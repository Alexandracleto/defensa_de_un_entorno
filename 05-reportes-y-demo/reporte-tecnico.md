# Reporte técnico integrador — Evaluación y defensa

**Institución:** ESCOM - IPN · **Asignatura:** Computer Security · **Grupo:** 6CV1 · **Semestre:** 27/1  
**Equipo:** Cleto Garduño Alexandra Paulette, Cárdenas Gómez Christopher, Lanza Rodríguez Irving, Ramirez Gomez Arturo  
**Fecha del documento:** 14 dic 2026 · **Estado:** reporte de diseño y pruebas unitarias; despliegue Docker y pruebas de red pendientes.

## 1. Resumen metodológico

El proyecto documenta un laboratorio Docker aislado y un SIEM académico para practicar gobierno, detección y respuesta sin ejecutar ataques. Las fuentes envían eventos sintéticos a un colector Flask/Waitress con reglas configurables; cuatro reglas se mapean a ATT&CK como referencias de clasificación. Se crearon playbooks y controles de riesgo/Zero Trust.

Se validó en este entorno la sintaxis Python, las pruebas unitarias del motor/endpoints, la lectura YAML de Compose/Sigma y los enlaces Markdown. No se pudo ejecutar Docker en el entorno disponible; no se validaron sockets Syslog reales, dashboard en contenedor, MTTD, falsos positivos operativos ni controles de runtime.

## 2. Alcance, autorización y salvaguardas

La propuesta de red es `172.28.0.0/24`, `internal: true`, dashboard publicado en `127.0.0.1:5000` y Syslog interno. La carta de autorización es una solicitud y no se registra aquí como aprobada. Antes del despliegue debe revisarse la disponibilidad de subred, autorización, ventana, exclusiones y condiciones de suspensión.

No forman parte de la implementación actual DVWA, Kali, servidor SSH, sudoers vulnerable, credenciales débiles, extracción de datos ni shells. Las referencias VULN-01–04 describen escenarios hipotéticos solicitados y no hallazgos observados.

## 3. Arquitectura del entorno

| IP | Servicio | Función / exposición |
|---|---|---|
| `172.28.0.10` | `event-simulator` | Eventos base sintéticos. |
| `172.28.0.20` | `web-log-source` | Eventos web sintéticos; no ejecuta Apache/DVWA. |
| `172.28.0.30` | `auth-log-source` | Eventos auth/host sintéticos; no ofrece SSH. |
| `172.28.0.40` | `siem-collector` | Syslog UDP/TCP 514 en la red; dashboard HTTP 5000 publicado en loopback. |

Compose declara una red bridge interna, servicios con usuario no root, `read_only`, capacidades reducidas en emisores y sin volúmenes persistentes de eventos. El despliegue y su aislamiento real están pendientes.

## 4. Escenarios de hallazgo e interpretación

| Referencia | Escenario hipotético (no hallazgo confirmado) | ATT&CK de referencia | CVSS | Evidencia disponible |
|---|---|---|---|---|
| VULN-01 | Fallos repetidos de autenticación SSH | T1110.001 — Brute Force | N/A: no existe activo SSH vulnerable ni evaluación técnica. | Evento sintético SIM-01 y regla RULE-01 en código. |
| VULN-02 | Indicador de entrada SQLi en log web | T1190 — Exploit Public-Facing Application | N/A: no existe aplicación/consulta vulnerable evaluada. | Evento sintético SIM-02 y regla RULE-02 en código. |
| VULN-03 | Indicador de comando/shell en log web | T1059.004 — Unix Shell | N/A: no se observó ejecución ni existe servicio vulnerable. | Evento sintético SIM-03 y regla RULE-03 en código. |
| VULN-04 | Registro de comando sudo de riesgo | T1548.003 — Sudo and Sudo Caching | N/A: no existe host sudo/sudoers evaluado. | Evento sintético SIM-04 y regla RULE-04 en código. |

No se calculan vectores CVSS para escenarios no reproducidos. Una evaluación futura debe confirmar activo, precondiciones, impacto, alcance y evidencia antes de puntuar.

## 5. Implementación SIEM y detecciones

El colector en `01-entorno-lab/infraestructura/siem-collector/app.py` carga `rules.json`, recibe Syslog UDP/TCP y acepta eventos web JSON por `/ingest`. El dashboard local muestra UTC, origen/destino declarados por la fuente, severidad de demostración, ATT&CK de referencia, caso, regla y playbook. La acción de mitigación solo cambia un estado en memoria.

