import pytest

from coerceenv import (
    MissingEnvError,
    ParseEnvError,
    env,
    env_bool,
    env_duration,
    env_float,
    env_int,
    env_json,
    env_list,
)


def test_env_returns_raw_string(monkeypatch):
    monkeypatch.setenv("NAME", "  demo  ")
    assert env("NAME") == "demo"
    assert env("NAME", strip=False) == "  demo  "


def test_env_supports_default(monkeypatch):
    monkeypatch.delenv("MISSING", raising=False)
    assert env("MISSING", default="fallback") == "fallback"


def test_env_raises_for_missing_value(monkeypatch):
    monkeypatch.delenv("MISSING", raising=False)
    with pytest.raises(MissingEnvError):
        env("MISSING")


@pytest.mark.parametrize(
    ("raw", "expected"),
    [("true", True), ("YES", True), ("1", True), ("off", False), ("0", False)],
)
def test_env_bool(monkeypatch, raw, expected):
    monkeypatch.setenv("FEATURE_FLAG", raw)
    assert env_bool("FEATURE_FLAG") is expected


def test_env_bool_invalid(monkeypatch):
    monkeypatch.setenv("FEATURE_FLAG", "maybe")
    with pytest.raises(ParseEnvError):
        env_bool("FEATURE_FLAG")


def test_env_int_and_float(monkeypatch):
    monkeypatch.setenv("PORT", "8080")
    monkeypatch.setenv("THRESHOLD", "0.25")
    monkeypatch.setenv("HEX", "ff")
    assert env_int("PORT") == 8080
    assert env_float("THRESHOLD") == 0.25
    assert env_int("HEX", base=16) == 255


def test_env_json(monkeypatch):
    monkeypatch.setenv("APP_JSON", '{"debug": true, "retries": 3}')
    assert env_json("APP_JSON") == {"debug": True, "retries": 3}


def test_env_json_invalid(monkeypatch):
    monkeypatch.setenv("APP_JSON", "{broken}")
    with pytest.raises(ParseEnvError):
        env_json("APP_JSON")


def test_env_list(monkeypatch):
    monkeypatch.setenv("ALLOWED_HOSTS", "api.local, admin.local, ,cdn.local")
    assert env_list("ALLOWED_HOSTS") == ["api.local", "admin.local", "cdn.local"]
    assert env_list("ALLOWED_HOSTS", drop_empty=False) == [
        "api.local",
        "admin.local",
        "",
        "cdn.local",
    ]


def test_env_duration(monkeypatch):
    monkeypatch.setenv("CACHE_TTL", "1h30m15s")
    monkeypatch.setenv("TIMEOUT", "250ms")
    monkeypatch.setenv("SECONDS", "45")
    assert env_duration("CACHE_TTL") == 5415
    assert env_duration("TIMEOUT") == 0.25
    assert env_duration("SECONDS") == 45


def test_env_duration_invalid(monkeypatch):
    monkeypatch.setenv("CACHE_TTL", "1hour")
    with pytest.raises(ParseEnvError):
        env_duration("CACHE_TTL")
