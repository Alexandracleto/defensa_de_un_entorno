# Reglas de detección — motor y Sigma

> **Interpretación:** los cuatro escenarios se corresponden con los IDs VULN-01 a VULN-04 solicitados como referencias de evaluación, pero el repositorio no contiene evidencia de que esas vulnerabilidades se hayan ejecutado o confirmado. En esta topología solo se inyectan eventos sintéticos. No presentar coincidencias de firmas como prueba de explotación.

Las reglas operativas del prototipo están en `01-entorno-lab/infraestructura/siem-collector/rules.json`; los documentos Sigma portables están en este directorio. Sigma no se ejecuta directamente por el prototipo: sus campos deben adaptarse al backend y al esquema de cada fuente.

## Resumen

| ID regla | Referencia de caso | Fuente / canal | Lógica | Umbral / ventana | Nivel demo | ATT&CK de referencia |
|---|---|---|---|---|---|---|
| RULE-01-ssh-bruteforce | VULN-01 (no confirmado) | Syslog `auth` / sshd | Fallos de autenticación por IP | 5 o más en 60 s | High | T1110.001 — Brute Force |
| RULE-02-sqli-web | VULN-02 (no confirmado) | HTTP `/ingest`, canal `web` | Firma textual SQLi | Cualquier coincidencia | High | T1190 — Exploit Public-Facing Application |
| RULE-03-cmd-injection | VULN-03 (no confirmado) | HTTP `/ingest`, canal `web` | Firma textual de shell en log | Cualquier coincidencia | Critical | T1059.004 — Unix Shell |
| RULE-04-sudo-privesc | VULN-04 (no confirmado) | Syslog canal `auth`/`host` | `sudo` combinado con comando privilegiado | Cualquier coincidencia | High | T1548.003 — Sudo and Sudo Caching |

Los niveles son prioridades didácticas y no un cálculo de CVSS. La regla SSH está agregada por IP; las reglas de texto pueden dispararse por contenido legítimo, documentación, pruebas automatizadas o parámetros registrados.

## RULE-01 — Fallos SSH repetidos

- **Fuentes/campos:** eventos de `sshd` / autenticación; `source_ip` debe proceder de una fuente de log normalizada.
- **Condición:** al menos 5 mensajes `Failed password`, `authentication failure` o `Invalid user` para la misma IP en 60 segundos.
- **Afinado:** agrupar por IP de origen, usar ventana corta y no alertar por un solo error. Revisar NAT, bastiones y cuentas de servicio antes de permitir listas de excepción.
- **Falsos positivos esperables:** errores humanos, agentes con contraseña expirada, pruebas de salud y direcciones NAT compartidas.
- **Limitación:** no detecta intentos distribuidos por muchas IP ni autenticación no registrada en el origen.
- **Sigma:** [RULE-01-ssh-bruteforce.yml](RULE-01-ssh-bruteforce.yml).

## RULE-02 — Firma SQLi en telemetría web

- **Fuentes/campos:** registros web con URL/request sanitizado y `source_ip`; enviar a `/ingest` con `channel=web`.
- **Condición:** coincidencia de firmas indicativas, incluyendo variaciones de `OR 1=1` y `UNION SELECT`.
- **Afinado:** inspeccionar solo campos de request normalizados; excluir cuerpos y parámetros sensibles; confirmar contexto con la aplicación/WAF.
- **Falsos positivos esperables:** documentación, pruebas QA, texto citado y endpoints que reciben fragmentos SQL legítimos.
- **Limitación:** las firmas simples no reconocen todas las codificaciones ni prueban que la entrada haya llegado a una consulta.
- **Sigma:** [RULE-02-sqli-web.yml](RULE-02-sqli-web.yml).

## RULE-03 — Firma de inyección de comandos en logs web

- **Fuentes/campos:** registros web sanitizados de solicitudes; canal `web`.
- **Condición:** coincidencia de separador seguido de `nc`, pipe seguido de `bash` o referencia a `/bin/sh`.
- **Afinado:** restringir a parámetros de entrada esperados y correlacionar con alertas de host; redactar parámetros sensibles.
- **Falsos positivos esperables:** guías técnicas, texto de código, escáneres QA autorizados y contenido de usuarios.
- **Limitación:** el registro de una cadena no demuestra ejecución ni conexión posterior.
- **Sigma:** [RULE-03-cmd-injection.yml](RULE-03-cmd-injection.yml).

## RULE-04 — Comando sudo de riesgo

- **Fuentes/campos:** logs `sudo`/audit del host; mensaje debe incluir la invocación registrada.
- **Condición:** `sudo` junto con `find` o intérpretes/rutas privilegiadas expresamente listadas en la regla.
- **Afinado:** incluir identidad, TTY, comando completo sanitizado y política aprobada; excepciones necesitan propietario y vencimiento.
- **Falsos positivos esperables:** administración rutinaria, automatización y mantenimiento autorizados.
- **Limitación:** depende de logs completos y no sustituye auditoría de políticas `sudoers`.
- **Sigma:** [RULE-04-sudo-privesc.yml](RULE-04-sudo-privesc.yml).

## Prueba y operación común

1. Validar sintaxis YAML contra el esquema Sigma soportado por el backend elegido.
2. En la demo interna, comprobar eventos sintéticos; registrar entradas, alertas, hora de recepción y estado real.
3. Añadir falsos positivos únicamente cuando se observen. No rellenar métricas retrospectivamente ni afirmar un afinado no ejecutado.
4. Cambios de regla deben revisarse, versionarse y volver a probarse con eventos benignos y marcadores aprobados.
