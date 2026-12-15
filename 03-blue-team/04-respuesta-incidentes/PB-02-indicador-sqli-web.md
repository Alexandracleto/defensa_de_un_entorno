# PB-02 — Indicador SQLi en telemetría web

**Regla:** `RULE-02-sqli-web` · **ATT&CK de referencia:** T1190  
**Caso:** VULN-02 (escenario no confirmado) · **Responsables:** Ramirez Gomez Arturo / Cárdenas Gómez Christopher

## Preparación

- Confirmar dueño de aplicación, autorización, ruta de escalamiento y método aprobado de despliegue/rollback.
- Asegurar acceso a logs minimizados; no conservar contraseñas, cookies, tokens, cuerpos de solicitud ni datos de usuarios.
- La fuente `web-log-source` actual no ejecuta DVWA ni una aplicación web.

## Detección y análisis

1. Revisar regla, hora UTC, IP origen afirmada, activo y campo de petición sanitizado.
2. Determinar si es evento sintético, prueba QA, documentación o solicitud real; una firma textual no demuestra ejecución ni acceso a base de datos.
3. Correlacionar con logs de aplicación y base de datos solo si existe autorización y acceso necesario.
4. Escalar al dueño de la aplicación si hay errores de base de datos, lectura/escritura no esperada o evidencia de exposición.

## Contención, erradicación y recuperación

- Con aprobación del propietario, limitar temporalmente el endpoint o aplicar controles administrados de WAF; documentar alcance y reversión.
- Corregir consultas concatenadas usando consultas parametrizadas/ORM, validar entrada por esquema y usar cuenta de base de datos con mínimo privilegio.
- Revisar dependencias y acceso a datos; rotar secretos únicamente si existe evidencia de exposición y mediante el gestor aprobado.
- Tras el cambio, ejecutar pruebas funcionales seguras, revisar logs y confirmar recuperación.
- No hay comandos de remediación Apache/DVWA aplicables en esta topología; no desplegar ni iniciar un objetivo vulnerable como parte de este playbook.

## Cierre

Cerrar con causa raíz, versión corregida, validación del dueño, estado de datos, evidencia sanitizada y riesgo residual. Registrar falsos positivos únicamente a partir de muestras observadas y aprobadas.
