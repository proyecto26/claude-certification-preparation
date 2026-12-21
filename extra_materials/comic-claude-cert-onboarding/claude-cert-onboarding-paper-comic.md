# Claude Code: La Ruta de la Certificación — Cómic de Onboarding

## Resumen
- **Tema**: Cómo un ingeniero de software se prepara para la certificación de Claude Code y onboarda a nuevos desarrolladores.
- **Estilo artístico**: Manga · MAPPA · Anime de los 90
- **Idioma**: Español (términos técnicos: Español (Inglés))
- **Páginas**: 10 + portada
- **Generado**: 2026-06-13

## Personajes
- **Leo Vargas** — el nuevo desarrollador (lector). De abrumado a certificado.
- **Sora Ishikawa** — la mentora, senior staff engineer (bomber naranja arcilla).
- **C.C.** — la IA copiloto, "Claude Code" personificado como espíritu de origami naranja.

---

## Páginas del cómic

### Portada
![Portada](00-cover.png)

### Página 1 — Primer día
![Página 1](01-page.png)
**Contenido**: Leo llega nervioso a su primer día; teme no entender el código ni aprobar la certificación. Sora se ofrece a guiarlo y C.C. aparece como su copiloto.

### Página 2 — El mapa de los 5 superpoderes
![Página 2](02-page.png)
**Contenido**: Sora dibuja el mapa: Comandos, Habilidades, Ganchos, Servidores MCP y Subagentes — las cinco piezas del motor de Claude Code.

### Página 3 — Comandos (Slash Commands)
![Página 3](03-page.png)
**Contenido**: Los comandos los invoca el usuario. Son archivos markdown en `.claude/commands/` que se lanzan escribiendo `/nombre`. Intención explícita.

### Página 4 — Habilidades (Skills)
![Página 4](04-page.png)
**Contenido**: Las Habilidades las invoca el propio modelo cuando hacen falta. Cada una tiene nombre y descripción; la descripción es el "imán" que la activa. Buenas descripciones = mejor activación.

### Página 5 — Ganchos (Hooks)
![Página 5](05-page.png)
**Contenido**: Los Ganchos se ejecutan automáticamente en eventos del ciclo de vida (PreToolUse, PostToolUse, Stop…), configurados en `settings.json`. Validan, bloquean y registran.

### Página 6 — Servidores MCP (MCP Servers)
![Página 6](06-page.png)
**Contenido**: El Model Context Protocol es un estándar abierto: los servidores MCP exponen herramientas y recursos para conectar a Claude con sistemas externos (GitHub, bases de datos, calendario…).

### Página 7 — Subagentes (Subagents)
![Página 7](07-page.png)
**Contenido**: Para tareas grandes, se delega en subagentes: instancias con su propio contexto y herramientas que trabajan en paralelo y devuelven un resultado.

### Página 8 — Todo junto (Integración)
![Página 8](08-page.png)
**Contenido**: Leo resuelve un bug real combinando los cinco: un comando inicia, una Habilidad se activa, MCP trae los datos, subagentes investigan y un Gancho valida antes del commit. No es una herramienta, es un flujo.

### Página 9 — El examen / certificación
![Página 9](09-page.png)
**Contenido**: Leo aprueba el "examen" distinguiendo los conceptos clave (Habilidad vs Comando, qué evento bloquea una herramienta…). Sello "APROBADO".

### Página 10 — Graduación / pasar la antorcha
![Página 10](10-page.png)
**Contenido**: Leo, ya certificado, onboarda al siguiente novato repitiendo el gesto de Sora. Recap de los cinco superpoderes.

---

## Puntos de conocimiento clave
1. **Comandos (Slash Commands)** — invocados por el usuario; markdown en `.claude/commands/`.
2. **Habilidades (Skills)** — invocadas por el modelo; nombre + descripción que actúa de imán.
3. **Ganchos (Hooks)** — automatización en eventos del ciclo de vida vía `settings.json`.
4. **Servidores MCP (MCP Servers)** — estándar abierto para conectar herramientas/datos externos.
5. **Subagentes (Subagents)** — delegación en contextos aislados y paralelizables.

---

## Cómo regenerar las imágenes
Desde la carpeta del cómic, con el backend `genimg-gemini-web` (requiere cuenta de Google):

```bash
OUT="/Users/jdnichollsc/dev/ai/claude/workshop/comic-outputs/2026-06-13/claude-cert-onboarding"
SKILL_DIR="$HOME/.claude/skills/genimg-gemini-web"
SID="comic-claude-cert-20260613"   # MISMO sessionId en todas las llamadas = personajes consistentes

# 1) Referencia de personajes (primero)
npx -y bun "$SKILL_DIR/scripts/main.ts" \
  --promptfiles "$OUT/references/base-prompt-es.md" "$OUT/prompts/00-characters-ref.md" \
  --image "$OUT/characters/characters.png" --sessionId "$SID"

# 2) Portada y páginas (mismo sessionId)
for p in 00-cover 01-page 02-page 03-page 04-page 05-page 06-page 07-page 08-page 09-page 10-page; do
  npx -y bun "$SKILL_DIR/scripts/main.ts" \
    --promptfiles "$OUT/references/base-prompt-es.md" "$OUT/prompts/$p.md" \
    --image "$OUT/$p.png" --sessionId "$SID"
done
```
