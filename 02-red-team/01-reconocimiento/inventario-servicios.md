# Inventario declarado de servicios de laboratorio

Este inventario se deriva de `docker-compose.yml`; no es el resultado de un escaneo. Las fuentes son emisores de eventos y no exponen servicios de administración o aplicaciones vulnerables.

| IP declarada | Servicio | Puertos / protocolo | Exposición | Evidencia |
|---|---|---|---|---|
| `172.28.0.10` | `event-simulator` | Ninguno en escucha | Solo salida Syslog UDP interna hacia `.40:514` | Compose + perfil `baseline` |
| `172.28.0.20` | `web-log-source` | Ninguno en escucha | Solo salida Syslog UDP interna hacia `.40:514` | Compose + perfil `web` |
| `172.28.0.30` | `auth-log-source` | Ninguno en escucha | Solo salida Syslog UDP interna hacia `.40:514` | Compose + perfil `auth` |
| `172.28.0.40` | `siem-collector` | `514/UDP`, `514/TCP`, `5000/TCP` | Syslog solo en red interna; dashboard publicado en `127.0.0.1:5000` | Compose y health check |

## Validación no intrusiva

Usar la inspección de la red Docker documentada en [`despliegue.md`](../../01-entorno-lab/despliegue.md) para confirmar asignaciones IP y estado. No se incluyen comandos de escaneo de puertos: el proyecto valida configuración declarada y telemetría sintética, no expone objetivos de explotación.

**Fecha / año:**  
**Commit de Compose:**  
**Resultado real de `docker network inspect`:**  
**Revisor:**  
