# Casos de evaluación simulados

> Estos casos son marcadores de telemetría generados por software de prueba. No son vulnerabilidades encontradas ni evidencia de que se haya realizado una intrusión. No contienen comandos de explotación y no deben convertirse en acciones contra sistemas reales.

| ID de caso | Activo emisor | Marcador sintético esperado | Alerta / regla | Resultado esperado |
|---|---|---|---|---|
| SIM-01 | `172.28.0.30` (`auth-log-source`) | `AUTH_FAILURE_BURST` | `AUTH_FAILURE_BURST` | Alerta de autenticación simulada visible en dashboard. |
| SIM-02 | `172.28.0.20` (`web-log-source`) | `WEB_INPUT_ANOMALY` | `WEB_INPUT_ANOMALY` | Alerta de anomalía web sintética. |
| SIM-03 | `172.28.0.10` (`event-simulator`) | `SHELL_BEHAVIOR_MARKER` | `SHELL_BEHAVIOR_MARKER` | Alerta de comportamiento de host simulado; no se ejecuta una shell. |
| SIM-04 | `172.28.0.30` (`auth-log-source`) | `PRIVILEGE_CHANGE` | `PRIVILEGE_CHANGE` | Alerta de cambio de privilegio simulado; no se realiza cambio real. |

## Registro de ejecución

| Campo | Valor |
|---|---|
| Fecha/año de ejecución real | |
| Autorización docente / referencia | |
| Versión de Compose / commit | |
| Caso(s) ejecutado(s) | |
| Resultado real observado en `/api/alerts` | |
| Evidencia sanitizada / revisor | |

## Límites de interpretación

- Los resultados solo validan que el motor reconoce marcadores sintéticos; no validan detección de ataques reales.
- No se extraen contraseñas, hashes, archivos ni datos.
- No se realizan conexiones interactivas, shells, cambios de privilegios ni pruebas de disponibilidad.
- Registrar fallos de detección como tales; no sustituirlos por una salida simulada.
