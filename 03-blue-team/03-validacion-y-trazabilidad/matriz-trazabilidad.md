# Matriz de validación y trazabilidad

## Estado de las referencias VULN

`VULN-01` a `VULN-04` se conservan como IDs solicitados de **escenarios de evaluación hipotéticos**, no como vulnerabilidades confirmadas. La Fase 1 vigente contiene únicamente emisores sintéticos; no hay DVWA, SSH vulnerable ni ejecución de ataques. Por ello, las alertas siguientes no acreditan explotación real.

## Matriz

| ID Hallazgo (referencia) | Técnica MITRE ATT&CK (referencia) | Fuente de log prevista | ID Regla SIEM | Alerta generada por el motor | Playbook asociado | Estado |
|---|---|---|---|---|---|---|
| VULN-01 — Fallos SSH repetidos (no confirmado) | T1110.001 — Brute Force | Syslog de autenticación/sshd; demo sintética de `auth-log-source` | RULE-01-ssh-bruteforce | `Múltiples fallos de autenticación SSH` | PB-01 — Fuerza bruta SSH | Regla implementada; correlación end-to-end pendiente. Demo sintética solamente. |
| VULN-02 — Firma SQLi web (no confirmado) | T1190 — Exploit Public-Facing Application | Apache/request sanitizado por `/ingest`; demo sintética de `web-log-source` | RULE-02-sqli-web | `Firma de inyección SQL en telemetría web` | PB-02 — Indicador SQLi web | Regla implementada; no existe DVWA ni prueba de extracción. |
| VULN-03 — Firma de comando en log web (no confirmado) | T1059.004 — Unix Shell | Apache/request sanitizado por `/ingest`; demo sintética de `web-log-source` | RULE-03-cmd-injection | `Firma de inyección de comandos en telemetría web` | PB-03 — Indicador de command injection | Regla implementada; no se ejecuta shell ni reverse shell. |
| VULN-04 — Registro sudo de riesgo (no confirmado) | T1548.003 — Sudo and Sudo Caching | Syslog/audit `sudo`; demo sintética de `auth-log-source` | RULE-04-sudo-privesc | `Firma de comando sudo privilegiado` | PB-04 — Uso de sudo de riesgo | Regla implementada; no hay sudoers vulnerable ni escalada. |

## Re-ejecución segura de validaciones

La re-ejecución admitida en este repositorio es la reproducción de registros sintéticos que los emisores generan automáticamente. No se repiten ataques. Después de desplegar Docker, comprobar el dashboard/API y registrar el resultado observado. Los casos se deben rotular `SINTÉTICO`.

| Caso | Entrada sintética | Resultado esperado | Resultado observado |
|---|---|---|---|
| SIM-01 / RULE-01 | Cinco líneas de autenticación fallida en la misma ventana y origen simulado | Una alerta por origen tras alcanzar el umbral | Pendiente de ejecución Docker |
| SIM-02 / RULE-02 | Marcador web con firma de SQLi | Alerta `RULE-02-sqli-web` | Pendiente de ejecución Docker |
| SIM-03 / RULE-03 | Marcador web con firma de shell | Alerta `RULE-03-cmd-injection` | Pendiente de ejecución Docker |
| SIM-04 / RULE-04 | Marcador sintético `sudo` + comando de revisión | Alerta `RULE-04-sudo-privesc` | Pendiente de ejecución Docker |
| BASE-01 | Evento de salud benigno | Sin alerta | Pendiente de ejecución Docker |

## MTTD y falsos positivos

No se han medido MTTD ni falsos positivos end-to-end: Docker no está disponible en el entorno donde se preparó esta documentación y no se han conectado registros reales. No se inventan cifras ni falsos positivos “encontrados”.

Medir MTTD en una ejecución aprobada como `hora_de_alerta - hora_del_evento_en_origen`, conservando timestamps UTC y usando el mismo reloj sincronizado. Reportar cada regla por separado, con número de muestras, mediana y percentil 95. Para el prototipo, una medición solo del proceso de clasificación en memoria no representa latencia de transporte ni MTTD de producción.

| Regla | MTTD medido | Falsos positivos observados | Afinado aplicado y evidencia |
|---|---|---|---|
| RULE-01 | No medido | No medidos | Agrupación por IP; 5 eventos/60 s para reducir alertas por errores aislados. |
| RULE-02 | No medido | No medidos | Canal web y firmas simples; revisar contexto antes de crear excepciones. |
| RULE-03 | No medido | No medidos | Canal web y patrones limitados; no interpretar coincidencia como ejecución. |
| RULE-04 | No medido | No medidos | Correlación `sudo` + comando; revisar tareas administrativas legítimas. |

Al probar y ajustar, registrar versión previa/nueva, muestra benigna que produjo ruido, cambio específico, revisión y resultado posterior. No declarar “Afinado” hasta guardar evidencia.
