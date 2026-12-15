# Solicitud de autorización del laboratorio

**A:** Profesor(a) titular de la asignatura Computer Security, Grupo 6CV1  
**Institución:** Escuela Superior de Cómputo (ESCOM - IPN)  
**Asunto:** Solicitud de autorización para desplegar un laboratorio Docker aislado y ejecutar simulaciones defensivas  
**Proyecto:** Evaluación y defensa de un entorno de laboratorio autorizado  
**Semestre:** 27/1

Por medio de la presente, el equipo solicita autorización para desplegar el entorno académico descrito a continuación. Este documento es una **solicitud**, no evidencia de aprobación. No se iniciará el despliegue hasta obtener la aceptación del profesor y verificar que la subred no colisiona con redes presentes en el equipo anfitrión.

## Alcance solicitado

El laboratorio se ejecutará en Docker sobre Linux/WSL2, conectado exclusivamente a una red bridge Docker con `internal: true`, sin salida a Internet. La subred propuesta es `172.28.0.0/24` y los únicos servicios del laboratorio serán emisores de registros sintéticos y un colector:

| IP solicitada | Servicio | Función autorizada |
|---|---|---|
| `172.28.0.10` | `event-simulator` | Generación de eventos de demostración no operativos. |
| `172.28.0.20` | `web-log-source` | Emisión de marcadores sintéticos de telemetría web; no ejecuta DVWA ni una aplicación vulnerable. |
| `172.28.0.30` | `auth-log-source` | Emisión de marcadores sintéticos de autenticación; no ofrece SSH ni acepta credenciales. |
| `172.28.0.40` | `siem-collector` | Recepción Syslog dentro de la red y visualización local de alertas. |

El dashboard se publicará únicamente en `127.0.0.1:5000`. Syslog `514/UDP` y `514/TCP` será accesible solo entre contenedores de la red interna. No habrá puertos de ataque publicados en el host.

## Límites y salvaguardas

- Se permiten únicamente el despliegue Docker descrito, la verificación de conectividad de la red interna y la reproducción de eventos sintéticos.
- No se ejecutarán fuerza bruta, explotación web, extracción de hashes o datos, shells inversas, escalada de privilegios ni denegación de servicio.
- No habrá salida a Internet, modo bridge hacia una LAN física, reenvío de puertos de Syslog ni acceso a redes institucionales, públicas o de terceros.
- No se usarán credenciales reales, datos personales ni secretos.
- Se detendrá el ejercicio ante colisión de subred, conectividad inesperada, exposición del dashboard fuera de loopback o cualquier indicación del profesor.
- El equipo documentará la versión del Compose, las imágenes y el resultado del despliegue; al terminar, apagará los servicios y eliminará los recursos temporales siguiendo la guía.

## Aprobación solicitada

La autorización, en caso de otorgarse, se limita al alcance y periodo que el profesor indique aquí. Cualquier cambio de topología, servicio o actividad requiere nueva aprobación.

| Rol | Nombre | Firma / aprobación | Fecha |
|---|---|---|---|
| Profesor(a) de Computer Security | | | |
| Responsable del equipo | Cleto Garduño Alexandra Paulette | | |
| Integrante | Cárdenas Gómez Christopher | | |
| Integrante | Lanza Rodríguez Irving | | |
| Integrante | Ramirez Gomez Arturo | | |

**Periodo autorizado:**  
**Observaciones / restricciones adicionales del profesor:**  
**Estado:** Solicitud pendiente hasta aprobación expresa.
