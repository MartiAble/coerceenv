# coerceenv plan

## 1) Product stage

### Chosen stack
Python

### Chosen idea
A tiny dependency-free environment variable coercion library for Python apps and scripts.

### Why this idea
- Useful in nearly every small Python service or CLI
- Easy to verify with solid unit tests
- Small enough for a publishable MVP in one run
- Distinct value: duration parsing + clear error model without pulling in a full config framework

### MVP
- Read required or optional env vars
- Parse booleans, integers, floats, JSON, comma-separated lists, and durations
- Raise explicit missing/parse errors
- Document quick-start usage
- Include unit tests and CI

### Release checklist
- [x] Pick one focused problem and scope it down
- [x] Design API and package layout
- [x] Implement code
- [x] Add tests
- [x] Write README in English
- [x] Add CI workflow
- [ ] Verify GitHub Actions run after push
- [ ] Publish to package index (future)

## 2) Spec / design stage

### DX goals
- Import a few obvious helpers
- No runtime dependencies
- Useful defaults, clear exceptions
- No framework lock-in

### API shape
- `env(name, cast=None, default=MISSING, strip=True)`
- `env_bool(name, default=MISSING)`
- `env_int(name, default=MISSING, base=10)`
- `env_float(name, default=MISSING)`
- `env_json(name, default=MISSING)`
- `env_list(name, default=MISSING, separator=",", strip_items=True, drop_empty=True)`
- `env_duration(name, default=MISSING)`

### README structure
- Problem / why
- Install
- Quick start
- API reference
- Error model
- Project structure
- Release checklist
- Limitations

### Architecture
- `src/coerceenv/core.py`: implementation and exceptions
- `src/coerceenv/__init__.py`: public exports
- `tests/test_core.py`: unit tests
- `.github/workflows/python-ci.yml`: CI
