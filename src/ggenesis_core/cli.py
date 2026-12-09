"""Command-line interface for the GGENESIS Core prototype."""

import argparse
from collections.abc import Sequence
import sys
from pathlib import Path

from .manifest import ManifestError, ModuleManifest


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ggenesis",
        description="Validate GGENESIS module manifests.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    validate = commands.add_parser(
        "validate",
        help="parse and validate one JSON manifest",
    )
    validate.add_argument("path", type=Path, help="path to a JSON manifest file")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "validate":
        try:
            manifest = ModuleManifest.from_json_file(args.path)
        except ManifestError as exc:
            print(f"invalid manifest: {exc}", file=sys.stderr)
            return 2

        print(f"valid manifest: {manifest.name}@{manifest.version}")
        return 0

    return 2