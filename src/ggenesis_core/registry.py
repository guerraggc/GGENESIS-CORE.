"""Process-local registry for validated module manifests."""

from .manifest import ModuleManifest


class DuplicateModuleError(ValueError):
    """Raised when a module name is already registered."""


class ModuleRegistry:
    """Store module metadata in memory without importing or executing modules."""

    def __init__(self) -> None:
        self._modules: dict[str, ModuleManifest] = {}

    def register(self, manifest: ModuleManifest) -> None:
        """Register a manifest; names must be unique within this registry."""

        if not isinstance(manifest, ModuleManifest):
            raise TypeError("manifest must be a ModuleManifest")

        if manifest.name in self._modules:
            raise DuplicateModuleError(f"module is already registered: {manifest.name}")

        self._modules[manifest.name] = manifest

    def get(self, name: str) -> ModuleManifest:
        """Return a registered manifest by its name."""

        try:
            return self._modules[name]
        except KeyError as exc:
            raise KeyError(f"unknown module: {name}") from exc

    def list_modules(self) -> tuple[ModuleManifest, ...]:
        """Return registered manifests in name order."""

        return tuple(self._modules[name] for name in sorted(self._modules))

    def unregister(self, name: str) -> bool:
        """Remove a manifest, returning whether the name was registered."""

        return self._modules.pop(name, None) is not None