# GGENESIS Core Architecture

## Scope

This repository contains a small Python prototype for the first shared part of the GGENESIS ecosystem: a manifest format and a process-local registry. It is not yet a distributed system or a general-purpose AI platform.

## Current components

- ModuleManifest validates module metadata from JSON.
- ModuleRegistry stores validated manifests in memory and supports register, get, list, and unregister operations.
- The ggenesis validate command-line interface validates one manifest file.

The manifest is data only. The registry does not import Python paths, execute plugins, open network connections, or load secrets.

## Data flow

1. A user provides a JSON manifest file.
2. The parser checks its JSON structure and required fields.
3. Validation checks the schema version, name, version, description, capabilities, and unknown fields.
4. Validated metadata can be placed in an in-memory registry.

The registry is local to one process and is lost when that process exits.

## Manifest rules

Schema version 1 requires name, version, and description. The optional capabilities field is a list of unique identifiers.

- Names use lowercase kebab case, such as sample-analyzer.
- Versions use three numeric components, such as 0.1.0.
- Descriptions are non-empty and limited to 280 characters.
- Capability identifiers are non-empty, unique, and limited to 64 characters.
- Unknown fields and unsupported schema versions are rejected.

## Source layout

- src/ggenesis_core/manifest.py defines parsing and validation.
- src/ggenesis_core/registry.py defines the in-memory registry.
- src/ggenesis_core/cli.py defines the command-line interface.
- examples/sample-module.json shows a valid manifest.

## Not implemented

The following items remain future work:

- Persistent storage or repository-wide module discovery.
- Module execution, process isolation, or lifecycle management.
- Network APIs, inter-module messaging, authentication, or permissions.
- AI provider integrations, data pipelines, or the specialized modules described in PROJECTS.md.
- Automated tests and continuous integration.

Future work should be added only after its behavior and security boundaries are specified.