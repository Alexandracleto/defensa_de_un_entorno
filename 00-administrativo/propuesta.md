# Propuesta del Proyecto Integrador

**ESCOM - IPN | Computer Security | Grupo 6CV1 | Semestre 27/1**  
**Título:** Evaluación y defensa de un entorno de laboratorio autorizado  
**Equipo:** Cleto Garduño Alexandra Paulette; Cárdenas Gómez Christopher; Lanza Rodríguez Irving; Ramirez Gomez Arturo

## Introducción

El proyecto propone construir un laboratorio ligero y reproducible con Docker para estudiar cómo los registros de seguridad se convierten en alertas accionables. La topología estará aislada de redes externas y utilizará emisores de eventos sintéticos, un colector Syslog y un dashboard local. Se documentarán gobierno, riesgos, arquitectura, detección y respuesta sin desplegar servicios vulnerables ni ejecutar acciones de explotación. La autorización del profesor y la verificación de que la subred no esté en uso son condiciones previas.

## Objetivo

Diseñar y validar un entorno Docker defensivo que demuestre, mediante eventos sintéticos trazables, el ciclo de telemetría, detección, análisis y respuesta, y que permita proponer controles alineados con ISO/IEC 27001, NIST CSF y principios Zero Trust.

## Alcance técnico

Red Docker bridge con `internal: true`, subred `172.28.0.0/24` y sin salida a Internet. Las cuatro direcciones reservadas serán `172.28.0.10` (`event-simulator`), `172.28.0.20` (`web-log-source`), `172.28.0.30` (`auth-log-source`) y `172.28.0.40` (`siem-collector`). Los emisores solo transmitirán registros sintéticos; no prestarán servicios vulnerables ni aceptarán sesiones interactivas. El colector recibirá Syslog UDP/TCP en el puerto 514 dentro de la red. El dashboard se publicará exclusivamente en `127.0.0.1:5000`.

Quedan fuera de alcance los escaneos ofensivos, fuerza bruta, explotación web, extracción de credenciales o datos, shell inversa, escalada de privilegios, DoS, redes institucionales/públicas, Internet y activos de terceros. La autorización debe firmarse antes del despliegue.

## Objetivos específicos

1. Solicitar aprobación formal y fijar alcance, límites, responsabilidades y procedimiento de suspensión.
2. Desplegar servicios versionados con privilegios mínimos en una red interna Docker.
3. Emitir eventos sintéticos reproducibles y generar alertas visibles en el dashboard local.
4. Relacionar cada escenario con su regla, resultado, limitaciones y playbook de respuesta.
5. Analizar riesgos y proponer controles verificables con referencias a ISO/IEC 27001, NIST CSF y Zero Trust.
6. Entregar bitácora, evidencia sanitizada y reportes técnico y ejecutivo.

## Cronograma resumido

El calendario proporcionado no especifica año; las fechas se mantienen como día/mes y los estados se actualizarán con evidencia real.

| Fecha | Actividad / entregable | Responsable |
|---|---|---|
| 14 sep | Equipo, solicitud de autorización, propuesta y repositorio | Cleto (coordinación), Lanza (GRC), Ramirez (documentación) |
| 29 sep | Diseño, Docker Compose, guía y verificación de aislamiento | Cleto (arquitectura), Lanza (revisión) |
| 3 nov | Escenarios sintéticos, alertas, trazabilidad y tabletop | Cárdenas (escenarios), Cleto (SIEM), Ramirez (IR) |
| 8 dic | Matriz de riesgos, políticas y reportes integrados | Lanza (GRC), Ramirez (reportes), equipo |
| 10 dic | Presentación: Simulación → Detección → Respuesta | Equipo |

## Criterios de aceptación

Red interna con las cuatro IP definidas, dashboard disponible solo en loopback, Syslog no publicado en el host, eventos rotulados como sintéticos, alertas visibles, procedimiento reproducible y aprobación documentada. Los resultados se reportarán como simulaciones, no como vulnerabilidades efectivamente explotadas.
