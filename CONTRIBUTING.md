# Contributing to GGENESIS Core / Cómo contribuir a GGENESIS Core

[English](#english) | [Español](#español)

## English

Thanks for considering a contribution. This repository is an early prototype, so focused fixes and clear proposals are especially useful.

### Before making a change

- Check the current scope in the README and architecture document.
- Open an issue for a larger feature so its behavior can be discussed before implementation.
- Keep changes aligned with the current manifest and in-memory registry prototype.
- Do not add claims about completed modules, users, downloads, or integrations without evidence.

### Development setup

Use Python 3.11 or newer. From the repository root:

    python -m pip install -e .
    ggenesis validate examples/sample-module.json

Automated tests and CI are not configured yet. When proposing a change, describe the checks you ran and include regression coverage when the project test setup is established.

### Pull requests

A pull request should explain:

1. What changed.
2. Why the change is useful.
3. How it was checked.
4. Any limitations or follow-up work.

Keep pull requests focused. Do not include credentials, API keys, private user data, or unrelated generated files.

### Project conduct

Be respectful, specific, and constructive in issues and reviews. Contributions are covered by the repository MIT License.

## Español

Gracias por considerar una contribución. Este repositorio es un prototipo inicial, así que son especialmente útiles las correcciones puntuales y las propuestas claras.

### Antes de hacer un cambio

- Revisa el alcance actual en el README y el documento de arquitectura.
- Abre un issue para una función grande y conversa sobre su comportamiento antes de implementarla.
- Mantén los cambios alineados con el prototipo actual de manifiestos y registro en memoria.
- No agregues afirmaciones sobre módulos terminados, usuarios, descargas o integraciones sin evidencia.

### Preparación del entorno

Usa Python 3.11 o posterior. Desde la raíz del repositorio:

    python -m pip install -e .
    ggenesis validate examples/sample-module.json

Todavía no hay pruebas automatizadas ni CI. Al proponer un cambio, describe las comprobaciones que ejecutaste e incluye pruebas de regresión cuando el proyecto tenga una configuración de pruebas.

### Pull requests

Una pull request debe explicar:

1. Qué cambió.
2. Por qué sirve el cambio.
3. Cómo se comprobó.
4. Qué limitaciones o tareas de seguimiento quedan.

Mantén las pull requests enfocadas. No incluyas credenciales, claves de API, datos privados de usuarios ni archivos generados que no correspondan.

### Conducta en el proyecto

Mantén una comunicación respetuosa, específica y constructiva en los issues y las revisiones. Las contribuciones están cubiertas por la licencia MIT del repositorio.