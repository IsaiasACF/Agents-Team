#!/usr/bin/env python3
"""Hook PreToolUse del tester: bloquea cualquier escritura fuera de tests/.

Claude Code envía por stdin un JSON con tool_name y tool_input.
Salida 0 = se permite. Salida 2 = se bloquea y el mensaje de stderr le llega al agente.

Carpeta permitida: la variable de entorno TESTS_DIR (por defecto "tests").
"""
import json
import os
import sys
from pathlib import Path


def block(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(2)


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        block("Bloqueado por el hook: no se pudo leer la entrada del hook.")

    tool_input = data.get("tool_input") or {}
    target = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not target:
        sys.exit(0)

    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()).resolve()
    tests_dir = (project / os.environ.get("TESTS_DIR", "tests")).resolve()

    path = Path(target)
    if not path.is_absolute():
        path = Path(data.get("cwd") or project) / path
    path = path.resolve()

    if path == tests_dir or tests_dir in path.parents:
        sys.exit(0)

    block(
        f"Bloqueado por el hook: el tester solo puede escribir en {tests_dir.name}/ "
        f"y ha intentado escribir en {path}. "
        "Si el fallo está en el código, explícalo en vez de arreglarlo."
    )


if __name__ == "__main__":
    main()
