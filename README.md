# GGENESIS Core

GGENESIS Core is an early Python prototype for describing ecosystem modules with JSON manifests and keeping them in a small in-memory registry.

The current code can:

- Validate a module manifest against schema version 1.
- Register, retrieve, list, and unregister manifests in the current Python process.
- Validate a manifest from the command line.

It does not execute modules, connect services, persist registry data, or call an AI provider. Those capabilities are future work, not current features.

## Quick start

Requires Python 3.11 or newer. From the repository root, install the package in editable mode:

    python -m pip install -e .

Validate the included example:

    ggenesis validate examples/sample-module.json

The command prints the module name and version when the manifest is valid. It exits with a nonzero status and explains the problem when validation fails.

## Python API

    from ggenesis_core import ModuleManifest, ModuleRegistry

    manifest = ModuleManifest.from_json_file("examples/sample-module.json")
    registry = ModuleRegistry()
    registry.register(manifest)

    for item in registry.list_modules():
        print(f"{item.name}@{item.version}")

The registry exists only in memory. It does not import, start, or otherwise execute a module.

## Manifest format

A manifest uses JSON and contains a module name, version, short description, and optional capability identifiers. Names use lowercase kebab case. Versions use the three-part numeric form MAJOR.MINOR.PATCH.

    {
      "schema_version": 1,
      "name": "sample-analyzer",
      "version": "0.1.0",
      "description": "Example manifest for the GGENESIS Core prototype.",
      "capabilities": ["demo:hello"]
    }

See [examples/sample-module.json](examples/sample-module.json) for a complete example. Unknown fields are rejected so spelling mistakes do not silently pass validation.

## Project status

This is a small, early-stage prototype. The wider GGENESIS ecosystem and the modules listed in [PROJECTS.md](PROJECTS.md) are concepts and plans; they are not implemented by this repository. The current code is limited to manifest validation and an in-process registry.

There is no automated test suite or continuous-integration workflow in this repository yet. See [ROADMAP.md](ROADMAP.md) for planned work and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidance.

## Project documents

- [Architecture](ARCHITECTURE.md)
- [Planned ecosystem projects](PROJECTS.md)
- [Development roadmap](ROADMAP.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)