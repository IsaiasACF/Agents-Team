# Equipo de agentes para Claude Code

Plantilla base para empezar cualquier proyecto con un equipo de cuatro agentes en Claude Code.
No incluye código de ejemplo: solo los agentes, sus permisos y las reglas.

| Agente | Rol | Puede escribir | Modelo |
|---|---|---|---|
| `orchestrator` | Jefe de equipo. Reparte y comprueba, no programa | No | Opus |
| `implementer` | Hace los cambios de código | Sí | Sonnet |
| `tester` | Escribe y ejecuta tests | Solo `tests/` | Haiku |
| `reviewer` | Revisa con contexto limpio | No | Sonnet, esfuerzo alto |

Flujo: tú hablas con el orquestador → implementer → tester → reviewer → si hay fallos, como mucho 2 vueltas más → resumen final.

## Estructura

```
CLAUDE.md                 Reglas del proyecto. Rellénalo en cada proyecto nuevo.
.claude/
  agents/
    orchestrator.md       Jefe de equipo (agente principal)
    implementer.md        Implementador
    tester.md             Tester (con hook)
    reviewer.md           Revisor de solo lectura
  hooks/tests_only.py     Impide al tester escribir fuera de tests/
  settings.json           Permisos (permite tests y git de lectura, bloquea push y .env) y plugin Agents Observe
```

## Empezar un proyecto nuevo con esta base

**Opción A: usar este repo como plantilla.** En GitHub, marca el repo como *Template repository* y crea
cada proyecto con *Use this template*. O cópialo a mano:

```bash
git clone <url-de-este-repo> mi-proyecto
cd mi-proyecto
rm -rf .git && git init -b main
```

**Opción B: añadirlo a un proyecto que ya existe.** Copia `.claude/` y `CLAUDE.md` en la raíz
del proyecto (si ya tiene `CLAUDE.md`, junta las reglas).

Después, en cualquiera de los dos casos:

1. Rellena `CLAUDE.md`, sobre todo el comando de tests y la carpeta del código.
2. Si el comando de tests no es `python -m unittest`, cámbialo en `.claude/settings.json`.
3. Si la carpeta de tests no es `tests/`, cámbiala en `.claude/agents/tester.md` y define la variable `TESTS_DIR`.

**Agentes para todos tus proyectos:** si quieres el equipo disponible en cualquier carpeta sin copiarlo,
copia `.claude/agents/*.md` a `~/.claude/agents/`. Los agentes del proyecto tienen prioridad sobre los globales.

## Uso

```bash
claude --agent orchestrator   # el orquestador es el agente principal y reparte el trabajo
claude                        # sesión normal; llama a uno concreto con @agent-reviewer, @agent-tester...
```

Para que un proyecto arranque siempre con el orquestador, añade `"agent": "orchestrator"` a `.claude/settings.json`.

Con `/agents` ves y editas los agentes, y con `/usage` ves cuánto consumió cada uno.

### El hook del tester

Necesita `python` en el PATH. En macOS y Linux: `chmod +x .claude/hooks/tests_only.py`.

Probarlo a mano:

```bash
echo '{"tool_input":{"file_path":"src/app.py"}}' | python .claude/hooks/tests_only.py; echo $?         # 2 = bloqueado
echo '{"tool_input":{"file_path":"tests/test_app.py"}}' | python .claude/hooks/tests_only.py; echo $?  # 0 = permitido
```

## Ver al equipo trabajando: Agents Observe

El repo incluye [Agents Observe](https://github.com/simple10/agents-observe), un panel web en vivo
que muestra qué agente está trabajando, quién lanzó a quién (orquestador → implementer → tester → reviewer),
qué herramientas usa cada uno y cuántos tokens gasta. También permite repetir una sesión completa.

`.claude/settings.json` ya registra el plugin, así que al abrir el proyecto y confiar en la carpeta
Claude Code ofrece instalarlo. Si no aparece, instálalo a mano:

```bash
claude plugin marketplace add simple10/agents-observe
claude plugin install agents-observe
```

**Requisitos** (si falta alguno, el plugin no carga):

- **Docker** abierto (el servidor corre en un contenedor). En Windows: Docker Desktop.
- **Node.js** (los hooks corren con `node`).
- **Bash**. En Windows viene con Git for Windows (Git Bash).

**Uso:**

1. Abre Docker y lanza `claude --agent orchestrator` como siempre.
2. Abre el panel en http://localhost:4981 (si el puerto está ocupado usa otro; `/observe status` te dice cuál).
3. Comandos dentro de Claude Code: `/observe` (abrir panel), `/observe status`, `/observe stats`,
   `/observe start`, `/observe stop`, `/observe restart`, `/observe logs`, `/observe debug` (si algo falla).

Para fijar el puerto, define `AGENTS_OBSERVE_SERVER_PORT` en el bloque `env` de tu `~/.claude/settings.json`.

**Si no lo quieres en un proyecto:** borra los bloques `extraKnownMarketplaces` y `enabledPlugins`
de `.claude/settings.json`, o desinstálalo con `claude plugin uninstall agents-observe`.

## Reglas del equipo

1. Empieza con un agente. Añade otro solo cuando entiendas bien el primero.
2. Divide por zonas del proyecto, no solo por tipo de tarea.
3. Los subagentes empiezan con contexto limpio: dales un encargo completo y cerrado.
4. Permisos mínimos: instrucciones + hooks + reglas de permisos.
5. Modelos caros para pensar (orquestador), baratos para ejecutar (tester).
6. El revisor siempre independiente de quien implementó.

Si dos agentes van a tocar los mismos archivos a la vez, usa worktrees de git
(`claude --worktree <nombre>`) para que cada uno trabaje en su rama.
