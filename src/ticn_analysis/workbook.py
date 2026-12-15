"""Read-only comparisons against cached cells in the supplied research workbook.

This module does not recalculate Excel formulas or modify the XLSX archive.
"""

import argparse
import hashlib
import json
import math
import posixpath
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from statistics import mean
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from .cases import LEGACY_CASES
from .io import read_thermo
from .layers import analyze_layer, layer_paths
from .legacy import COMPOSITIONS, legacy_statistics

MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def cached_cells(path: Path) -> dict[str, dict[str, str]]:
    """Return sheet names and cached scalar values, resolving workbook relationships."""
    with ZipFile(path) as archive:
        strings = []
        if "xl/sharedStrings.xml" in archive.namelist():
            strings = [
                "".join(node.itertext())
                for node in ET.fromstring(archive.read("xl/sharedStrings.xml"))
            ]
        relationships = {
            node.attrib["Id"]: node.attrib["Target"]
            for node in ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        }
        sheets = ET.fromstring(archive.read("xl/workbook.xml")).find(f"{MAIN}sheets")
        if sheets is None:
            raise ValueError("workbook has no sheets")
        result = {}
        for sheet in sheets:
            target = relationships[sheet.attrib[f"{REL}id"]]
            member = (
                target.lstrip("/") if target.startswith("/") else posixpath.normpath("xl/" + target)
            )
            cells = {}
            for cell in ET.fromstring(archive.read(member)).iter(f"{MAIN}c"):
                value = cell.find(f"{MAIN}v")
                if value is not None and value.text is not None:
                    text = value.text
                    if cell.attrib.get("t") == "s":
                        text = strings[int(text)]
                    cells[cell.attrib["r"]] = text
                elif cell.attrib.get("t") == "inlineStr":
                    cells[cell.attrib["r"]] = "".join(cell.itertext())
            result[sheet.attrib["name"]] = cells
    return result


@dataclass(frozen=True)
class Comparison:
    sheet: str
    cell: str
    source: str
    calculated: float
    cached: float
    matches: bool


def audit_workbook(root: Path, workbook: Path) -> list[Comparison]:
    """Compare identifiable numerical ranges; mismatches remain explicit evidence."""
    sheets = cached_cells(workbook)
    records: list[Comparison] = []

    def compare(sheet: str, cell: str, value: float, source: str) -> None:
        cached = float(sheets[sheet][cell])
        records.append(
            Comparison(
                sheet,
                cell,
                source,
                value,
                cached,
                math.isclose(value, cached, rel_tol=1e-12, abs_tol=1e-9),
            )
        )

    cases = [
        f"{label}-Ti(C{x},N{COMPOSITIONS[::-1][i]})"
        for i, (label, x) in enumerate(zip("ABCDE", COMPOSITIONS, strict=True))
    ]
    for index, case in enumerate(cases):
        path = Path("Temp_Stab") / case / "temp_v1.log"
        bulk_values = legacy_statistics(root / path).legacy_values()
        for column, value in zip("PQRS", bulk_values, strict=True):
            compare("bulk a 300k", f"{column}{index + 4}", value, str(path))
        path = Path("Temp_Stab_1K") / case / "temp_v1.log"
        for column, value in zip(
            "CDEF", legacy_statistics(root / path).legacy_values(), strict=True
        ):
            compare("Energias Superficiales", f"{column}{index + 4}", value, str(path))
        # Surface-energy reference energies are separate, manually entered cells.
        energy = legacy_statistics(root / path).potential_mean_ev / 4096
        for base in (15, 36, 57, 78):
            compare("Energias Superficiales", f"C{base + 3 * index}", energy, str(path))

    for material, start in (("TiC", 4), ("TiN", 27)):
        directory = Path("Surfaces/100 Atomic Surface Analisis") / material
        for index, layer in enumerate(("z1", "z2", "z3", "z4")):
            result = analyze_layer(layer_paths(root / directory, layer, 400, 451, 1), legacy=True)
            layer_values = [
                result.titanium_mean_angstrom,
                result.titanium_sd_angstrom,
                result.anion_mean_angstrom,
                result.anion_sd_angstrom,
                result.width_angstrom,
                result.legacy_width_error_angstrom,
            ]
            for offset, layer_value in enumerate(layer_values):
                assert layer_value is not None
                cell = f"{'C' if offset % 2 == 0 else 'D'}{start + 5 * index + offset // 2}"
                compare("SupAnalys", cell, layer_value, str(directory / layer))

    patterns = (
        r"^Bulk Modulus = ([\d.eE+-]+) GPa$",
        r"^Elastic Constant C11all = ([\d.eE+-]+) GPa$",
        r"^Elastic Constant C12all = ([\d.eE+-]+) GPa$",
        r"^Elastic Constant C44all = ([\d.eE+-]+) GPa$",
    )
    for index, case in enumerate(cases):
        collected: list[list[float]] = [[], [], [], []]
        for version, column in enumerate("DEFG", 1):
            path = Path("Elastic") / case / f"{case[2:]}_v{version}.log"
            if not (root / path).exists():
                continue
            text = (root / path).read_text()
            for offset, pattern in enumerate(patterns):
                match = re.search(pattern, text, re.MULTILINE)
                if match is None:
                    raise ValueError(f"{path}: missing final elastic result")
                value = float(match[1])
                collected[offset].append(value)
                compare("Datos Elásticos", f"{column}{5 + 5 * index + offset}", value, str(path))
        for offset, elastic_values in enumerate(collected):
            compare(
                "Datos Elásticos",
                f"J{5 + 5 * index + offset}",
                mean(elastic_values) / 100,
                f"Elastic/{case}: average of available versions / 100",
            )

    for kind, base in (
        ("surface-100", 15),
        ("surface-110", 36),
        ("surface-111-ti", 57),
        ("surface-111-x", 78),
    ):
        profile = LEGACY_CASES[kind]
        for index, case in enumerate(cases):
            path = Path(profile.directory) / case / "temp_v1.log"
            unrelaxed = read_thermo(root / path, max_blocks=1)[0].column("PotEng")[0]
            relaxed = legacy_statistics(
                root / path, block_count=profile.block_count
            ).potential_mean_ev
            compare("Energias Superficiales", f"F{base + 3 * index}", unrelaxed, str(path))
            compare("Energias Superficiales", f"F{base + 3 * index + 1}", relaxed, str(path))
    return records


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    records = audit_workbook(args.root, args.workbook)
    print(
        json.dumps(
            {
                "workbook_sha256": hashlib.sha256(args.workbook.read_bytes()).hexdigest(),
                "method": "Compare cached cells; no workbook writes or formula recalculation",
                "relative_tolerance": 1e-12,
                "absolute_tolerance": 1e-9,
                "comparisons": len(records),
                "matches": sum(r.matches for r in records),
                "records": [asdict(r) for r in records],
            },
            indent=2,
            allow_nan=False,
        )
    )


if __name__ == "__main__":
    main()
