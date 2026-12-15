# Guion final de exposición — 12 minutos

**ESCOM - IPN · Computer Security · Grupo 6CV1 · Semestre 27/1**  
**Flujo:** Evento sintético → Detección SIEM → Respuesta simulada → Gobierno/Zero Trust

## Condiciones previas

- La demo requiere autorización del curso y revisión de que `172.28.0.0/24` no colisiona.
- No se usa Kali, DVWA ni se ejecutan exploits; VULN-01–04 son casos de detección didácticos.
- Si Docker no está disponible, presentar únicamente resultados observados de pruebas unitarias. No simular una salida de despliegue.
- Mantener dashboard en `127.0.0.1:5000`, Syslog sin publicar en host y red sin conexiones adicionales.

Desde la raíz del repositorio, preparar el entorno:

```bash
cd 01-entorno-lab/infraestructura
docker compose config
docker compose up --build -d
docker compose ps
curl --fail http://127.0.0.1:5000/health
```

Abrir `http://127.0.0.1:5000` y confirmar los servicios antes de continuar. Si falla salud, aislamiento o autorización, detener y usar documentación validada.

## Presentación minuto a minuto

| Tiempo | Responsable | Desarrollo y acción |
|---|---|---|
| 00:00–01:00 | **Cleto Garduño Alexandra Paulette** | Objetivo, roles y límites: se valida detección sobre eventos sintéticos; no se presenta explotación real. |
| 01:00–02:00 | **Cleto** | Mostrar arquitectura y red interna. Ejecutar `docker compose ps` y `curl --fail http://127.0.0.1:5000/health`. Explicar el acceso loopback. |
| 02:00–03:00 | **Cleto** | Mostrar dashboard, campos de alerta, reglas cargadas y que la mitigación del panel solo cambia estado en memoria. |
| 03:00–04:00 | **Cárdenas Gómez Christopher** | Explicar los casos VULN-01–04 como referencias de escenario y su relación con SIM-01–04/ATT&CK. CVSS no aplica sin vulnerabilidad confirmada. |
| 04:00–05:00 | **Christopher** | Reproducir el perfil de autenticación con `docker compose restart auth-log-source`. Aclarar que el emisor escribe eventos de prueba; no inicia sesiones SSH. |
| 05:00–06:00 | **Christopher** | Reproducir el perfil web con `docker compose restart web-log-source`. Aclarar que son registros sintéticos, no requests a DVWA. |
| 06:00–07:00 | **Cleto** | Consultar `curl --fail http://127.0.0.1:5000/api/alerts`; señalar regla, técnica ATT&CK, IPs indicadas en el evento y playbook asociado. |
| 07:00–08:00 | **Ramirez Gomez Arturo** | Mostrar `docker compose logs --tail=20 siem-collector`; diferenciar resultado unitario de validación de red y aclarar métricas pendientes. |
| 08:00–09:00 | **Ramirez** | Pulsar **Mitigar (simulado)** en una fila del panel. Mostrar el nuevo estado; confirmar que no bloquea IP ni cambia configuración del host. |
| 09:00–10:00 | **Lanza Rodríguez Irving** | Presentar la matriz P×I: inherente y residual objetivo. Explicar que el residual es estimado y requiere validar preventivos. |
| 10:00–11:00 | **Lanza** | Mostrar Programa de Seguridad, NIST CSF 2.0 e ISO/IEC 27001:2022; explicar PE, PA, PEP, MFA/llaves, WAF y microsegmentación como arquitectura objetivo. |
| 11:00–12:00 | **Equipo** | Presentar próximos pasos, responder preguntas y detener servicios con `docker compose down`. |

## Comandos de demostración

Ejecutar desde `01-entorno-lab/infraestructura/`:

```bash
docker compose ps
curl --fail http://127.0.0.1:5000/health
docker compose restart auth-log-source
docker compose restart web-log-source
curl --fail http://127.0.0.1:5000/api/alerts
docker compose logs --tail=20 siem-collector
docker compose down
```

Estos comandos reinician fuentes sintéticas, consultan el colector y cierran el laboratorio. No se ejecutan comandos de Kali, escaneos, fuerza bruta, SQLi, shells, escalada ni bloqueo de firewall.

## Preguntas del profesor

**¿Se comprobaron los cuatro hallazgos?**  
Se verificaron cuatro reglas con casos sintéticos en pruebas unitarias; no se confirmaron vulnerabilidades en activos.

**¿Por qué CVSS está como N/A?**  
CVSS requiere una vulnerabilidad técnica evaluada y contexto del activo; una firma de log o regla SIEM no es una vulnerabilidad.

**¿Cuál fue el MTTD/MTTR?**  
No se midió end-to-end. No hubo despliegue Docker ni incidente real. El reporte especifica el método para medición futura con timestamps y muestras.

**¿Cuántos falsos positivos se detectaron?**  
Ninguno en los mensajes base probados; esa muestra unitaria es demasiado pequeña para estimar la tasa con logs operacionales.

**¿El botón contiene el incidente?**  
No. Solo registra “mitigación simulada” en memoria y no cambia firewall, contenedores ni hosts.

**¿Se puede llamar Zero Trust o cumplimiento ISO?**  
Se presenta una arquitectura objetivo y políticas propuestas; no se implementó PE/PA/PEP completo ni se realizó auditoría o certificación.

## Resultado de cierre

La exposición concluye cuando los servicios se detienen y el equipo comunica los límites, resultados medidos y trabajo pendiente. Registrar posteriormente la evidencia real de ejecución y retroalimentación; no completar datos por estimación.

Material: [reporte técnico](reporte-tecnico.md), [reporte ejecutivo](reporte-ejecutivo.md), [registro de escenarios](../02-red-team/04-hallazgos/registro-hallazgos.md), [trazabilidad](../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md).
