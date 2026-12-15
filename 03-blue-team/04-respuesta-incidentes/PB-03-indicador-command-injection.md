# PB-03 — Indicador de command injection / shell

**Regla:** `RULE-03-cmd-injection` · **ATT&CK de referencia:** T1059.004  
**Caso:** VULN-03 (escenario no confirmado) · **Responsables:** Ramirez Gomez Arturo / Cárdenas Gómez Christopher

## Preparación

- Confirmar propietario del servicio, aprobación de contención, canal de emergencia y método de restauración.
- Mantener logs limitados y sanitizados; no guardar cuerpos de petición ni secretos.
- La infraestructura actual no incluye DVWA, shell ni un receptor para conexiones inversas.

## Detección y análisis

1. Confirmar si coincidió una cadena dentro de un log o si existe evidencia independiente de ejecución; la coincidencia no prueba ejecución.
2. Registrar timestamps, activo, proceso reportado por herramientas defensivas aprobadas y telemetría de egreso autorizada.
3. Si se sospecha ejecución o comunicación no autorizada, escalar como incidente y suspender cualquier experimento.
4. No intentar reproducir el indicador, iniciar listeners ni conectarse a una shell.

## Contención, erradicación y recuperación

- Aislar el activo mediante EDR/segmentación existente con autorización del propietario; preservar evidencia volátil cuando el equipo de respuesta lo indique.
- Si el servicio está confirmado afectado, el dueño puede detener temporalmente su unidad o contenedor mediante el procedimiento operativo aprobado. No aplicar comandos genéricos en producción.
- Eliminar la invocación de shell desde la aplicación; reemplazarla por APIs seguras, argumentos estructurados y allowlists; ejecutar con mínimo privilegio y egreso denegado por defecto.
- Revisar persistencia y alcance con herramientas forenses aprobadas, restaurar desde fuente conocida y rotar credenciales si se confirma exposición.
- En el laboratorio vigente no hay servicio web a detener; el botón de mitigación solo actualiza estado en memoria.

## Cierre

Requiere validación del propietario de que la ruta de ejecución se eliminó, sistema restaurado, egreso revisado y monitoreo reforzado. Registrar incertidumbres y no describir una reverse shell como observada si solo hubo una firma sintética.
