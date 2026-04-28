from __future__ import annotations

import json
import os
import re
from typing import Any, Callable, Iterable, TypeVar

T = TypeVar("T")
MISSING = object()
_DURATION_PART_RE = re.compile(r"(?P<value>\d+)(?P<unit>ms|s|m|h|d)")
_DURATION_UNITS = {
    "ms": 0.001,
    "s": 1,
    "m": 60,
    "h": 3600,
    "d": 86400,
}
_TRUE_VALUES = {"1", "true", "t", "yes", "y", "on"}
_FALSE_VALUES = {"0", "false", "f", "no", "n", "off"}


class EnvError(ValueError):
    """Base error for environment parsing failures."""


class MissingEnvError(EnvError):
    """Raised when a required environment variable is missing."""


class ParseEnvError(EnvError):
    """Raised when an environment variable cannot be parsed."""


def env(
    name: str,
    cast: Callable[[str], T] | None = None,
    default: T | object = MISSING,
    *,
    strip: bool = True,
) -> T | str:
    value = os.getenv(name)
    if value is None:
        if default is MISSING:
            raise MissingEnvError(f"Environment variable '{name}' is required")
        return default  # type: ignore[return-value]

    if strip:
        value = value.strip()

    if cast is None:
        return value

    try:
        return cast(value)
    except EnvError:
        raise
    except Exception as exc:  # pragma: no cover - defensive wrapper
        raise ParseEnvError(f"Could not parse environment variable '{name}': {exc}") from exc


def env_bool(name: str, default: bool | object = MISSING) -> bool:
    def parse(value: str) -> bool:
        lowered = value.strip().lower()
        if lowered in _TRUE_VALUES:
            return True
        if lowered in _FALSE_VALUES:
            return False
        raise ParseEnvError(
            f"Environment variable '{name}' must be a boolean string; got {value!r}"
        )

    return env(name, parse, default)


def env_int(name: str, default: int | object = MISSING, *, base: int = 10) -> int:
    return env(name, lambda value: int(value, base=base), default)


def env_float(name: str, default: float | object = MISSING) -> float:
    return env(name, float, default)


def env_json(name: str, default: Any = MISSING) -> Any:
    def parse(value: str) -> Any:
        try:
            return json.loads(value)
        except json.JSONDecodeError as exc:
            raise ParseEnvError(
                f"Environment variable '{name}' must contain valid JSON: {exc.msg}"
            ) from exc

    return env(name, parse, default)


def env_list(
    name: str,
    default: list[str] | object = MISSING,
    *,
    separator: str = ",",
    strip_items: bool = True,
    drop_empty: bool = True,
) -> list[str]:
    def parse(value: str) -> list[str]:
        items = value.split(separator)
        if strip_items:
            items = [item.strip() for item in items]
        if drop_empty:
            items = [item for item in items if item]
        return items

    return env(name, parse, default)


def env_duration(name: str, default: float | object = MISSING) -> float:
    def parse(value: str) -> float:
        compact = value.replace(" ", "")
        if compact.isdigit():
            return float(compact)

        total = 0.0
        position = 0
        for match in _DURATION_PART_RE.finditer(compact):
            if match.start() != position:
                raise ParseEnvError(
                    f"Environment variable '{name}' must be a duration like '30s', '5m', or '1h30m'"
                )
            total += int(match.group("value")) * _DURATION_UNITS[match.group("unit")]
            position = match.end()

        if position != len(compact) or total == 0.0:
            raise ParseEnvError(
                f"Environment variable '{name}' must be a duration like '30s', '5m', or '1h30m'"
            )
        return total

    return env(name, parse, default)
