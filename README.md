# coerceenv

Tiny dependency-free environment variable parsing for Python.

`coerceenv` helps small apps and scripts read environment variables safely without pulling in a full settings framework. It focuses on a strong MVP: a small API, predictable errors, and the coercions people reach for most often.

## Why

Reading env vars by hand usually turns into repetitive code:

- string-to-bool conversion
- JSON parsing
- comma-separated list parsing
- duration parsing (`1h30m`, `15s`, `250ms`)
- good errors when required values are missing

`coerceenv` wraps those cases in a tiny library with no runtime dependencies.

## Install

```bash
pip install coerceenv
```

## Quick start

```python
from coerceenv import env, env_bool, env_duration, env_int, env_json, env_list

debug = env_bool("DEBUG", default=False)
port = env_int("PORT", default=8000)
cache_ttl_seconds = env_duration("CACHE_TTL", default=300)
allowed_hosts = env_list("ALLOWED_HOSTS", default=["localhost"])
service_account = env_json("SERVICE_ACCOUNT_JSON", default={})
app_name = env("APP_NAME", default="demo")
```

## API

### `env(name, cast=None, default=MISSING, strip=True)`

Read a variable as a string or pass a custom `cast` callable.

```python
workers = env("WORKERS", int, default=4)
```

### `env_bool(name, default=MISSING)`

Accepted true values: `1`, `true`, `t`, `yes`, `y`, `on`

Accepted false values: `0`, `false`, `f`, `no`, `n`, `off`

### `env_int(name, default=MISSING, base=10)`

```python
port = env_int("PORT", default=8000)
mask = env_int("FILE_MASK", base=8)
```

### `env_float(name, default=MISSING)`

### `env_json(name, default=MISSING)`

Parses JSON objects, arrays, numbers, booleans, and strings.

### `env_list(name, default=MISSING, separator=",", strip_items=True, drop_empty=True)`

```python
origins = env_list("CORS_ORIGINS", separator=",")
```

### `env_duration(name, default=MISSING)`

Returns seconds as `float`.

Supported units:

- `ms`
- `s`
- `m`
- `h`
- `d`

Examples:

- `45` → `45.0`
- `30s` → `30.0`
- `5m` → `300.0`
- `1h30m` → `5400.0`
- `250ms` → `0.25`

## Error model

- `MissingEnvError`: required variable is not set
- `ParseEnvError`: variable exists but cannot be parsed
- `EnvError`: common base class

## Project structure

```text
coerceenv/
├── .github/workflows/python-ci.yml
├── pyproject.toml
├── README.md
├── src/coerceenv/
│   ├── __init__.py
│   └── core.py
└── tests/
    └── test_core.py
```

## Release checklist

- [x] Define small MVP around common env coercions
- [x] Implement library code
- [x] Add tests for happy paths and failures
- [x] Write English README
- [x] Add GitHub Actions CI
- [ ] Publish to PyPI
- [ ] Add type-checking / lint workflow

## Limitations

- No nested settings model or dataclass integration yet
- No `.env` file loading; this package only reads process environment variables
- Duration parsing supports compact units only (`1h30m`, not `1 hour 30 minutes`)
- Runtime verified with unit tests locally; CI execution on GitHub depends on workflow permissions and first push success

## License

MIT
