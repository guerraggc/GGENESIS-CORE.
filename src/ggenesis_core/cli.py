"""Command-line interface for GGENESIS Core. / Interfaz de línea de comandos."""

import argparse
from collections.abc import Sequence
import sys
from pathlib import Path

from .manifest import ManifestError, ModuleManifest


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ggenesis",
        description="Validate module manifests / Valida manifiestos de módulos.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    validate = commands.add_parser(
        "validate",
        help="Parse and validate one JSON manifest / Analiza y valida un manifiesto JSON",
    )
    validate.add_argument(
        "path",
        type=Path,
        help="Path to a JSON manifest / Ruta a un manifiesto JSON",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "validate":
        try:
            manifest = ModuleManifest.from_json_file(args.path)
        except ManifestError as exc:
            print(f"invalid manifest / manifiesto inválido: {exc}", file=sys.stderr)
            return 2

        print(f"valid manifest / manifiesto válido: {manifest.name}@{manifest.version}")
        return 0

    return 2