# Reporte técnico integrador — Evaluación y defensa

**ESCOM - IPN · Computer Security · Grupo 6CV1 · Semestre 27/1**  
**Equipo:** Cleto Garduño Alexandra Paulette, Cárdenas Gómez Christopher, Lanza Rodríguez Irving y Ramirez Gomez Arturo  
**Fecha:** 14 dic 2026  
**Estado de entrega:** implementación de detección validada con pruebas unitarias; ejecución Docker end-to-end no realizada en el entorno de trabajo.

## 1. Resumen

Se preparó una topología Docker defensiva con emisores de logs sintéticos, colector SIEM Flask/Waitress, cuatro reglas y dashboard local. Se completaron cuatro casos de detección asociados a referencias ATT&CK y playbooks. Las seis pruebas unitarias pasaron; las reglas dispararon alertas esperadas y el caso base no generó alertas.

El alcance no incluye DVWA, Kali, servicio SSH vulnerable, configuración sudo vulnerable ni ejecución de ataques. Por ello, VULN-01–VULN-04 son IDs organizativos de escenarios de prueba, no hallazgos confirmados. CVSS, MTTD/MTTR end-to-end y tasa operacional de falsos positivos no son aplicables o medibles con la evidencia actual.

## 2. Método y salvaguardas

Se validó sintaxis Python, clasificación de reglas, ingestión HTTP mediante Flask test client, generación sintética por perfiles, el cambio de estado de mitigación simulada, parseo YAML de Compose/Sigma y enlaces Markdown. No se desplegó Docker porque el comando no estaba disponible en el entorno de trabajo; tampoco se conectaron logs reales.

La propuesta de red es `172.28.0.0/24`, declarada `internal: true`; dashboard `127.0.0.1:5000`; Syslog UDP/TCP 514 interno. La carta de autorización sigue siendo una solicitud. Antes del despliegue se requiere aprobación y verificación de no colisión del segmento.

## 3. Arquitectura del laboratorio

| Dirección | Servicio | Función | Exposición |
|---|---|---|---|
| `172.28.0.10` | `event-simulator` | Eventos base | Syslog interno |
| `172.28.0.20` | `web-log-source` | Eventos web sintéticos | Syslog interno; no es Apache/DVWA |
| `172.28.0.30` | `auth-log-source` | Eventos auth/host sintéticos | Syslog interno; no ofrece SSH |
| `172.28.0.40` | `siem-collector` | Reglas, Syslog y dashboard | 514 interno; 5000 publicado en loopback |

Compose configura red bridge interna, emisores no root, filesystem de solo lectura y capacidades reducidas. Las alertas se conservan en memoria; la fuente HTTP entrega registros JSON y no almacena el texto completo en cada alerta. No es una arquitectura de producción.

## 4. Registro de escenarios, CVSS y ATT&CK

| ID de escenario | Resultado observado | Activo sintético | CVSS v3.1 | ATT&CK de referencia | Regla |
|---|---|---|---|---|---|
| VULN-01 / SIM-01 | 5 eventos de fallo dentro de la ventana generan alerta | `auth-log-source` | N/A: no se evaluó SSH vulnerable | T1110.001 — Brute Force | RULE-01 |
| VULN-02 / SIM-02 | Firma de SQLi genera alerta web | `web-log-source` | N/A: no se evaluó aplicación/consulta | T1190 — Exploit Public-Facing Application | RULE-02 |
| VULN-03 / SIM-03 | Firma shell genera alerta web | `web-log-source` | N/A: no se observó ejecución | T1059.004 — Unix Shell | RULE-03 |
| VULN-04 / SIM-04 | Firma `sudo` + comando genera alerta host | `auth-log-source` | N/A: no se evaluó sudoers/host | T1548.003 — Sudo and Sudo Caching | RULE-04 |

CVSS no se asigna a una regla ni a una cadena de log. Se requiere una debilidad reproducida, activo y condiciones técnicas confirmadas. La tabla detallada y evidencias están en el [registro de escenarios](../02-red-team/04-hallazgos/registro-hallazgos.md).

## 5. SIEM y reglas

