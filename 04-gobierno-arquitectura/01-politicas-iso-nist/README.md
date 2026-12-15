# Programa de Seguridad de la Información

**Proyecto:** Evaluación y defensa de un entorno de laboratorio autorizado  
**Marco de referencia:** ISO/IEC 27001:2022 e ISO/IEC 27002:2022; NIST Cybersecurity Framework (CSF) 2.0  
**Responsable de gobierno:** Lanza Rodríguez Irving  
**Estado:** propuesta de política para revisión y aprobación del profesor/patrocinador. No representa certificación ni cumplimiento auditado.

## 1. Propósito y alcance

Establecer responsabilidades y requisitos mínimos para proteger la confidencialidad, integridad y disponibilidad de los activos del proyecto, así como asegurar que las actividades se mantengan dentro de la autorización vigente. Aplica al repositorio, estaciones del equipo, configuraciones Docker, emisores de eventos sintéticos, colector SIEM, evidencias y reportes.

La red de laboratorio propuesta es `172.28.0.0/24`, con la asignación documentada en el [README del proyecto](../../README.md). La aprobación formal, la comprobación de no colisión del segmento y la ejecución del despliegue no se presumen. No quedan dentro de alcance redes públicas/institucionales, datos reales, cuentas de terceros ni activos no expresamente autorizados.

## 2. Gobierno, funciones y revisión

| Función | Responsable | Autoridad / obligación |
|---|---|---|
| Patrocinio y aceptación del alcance | Profesor(a) de Computer Security | Aprobar autorización, restricciones y excepciones antes del trabajo técnico. |
| Dirección y arquitectura del laboratorio | Cleto Garduño Alexandra Paulette | Coordinar cambios, diseño Docker y controles del Equipo Azul. |
| Evaluación simulada | Cárdenas Gómez Christopher | Diseñar escenarios benignos y documentar límites; no ampliar alcance. |
| Gobierno, riesgos y cumplimiento | Lanza Rodríguez Irving | Mantener matriz de riesgos y mapeo de controles; elevar riesgos no aceptables. |
| Respuesta y registros | Ramirez Gomez Arturo | Mantener playbooks, cronología y reportes sanitizados. |

El dueño de cada activo aprueba sus cambios. El equipo revisa el programa al inicio de cada fase, después de un incidente/desviación y antes de la exposición final. Cambios de alcance requieren aprobación escrita.

## 3. Modelo de gestión y alineación

| NIST CSF 2.0 | Aplicación en el proyecto | Evidencia esperada |
|---|---|---|
| **Govern (GV)** | Roles, autorización, política, apetito de riesgo, excepciones y supervisión. | Carta autorizada, políticas revisadas, decisiones y responsables. |
| **Identify (ID)** | Inventario de activos, dependencias, datos, amenazas y riesgos. | Inventario Docker, diagrama y matriz de riesgos. |
| **Protect (PR)** | Identidad, mínimo privilegio, configuración segura, segmentación y protección de datos. | Compose revisado, control de acceso, reglas de red, revisión de código. |
| **Detect (DE)** | Telemetría minimizada, correlación, reglas, revisión y escalamiento. | `rules.json`, reglas Sigma, alertas y matriz de validación. |
| **Respond (RS)** | Análisis, comunicaciones, contención aprobada y documentación. | Plan Maestro y playbooks PB-01 a PB-04. |
| **Recover (RC)** | Restauración, validación, comunicación de recuperación y mejora. | Registro de restauración y revisión posterior. |

| Referencia ISO/IEC 27001:2022 Anexo A | Aplicación prevista |
|---|---|
| **A.5.1 — Políticas para la seguridad de la información (dominio A.5)** | Aprobar, publicar, comunicar y revisar políticas de seguridad pertinentes. |
| **A.8.2 — Derechos de acceso privilegiado** | Autorizar por rol, limitar, revisar y retirar privilegios administrativos. |
| **A.8.15 — Registro** | Definir eventos, acceso, integridad, retención y protección de logs. |
| **A.8.20 — Seguridad de redes** | Diseñar, operar y revisar controles de red y segmentación. |
| **A.8.28 — Codificación segura** | Integrar prácticas de desarrollo seguro, revisión y pruebas en el ciclo de vida. |

