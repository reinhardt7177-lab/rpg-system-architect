"""Validate JSON or YAML data against a JSON Schema."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _load_data(path: Path) -> Any:
    if path.suffix.lower() == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    try:
        import yaml
    except ImportError as error:
        raise RuntimeError("YAML validation requires: pip install -e '.[validation]'") from error
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def validate_file(data_path: Path, schema_path: Path) -> None:
    try:
        from jsonschema import Draft202012Validator
    except ImportError as error:
        raise RuntimeError("Schema validation requires: pip install -e '.[validation]'") from error

    data = _load_data(data_path)
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(data), key=lambda item: list(item.absolute_path))
    if errors:
        messages = []
        for error in errors:
            location = ".".join(str(part) for part in error.absolute_path) or "<root>"
            messages.append(f"{location}: {error.message}")
        raise ValueError("Validation failed:\n" + "\n".join(messages))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data")
    parser.add_argument("schema")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    data_path = Path(args.data)
    schema_path = Path(args.schema)
    validate_file(data_path, schema_path)
    print(f"valid: {data_path} against {schema_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
