# Registro final de escenarios evaluados

**Proyecto:** Evaluación y defensa de un entorno de laboratorio autorizado  
**Resultado:** validación de reglas mediante eventos de prueba en Python/Flask; no se desplegaron servicios vulnerables ni se ejecutaron ataques. Los IDs VULN-01–VULN-04 identifican escenarios académicos usados para organizar la cobertura defensiva, no defectos confirmados en activos.

| ID de escenario | Caso validado | Activo emisor / objetivo simulado | CVSS v3.1 | ATT&CK de referencia | Regla / severidad de alerta | Resultado de validación |
|---|---|---|---|---|---|---|
| VULN-01 | Cinco registros consecutivos de fallo SSH dentro del umbral | `auth-log-source` → objetivo simulado `172.28.0.30`; origen indicado `172.28.0.10` | N/A: no se evaluó un servicio SSH vulnerable | T1110.001 — Brute Force | `RULE-01-ssh-bruteforce` / High | PASS en prueba unitaria: alerta al quinto evento dentro de la ventana de 60 s; IPs y referencia PB-01 incluidas. |
| VULN-02 | Firma de SQLi en telemetría web | `web-log-source` → objetivo simulado `172.28.0.20` | N/A: no se evaluó aplicación ni consulta vulnerable | T1190 — Exploit Public-Facing Application | `RULE-02-sqli-web` / High | PASS en prueba del motor y endpoint Flask: alerta `SIM-02`, asociada a PB-02; el texto original no queda guardado en la alerta. |
| VULN-03 | Firma de shell en telemetría web | `web-log-source` → objetivo simulado `172.28.0.20` | N/A: no se observó ejecución de comandos | T1059.004 — Unix Shell | `RULE-03-cmd-injection` / Critical | PASS en prueba del motor y perfil sintético: alerta `SIM-03`, asociada a PB-03; coincidencia de log, no ejecución. |
| VULN-04 | Registro sintético `sudo` combinado con comando de revisión | `auth-log-source` → objetivo simulado `172.28.0.30` | N/A: no se evaluó host ni política sudoers | T1548.003 — Sudo and Sudo Caching | `RULE-04-sudo-privesc` / High | PASS en prueba del motor y perfil sintético: alerta `SIM-04`, asociada a PB-04; no se realizó cambio de privilegios. |

## Evidencia y criterio de severidad

- Las severidades **High/Critical** son prioridades de alerta definidas para la demostración, no puntuaciones CVSS ni clasificación de impacto de un activo real.
- CVSS v3.1 se deja como **N/A** porque no existe una vulnerabilidad reproducida, vector técnico confirmado ni activo evaluado. No es correcto asignar vectores o puntuaciones a marcadores sintéticos.
- Las seis pruebas unitarias del colector pasaron, incluidas las comprobaciones de las cuatro reglas, el umbral SSH, el endpoint HTTP, el dashboard y la acción simulada. La prueba unitaria no valida transporte Docker ni eficacia ante ataques reales.
- Evidencia de código: [pruebas del colector](../../01-entorno-lab/infraestructura/siem-collector/test_app.py), [reglas cargables](../../01-entorno-lab/infraestructura/siem-collector/rules.json) y [matriz de trazabilidad](../../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md).

## Tratamiento recomendado

Aplicar controles preventivos del [Programa de Seguridad](../../04-gobierno-arquitectura/01-politicas-iso-nist/README.md) y validar su efectividad en un activo expresamente autorizado antes de clasificar cualquier escenario como hallazgo real. Los controles detectivos se documentan en Fase 2; no sustituyen correcciones de autenticación, aplicación, sistema o configuración.
