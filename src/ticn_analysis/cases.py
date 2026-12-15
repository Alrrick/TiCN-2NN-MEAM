"""Scientific selections verified against the corrected paper-source scripts."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class LegacyCase:
    directory: str
    block_count: int
    target_temperature_kelvin: int


LEGACY_CASES = {
    "bulk": LegacyCase("Temp_Stab", 2, 300),
    "bulk-1k": LegacyCase("Temp_Stab_1K", 2, 1),
    "surface-100": LegacyCase("Surfaces/1k (100) Real", 3, 1),
    "surface-110": LegacyCase("Surfaces/1k (110)", 3, 1),
    "surface-111-ti": LegacyCase("Surfaces/1k (111) Ti", 3, 1),
    "surface-111-x": LegacyCase("Surfaces/1k (111) X", 2, 1),
}


def resolve_legacy_kind(kind: str, directory: Path) -> str:
    """Resolve the old surface-other alias only for a recognized case folder."""
    if kind == "surface-other":
        matches = [
            name
            for name, case in LEGACY_CASES.items()
            if name.startswith("surface-") and Path(case.directory).name == directory.name
        ]
        if len(matches) != 1:
            raise ValueError("surface-other requires a known case folder; specify the surface kind")
        return matches[0]
    if kind not in LEGACY_CASES:
        raise ValueError(f"unknown legacy case kind: {kind}")
    # Avoid mislabelling the temperature or selection of recognized archive folders.
    for name, case in LEGACY_CASES.items():
        if Path(case.directory).name == directory.name and name != kind:
            raise ValueError(f"{directory.name} requires --kind {name}")
    return kind
