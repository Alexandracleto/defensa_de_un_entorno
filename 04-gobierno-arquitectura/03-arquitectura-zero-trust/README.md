# Arquitectura de referencia Zero Trust

**Marco:** NIST SP 800-207, *Zero Trust Architecture*.  
**Propósito:** proteger recursos mediante verificación explícita, mínimo privilegio y evaluación continua, sin asumir confianza implícita por ubicación de red.

## Estado y alcance

El lado “inicial” del diagrama es una **hipótesis de diseño** derivada de los escenarios VULN-01–04 solicitados; no es una infraestructura observada ni desplegada. El Compose real de este repositorio solo contiene fuentes sintéticas y SIEM. El lado Zero Trust es una arquitectura objetivo: MFA, SSH keys, WAF, PAM y PEP no se han instalado ni validado en el laboratorio académico.

## Componentes NIST SP 800-207

- **Policy Engine (PE):** decide conceder, denegar o revocar acceso a un recurso con base en identidad, postura del dispositivo, sensibilidad del recurso, contexto y política.
- **Policy Administrator (PA):** ejecuta la decisión del PE; establece, termina o modifica la sesión y comunica la política a los puntos de aplicación.
- **Policy Enforcement Point (PEP):** habilita, monitorea y termina el acceso entre sujeto y recurso. Puede implementarse como gateway, proxy, agente de endpoint o control de servicio; no es un único producto.
- **Fuentes de política/contexto:** IdP/MFA, inventario/estado de dispositivo, clasificación de activos, inteligencia aprobada y logs del SIEM. El SIEM aporta contexto y señales, pero no sustituye por sí solo al PE.

## Diagrama comparativo

```mermaid
flowchart LR
  subgraph OLD["Escenario vulnerable hipotético — no desplegado"]
    U1["Usuario / red no verificada"] -->|Contraseña SSH| SSH1["Host con SSH expuesto<br/>posible contraseña débil"]
    U1 --> WEB1["Aplicación web<br/>sin WAF / validación insuficiente"]
    WEB1 --> DB1["Base de datos"]
    SSH1 --> SUDO1["Privilegios sudo excesivos<br/>hipótesis VULN-04"]
    NET1["Red plana / confianza implícita"] --- SSH1
    NET1 --- WEB1
    SSH1 -. "logs incompletos" .-> LOG1["Monitoreo limitado"]
    WEB1 -. "logs incompletos" .-> LOG1
  end

  subgraph ZT["Arquitectura objetivo Zero Trust — propuesta"]
    USER["Usuario"] --> IDP["IdP + MFA<br/>identidad fuerte"]
    DEVICE["Dispositivo gestionado<br/>postura comprobada"] --> PE
    IDP --> PE["Policy Engine (PE)<br/>decisión contextual por recurso"]
    ASSET["Inventario, clasificación<br/>y riesgo"] --> PE
    SIEM["SIEM / telemetría<br/>señales continuas"] --> PE
    PE --> PA["Policy Administrator (PA)<br/>aplica / revoca sesión"]
    PA --> PEP["Policy Enforcement Point (PEP)<br/>gateway / proxy / agente"]
    PEP --> SEG["Microsegmentación<br/>flujos mínimos permitidos"]
    SEG -->     SSH2["Host administrado<br/>SSH con llaves + MFA/bastión<br/>sin password auth / sudo NOPASSWD"]
    SEG --> WAF["WAF / reverse proxy<br/>TLS + validación"]
    WAF --> APP2["Aplicación segura<br/>consultas parametrizadas<br/>sin shell; no NOPASSWD"]
    APP2 --> DB2["Base de datos<br/>cuenta mínimo privilegio"]
    SSH2 -. "audit/auth logs" .-> SIEM
    WAF -. "access/security logs sanitizados" .-> SIEM
    APP2 -. "audit logs" .-> SIEM
    PEP -. "sesión / decisión" .-> SIEM
    REC["Recuperación aprobada<br/>backup + validación"] -.-> SSH2
    REC -.-> APP2
  end
```

## Flujos de confianza

