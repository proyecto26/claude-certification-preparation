# Storyboard — "Claude Code: La Ruta de la Certificación"

## Metadatos
- **Título**: Claude Code — La Ruta de la Certificación
- **Subtítulo**: Cómo un ingeniero de software se prepara (y onboarda a otros)
- **Estilo**: Manga · MAPPA · Anime de los 90
- **Idioma**: Español (términos técnicos: Español (Inglés))
- **Páginas**: 10 + portada
- **Tema educativo**: los 5 superpoderes de Claude Code —
  Comandos (Slash Commands), Habilidades (Skills), Ganchos (Hooks),
  Servidores MCP (MCP Servers), Subagentes (Subagents).

## Estructura narrativa (4 actos)
| Acto | Páginas | Contenido |
|------|---------|-----------|
| Introducción | 1–2 | Primer día de Leo; el reto de la certificación; el mapa de 5 piezas |
| Exploración / Núcleo | 3–7 | Una página por superpoder, con metáfora visual |
| Integración | 8 | Resolver un bug real combinando los 5 |
| Desenlace | 9–10 | El "examen" de certificación + Leo onboarda al siguiente novato |

---

## Portada (00-cover)
Leo, Sora y C.C. en pose heroica de portada de manga. Fondo: oficina tech al atardecer,
muralla de terminales con código brillante. C.C. irradia naranja arcilla. Título grande
estilo manga: "CLAUDE CODE — La Ruta de la Certificación".

## Página 1 — Primer día (Introducción)
- Personajes: Leo, Sora, C.C.
- V1 (general): oficina al atardecer, Leo entra nervioso con tarjeta "NUEVO". Narración: "Lunes. Primer día."
- V2 (plano de Leo): muralla de monitores con código. Pensamiento: "¿Cómo voy a entender esto... y aprobar la certificación de Claude Code?"
- V3: cursor parpadeando; Sora aparece detrás, mano en el hombro. "Respira. Nadie nace sabiendo. Yo te guío."
- V4: C.C. emerge de la terminal, brillo naranja. "¡Hola! Soy C.C., tu copiloto."

## Página 2 — El mapa de los 5 superpoderes (Introducción)
- Personajes: Leo, Sora, C.C.
- V1: Sora en la pizarra dibuja un mapa con 5 nodos. "Claude Code tiene cinco superpoderes que dominar."
- V2 (cenital del mapa): 5 nodos con íconos — Comandos, Habilidades, Ganchos, Servidores MCP, Subagentes.
- V3 (primer plano Leo): ojos iluminados. "¿Cinco llaves para la certificación?"
- V4: Sora con media sonrisa. "Cinco piezas de un mismo motor. Empecemos por la puerta de entrada."

## Página 3 — Comandos (Slash Commands)
**Concepto**: prompts que TÚ invocas; archivos markdown en `.claude/commands/`; escribes `/nombre`.
- Personajes: Sora, Leo, C.C.
- V1: Sora escribe "/" y aparece un menú de comandos como lista de hechizos. "Los comandos los invocas TÚ."
- V2: C.C. se convierte en un pergamino-carta "/desplegar"; etiqueta: archivo .md en .claude/commands/.
- V3: Leo lanza "/revisar" — efecto mágico naranja, el código se revisa solo. "¡Es como lanzar un hechizo guardado!"
- V4 (narración): "Tú decides cuándo. Comando = intención explícita."

## Página 4 — Habilidades (Skills)
**Concepto**: las invoca el MODELO automáticamente; cada Skill tiene nombre + descripción; la descripción es el imán.
- Personajes: Sora, Leo, C.C.
- V1: Sora: "Las Habilidades son distintas: las invoca el propio Claude cuando hacen falta."
- V2: biblioteca de pergaminos-habilidad, cada uno con su etiqueta (descripción). Al pedir algo, el correcto BRILLA y sale flotando solo.
- V3: C.C.: "Cada Habilidad tiene un nombre y una descripción. La descripción es el imán que la atrae."
- V4 (primer plano Leo, ojo de '¡ajá!'): "¡Entonces escribir buenas descripciones es la clave!" Sora asiente.

