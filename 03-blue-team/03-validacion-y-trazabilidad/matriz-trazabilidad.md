# Matriz final de validación y trazabilidad

## Resultado de la validación

El motor y los endpoints se probaron localmente con seis pruebas unitarias. Los perfiles de fuentes sintéticas fueron reproducidos en memoria y generaron las cuatro alertas previstas; el caso base no generó alerta. La validación no incluyó despliegue Docker, sockets Syslog reales ni logs de sistemas productivos. Los IDs VULN son referencias de cobertura y los casos SIM son los eventos usados en las pruebas.

| ID de referencia | Caso | Técnica MITRE ATT&CK (clasificación) | Fuente/canal probado | ID de regla | Alerta observada en prueba | Playbook | Estado final de prueba |
|---|---|---|---|---|---|---|---|
| VULN-01 / SIM-01 | Ráfaga de cinco registros SSH fallidos | T1110.001 — Brute Force | Perfil `auth` / canal `auth`; registros del emisor en memoria | RULE-01-ssh-bruteforce | `Múltiples fallos de autenticación SSH` | PB-01 | PASS unitario: alerta al alcanzar 5 eventos/60 s; detección Docker pendiente. |
| VULN-02 / SIM-02 | Firma SQLi en registro web | T1190 — Exploit Public-Facing Application | Perfil `web` / canal `web`; test client Flask | RULE-02-sqli-web | `Firma de inyección SQL en telemetría web` | PB-02 | PASS unitario/endpoint: alerta con metadatos sanitizados; no acredita explotación. |
| VULN-03 / SIM-03 | Firma de shell en registro web | T1059.004 — Unix Shell | Perfil `web` / canal `web`; motor en memoria | RULE-03-cmd-injection | `Firma de inyección de comandos en telemetría web` | PB-03 | PASS unitario: alerta por firma textual; no se ejecutó shell. |
| VULN-04 / SIM-04 | Firma sudo + comando en registro host | T1548.003 — Sudo and Sudo Caching | Perfil `auth` / canal `host`; motor en memoria | RULE-04-sudo-privesc | `Firma de comando sudo privilegiado` | PB-04 | PASS unitario: alerta por firma textual; no hubo escalada. |
| BASE-01 | Mensajes base de salud | No aplica | Perfil `baseline` | Ninguna | Sin alerta | No aplica | PASS unitario: ningún mensaje base activa una regla. |

ATT&CK identifica el contexto al que se asocia una regla; no demuestra que la técnica haya ocurrido. Las IPs `172.28.0.10`, `.20` y `.30` son valores de escenario en los mensajes.

## Re-ejecución aceptada

La validación reproducible es la ejecución de pruebas unitarias o el reinicio de los emisores para regenerar eventos sintéticos. No se repiten ataques. Comandos de demostración disponibles en el directorio de infraestructura:

```bash
python -m unittest discover -s 01-entorno-lab/infraestructura/siem-collector -p "test_*.py" -v
```

La validación del runtime Docker requiere Linux/WSL2, autorización vigente y el procedimiento de [despliegue](../../01-entorno-lab/despliegue.md).

## Métricas

| Métrica | Resultado validado | Alcance / interpretación |
|---|---|---|
| Pruebas unitarias | 6/6 PASS | Motor y endpoints Flask en proceso local. |
| Detecciones en perfiles sintéticos | 4/4 reglas producen alerta | Replay de perfiles por función; no es tráfico real ni prueba de red Docker. |
| Evento base | 0 alertas en los mensajes de baseline probados | Verificación de no coincidencia para estos casos; no estima tasa de FP operacional. |
| MTTD end-to-end | N/D | No hay timestamps sincronizados de evento y alerta desde un despliegue Docker. |
| MTTR | N/D | No ocurrió incidente ni recuperación real; el botón de demo solo cambia estado en memoria. |
| Falsos positivos operacionales | N/D | No se usaron logs benignos reales ni una muestra representativa. |

## Afinado de reglas

| Regla | Ajuste incorporado | Evidencia y limitación |
|---|---|---|
| RULE-01 | Agrupación por IP de origen; cinco fallos en 60 segundos y supresión repetida durante la ventana. | Prueba unitaria confirma el umbral. NAT, fallos legítimos y ataques distribuidos requieren datos reales para afinar. |
| RULE-02 | Búsqueda limitada al canal web y patrones definidos en `rules.json`. | Test client confirma alerta y evita almacenar el texto completo. La firma no prueba ejecución; falta medir falsos positivos. |
| RULE-03 | Búsqueda limitada al canal web y coincidencia de patrones shell. | Perfil sintético confirma alerta; contenido citado y pruebas QA pueden coincidir. |
| RULE-04 | Regla requiere `sudo` junto con comando de revisión y solo evalúa canal host/auth. | Perfil sintético confirma alerta; tareas administrativas legítimas requieren revisión contextual. |

No se declara una tasa de falsos positivos ni un afinado con tráfico operativo. El ajuste de reglas se considera validado solo para los casos unitarios descritos.
