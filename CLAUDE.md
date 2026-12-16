# CLAUDE.md

Instrucciones del proyecto que lee Claude Code y todos los agentes del equipo.
Al empezar un proyecto nuevo, rellena los huecos marcados con `<...>`
(o pídele a Claude: "rellena CLAUDE.md para este proyecto").

## Proyecto

- Nombre: `<nombre del proyecto>`
- Qué hace: `<una frase>`
- Stack: `<lenguaje, framework, dependencias permitidas>`

## Estructura

- Código: `<carpeta del código, p. ej. src/>`
- Tests: `tests/` (el tester solo puede escribir aquí; ver `.claude/hooks/tests_only.py`)

## Comandos

- Ejecutar los tests: `<p. ej. python -m unittest discover -s tests>`
- Ejecutar la app: `<comando>`

## Reglas

- Código en inglés (carpetas, archivos, funciones, variables). Textos para el usuario en español.
- Cambios pequeños y acotados a lo que se pidió.
- Ejecuta los tests antes de dar un cambio por terminado.
- No hagas commit ni push. Eso lo hace la persona.
- Nunca leas ni muestres secretos (`.env`, claves, tokens).