## Página 5 — Ganchos (Hooks)
**Concepto**: comandos que se ejecutan en eventos del ciclo de vida (PreToolUse, PostToolUse, Stop…); en settings.json; validan/bloquean/registran.
- Personajes: Sora, Leo, C.C.
- V1: línea de tiempo con puertas torii en cada etapa. Sora: "Los Ganchos son guardianes automáticos en cada etapa."
- V2 (acción MAPPA): un comando peligroso se acerca a la puerta "PreToolUse" — la puerta se cierra de golpe y lo bloquea. "Se ejecutan solos: validan, bloquean, registran."
- V3: C.C. señala un pergamino "settings.json": "PreToolUse, PostToolUse, Stop..."
- V4: Leo cae en cuenta. "¡Como el objetivo que me pusieron hoy! Un gancho 'Stop' me mantiene en la meta." Sora sonríe de lado.

## Página 6 — Servidores MCP (MCP Servers)
**Concepto**: Model Context Protocol; servidores que exponen herramientas y recursos; conectan a sistemas externos (GitHub, base de datos, calendario…).
- Personajes: Sora, Leo, C.C.
- V1: islas conectadas por puentes/portales hacia GitHub, Base de datos, Calendario, Figma. Sora: "Los servidores MCP conectan a Claude con el mundo exterior."
- V2: C.C.: "Hablan un idioma común — el Model Context Protocol — y ofrecen herramientas y recursos."
- V3: Leo conecta un cable a un portal; herramientas fluyen hacia él. "¡Así Claude puede leer mi base de datos o crear un PR!"
- V4 (narración): "Un estándar abierto: conecta una vez, úsalo en todas partes."

## Página 7 — Subagentes (Subagents)
**Concepto**: instancias de agente separadas, con su propio contexto/herramientas; se lanzan para tareas especializadas o en paralelo.
- Personajes: Sora, Leo, C.C.
- V1 (MAPPA dramático): Sora invoca "clones" especialistas — Explorador, Revisor, Tester. "Cuando la tarea es grande, delegas en subagentes."
- V2: el agente principal + 3 subagentes trabajando en burbujas paralelas, cada uno con su memoria.
- V3: C.C.: "Cada subagente tiene su propia memoria y herramientas. Vuelven con un resultado."
- V4 (Leo emocionado): "¡Un equipo dentro del equipo!"

## Página 8 — Todo junto (Integración)
**Concepto**: una tarea real combinando los 5 superpoderes.
- Personajes: Leo, Sora, C.C.
- V1: Leo al teclado, decidido; ticket "BUG-42". Narración: "Una tarea real. Hora de combinar todo."
- V2 (montaje con flechas): /comando para empezar → una Habilidad se activa → MCP trae los datos → subagentes investigan → un Gancho valida antes del commit.
- V3: C.C. animando; check verde. "Las pruebas pasan. ✓"
- V4: Sora: "Eso es Claude Code: no una herramienta, un flujo." Leo orgulloso.

## Página 9 — El examen / certificación (Desenlace)
**Concepto**: repaso en forma de "batalla". Refuerza las distinciones clave.
- Personajes: Leo, C.C.
- V1 (dramático): Leo entra a una arena "CERTIFICACIÓN CLAUDE CODE". Preguntas como enemigos flotantes.
- V2: preguntas-enemigo: "¿Habilidad o Comando?", "¿Qué evento bloquea una herramienta?" Leo responde y cada una se rompe.
- V3 (primer plano de ojos, MAPPA): "Las Habilidades las invoca el modelo; los comandos, yo. Los Ganchos viven en el ciclo de vida..."
- V4: sello "APROBADO" brillando en naranja. C.C. celebra.

## Página 10 — Graduación / pasar la antorcha (Desenlace)
- Personajes: Leo, C.C., nuevo novato.
- V1: Leo con tarjeta "CERTIFICADO", seguro.
- V2: llega un nuevo novato nervioso (espejo de Leo en pág. 1). Leo se gira y sonríe, mano en el hombro (espejo de Sora).
- V3: Leo: "Respira. Te muestro los cinco superpoderes." C.C. saluda.
- V4 (general + banner): los 5 íconos en fila. Narración: "Ganchos, Habilidades, MCP, Subagentes, Comandos. Ahora te toca a ti."

---

## Puntos de conocimiento clave (resumen educativo)
1. **Comandos (Slash Commands)** — invocados por el usuario; markdown en `.claude/commands/`.
2. **Habilidades (Skills)** — invocadas por el modelo; nombre + descripción que actúa de imán.
3. **Ganchos (Hooks)** — automatización en eventos del ciclo de vida vía `settings.json`.
4. **Servidores MCP (MCP Servers)** — estándar abierto para conectar herramientas/datos externos.
5. **Subagentes (Subagents)** — delegación en contextos aislados, paralelizables.
