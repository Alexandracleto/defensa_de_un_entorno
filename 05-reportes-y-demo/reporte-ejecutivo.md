# Reporte ejecutivo

**ESCOM - IPN · Computer Security · Grupo 6CV1 · Semestre 27/1**  
**Proyecto:** Evaluación y defensa de un entorno de laboratorio autorizado  
**Fecha:** 14 dic 2026 · **Audiencia:** profesor y equipo · **Clasificación:** académica, sin datos reales

## Decisión ejecutiva

El equipo diseñó una demostración defensiva reproducible para enseñar la ruta **evento sintético → detección → respuesta**. El repositorio incluye reglas SIEM, cuatro reglas Sigma, playbooks y controles de gobierno/Zero Trust. Se recomienda autorizar y verificar primero el despliegue aislado en Linux/WSL2; no se recomienda usarlo para monitoreo institucional ni afirmar que se probó la eficacia operacional.

## Postura inicial frente a objetivo

Los cuatro IDs VULN-01 a VULN-04 describen escenarios hipotéticos —fallos de autenticación SSH, indicador SQLi, indicador de comando/shell y comando sudo de riesgo—, no vulnerabilidades confirmadas. La infraestructura vigente no contiene Kali, DVWA, SSH vulnerable ni sudoers vulnerable; utiliza fuentes de logs sintéticas. Por tanto, no hay una “postura inicial vulnerable” medida ni explotación documentada.

| Dimensión | Línea base verificable | Objetivo |
|---|---|---|
| Alcance | Carta de autorización preparada como solicitud; firma pendiente. | Aprobación escrita, límites y criterios de suspensión claros. |
| Laboratorio | Compose define red interna `172.28.0.0/24`; ejecución Docker no validada en este entorno. | Despliegue verificado, sin colisión ni egress, dashboard limitado a loopback. |
| Detección | Cuatro reglas de firma/correlación en código y pruebas unitarias locales. | Validación de transporte en Docker, ajuste con muestras benignas y revisión de falsos positivos. |
| Respuesta | Plan Maestro y PB-01 a PB-04 documentados; botón del SIEM es solo simulación. | Tabletop aprobado, responsables y evidencia de recuperación confirmados. |
| Gobierno | Políticas propuestas y riesgos estimados. | Aprobación, asignación de dueños, revisión periódica y aceptación formal del riesgo residual. |

## Riesgo e impacto operativo

La matriz estima riesgos inherentes para escenarios hipotéticos: VULN-01 16/25 alto; VULN-02 20/25 crítico; VULN-03 15/25 alto; VULN-04 20/25 crítico; fuga de datos 15/25 alto; movimiento lateral 15/25 alto. Son valores académicos basados en escala P×I, no hallazgos ni mediciones de activos reales. Las cifras de riesgo residual son objetivos condicionados a controles implementados y verificados; hoy no se declara reducción materializada.

Para una institución, el impacto potencial de estas clases de riesgo comprende acceso no autorizado, exposición o alteración de información, indisponibilidad, interrupción de servicios y costos de respuesta. El impacto concreto depende de los activos y datos reales, que no forman parte del laboratorio.

## Hoja de ruta

| Horizonte | Acción | Responsable propuesto | Criterio de cierre |
|---|---|---|---|
| Corto plazo — antes de demo | Conseguir autorización, validar conflicto de subred, ejecutar Compose y guardar evidencia de aislamiento/health. | Cleto + Lanza | Aprobación y verificación reproducible; sin puertos inesperados. |
| Corto plazo — antes de demo | Confirmar cada evento sintético, alerta, regla y playbook; ensayar dashboard y apagado. | Cleto + Christopher + Ramirez | Resultados observados y etiquetados como simulación. |
| Mediano plazo — si el curso lo aprueba | Revisar falsos positivos, ajustar umbrales con datos benignos y documentar MTTD/tiempos de respuesta. | Cleto + Ramirez | Muestras, periodo, mediana/P95, revisión y versión de reglas. |
| Mediano plazo — adopción organizacional | Aprobar políticas, clasificar activos, definir SLA, dueños, retención y procedimiento formal. | Patrocinador + GRC | Aprobación institucional y evidencia de controles operativos. |
| Mediano plazo — aplicación autorizada | Diseñar controles preventivos Zero Trust y revisar código/configuración; no incorporar sistemas vulnerables sin autorización aparte. | Dueños técnicos + GRC | Revisión independiente y aceptación del riesgo residual. |

## Métricas para decisión

| Indicador | Resultado disponible | Cómo reportarlo |
|---|---|---|
| Cobertura de reglas en pruebas unitarias | 4 reglas evaluadas por pruebas de aplicación; no equivale a cobertura de ataques. | Casos detectados / casos sintéticos ejecutados, por ID y versión. |
| MTTD | No medido end-to-end; Docker no estuvo disponible en el entorno de trabajo. | Hora UTC de alerta menos hora UTC de evento origen; mediana y P95 por regla. |
| MTTR | No medido; no hubo incidente real ni contención ejecutada. | Hora de recuperación confirmada menos hora de detección; especificar criterios y denominador. |
| Falsos positivos | No medidos con datos operativos. | Alertas benignas confirmadas / eventos benignos revisados. |
| Riesgo residual | Objetivo estimado, no reducción observada. | Reevaluar P×I con evidencia del control, dueño y aprobación. |

## Solicitud al patrocinador

1. Aprobar o rechazar por escrito el alcance y la ventana del laboratorio.
2. Autorizar la validación Docker aislada y el uso de eventos sintéticos.
3. Confirmar que no se requiere integrar DVWA, Kali ni activos externos para esta exposición.
4. Acordar cómo se revisarán métricas y controles antes de cualquier declaración de efectividad.

**Conclusión:** existe un diseño de demostración defensiva y artefactos de gobierno. El siguiente paso es una validación técnica autorizada; hasta entonces, hallazgos y métricas reales permanecen no confirmados/no medidos.

## Documentación de respaldo

- [Reporte técnico](reporte-tecnico.md)
- [Matriz de riesgos](../04-gobierno-arquitectura/02-matriz-riesgos/registro-riesgos.md)
- [Programa de seguridad](../04-gobierno-arquitectura/01-politicas-iso-nist/README.md)
- [Matriz de trazabilidad SIEM](../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md)
