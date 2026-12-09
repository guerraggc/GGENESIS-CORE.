"""Small building blocks for GGENESIS Core. / Componentes básicos de GGENESIS Core."""

from .manifest import ManifestError, ModuleManifest
from .registry import DuplicateModuleError, ModuleRegistry

__all__ = [
    "DuplicateModuleError",
    "ManifestError",
    "ModuleManifest",
    "ModuleRegistry",
]