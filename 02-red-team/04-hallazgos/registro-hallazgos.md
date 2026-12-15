# Registro de escenarios y resultados

No se registran vulnerabilidades confirmadas en la arquitectura de simulación: sus fuentes no ofrecen servicios de autenticación, aplicaciones web ni shells. Por tanto, CVSS no aplica a los escenarios de telemetría de esta tabla. No presentar eventos sintéticos como hallazgos reales.

| ID | Escenario de validación (no vulnerabilidad) | Activo | CVSS v3.1 | Mapeo ATT&CK de referencia | Resultado / acción defensiva |
|---|---|---|---|---|---|
| SIM-01 | Ráfaga sintética de eventos de fallo de autenticación | `auth-log-source` | N/A | T1110.001 — Brute Force (solo como contexto de detección; no se ejecuta fuerza bruta) | Validar alerta `AUTH_FAILURE_BURST`; revisar límites y falsos positivos. |
| SIM-02 | Marcador sintético de anomalía en registro web | `web-log-source` | N/A | T1190 — Exploit Public-Facing Application (solo como contexto; no se explota una aplicación) | Validar alerta `WEB_INPUT_ANOMALY`; no hay aplicación vulnerable. |
| SIM-03 | Marcador sintético de comportamiento de shell | `event-simulator` | N/A | T1059.004 — Unix Shell (solo como etiqueta de telemetría; no se ejecuta shell) | Validar alerta `SHELL_BEHAVIOR_MARKER`; no hay shell ni comando. |
| SIM-04 | Marcador sintético de cambio de privilegio | `auth-log-source` | N/A | T1548.003 — Sudo and Sudo Caching (solo como contexto; no se usa sudo) | Validar alerta `PRIVILEGE_CHANGE`; no se realiza escalada ni lectura de archivos. |

## Cómo reportar un hallazgo real

Un hallazgo requiere activo autorizado, evidencia obtenida de forma segura, impacto verificable, revisión y aprobación. Si una evaluación futura autorizada identifica una vulnerabilidad, abrir una ficha separada con versión/vector CVSS justificados, técnica pertinente, recomendación y evidencia sanitizada. No inferir puntuaciones CVSS a partir de una simulación.