La selección es contextual y no sustituye una Declaración de Aplicabilidad (SoA), análisis de brecha, auditoría o evaluación de conformidad de la organización.

## 4. Políticas institucionales propuestas

### P-01 — Política de Control de Accesos y Privilegios Mínimos

**Objetivo y alcance.** Evitar accesos no autorizados a cuentas, activos, datos y funciones administrativas.

**Requisitos obligatorios**

1. Asignar identidades individuales; prohibir cuentas compartidas salvo excepción documentada y control compensatorio.
2. Conceder acceso por necesidad de negocio, rol y duración. El dueño del activo aprueba altas, cambios y bajas.
3. Exigir MFA para acceso administrativo y remoto donde la plataforma lo permita. Para SSH administrado, preferir llaves individuales protegidas y deshabilitar autenticación por contraseña solo después de comprobar un mecanismo de recuperación.
4. Separar cuentas ordinarias y administrativas; usar elevación temporal y registrar su motivo.
5. Prohibir privilegios `NOPASSWD` amplios, comodines peligrosos y permisos no vinculados a una función. Los permisos excepcionales deben limitar ejecutable/argumentos y tener fecha de expiración.
6. Revisar privilegios al menos trimestralmente y ante cambios de puesto, proyecto o salida. Revocar inmediatamente accesos innecesarios.
7. Proteger llaves y factores; no almacenarlos en Git, logs, imágenes o reportes.

**Incidentes y excepciones.** Reportar credenciales expuestas inmediatamente; revocar/rotar mediante el dueño del servicio y preservar evidencia. Toda excepción debe indicar solicitante, activo, justificación, riesgo, control compensatorio, aprobador y vencimiento.

**Responsables y evidencia.** Dueño del activo; registro de autorización, revisiones y excepciones. Mapeo: ISO A.5/A.8.2; NIST GV, ID, PR, DE.

### P-02 — Política de Gestión de Vulnerabilidades y Parches

**Objetivo y alcance.** Reducir exposición mediante inventario, evaluación priorizada, corrección y verificación.

**Requisitos obligatorios**

1. Mantener inventario con dueño, versión, criticidad, exposición y fin de soporte de cada activo.
2. Obtener avisos de seguridad de fuentes confiables; evaluar aplicabilidad y registrar evidencia y versión afectada.
3. Priorizar por severidad técnica, explotación conocida, exposición, criticidad del activo y controles existentes; CVSS es insumo, no decisión automática.
4. Definir SLA institucional aprobado para cada prioridad. Mientras no exista SLA formal, escalar los riesgos altos/críticos al dueño y patrocinador sin inventar un plazo de cumplimiento.
5. Probar cambios en ambiente controlado, respaldar, obtener aprobación y disponer de plan de reversión.
6. Confirmar versión corregida y repetir la comprobación autorizada. Registrar riesgo residual si no puede parchearse.
7. No instalar servicios vulnerables ni ejecutar exploits como método de inventario o validación sin alcance y autorización específicos.

**Excepciones.** Riesgo aceptado solo por dueño con autoridad, con justificación, controles compensatorios, fecha de vencimiento y revisión.

**Responsables y evidencia.** Dueño técnico, GRC y aprobador; inventario, ticket, cambio, versión y verificación. Mapeo: ISO A.5/A.8.20/A.8.28; NIST GV, ID, PR, DE, RS.

### P-03 — Política de Monitoreo y Registro de Eventos

**Objetivo y alcance.** Asegurar telemetría útil, protegida, proporcional y trazable.

**Requisitos obligatorios**

