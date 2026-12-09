"""JSON parsing and validation for module manifests. / Análisis y validación de manifiestos."""

from collections.abc import Mapping
from dataclasses import dataclass
import json
from pathlib import Path
import re
from typing import Any

_NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_VERSION_PATTERN = re.compile(
    r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$"
)
_CAPABILITY_PATTERN = re.compile(r"^[a-z0-9][a-z0-9._:-]{0,63}$")
_ALLOWED_FIELDS = {"schema_version", "name", "version", "description", "capabilities"}


class ManifestError(ValueError):
    """Raised when a manifest is invalid. / Se lanza cuando un manifiesto no es válido."""


@dataclass(frozen=True, slots=True)
class ModuleManifest:
    """Validated immutable module metadata. / Metadatos validados e inmutables."""

    name: str
    version: str
    description: str
    capabilities: tuple[str, ...] = ()
    schema_version: int = 1

    def __post_init__(self) -> None:
        if type(self.schema_version) is not int or self.schema_version != 1:
            raise ManifestError(
                "schema_version must be the integer 1 / "
                "schema_version debe ser el entero 1"
            )

        if not isinstance(self.name, str) or not _NAME_PATTERN.fullmatch(self.name):
            raise ManifestError(
                "name must use lowercase kebab case, for example sample-analyzer / "
                "name debe usar minúsculas y guiones, por ejemplo sample-analyzer"
            )

        if not isinstance(self.version, str) or not _VERSION_PATTERN.fullmatch(
            self.version
        ):
            raise ManifestError(
                "version must use MAJOR.MINOR.PATCH numeric form / "
                "version debe usar el formato numérico MAJOR.MINOR.PATCH"
            )

        if (
            not isinstance(self.description, str)
            or not self.description.strip()
            or self.description != self.description.strip()
        ):
            raise ManifestError(
                "description must be non-empty without outer spaces / "
                "description no puede estar vacía ni tener espacios al inicio o al final"
            )

        if len(self.description) > 280:
            raise ManifestError(
                "description must be 280 characters or fewer / "
                "description debe tener 280 caracteres o menos"
            )

        if not isinstance(self.capabilities, tuple):
            raise ManifestError(
                "capabilities must be a tuple of strings / "
                "capabilities debe ser una tupla de cadenas"
            )

        for capability in self.capabilities:
            if (
                not isinstance(capability, str)
                or not _CAPABILITY_PATTERN.fullmatch(capability)
            ):
                raise ManifestError(
                    "each capability must be a lowercase identifier of at most "
                    "64 characters / cada capacidad debe ser un identificador en "
                    "minúsculas de hasta 64 caracteres"
                )

        if len(set(self.capabilities)) != len(self.capabilities):
            raise ManifestError(
                "capabilities must not contain duplicates / "
                "capabilities no debe contener duplicados"
            )

    @classmethod
    def from_mapping(cls, data: Mapping[str, Any]) -> "ModuleManifest":
        """Build a manifest from a decoded JSON object. / Crea un manifiesto desde un objeto JSON."""

        if not isinstance(data, Mapping):
            raise ManifestError(
                "manifest must be a JSON object / el manifiesto debe ser un objeto JSON"
            )

        unknown_fields = sorted(str(key) for key in set(data) - _ALLOWED_FIELDS)
        if unknown_fields:
            fields = ", ".join(unknown_fields)
            raise ManifestError(
                f"unknown field(s) / campo(s) desconocido(s): {fields}"
            )

        missing_fields = [
            field for field in ("name", "version", "description") if field not in data
        ]
        if missing_fields:
            fields = ", ".join(missing_fields)
            raise ManifestError(
                f"missing field(s) / campo(s) faltante(s): {fields}"
            )

        capabilities = data.get("capabilities", [])
        if not isinstance(capabilities, list):
            raise ManifestError(
                "capabilities must be a JSON array / "
                "capabilities debe ser una lista JSON"
            )

        try:
            return cls(
                name=data["name"],
                version=data["version"],
                description=data["description"],
                capabilities=tuple(capabilities),
                schema_version=data.get("schema_version", 1),
            )
        except TypeError as exc:
            raise ManifestError(
                "manifest fields have invalid types / "
                "los campos del manifiesto tienen tipos no válidos"
            ) from exc

    @classmethod
    def from_json(cls, raw_json: str) -> "ModuleManifest":
        """Parse and validate a JSON string. / Analiza y valida una cadena JSON."""

        if not isinstance(raw_json, str):
            raise ManifestError(
                "manifest JSON must be text / el JSON del manifiesto debe ser texto"
            )

        try:
            data = json.loads(raw_json)
        except json.JSONDecodeError as exc:
            raise ManifestError(
                "invalid JSON at line "
                f"{exc.lineno}, column {exc.colno} / "
                "JSON no válido en la línea "
                f"{exc.lineno}, columna {exc.colno}: {exc.msg}"
            ) from exc

        return cls.from_mapping(data)

    @classmethod
    def from_json_file(cls, path: str | Path) -> "ModuleManifest":
        """Read and validate a UTF-8 JSON file. / Lee y valida un archivo JSON UTF-8."""

        manifest_path = Path(path)
        try:
            raw_json = manifest_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise ManifestError(
                f"cannot read manifest / no se puede leer el manifiesto "
                f"{manifest_path}: {exc}"
            ) from exc

        return cls.from_json(raw_json)

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable dictionary. / Devuelve un diccionario serializable como JSON."""

        return {
            "schema_version": self.schema_version,
            "name": self.name,
            "version": self.version,
            "description": self.description,
            "capabilities": list(self.capabilities),
        }