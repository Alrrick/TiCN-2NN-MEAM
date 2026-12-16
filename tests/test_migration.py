"""Verify the corrected archive, source provenance, and workbook relationships."""

import hashlib
import json
import math
import re
import runpy
import unittest
from dataclasses import asdict
from pathlib import Path
from unittest.mock import patch

from ticn_analysis.cases import LEGACY_CASES, resolve_legacy_kind
from ticn_analysis.io import read_thermo
from ticn_analysis.workbook import audit_workbook

ROOT = Path(__file__).resolve().parents[1]


class CorrectedArchiveTests(unittest.TestCase):
    def test_public_source_files_match_migration_manifest(self):
        manifest = json.loads((ROOT / "provenance/migration-manifest.json").read_text())
        self.assertEqual(len(manifest["files"]), 800)
        for entry in manifest["files"]:
            if entry["git_ignored"]:
                continue  # Trajectories, binaries, and restarts are not needed in a clone.
            with self.subTest(path=entry["destination"]):
                path = ROOT / entry["destination"]
                self.assertTrue(path.is_file())
                self.assertEqual(path.stat().st_size, entry["size"])
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), entry["sha256"])

    def test_all_potential_copies_match_the_corrected_root(self):
        for name in ("TiCN.meam", "library.meam"):
            expected = (ROOT / name).read_bytes()
            paths = [
                p
                for folder in ("Elastic", "Surfaces", "Temp_Stab", "Temp_Stab_1K")
                for p in (ROOT / folder).rglob(name)
            ]
            self.assertEqual(len(paths), 35)
            for path in paths:
                with self.subTest(path=path):
                    self.assertEqual(path.read_bytes(), expected)
        text = (ROOT / "TiCN.meam").read_text()
        for parameter, value in (
            ("re(1,2)", "2.161"),
            ("alpha(1,2)", "4.61286"),
            ("re(1,3)", "2.1169"),
            ("alpha(1,3)", "4.87483"),
        ):
            self.assertRegex(text, re.escape(parameter) + r"\s*=\s*" + re.escape(value))

    def test_case_configuration_and_wrappers_match_original_scripts(self):
        evidence = json.loads((ROOT / "provenance/reference-generation.json").read_text())["cases"]
        for kind, case in LEGACY_CASES.items():
            path = ROOT / case.directory / "analyze_stability.py"
            key = str(path.relative_to(ROOT))
            with self.subTest(case=case.directory):
                self.assertEqual(case.block_count, evidence[key]["block_count"])
                with patch("ticn_analysis.legacy.run_stability") as run, patch("builtins.print"):
                    runpy.run_path(str(path), run_name="__main__")
                run.assert_called_once_with(
                    Path.cwd(), Path.cwd(), kind=kind, overwrite=True, show=True
                )

    def test_complete_thermo_logs_and_bulk_temperature_inputs(self):
        for kind, profile in LEGACY_CASES.items():
            cases = sorted((ROOT / profile.directory).glob("*-Ti(*)"))
            self.assertEqual(len(cases), 5)
            for case in cases:
                with self.subTest(case=case):
                    path = case / "temp_v1.log"
                    self.assertEqual(len(read_thermo(path)), 3 if kind.startswith("bulk") else 4)
                    self.assertIn("Total wall time:", path.read_text())
                    if kind.startswith("bulk"):
                        text = (case / "temp_code.inp").read_text()
                        match = re.search(r"variable Temper equal ([\d.]+)", text)
                        self.assertEqual(float(match[1]), profile.target_temperature_kelvin)

    def test_lammps_input_references_exist(self):
        inputs = [
            p
            for name in ("Elastic", "Surfaces", "Temp_Stab", "Temp_Stab_1K")
            for p in (ROOT / name).rglob("*")
            if p.suffix in (".inp", ".mod", ".elastic")
        ]
        for path in inputs:
            for line in path.read_text().splitlines():
                tokens = line.split("#", 1)[0].split()
                if not tokens:
                    continue
                if tokens[0] in ("include", "read_data", "jump"):
                    target = tokens[1].replace("${i}", "1")
                    with self.subTest(path=path, target=target):
                        self.assertTrue((path.parent / target).is_file())
                if tokens[0] == "pair_coeff":
                    for target in ("TiCN.meam", "library.meam"):
                        self.assertTrue((path.parent / target).is_file())

    def test_old_surface_alias_resolves_by_orientation(self):
        for kind in ("surface-110", "surface-111-ti", "surface-111-x"):
            self.assertEqual(
                resolve_legacy_kind("surface-other", Path(LEGACY_CASES[kind].directory)), kind
            )
        with self.assertRaises(ValueError):
            resolve_legacy_kind("surface-other", Path("unspecified"))

    def test_workbook_matches_and_discrepancies_are_explicit(self):
        records = audit_workbook(ROOT, ROOT / "Tablitas de datos_3.xlsx")
        expected = json.loads((ROOT / "provenance/workbook-audit.json").read_text())
        for record, saved in zip(records, expected["records"], strict=True):
            with self.subTest(sheet=record.sheet, cell=record.cell):
                # Python versions can round the last digit of a statistic differently.
                self.assertTrue(
                    math.isclose(
                        record.calculated,
                        saved["calculated"],
                        rel_tol=1e-12,
                        abs_tol=1e-9,
                    ),
                    f"{record.calculated} differs from {saved['calculated']}",
                )
                self.assertEqual(asdict(record), {**saved, "calculated": record.calculated})
        self.assertEqual(len(records), 224)
        self.assertEqual(sum(record.matches for record in records), 184)
        for record in records:
            if not record.matches:
                self.assertEqual(record.sheet, "Energias Superficiales")
                self.assertTrue(record.source.startswith("Temp_Stab_1K/"))
