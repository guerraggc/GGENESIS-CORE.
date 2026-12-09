"""Process-local registry for module metadata. / Registro local de metadatos de módulos."""

from .manifest import ModuleManifest


class DuplicateModuleError(ValueError):
    """Raised for duplicate names. / Se lanza cuando se repite un nombre."""


class ModuleRegistry:
    """Store metadata without executing modules. / Guarda metadatos sin ejecutar módulos."""

    def __init__(self) -> None:
        self._modules: dict[str, ModuleManifest] = {}

    def register(self, manifest: ModuleManifest) -> None:
        """Register a manifest. / Registra un manifiesto."""

        if not isinstance(manifest, ModuleManifest):
            raise TypeError(
                "manifest must be a ModuleManifest / "
                "manifest debe ser una instancia de ModuleManifest"
            )

        if manifest.name in self._modules:
            raise DuplicateModuleError(
                f"module is already registered / el módulo ya está registrado: "
                f"{manifest.name}"
            )

        self._modules[manifest.name] = manifest

    def get(self, name: str) -> ModuleManifest:
        """Return a manifest by name. / Devuelve un manifiesto por nombre."""

        try:
            return self._modules[name]
        except KeyError as exc:
            raise KeyError(
                f"unknown module / módulo desconocido: {name}"
            ) from exc

    def list_modules(self) -> tuple[ModuleManifest, ...]:
        """Return manifests in name order. / Devuelve los manifiestos ordenados por nombre."""

        return tuple(self._modules[name] for name in sorted(self._modules))

    def unregister(self, name: str) -> bool:
        """Remove a manifest and report whether it existed. / Quita un manifiesto e indica si existía."""

        return self._modules.pop(name, None) is not None