1. Un sujeto solicita un recurso; el PEP retiene el acceso hasta obtener decisión.
2. El PE evalúa identidad/MFA, postura, contexto, riesgo y política específica de recurso.
3. El PA establece una sesión de alcance/tiempo limitados o la revoca; el PEP aplica la decisión.
4. Logs de autenticación, WAF, aplicaciones, cambios privilegiados y PEP se envían con reloj coherente, minimización y control de acceso al SIEM.
5. Las alertas escalan a revisión humana. Una alerta no bloquea automáticamente recursos en este prototipo.
6. Segmentos y listas de flujos se prueban por denegación por defecto; se mantiene un procedimiento de recuperación que no dependa de una ruta de acceso comprometida.

## Catálogo de controles técnicos y administrativos

| Escenario / riesgo relacionado | Control preventivo objetivo | Control detective / respuesta | Política / marco | Estado en el laboratorio |
|---|---|---|---|---|
| VULN-01 — SSH/auth, no confirmado | MFA, llaves individuales protegidas, bastión, sin contraseñas, mínimo privilegio y revisión de derechos. | RULE-01, alertas de auth, PB-01 y recertificación de accesos. | P-01; ISO A.8.2/A.8.15; NIST PR/DE/RS. | La regla está en código; no hay servicio SSH y no se validó runtime. |
| VULN-02 — SQLi, no confirmado | WAF/reverse proxy, validación por esquema, consultas parametrizadas y cuenta DB limitada. | RULE-02 con logs web sanitizados, revisión de alertas y PB-02. | P-02/P-04; ISO A.8.20/A.8.28; NIST PR/DE/RS. | Regla y endpoint `/ingest` definidos; no hay aplicación ni WAF. |
| VULN-03 — command injection, no confirmado | No invocar shell con datos externos; API segura, allowlist, proceso sin privilegios y egreso mínimo. | RULE-03, correlación host/web y PB-03; escalar si hay evidencia independiente. | P-03/P-04; ISO A.8.15/A.8.28; NIST PR/DE/RS. | Firma sintética implementada; no existe shell/listener objetivo. |
| VULN-04 — sudo, no confirmado | Eliminar NOPASSWD innecesario, permisos exactos, elevación temporal y revisión independiente de sudoers. | RULE-04, auditoría de cambios y PB-04. | P-01/P-03; ISO A.8.2/A.8.15; NIST PR/DE/RS. | Regla sintética; no hay host sudo. |
| Fuga de información | Clasificación, minimización, control de acceso, sanitización, cifrado/retención institucional. | Revisión de logs, alertas de acceso y playbook institucional. | P-03/P-04; NIST GV/PR/DE/RS. | Las alertas no conservan mensaje; endpoint y panel sin autenticación, solo loopback/red interna de demo. |
| Movimiento lateral | Microsegmentación, identidad por servicio, egress restrictivo y políticas por recurso. | Logs de PEP/flujo y revisión de rutas/alertas. | P-01/P-03; ISO A.8.20; NIST PR/DE. | Compose `internal: true`; despliegue y ausencia de rutas externas pendientes de comprobar. |

## Decisiones de arquitectura y riesgos

- Separar funciones y datos por zona; evitar redes planas y conectividad de salida por defecto.
- MFA y llaves son controles complementarios; las llaves deben protegerse y el acceso de emergencia gestionarse.
- Aplicar PEP cerca del recurso sensible; una VPN o firewall de perímetro no constituye por sí sola Zero Trust.
- Mantener privilegios mínimos en contenedores/servicios y no incluir secretos en imagen, logs o repositorio.
- El dashboard académico carece de autenticación y Syslog no está cifrado: es aceptable solo para la demo aislada/local, no para producción. No exponer fuera de loopback.

## Criterios de validación y fuentes

Validar inventario, decisión PE/PA, enforcement PEP, rechazo de flujos no autorizados, autenticación, calidad de logs, recuperación y alertamiento antes de declarar un control operativo. Registrar evidencias y excepciones.

- NIST SP 800-207, *Zero Trust Architecture* (2020).
- ISO/IEC 27001:2022 e ISO/IEC 27002:2022.
- NIST CSF 2.0 (2024).

## Artefactos relacionados

- [Programa de Seguridad y políticas](../01-politicas-iso-nist/README.md)
- [Matriz de riesgos](../02-matriz-riesgos/registro-riesgos.md)
- [SIEM y arquitectura de ingestión](../../03-blue-team/01-siem-despliegue/README.md)
- [Trazabilidad de escenarios y detecciones](../../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md)
