# Infraestructura Docker del laboratorio

El Compose de este directorio inicia una red interna con tres fuentes de eventos sintéticos y un colector. No crear servicios vulnerables ni añadir herramientas de intrusión.

## Componentes

- `docker-compose.yml`: red `lab_net` interna, asignaciones estáticas y dashboard accesible solo desde loopback.
- `event-simulator/`: imagen Python mínima que emite marcadores de prueba benignos.
- `siem-collector/`: receptor UDP/TCP Syslog, motor de reglas de demostración y dashboard HTTP sin dependencias externas.

## Salvaguardas

- Verificar que `172.28.0.0/24` no colisione antes de desplegar.
- Mantener `internal: true`; no conectar los servicios a redes adicionales.
- No publicar Syslog en el anfitrión. Mantener el dashboard enlazado a `127.0.0.1`.
- Los registros son sintéticos, no evidencian vulnerabilidades reales y se conservan solo en memoria.
- Las imágenes Python se descargan durante el build; los servicios no necesitan Internet en ejecución.
