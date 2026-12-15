# Matriz de análisis y tratamiento de riesgos

**Método:** análisis cualitativo semicuantitativo (P × I), versión inicial 1.0  
**Propietario GRC:** Lanza Rodríguez Irving  
**Fecha de evaluación:** 14 dic 2026  
**Estado:** estimación académica de escenarios, no evaluación técnica independiente.

## Alcance e interpretación

La topología desplegable vigente contiene emisores sintéticos `.10`, `.20`, `.30` y colector `.40`; no contiene DVWA, SSH, sudoers vulnerables ni pruebas de explotación. En consecuencia, `VULN-01` a `VULN-04` son **escenarios hipotéticos solicitados**, no vulnerabilidades verificadas. Los riesgos de la tabla evalúan qué ocurriría si esas condiciones existieran en un activo autorizado. No describen el estado real de un servidor.

Las puntuaciones de riesgo residual son **objetivos estimados posteriores a controles**, condicionados a que se implementen y prueben. Hasta esa verificación, no se declara reducción del riesgo: el riesgo real queda **no determinado** y no debe cerrarse por la sola existencia de documentación o reglas.

## Escala

**Probabilidad (P), 1–5:** 1 rara; 2 improbable; 3 posible; 4 probable; 5 casi cierta en el horizonte de evaluación definido por el dueño.  
**Impacto (I), 1–5:** 1 insignificante; 2 menor; 3 significativo; 4 mayor; 5 crítico para confidencialidad, integridad, disponibilidad, cumplimiento o seguridad.  
**Riesgo = P × I:** 1–4 bajo; 5–9 moderado; 10–16 alto; 17–25 crítico.

Impacto puede elevarse por datos regulados, servicio esencial, privilegios o propagación. La organización debe aprobar apetito y horizonte antes de aceptar riesgos.

## Registro

