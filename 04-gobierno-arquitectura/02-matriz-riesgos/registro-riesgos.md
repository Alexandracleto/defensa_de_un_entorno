# Matriz final de análisis y tratamiento de riesgos

**Proyecto:** Evaluación y defensa de un entorno de laboratorio autorizado  
**Método:** análisis semicuantitativo `P × I`, escala 1–5  
**Responsable GRC:** Lanza Rodríguez Irving  
**Fecha de revisión:** 14 dic 2026  
**Base de evaluación:** escenarios académicos y arquitectura objetivo; sin inferir exposición de activos reales.

## Escala y criterios

**Probabilidad (P):** 1 rara, 2 improbable, 3 posible, 4 probable, 5 casi cierta en el horizonte de análisis.  
**Impacto (I):** 1 insignificante, 2 menor, 3 significativo, 4 mayor, 5 crítico para confidencialidad, integridad, disponibilidad, cumplimiento u operación.  
**Nivel:** 1–4 bajo; 5–9 moderado; 10–16 alto; 17–25 crítico.

El riesgo inherente puntúa cada escenario antes de los controles propuestos. El riesgo residual mostrado es el **objetivo estimado después de la implantación y verificación** de controles, no una reducción medida. Mientras no se valide un control preventivo en un activo autorizado, el riesgo residual operativo permanece **sin determinar**. Las reglas de detección por sí solas no eliminan la vulnerabilidad.

## Registro

| ID / referencia | Activo y escenario de riesgo | Inherente P×I | Controles de Fase 2 y Fase 3 | Tratamiento | Residual objetivo P×I | Estado de control |
|---|---|---:|---|---|---:|---|
| R-01 / VULN-01 | Servicio SSH hipotético; autenticaciones repetidas ante contraseña débil o falta de MFA; acceso no autorizado a una cuenta. | 4×4 = **16 Alto** | F2 RULE-01 (5 fallos/60 s), PB-01. F3 P-01: MFA/llaves individuales, sin password auth tras validar recuperación, bastión y mínimo privilegio. | Mitigar | 2×3 = **6 Moderado** | Detección PASS unitario; preventivos son objetivo. No hay SSH en el Compose vigente. |
| R-02 / VULN-02 | Aplicación web hipotética; entrada no validada alcanza consulta SQL insegura y puede afectar datos. | 4×5 = **20 Crítico** | F2 RULE-02, PB-02. F3 P-02/P-04: consultas parametrizadas, validación, cuenta DB limitada y WAF/proxy en arquitectura objetivo. | Mitigar | 2×4 = **8 Moderado** | Detección PASS unitario; no hay aplicación, base de datos ni WAF desplegados. |
| R-03 / VULN-03 | Aplicación web hipotética; entrada no confiable alcanza una invocación de shell y afecta servicio/datos. | 3×5 = **15 Alto** | F2 RULE-03, PB-03. F3 P-04: evitar shell, usar APIs seguras/allowlists, identidad de servicio sin privilegios y egreso mínimo. | Mitigar | 1×4 = **4 Bajo** | Detección PASS unitario; no se ejecutó shell ni existe objetivo web vulnerable. |
| R-04 / VULN-04 | Host Linux hipotético; privilegios sudo amplios permiten administración no autorizada. | 4×5 = **20 Crítico** | F2 RULE-04, PB-04. F3 P-01/P-02: revisar sudoers, retirar NOPASSWD innecesario, privilegios temporales y auditoría. | Mitigar | 2×4 = **8 Moderado** | Detección PASS unitario; no hay host sudoers para inspeccionar. |
| R-05 / fuga de datos | Repositorio, logs o evidencia exponen credenciales, cookies o información institucional. | 3×5 = **15 Alto** | F2 minimiza metadatos de alerta y excluye secretos por `.gitignore`; P-03/P-04: sanitización, clasificación, mínimo dato, acceso y revisión antes de publicar. | Mitigar | 1×3 = **3 Bajo** | Diseño documentado; revisión de datos reales no realizada. `.gitignore` no revoca secretos ya filtrados. |
| R-06 / movimiento lateral | Compromiso hipotético de un servicio y propagación por red plana o permisos compartidos. | 3×5 = **15 Alto** | F2 Compose `internal: true`, servicios segmentados, puerto dashboard loopback; F3 Zero Trust: microsegmentación por flujo, identidad de servicio, PEP y telemetría. | Mitigar | 1×4 = **4 Bajo** | Compose parseado estáticamente; despliegue y verificación de rutas Docker pendientes. |

## Justificación y aceptación

Las probabilidades son estimaciones académicas por escenario, no frecuencia observada. Los impactos reflejan el máximo razonable para activos con datos o privilegios críticos; el dueño del activo debe ajustarlos a su contexto. El riesgo residual objetivo supone que controles preventivos y de recuperación se implementan correctamente y pasan pruebas; detección y playbooks mejoran visibilidad/contención, pero no garantizan reducción de probabilidad.

Ningún integrante del equipo acepta riesgos institucionales en nombre de un propietario. La aceptación requiere aprobación de la autoridad competente, justificación, vencimiento, control compensatorio y revisión.

## Seguimiento y evidencia

| Riesgo | Evidencia disponible | Verificación pendiente |
|---|---|---|
| R-01 a R-04 | Pruebas unitarias de RULE-01–04; playbooks PB-01–04. | Evaluar activos reales solo con autorización; medir eficacia preventiva, cobertura y residual. |
| R-05 | Revisión documental de minimización y exclusiones de repositorio. | Escaneo/revisión de contenido real y proceso de respuesta a secretos. |
| R-06 | Configuración Compose con red interna; validación YAML. | Ejecutar en Docker autorizado y confirmar interfaces, rutas y ausencia de egress. |

Referencias: [Programa de Seguridad](../01-politicas-iso-nist/README.md), [arquitectura Zero Trust](../03-arquitectura-zero-trust/README.md), [matriz de detección](../../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md) y [reporte técnico](../../05-reportes-y-demo/reporte-tecnico.md).