El [colector](../01-entorno-lab/infraestructura/siem-collector/app.py) carga patrones desde `rules.json`, escucha Syslog UDP/TCP y acepta eventos web JSON por `/ingest`. El dashboard contiene timestamp UTC, IP origen/destino declaradas en el log, severidad de regla, técnica de referencia, caso, regla, playbook y botón de mitigación simulada.

| Regla | Lógica | Alerta de demostración | ATT&CK | Playbook |
|---|---|---|---|---|
| RULE-01 | 5 fallos de auth por origen/60 s | Múltiples fallos de autenticación SSH | T1110.001 | PB-01 |
| RULE-02 | Patrones SQLi en canal web | Firma de inyección SQL en telemetría web | T1190 | PB-02 |
| RULE-03 | Firmas de shell en canal web | Firma de inyección de comandos en telemetría web | T1059.004 | PB-03 |
| RULE-04 | `sudo` junto con comando de riesgo en canal host/auth | Firma de comando sudo privilegiado | T1548.003 | PB-04 |

Las [reglas Sigma](../03-blue-team/02-reglas-deteccion/README.md) son artefactos para adaptar al backend; el SIEM académico no compila Sigma.

## 6. Validación y métricas

| Indicador | Resultado | Interpretación |
|---|---|---|
| Pruebas unitarias | 6/6 PASS | Motor, perfiles sintéticos, HTTP, dashboard y mitigación simulada. |
| Reglas reconocidas en perfiles | 4/4 | Replay de registros en proceso local. |
| Mensajes base | 0 alertas en casos base probados | No equivale a tasa de falsos positivos operacional. |
| MTTD end-to-end | N/D | Requiere evento y alerta con timestamps sincronizados en Docker. |
| MTTR | N/D | No se gestionó incidente ni se recuperó un activo. |
| Falsos positivos con datos reales | N/D | No se utilizaron logs benignos operacionales. |

La [matriz de trazabilidad](../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md) conserva caso, origen, regla, alerta, playbook y estado. El botón de mitigación solo modifica un estado en memoria: no bloquea IPs ni realiza contención.

## 7. Gobierno, riesgos y arquitectura

El [Programa de Seguridad](../04-gobierno-arquitectura/01-politicas-iso-nist/README.md) propone cuatro políticas alineadas con ISO/IEC 27001:2022 A.5.1, A.8.2, A.8.15, A.8.20 y A.8.28 y NIST CSF 2.0. La [matriz de riesgos](../04-gobierno-arquitectura/02-matriz-riesgos/registro-riesgos.md) cubre cuatro escenarios de amenaza, fuga de datos y movimiento lateral con puntuaciones académicas P×I. Los residuales son objetivos condicionados a controles implementados y probados.

La [arquitectura Zero Trust](../04-gobierno-arquitectura/03-arquitectura-zero-trust/README.md) describe PE, PA, PEP, microsegmentación, MFA/llaves, WAF y mínimo privilegio como objetivo; estos controles no están desplegados como servicios en el Compose actual.

## 8. Recomendaciones

1. Aprobar alcance y comprobar la red antes de `docker compose up`.
2. Ejecutar validación runtime y guardar salidas/fecha/revisor; comprobar puertos, aislamiento, alertas y parada.
3. Antes de recibir logs reales, autenticar fuentes, proteger transporte, restringir `/ingest` y definir sanitización/retención.
4. Mantener P-01 a P-04, acceso mínimo, revisión de cambios y dueños de riesgo.
5. Validar controles preventivos en sistemas autorizados antes de aceptar riesgos residuales.
6. Medir MTTD/MTTR y falsos positivos con un plan de prueba documentado, muestras representativas y reloj sincronizado.

## 9. Conclusión

El resultado académico verificable es un SIEM demostrativo con cuatro reglas cubiertas por pruebas locales y controles organizativos documentados. No constituye evidencia de explotación, seguridad de una aplicación real, despliegue Docker operativo, certificación ISO/NIST ni reducción de riesgo medida.

## Referencias

ISO/IEC 27001:2022; ISO/IEC 27002:2022; NIST CSF 2.0; NIST SP 800-207; NIST SP 800-61 Rev. 2; MITRE ATT&CK (mapeos indicados como referencias).
