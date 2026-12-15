# Reglas de detección de demostración

Las reglas efectivas están definidas en `01-entorno-lab/infraestructura/siem-collector/collector.py`. El motor busca marcadores sintéticos explícitos; no inspecciona actividad real ni demuestra detección de una técnica ATT&CK.

| Marcador recibido | ID de regla | Severidad demo | Propósito |
|---|---|---|---|
| `AUTH_FAILURE_BURST` | `AUTH_FAILURE_BURST` | Medium | Mostrar una alerta ante evento sintético de autenticación. |
| `WEB_INPUT_ANOMALY` | `WEB_INPUT_ANOMALY` | Medium | Mostrar una alerta ante marcador de anomalía web sintético. |
| `SHELL_BEHAVIOR_MARKER` | `SHELL_BEHAVIOR_MARKER` | Low | Mostrar una alerta de comportamiento de host simulado; no se ejecuta una shell. |
| `PRIVILEGE_CHANGE` | `PRIVILEGE_CHANGE` | Low | Mostrar una alerta de cambio de privilegio simulado; no se modifica una cuenta. |

Las severidades solo priorizan la demo, no son una evaluación de impacto. Los mapeos ATT&CK de referencia en la matriz identifican el contexto que motivaría una detección equivalente, no una técnica ejecutada.

## Validación

Los emisores envían los eventos cada 30 segundos. Confirmar las cuatro reglas en `/api/alerts` y el dashboard. Un evento `[SIM] BASELINE` no debe producir alerta. Registrar la hora, el resultado real y cualquier discrepancia en la matriz de trazabilidad. No inventar resultados cuando Docker no esté disponible.
