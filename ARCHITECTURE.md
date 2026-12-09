# GGENESIS Core Architecture / Arquitectura de GGENESIS Core

[English](#english) | [Español](#español)

## English

### Scope

This repository contains a small Python prototype for the first shared part of the GGENESIS ecosystem: a manifest format and a process-local registry. It is not yet a distributed system or a general-purpose AI platform.

### Current components

- ModuleManifest validates module metadata from JSON.
- ModuleRegistry stores validated manifests in memory and supports register, get, list, and unregister operations.
- The ggenesis validate command-line interface validates one manifest file.

The manifest is data only. The registry does not import Python paths, execute plugins, open network connections, or load secrets.

### Data flow

1. A user provides a JSON manifest file.
2. The parser checks its JSON structure and required fields.
3. Validation checks the schema version, name, version, description, capabilities, and unknown fields.
4. Validated metadata can be placed in an in-memory registry.

The registry is local to one process and is lost when that process exits.

### Manifest rules

Schema version 1 requires name, version, and description. The optional capabilities field is a list of unique identifiers.

- Names use lowercase kebab case, such as sample-analyzer.
- Versions use three numeric components, such as 0.1.0.
- Descriptions are non-empty and limited to 280 characters.
- Capability identifiers are non-empty, unique, and limited to 64 characters.
- Unknown fields and unsupported schema versions are rejected.

### Source layout

- src/ggenesis_core/manifest.py defines parsing and validation.
- src/ggenesis_core/registry.py defines the in-memory registry.
- src/ggenesis_core/cli.py defines the command-line interface.
- examples/sample-module.json shows a valid manifest.

### Not implemented

The following items remain future work:

- Persistent storage or repository-wide module discovery.
- Module execution, process isolation, or lifecycle management.
- Network APIs, inter-module messaging, authentication, or permissions.
- AI provider integrations, data pipelines, or the specialized modules described in PROJECTS.md.
- Automated tests and continuous integration.

Future work should be added only after its behavior and security boundaries are specified.

## Español

### Alcance

Este repositorio contiene un prototipo pequeño en Python para la primera pieza compartida del ecosistema GGENESIS: un formato de manifiesto y un registro limitado al proceso actual. Todavía no es un sistema distribuido ni una plataforma de IA de propósito general.

### Componentes actuales

- ModuleManifest valida metadatos de módulos desde JSON.
- ModuleRegistry guarda manifiestos validados en memoria y permite registrarlos, consultarlos, listarlos y quitarlos.
- La interfaz de línea de comandos ggenesis validate valida un archivo de manifiesto.

El manifiesto contiene únicamente datos. El registro no importa rutas de Python, ejecuta complementos, abre conexiones de red ni carga secretos.

### Flujo de datos

1. Una persona proporciona un archivo de manifiesto JSON.
2. El analizador comprueba la estructura JSON y los campos obligatorios.
3. La validación revisa la versión del esquema, el nombre, la versión, la descripción, las capacidades y los campos desconocidos.
4. Los metadatos validados se pueden guardar en un registro en memoria.

El registro vive en un solo proceso y se pierde al cerrar ese proceso.

### Reglas del manifiesto

La versión 1 del esquema requiere nombre, versión y descripción. El campo opcional de capacidades es una lista de identificadores únicos.

- Los nombres usan minúsculas y guiones, por ejemplo sample-analyzer.
- Las versiones usan tres componentes numéricos, por ejemplo 0.1.0.
- Las descripciones no pueden estar vacías y tienen un máximo de 280 caracteres.
- Los identificadores de capacidades no pueden estar vacíos, deben ser únicos y admiten hasta 64 caracteres.
- Se rechazan los campos desconocidos y las versiones de esquema no admitidas.

### Estructura del código

- src/ggenesis_core/manifest.py define el análisis y la validación.
- src/ggenesis_core/registry.py define el registro en memoria.
- src/ggenesis_core/cli.py define la interfaz de línea de comandos.
- examples/sample-module.json muestra un manifiesto válido.

### Lo que aún no está implementado

Estos elementos siguen siendo trabajo futuro:

- Almacenamiento persistente o descubrimiento de módulos en todo el repositorio.
- Ejecución de módulos, aislamiento de procesos o administración de su ciclo de vida.
- APIs de red, mensajería entre módulos, autenticación o permisos.
- Integraciones con proveedores de IA, flujos de datos o los módulos especializados descritos en PROJECTS.md.
- Pruebas automatizadas e integración continua.

El trabajo futuro debe comenzar después de definir su comportamiento y sus límites de seguridad.