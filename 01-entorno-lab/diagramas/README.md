# Arquitectura de red del laboratorio

Diagrama de referencia de la topología Docker defensiva. Las fuentes generan únicamente eventos sintéticos; no son máquinas objetivo ni ejecutan pruebas de intrusión. El año/fecha de aprobación debe añadirse después de la revisión docente.

```mermaid
flowchart LR
    HOST["Anfitrión Linux / WSL2"]
    BROWSER["Navegador local<br/>127.0.0.1"]
    subgraph NET["Docker bridge interna: lab_net — 172.28.0.0/24<br/>internal: true — sin salida externa"]
        SIM["event-simulator<br/>172.28.0.10<br/>emite casos sintéticos"]
        WEB["web-log-source<br/>172.28.0.20<br/>eventos web de prueba"]
        AUTH["auth-log-source<br/>172.28.0.30<br/>eventos de autenticación de prueba"]
        SIEM["siem-collector<br/>172.28.0.40<br/>Syslog UDP/TCP :514<br/>motor de reglas + dashboard :5000"]
        SIM -->|"Syslog UDP :514"| SIEM
        WEB -->|"Syslog UDP :514"| SIEM
        AUTH -->|"Syslog UDP :514"| SIEM
    end
    HOST -->|"127.0.0.1:5000 → contenedor :5000"| SIEM
    BROWSER -->|"HTTP :5000 (solo loopback)"| HOST
```

## Flujos y límites

- **Telemetría:** los emisores transmiten registros de demostración al colector por UDP/514 dentro de `lab_net`; TCP/514 también está habilitado para pruebas de transporte interno.
- **Visualización:** el anfitrión accede al dashboard por `127.0.0.1:5000`; el puerto no se publica en interfaces externas.
- **Aislamiento:** `internal: true`; no hay rutas de salida a Internet ni puertos de Syslog publicados en el anfitrión.
- **Direcciones reservadas:** `.10`, `.20`, `.30` y `.40` dentro de `172.28.0.0/24`.
- **Flujo de ataque:** no se ejecutan ataques. La demo presenta exclusivamente eventos rotulados como sintéticos y alertas generadas por reglas locales.
