# Bitácora del proyecto

**Proyecto:** Evaluación y defensa de un entorno de laboratorio autorizado  
**Grupo:** 6CV1 | **Semestre:** 27/1

## Responsabilidades del equipo

| Integrante | Rol | Entregables / límites |
|---|---|---|
| Cleto Garduño Alexandra Paulette | Líder de Proyecto; Arquitectura Docker; Equipo Azul | Coordinación; `docker-compose.yml`; SIEM, reglas y trazabilidad. No habilitar servicios vulnerables ni accesos de explotación. |
| Cárdenas Gómez Christopher | Líder de Equipo Rojo | Diseño de casos de evaluación simulados e inventario declarado; no ejecutar fuerza bruta, explotación, extracción ni post-explotación. |
| Lanza Rodríguez Irving | Gobierno, Riesgos y Cumplimiento (GRC) | Solicitud de autorización; ISO/IEC 27001, NIST CSF, matriz de riesgos y Zero Trust. |
| Ramirez Gomez Arturo | Respuesta a Incidentes y Documentación | Playbooks, automatización de logs, bitácora y reportes técnico/ejecutivo. |

## Cronograma y registro de actividades

Fechas transcritas del cronograma facilitado; no se indicó el año. Se registran como **planificadas / por verificar**, no como actividades realizadas. Después de cada hito, sustituir el estado por evidencia real (fecha, autor, revisión y commit) sin inventar resultados.

| Fecha | Fase/Actividad | Responsable | Entregable | Estado / evidencia |
|---|---|---|---|---|
| 14 sep | Fase 0 — Confirmar equipo y responsabilidades | Cleto (coordinación); equipo | `README.md`, esta bitácora | Planificado; confirmar registro con el curso. |
| 14 sep | Fase 0 — Presentar solicitud de autorización | Lanza (GRC); firma del profesor y equipo | `00-administrativo/carta-autorizacion.md` | Borrador; requiere aprobación firmada antes del despliegue. |
| 14 sep | Fase 0 — Definir objetivo, alcance y metodología | Lanza (GRC); Cleto (arquitectura); equipo | `00-administrativo/propuesta.md` | Propuesta base; aprobación por verificar. |
| 14 sep | Fase 0 — Verificar repositorio y controles de información | Ramirez (documentación); Cleto (coordinación) | `.gitignore`, estructura del repositorio | Planificado; registrar URL y commit al verificarse. |
| 29 sep | Fase 1 — Revisar topología aislada y asignación IP | Cleto (arquitectura); Lanza (riesgos) | `01-entorno-lab/diagramas/README.md`, `docker-compose.yml` | Planificado; detener si `172.28.0.0/24` colisiona con una red existente. |
| 29 sep | Fase 1 — Construir colector y dashboard local | Cleto (SIEM); Ramirez (automatización) | `siem-collector/` | Planificado; validar salud y acceso local. |
| 29 sep | Fase 1 — Construir emisores de eventos sintéticos | Cleto (arquitectura); Ramirez (logs) | `event-simulator/` | Planificado; sin objetivos vulnerables ni tráfico ofensivo. |
| 29 sep | Fase 1 — Desplegar y comprobar aislamiento | Cleto (líder); Lanza (revisión) | `01-entorno-lab/despliegue.md` | Planificado; registrar salida real de `docker compose` al ejecutar. |
| 3 nov | Evaluación — Definir casos de telemetría simulada | Cárdenas (líder Rojo); Cleto (Azul) | `02-red-team/`, `03-blue-team/` | Planificado; casos de prueba, no hallazgos de vulnerabilidad. |
| 3 nov | Validación — Revisar alertas y trazabilidad | Cleto (reglas); Ramirez (logs) | `matriz-trazabilidad.md` | Planificado; guardar resultados medidos y falsos positivos. |
| 3 nov | Validación — Ejecutar tabletop de respuesta | Ramirez (IR); Lanza (GRC) | `plantilla-playbook.md` | Planificado; ejercicio de mesa, sin acciones de contención reales. |
| 8 dic | Gobierno — Revisar riesgos y controles | Lanza (GRC); equipo | `registro-riesgos.md`, políticas y Zero Trust | Planificado; documentar riesgo residual y aprobación. |
| 8 dic | Integración — Completar reportes y revisar evidencia | Ramirez (documentación); responsables de cada área | `reporte-tecnico.md`, `reporte-ejecutivo.md` | Planificado; revisión de sanitización y consistencia. |
| 8 dic | Ensayo — Probar presentación local y recuperación | Cleto (entorno); Ramirez (demo) | `guion-demo-12min.md` | Planificado; usar datos sintéticos y dashboard en loopback. |
| 10 dic | Presentación final — Simulación → Detección → Respuesta | Equipo; coordinación Cleto | Demo y reportes | Planificado; registrar retroalimentación y evidencia después de presentar. |

## Registro de ejecución real

Al preparar esta bitácora no se proporcionaron evidencias verificables de ejecución. Registrar aquí las actividades después de realizarlas, con fecha completa (incluido el año), responsable, evidencia/commit y resultado revisado. Las filas planificadas anteriores no deben marcarse como realizadas por defecto.

## Convenciones

- No marcar como completado un trabajo planificado sin evidencia verificable.
- Registrar desviaciones, fallos y cambios de alcance; no reemplazar resultados fallidos por resultados simulados.
- No versionar secretos, capturas sin sanitizar, PCAPs ni datos de terceros.