| ID / referencia | Activo / amenaza / vulnerabilidad (escenario) | Riesgo inherente P×I | Control aplicado o diseñado (Fase 2 / Fase 3) | Tratamiento | Riesgo residual objetivo P×I (estimado) | Responsable / estado verificable |
|---|---|---:|---|---|---:|---|
| R-01 / VULN-01 no confirmado | Servicio SSH hipotético; automatización de intentos de autenticación ante contraseña débil o ausencia de MFA; posible acceso no autorizado y abuso de cuenta. | 4×4 = **16 Alto**. Acceso remoto amplía exposición; impacto depende del privilegio de la cuenta. | F2: RULE-01, umbral agrupado de 5 fallos/60 s; PB-01. F3: P-01, MFA/llaves SSH individuales, mínimo privilegio, revisión de cuentas y limitación de acceso por red. El laboratorio actual no tiene SSH. | Mitigar | 2×4 = **8 Moderado** si MFA/llaves, restricción y alertas se verifican. | Christopher (escenario), Cleto (detección), Lanza (aceptación). En diseño; no probado end-to-end. |
| R-02 / VULN-02 no confirmado | Aplicación web hipotética; entrada no validada y consulta SQL insegura; divulgación o alteración de información. | 4×5 = **20 Crítico**. Una aplicación expuesta puede afectar datos y operaciones. | F2: RULE-02 detecta firmas en logs y PB-02. F3: P-02/P-04, consultas parametrizadas, validación, cuenta DB de mínimo privilegio y WAF en arquitectura objetivo. No hay DVWA ni aplicación en el Compose vigente. | Mitigar | 2×5 = **10 Alto** después de corrección y pruebas independientes; requiere dueño de datos. | Christopher (escenario), Cleto (regla), Lanza (riesgo). No confirmado; controles de aplicación objetivo, no desplegados. |
| R-03 / VULN-03 no confirmado | Aplicación web hipotética; entrada alcanza una invocación de shell o proceso privilegiado; impacto en el servicio y posible movimiento posterior. | 3×5 = **15 Alto**. Probabilidad posible; impacto crítico si el proceso tiene privilegios o egreso. | F2: RULE-03 y PB-03 como detección de indicador. F3: P-04, evitar shell, APIs seguras, allowlist, cuenta no privilegiada, segmentación y egreso restrictivo. No hay shell ni servicio web vulnerable en el laboratorio. | Mitigar | 1×5 = **5 Moderado** solo tras revisar código/configuración y validar aislamiento. | Christopher (escenario), Cleto (detección), Lanza (riesgo). Solo firma sintética; no se ejecutó comando. |
| R-04 / VULN-04 no confirmado | Host Linux hipotético; regla sudo demasiado amplia o comando privilegiado innecesario; modificación del sistema o acceso administrativo. | 4×5 = **20 Crítico**. El abuso de un permiso excesivo puede comprometer el host. | F2: RULE-04 y PB-04; registro de sudo previsto. F3: P-01/P-02, eliminar NOPASSWD innecesario, autorización temporal, revisión de sudoers y auditoría. La imagen actual no incluye sudo ni host objetivo. | Mitigar | 2×4 = **8 Moderado** después de revisar permisos efectivos y probar recuperación de acceso. | Lanza (GRC), Ramirez (playbook), dueño del host pendiente. No confirmado; sin escalada real. |
| R-05 / fuga de datos | Repositorio, logs o evidencia; exposición accidental de credenciales, cookies, datos personales o información institucional. | 3×5 = **15 Alto**. El versionado puede propagar la exposición; impacto regulatorio/reputacional potencial. | F2: alertas almacenan metadatos y no el mensaje completo; `.gitignore`, endpoint limitado y sanitización documentada. F3: P-03/P-04, mínimo dato, control de acceso, revisión previa a publicación y procedimiento de incidente. | Mitigar | 1×4 = **4 Bajo** si sanitización, acceso y revisión se prueban; los secrets nunca se consideran mitigados por `.gitignore` solamente. | Ramirez (logs/reportes), Lanza (riesgo). Revisión continua pendiente. |
| R-06 / movimiento lateral | Contenedor o activo inicial hipotéticamente comprometido; red plana, permisos excesivos o credenciales reutilizadas permiten alcanzar otros segmentos. | 3×5 = **15 Alto**. El impacto crece con alcance y conectividad. | F2: Compose con `internal: true`, un único puerto dashboard en loopback y servicios separados; requiere verificar configuración en runtime. F3: Zero Trust, microsegmentación por flujo, identidad fuerte, PEP y monitoreo continuo. | Mitigar | 1×4 = **4 Bajo** tras probar denegación de flujos y ausencia de rutas externas; hoy no verificado con Docker. | Cleto (arquitectura), Lanza (GRC). Compose estático revisado; despliegue no ejecutado. |

## Plan de tratamiento y aceptación

1. Mantener los seis escenarios abiertos hasta validar controles en el entorno acordado.
2. Verificar despliegue, aislamiento, reglas, acceso al dashboard, permisos y recuperación; registrar evidencia y revisor.
3. Reevaluar P e I con el dueño de cada activo, incluir exposición real y recalcular riesgo residual.
4. Solo el dueño con autoridad puede aceptar riesgo residual, con plazo, justificación y controles compensatorios; el equipo estudiantil no acepta riesgo institucional.
5. Reabrir evaluación ante nueva exposición, cambio de arquitectura, alerta confirmada o incidente.

## Seguimiento

| ID | Métrica/evidencia requerida | Estado | Revisión |
|---|---|---|---|
| R-01–R-04 | Activo real, configuración, evidencia de prueba autorizada y controles preventivos | No disponible; escenarios hipotéticos | Después de autorización y validación técnica |
| R-05 | Revisión de secretos/datos y procedimiento de sanitización | Política documentada; verificación por registrar | Antes de cada entrega |
| R-06 | Inspección de redes/rutas y prueba de aislamiento | Compose configurado; ejecución Docker pendiente | Antes de demo |

## Referencias de control

- [Programa y políticas de seguridad](../01-politicas-iso-nist/README.md)
- [Arquitectura Zero Trust](../03-arquitectura-zero-trust/README.md)
- [Matriz de detección y trazabilidad](../../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md)
- [Reporte técnico integrador](../../05-reportes-y-demo/reporte-tecnico.md)
