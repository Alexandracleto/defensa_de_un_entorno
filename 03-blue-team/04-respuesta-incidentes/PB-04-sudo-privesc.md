# PB-04 — Uso de sudo/comando privilegiado de riesgo

**Regla:** `RULE-04-sudo-privesc` · **ATT&CK de referencia:** T1548.003  
**Caso:** VULN-04 (escenario no confirmado) · **Responsable:** Ramirez Gomez Arturo

## Preparación

- Identificar administrador del host, política de cambios, respaldo y aprobador de modificaciones a sudoers.
- Habilitar auditoría suficiente y proteger registros de comandos/identidades.
- Los contenedores actuales no incluyen `sudo`, `find` privilegiado ni cuentas interactivas.

## Detección y análisis

1. Validar usuario, TTY, comando registrado, origen, activo, hora y si se trató de automatización aprobada.
2. Confirmar la regla sudoers efectiva y el propósito del permiso con el administrador; no inferir escalada solo por una coincidencia.
3. Preservar el registro de auditoría de acuerdo con la política y escalar si hay evidencia de uso no autorizado.

## Contención y erradicación

- Con autorización, suspender temporalmente el permiso/cuenta mediante gestión de identidades o control de configuración existente.
- Revisar archivos sudoers con el editor validado del sistema y eliminar privilegios innecesarios; no editar directamente a ciegas ni bloquear la cuenta de emergencia.
- Validar sintaxis antes de aplicar cambios:

  ```bash
  sudo visudo -c
  ```

- Aplicar mínimo privilegio: comandos exactos, argumentos permitidos, identidad de servicio específica y aprobación de cambios. Evitar comodines amplios y permisos de ejecución no requeridos.
- Rotar secretos solo si hay evidencia de acceso/exposición; recuperar desde configuración aprobada y comprobar acceso administrativo.
- No existe una configuración sudo vulnerable que corregir en la demo.

## Cierre

Cerrar cuando el propietario apruebe la política corregida, la validación de sintaxis pase, el acceso administrativo legítimo se confirme y exista evidencia de seguimiento. Documentar falsos positivos y excepciones con vencimiento.
