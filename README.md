# Escuela Superior de Cómputo (ESCOM - IPN)

**Computer Security | Grupo 6CV1 | Semestre 27/1**

# Evaluación y defensa de un entorno de laboratorio autorizado

## Descripción y objetivo

Proyecto Integrador para diseñar y validar un laboratorio Docker aislado y reproducible. El trabajo relaciona gobierno de seguridad, arquitectura, ejercicios **simulados** de evaluación y controles defensivos de telemetría, detección y respuesta. El objetivo es fortalecer la postura de seguridad mediante escenarios inocuos, evidencia reproducible y recomendaciones trazables; no se ejecutan exploits, fuerza bruta, extracción de datos ni acciones de acceso.

## Equipo y responsabilidades

| Integrante | Responsabilidad principal |
|---|---|
| Cleto Garduño Alexandra Paulette | Líder de Proyecto; Arquitectura del Entorno Docker; Equipo Azul (SIEM, reglas de detección y trazabilidad). |
| Cárdenas Gómez Christopher | Líder de Equipo Rojo; diseño de escenarios simulados de reconocimiento y evaluación web; documentación de resultados no intrusivos. |
| Lanza Rodríguez Irving | Gobierno, Riesgos y Cumplimiento (GRC); ISO/IEC 27001, NIST CSF, matriz de riesgos y arquitectura Zero Trust. |
| Ramirez Gomez Arturo | Respuesta a Incidentes (playbooks), automatización de logs y documentación técnica/ejecutiva. |

## Alcance del laboratorio

La topología propuesta usa la subred Docker `172.28.0.0/24` en modo `internal: true`, sin salida a Internet. Las cuatro direcciones se asignan a emisores de eventos **sintéticos** y al colector; no representan servicios vulnerables ni objetivos de explotación.

| IP | Servicio | Función |
|---|---|---|
| `172.28.0.10` | `event-simulator` | Emite eventos de prueba benignos para validar alertas. |
| `172.28.0.20` | `web-log-source` | Simula registros web; no ofrece un servidor vulnerable. |
| `172.28.0.30` | `auth-log-source` | Simula eventos de autenticación; no ofrece SSH ni cuentas de acceso. |
| `172.28.0.40` | `siem-collector` | Receptor Syslog UDP/TCP y dashboard HTTP. |

Solo el dashboard se publica en `127.0.0.1:5000`; Syslog `514/UDP` y `514/TCP` queda dentro de la red Docker. No se permite tráfico de prueba hacia redes institucionales, públicas o de terceros. Ver [carta de autorización](00-administrativo/carta-autorizacion.md) y [guía de despliegue](01-entorno-lab/despliegue.md).

## Navegación

| Ruta | Contenido |
|---|---|
| `00-administrativo/` | Solicitud de autorización y propuesta. |
| `01-entorno-lab/` | Despliegue reproducible, topología e infraestructura Docker segura. |
| `02-red-team/` | Inventario de servicios declarados y registro de escenarios sintéticos, sin explotación real. |
| `03-blue-team/` | SIEM, reglas, trazabilidad y respuesta a incidentes. |
| `04-gobierno-arquitectura/` | Gobierno, riesgos, ISO/IEC 27001, NIST CSF y Zero Trust. |
| `05-reportes-y-demo/` | Reportes y demostración basada en eventos simulados. |
| `BITACORA.md` | Responsabilidades, cronograma y estado verificable de entregables. |

## Hitos del cronograma

El cronograma facilitado contiene día y mes, pero no año. Las actividades de la bitácora se presentan como planificadas hasta que el equipo añada evidencia real; no se declara que hayan ocurrido.

| Fecha | Hito | Entregables asociados |
|---|---|---|
| 14 sep | Fase 0: equipo, solicitud de autorización, repositorio y propuesta | `00-administrativo/`, `BITACORA.md` |
| 29 sep | Fase 1: diseño y despliegue del laboratorio reproducible | `01-entorno-lab/` |
| 3 nov | Escenarios de evaluación simulados y validación de detecciones | `02-red-team/`, `03-blue-team/` |
| 8 dic | Integración de riesgos, playbooks y reportes | `04-gobierno-arquitectura/`, `05-reportes-y-demo/` |
| 10 dic | Presentación final: Simulación → Detección → Respuesta | `05-reportes-y-demo/guion-demo-12min.md` |

## Manejo de información

- No incluir contraseñas, tokens, llaves privadas ni datos personales o reales.
- Los registros generados por este laboratorio son sintéticos y deben identificarse como tales.
- No cambiar la red a modo puente ni publicar Syslog en el host.
- Detener el despliegue ante conflictos de subred o cualquier conectividad inesperada.
