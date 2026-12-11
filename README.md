# GGENESIS Core

[English](#english) | [Español](#español)

## English

GGENESIS Core is an early Python prototype for describing ecosystem modules with JSON manifests and keeping them in a small in-memory registry.

The current code can:

- Validate a module manifest against schema version 1.
- Register, retrieve, list, and unregister manifests in the current Python process.
- Validate a manifest from the command line.

It does not execute modules, connect services, persist registry data, or call an AI provider. Those capabilities are future work, not current features.

### Quick start

Requires Python 3.11 or newer. From the repository root, install the package in editable mode:

    python -m pip install -e .

Validate the included example:

    ggenesis validate examples/sample-module.json

The command prints the module name and version when the manifest is valid. It exits with a nonzero status and explains the problem when validation fails.

### Python API

    from ggenesis_core import ModuleManifest, ModuleRegistry

    manifest = ModuleManifest.from_json_file("examples/sample-module.json")
    registry = ModuleRegistry()
    registry.register(manifest)

    for item in registry.list_modules():
        print(f"{item.name}@{item.version}")

The registry exists only in memory. It does not import, start, or otherwise execute a module.

### Manifest format

A manifest uses JSON and contains a module name, version, short description, and optional capability identifiers. Names use lowercase kebab case. Versions use the three-part numeric form MAJOR.MINOR.PATCH.

    {
      "schema_version": 1,
      "name": "sample-analyzer",
      "version": "0.1.0",
      "description": "Example manifest for the GGENESIS Core prototype.",
      "capabilities": ["demo:hello"]
    }

See [examples/sample-module.json](examples/sample-module.json) for a complete example. Unknown fields are rejected so spelling mistakes do not silently pass validation.

### Project status

This is a small, early-stage prototype. The wider GGENESIS ecosystem and the modules listed in [PROJECTS.md](PROJECTS.md) are concepts and plans; they are not implemented by this repository. The current code is limited to manifest validation and an in-process registry.

There is no automated test suite or continuous-integration workflow in this repository yet. See [ROADMAP.md](ROADMAP.md) for planned work and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidance.

### Project documents

- [Architecture](ARCHITECTURE.md)
- [Planned ecosystem projects](PROJECTS.md)
- [Development roadmap](ROADMAP.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)

## Español

GGENESIS Core es un prototipo inicial en Python para describir los módulos del ecosistema mediante manifiestos JSON y mantenerlos en un registro pequeño en memoria.

El código actual puede:

- Validar un manifiesto de módulo con la versión 1 del esquema.
- Registrar, consultar, listar y quitar manifiestos durante el proceso actual de Python.
- Validar un manifiesto desde la línea de comandos.

No ejecuta módulos, conecta servicios, guarda el registro de forma persistente ni llama a proveedores de IA. Esas capacidades son trabajo futuro, no funciones actuales.

### Inicio rápido

Requiere Python 3.11 o posterior. Desde la raíz del repositorio, instala el paquete en modo editable:

    python -m pip install -e .

Valida el ejemplo incluido:

    ggenesis validate examples/sample-module.json

Si el manifiesto es válido, el comando muestra el nombre y la versión del módulo. Si la validación falla, termina con un código distinto de cero y explica el problema.

### API de Python

    from ggenesis_core import ModuleManifest, ModuleRegistry

    manifest = ModuleManifest.from_json_file("examples/sample-module.json")
    registry = ModuleRegistry()
    registry.register(manifest)

    for item in registry.list_modules():
        print(f"{item.name}@{item.version}")

El registro existe solo en memoria. No importa, inicia ni ejecuta módulos.

### Formato del manifiesto

El manifiesto usa JSON e incluye el nombre del módulo, su versión, una descripción breve y una lista opcional de identificadores de capacidades. El nombre usa minúsculas y guiones. La versión usa tres componentes numéricos: MAJOR.MINOR.PATCH.

    {
      "schema_version": 1,
      "name": "sample-analyzer",
      "version": "0.1.0",
      "description": "Example manifest for the GGENESIS Core prototype.",
      "capabilities": ["demo:hello"]
    }

Consulta [examples/sample-module.json](examples/sample-module.json) para ver un ejemplo completo. Se rechazan los campos desconocidos para que los errores de escritura no pasen inadvertidos.

### Estado del proyecto

Este es un prototipo pequeño y en etapa inicial. El ecosistema GGENESIS y los módulos descritos en [PROJECTS.md](PROJECTS.md) son conceptos y planes; este repositorio todavía no los implementa. El código actual se limita a validar manifiestos y mantener un registro dentro del proceso.

El repositorio aún no tiene una suite de pruebas automatizadas ni un flujo de integración continua. Consulta [ROADMAP.md](ROADMAP.md) para ver el trabajo planeado y [CONTRIBUTING.md](CONTRIBUTING.md) para las pautas de contribución.

### Documentos del proyecto

- [Arquitectura](ARCHITECTURE.md)
- [Proyectos planeados del ecosistema](PROJECTS.md)
- [Hoja de ruta de desarrollo](ROADMAP.md)
- [Cómo contribuir](CONTRIBUTING.md)
- [Licencia MIT](LICENSE)
