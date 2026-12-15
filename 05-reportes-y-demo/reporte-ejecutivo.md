# Reporte ejecutivo — Resultado de la simulación defensiva

**ESCOM - IPN · Computer Security · Grupo 6CV1 · Semestre 27/1**  
**Proyecto:** Evaluación y defensa de un entorno de laboratorio autorizado  
**Fecha:** 14 dic 2026 · **Audiencia:** profesor y equipo

## Resumen ejecutivo

Se preparó un laboratorio Docker aislado y un SIEM académico para ilustrar el ciclo **evento de prueba → alerta → respuesta documentada**. Las seis pruebas unitarias del colector pasaron; las cuatro reglas generaron alertas con sus referencias ATT&CK y playbooks. El caso base no disparó reglas en los mensajes probados.

El resultado es una simulación funcional a nivel de código. Docker no estaba disponible durante la validación, por lo que la red, ingestión Syslog end-to-end, métricas MTTD/MTTR y falsos positivos operacionales no fueron medidos. Los IDs VULN-01–VULN-04 organizan escenarios didácticos: no representan vulnerabilidades confirmadas. No se asigna CVSS a marcadores de log.

## Postura y objetivo

| Área | Resultado de prueba | Estado operativo | Meta siguiente |
|---|---|---|---|
| Reglas SIEM | 4/4 reconocidas en pruebas locales | Código probado; Docker pendiente | Validar flujo UDP/TCP y dashboard en entorno aprobado. |
| Red | Compose define `172.28.0.0/24`, `internal: true`, dashboard loopback | Configuración parseada; runtime pendiente | Verificar subred libre, puertos y egress. |
| Respuesta | PB-01 a PB-04 documentados; acción del panel simulada | Sin contención de sistemas | Ensayar tabletop y aprobar contactos/procedimientos. |
| Gobierno | Políticas propuestas y riesgos P×I estimados | Pendiente de aprobación institucional | Asignar dueños, apetito y calendario de revisión. |
| Hallazgos | Cuatro referencias de escenarios con reglas de detección | Sin hallazgo real confirmado | Evaluar activo real solo con autorización específica. |

## Riesgos prioritarios

Los valores siguientes corresponden a escenarios, no a activos inspeccionados: VULN-01 SSH 16/25 alto; VULN-02 SQLi 20/25 crítico; VULN-03 command injection 15/25 alto; VULN-04 sudo 20/25 crítico; fuga de datos 15/25 alto; movimiento lateral 15/25 alto. Los valores residuales publicados son objetivos tras controles preventivos verificados; la reducción actual no está medida.

Impactos potenciales de estas clases incluyen acceso no autorizado, exposición o alteración de información, interrupción de servicio y costos de respuesta. El impacto real depende de los activos y datos; ninguno de ellos se evaluó en esta simulación.

## Métricas

| Indicador | Resultado | Lectura |
|---|---|---|
| Pruebas unitarias | 6/6 PASS | No representa una prueba de penetración ni validación Docker. |
| Casos de detección | 4/4 PASS en proceso local | Marcadores sintéticos y firmas, no actividad real. |
| Caso base | Sin alerta en mensajes base probados | Muestra pequeña; no permite estimar una tasa general de falsos positivos. |
| MTTD | N/D end-to-end | No se midió timestamp origen a alerta en una red desplegada. |
| MTTR | N/D | No hubo incidente ni recuperación real. |
| CVSS | N/A para los cuatro casos | No se confirmaron debilidades técnicas en activos. |

## Hoja de ruta de decisión

| Plazo | Acción prioritaria | Responsable propuesto | Evidencia de cierre |
|---|---|---|---|
| Corto | Obtener aprobación, confirmar subred libre y desplegar en Linux/WSL2. | Cleto Garduño Alexandra Paulette + Lanza Rodríguez Irving | Autorización, `docker compose ps`, prueba de aislamiento y dashboard local. |
| Corto | Ensayar reenvío de perfiles sintéticos, reglas, playbooks y apagado. | Cleto + Cárdenas Gómez Christopher + Ramirez Gomez Arturo | Alertas observadas, IDs/versiones y acta de ensayo. |
| Medio | Medir MTTD por regla y MTTR del tabletop; revisar falsos positivos con logs benignos aprobados. | Equipo Azul + Respuesta a Incidentes | Timestamps UTC, muestras, denominador, mediana/P95 y revisión. |
| Medio | Aprobar políticas, apetito de riesgo, responsables y ciclo de parches. | Patrocinador + Lanza (GRC) | Aprobación formal y propietarios designados. |
| Medio | Evaluar controles Zero Trust en sistemas autorizados. | Dueños técnicos + GRC | Pruebas de enforcement, cambios revisados y riesgo residual aceptado. |

## Solicitud al patrocinador

Autorizar o rechazar el alcance del laboratorio y confirmar qué validaciones son apropiadas para la evaluación académica. La demostración actual no requiere Kali, DVWA ni pruebas ofensivas; utiliza únicamente reinicios de emisores sintéticos.

**Conclusión:** hay una implementación de detección probada en unit tests y documentación de gobierno lista para revisión. La eficacia en red y la reducción de riesgo deben quedar pendientes hasta contar con autorización, ejecución verificable y evidencia revisada.

## Documentación de respaldo

- [Reporte técnico](reporte-tecnico.md)
- [Registro de escenarios](../02-red-team/04-hallazgos/registro-hallazgos.md)
- [Matriz de riesgos](../04-gobierno-arquitectura/02-matriz-riesgos/registro-riesgos.md)
- [Matriz de trazabilidad](../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md)
