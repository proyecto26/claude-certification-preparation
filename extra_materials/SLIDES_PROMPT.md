# 🚀 Claude pa' los duros: arma tu propio harness con Plugins, Workflows y Managed Agents


## Workshop Agenda

### Plugins en serio: distribución, hooks y subagents

- Anatomía completa del plugin.json: skills, agents, hooks, MCPs, monitors
- Marketplaces privados, userConfig y ${CLAUDE_PLUGIN_DATA}
- Pitfalls de seguridad: qué NO funciona en plugins shipped
- Ejercicio: forkea uno de los plugins de Proyecto26 y publícalo en tu propio marketplace privado

### Dynamic Workflows / Ultracode (demo + concepto)

- Los tres modos de falla del harness por defecto: laziness, self-preferential bias, goal drift
- Cómo Claude escribe un script JavaScript que el runtime ejecuta con docenas de sub-agentes
- Los 6 patrones canónicos: classify-and-act, fan-out, adversarial verification, tournament, generate-and-filter, loop until done
- Demo en vivo: /deep-research corriendo en paralelo, vemos el script generado y lo entendemos paso a paso
- Cuándo usarlo, cuánto cuesta, y por qué requiere Opus 4.8 + plan Max

### Managed Agents y el patrón "One Source, Two Wrappers"

- Mental model: Agent → Environment → Session → Events
- Aislamiento de tres tiers: Reader / Orchestrator / Resolver (el patrón de oro contra prompt injection)
- Output schemas con maxLength y regex como defensa real contra documentos no confiables
- Ejercicio: despliega tu plugin como Managed Agent vía agent.yaml y observa el SSE stream

### Cuándo usar qué

- Decision tree: Skill vs Plugin vs Subagent vs Managed Agent vs Dynamic Workflow vs Cowork
- Caveats críticos: límites de tokens en Ultracode, callable_agents depth-1, por qué Managed Agents no es ZDR/HIPAA

___

## Slides Ideas

- 