| Regla | Condición | ATT&CK | Playbook |
|---|---|---|---|
| RULE-01 | Múltiples fallos de autenticación SSH: 5 por origen/60 s | T1110.001 | PB-01 |
| RULE-02 | Firma de inyección SQL en telemetría web | T1190 | PB-02 |
| RULE-03 | Firma de inyección de comandos en telemetría web | T1059.004 | PB-03 |
| RULE-04 | Firma de comando sudo privilegiado | T1548.003 | PB-04 |

Archivos Sigma: [`RULE-01`](../03-blue-team/02-reglas-deteccion/RULE-01-ssh-bruteforce.yml), [`RULE-02`](../03-blue-team/02-reglas-deteccion/RULE-02-sqli-web.yml), [`RULE-03`](../03-blue-team/02-reglas-deteccion/RULE-03-cmd-injection.yml), [`RULE-04`](../03-blue-team/02-reglas-deteccion/RULE-04-sudo-privesc.yml). Son reglas para adaptación a un backend; el prototipo no ejecuta Sigma.

## 6. Matriz de trazabilidad y respuesta

La [matriz completa](../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md) enlaza escenario, ATT&CK, fuente, regla, alerta y playbook. Las pruebas unitarias del código cubren los cuatro tipos de regla y eventos base; no equivalen a replay de ataques ni a prueba de red Docker.

| ID playbook | Escenario | Fases de respuesta |
|---|---|---|
| PB-01 | Alerta de autenticación SSH | Verificar señales, escalar al propietario, contención autorizada, recuperación de credenciales si procede y cierre evidenciado. |
| PB-02 | Indicador SQLi | Analizar log sanitizado, corregir consultas/validación y verificar con el dueño de aplicación. |
| PB-03 | Indicador de shell | Distinguir firma de ejecución, preservar evidencia, aislar con aprobación y corregir invocación insegura. |
| PB-04 | Sudo de riesgo | Verificar identidad/comando, revisar privilegios, validar política y recuperación de acceso. |

Plan Maestro: [`plantilla-playbook.md`](../03-blue-team/04-respuesta-incidentes/plantilla-playbook.md). Los playbooks no autorizan cambios fuera del alcance.

## 7. Gobierno, riesgos y Zero Trust

El programa de seguridad define cuatro políticas propuestas y mapeo a ISO/IEC 27001:2022 A.5, A.8.2, A.8.15, A.8.20 y A.8.28, así como a Govern, Identify, Protect, Detect, Respond y Recover de NIST CSF 2.0. La [matriz de riesgos](../04-gobierno-arquitectura/02-matriz-riesgos/registro-riesgos.md) incluye cuatro escenarios VULN no confirmados, fuga de datos y movimiento lateral; su riesgo residual es un objetivo estimado, no una reducción medida.

La arquitectura Zero Trust de referencia usa Policy Engine, Policy Administrator y Policy Enforcement Point; MFA/llaves, microsegmentación, WAF, mínimo privilegio y SIEM son objetivos, no controles instalados en este Compose.

## 8. Recomendaciones de endurecimiento

1. Obtener aprobación formal; verificar que la subred no colisione y desplegar en Linux/WSL2 conforme a la guía.
2. Confirmar loopback del dashboard, red interna y ausencia de publicación de Syslog con evidencia de runtime.
3. Restringir `/ingest` a fuentes confiables y sanitizar campos; añadir autenticación y protección de transporte antes de integrar logs reales.
4. Mantener reglas con pruebas benignas, ajustar umbrales a datos medidos y revisar falsos positivos.
5. No añadir una aplicación vulnerable al Compose académico actual; cualquier ampliación necesita revisión de alcance separada.
6. Aprobar políticas, dueños de riesgo, SLA de parches, retención y excepciones con el patrocinador.

## 9. Métricas, limitaciones y cierre

MTTD, MTTR, tasa de falsos positivos, incidentes reales y remediaciones cerradas: **no medidos / no aplicables a la simulación actual**. Medir solo después de despliegue aprobado, con reloj UTC sincronizado, definición de inicio/fin, muestras y denominador.

El prototipo no es SIEM de producción: no tiene autenticación de dashboard, persistencia, retención, TLS de Syslog ni alta disponibilidad. La clasificación por firma puede evadirse o alertar sobre texto benigno. ISO/NIST/ATT&CK son referencias; no se declara conformidad ni cobertura completa.

## Referencias

- ISO/IEC 27001:2022, Anexo A; ISO/IEC 27002:2022.
- NIST CSF 2.0; NIST SP 800-207, Zero Trust Architecture; NIST SP 800-61 Rev. 2.
- MITRE ATT&CK, IDs indicados como contexto de clasificación.
- Evidencia del repositorio: Compose, `rules.json`, reglas Sigma, pruebas unitarias y documentación enlazada arriba.