1. Definir para cada sistema eventos de autenticación, cambios privilegiados, administración, seguridad de red y fallos relevantes.
2. Sincronizar reloj con fuentes aprobadas y registrar timestamps en UTC cuando sea posible.
3. Restringir acceso a logs por rol; proteger integridad y transporte según riesgo y capacidad técnica.
4. Minimizar datos: no registrar contraseñas, tokens, cookies, claves privadas ni cuerpos de petición por defecto. Aplicar sanitización antes de centralizar o compartir.
5. Establecer retención y destrucción conforme a obligaciones institucionales y clasificación de información. En el SIEM académico actual las alertas son volátiles y se mantienen en memoria.
6. Documentar regla, fuente, propietario, severidad, ATT&CK de referencia, umbral, excepciones, validación, falsos positivos y fecha de revisión.
7. Una alerta exige análisis contextual; una firma textual o mapeo ATT&CK no prueba ejecución de una técnica.

**Responsables y evidencia.** Equipo Azul y dueño de fuente; configuración, regla versionada, auditoría de acceso, prueba y reporte. Mapeo: ISO A.5/A.8.15; NIST GV, ID, DE, RS.

### P-04 — Política de Desarrollo Seguro

**Objetivo y alcance.** Integrar seguridad en diseño, construcción, revisión, entrega y mantenimiento de software y automatización.

**Requisitos obligatorios**

1. Requisitos de seguridad y privacidad documentados desde diseño; validar entradas y codificar salidas según contexto.
2. Usar consultas parametrizadas/ORM; no concatenar entrada en consultas. Evitar shell y construir procesos mediante interfaces/argumentos seguros con allowlists cuando una integración sea imprescindible.
3. Aplicar autenticación/autorización del lado servidor, errores no reveladores y mínimo privilegio para cuentas de aplicación y base de datos.
4. Revisar cambios por pares; ejecutar análisis estático/dependencias y pruebas de seguridad no destructivas en CI cuando esté disponible.
5. Gestionar dependencias con versiones soportadas, fuentes confiables y proceso de actualización.
6. Mantener secretos fuera del repositorio y artefactos; rotarlos si se confirma exposición.
7. Probar controles con casos positivos/negativos autorizados; no introducir payloads operativos en documentación pública ni afirmar vulnerabilidades sin evidencia.
8. Revisar excepciones y defectos de seguridad antes de liberar; registrar dueño, corrección, validación y riesgo residual.

**Responsables y evidencia.** Líder técnico, revisores y dueño de producto; PR, análisis, pruebas y registro de defectos. Mapeo: ISO A.5/A.8.28; NIST GV, ID, PR, DE, RS, RC.

## 5. Excepciones, cumplimiento y mejora

Una excepción requiere solicitud escrita, alcance y duración, propietario del riesgo, justificación, controles compensatorios y aprobación del patrocinador. Se revisa al vencer o cambiar el riesgo. Incumplimientos o dudas de autorización se escalan; se suspende la actividad hasta aclararlos.

Indicadores mínimos: cobertura de inventario, porcentaje de accesos privilegiados revisados, tiempo de remediación por prioridad, fuentes con logs protegidos, reglas probadas, falsos positivos confirmados y acciones de respuesta cerradas. Reportar denominador y periodo; no completar métricas sin evidencia.

## Fuentes de referencia

- ISO/IEC 27001:2022, *Information security management systems — Requirements*, Anexo A.
- ISO/IEC 27002:2022, *Information security controls*.
- NIST, *Cybersecurity Framework (CSF) 2.0*, 2024.
- NIST SP 800-61 Rev. 2, respuesta a incidentes; y NIST SP 800-207, Zero Trust Architecture.

Consultar copias oficiales/licenciadas y registrar edición y fecha antes de una adopción institucional.

## Artefactos relacionados

- [Matriz de riesgos](../02-matriz-riesgos/registro-riesgos.md)
- [Arquitectura de referencia Zero Trust](../03-arquitectura-zero-trust/README.md)
- [Plan Maestro de Respuesta a Incidentes](../../03-blue-team/04-respuesta-incidentes/plantilla-playbook.md)
