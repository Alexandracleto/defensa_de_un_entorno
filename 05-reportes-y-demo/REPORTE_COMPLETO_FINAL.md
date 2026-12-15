<!-- COVER -->
## Computer Security · Grupo 6CV1 · Semestre 27/1

### Proyecto Integrador

# Evaluación y defensa de un entorno de laboratorio autorizado

**Autores:** Cleto Garduño Alexandra Paulette y Cárdenas Gómez Christopher

**Fecha de consolidación documental:** 15 de diciembre de 2026

**Repositorio oficial:** [https://github.com/Alexandracleto/defensa_de_un_entorno](https://github.com/Alexandracleto/defensa_de_un_entorno)

<!-- PAGEBREAK -->

## Resumen ejecutivo

El proyecto organiza un laboratorio aislado para relacionar cuatro escenarios de amenaza con telemetría, reglas SIEM, playbooks y controles de gobierno. El repositorio contiene una configuración Docker interna, emisores de eventos sintéticos, un colector Flask/Waitress, cuatro reglas de detección y documentación de respuesta, riesgos y arquitectura Zero Trust.

La evidencia verificable disponible es de pruebas unitarias locales: **6 de 6 pruebas PASS** y **4 de 4 reglas** activadas por sus perfiles de prueba. Los mensajes de baseline probados no generaron alertas. No se validaron sockets Syslog reales ni el runtime Docker. Por ello, los identificadores **VULN-01 a VULN-04** se conservan como referencias de escenario y no como vulnerabilidades confirmadas. **CVSS v3.1 no aplica** sin debilidad reproducida y activo evaluado. MTTD, MTTR y tasa operacional de falsos positivos permanecen **N/D**.

La configuración real difiere de una plataforma ofensiva vulnerable: no contiene DVWA, Kali, Apache, SSH ni un host con sudoers vulnerable. En su lugar usa emisores que envían únicamente registros marcados como simulados. Esos límites permiten demostrar la cadena de detección sin presentar eventos de prueba como explotación real.

Repositorio Git oficial del proyecto: [https://github.com/Alexandracleto/defensa_de_un_entorno](https://github.com/Alexandracleto/defensa_de_un_entorno).

### Decisiones y resultados principales

| Tema | Resultado sustentado por el repositorio |
|---|---|
| Laboratorio | Compose declara la red interna `172.28.0.0/24`, cuatro servicios de telemetría y un colector. |
| Detección | RULE-01 a RULE-04 cargadas desde `rules.json`; sus perfiles sintéticos generaron las cuatro alertas en pruebas locales. |
| Respuesta | PB-01 a PB-04 documentan acciones defensivas; el botón del dashboard solo cambia el estado de la alerta en memoria. |
| Hallazgos técnicos | No hay vulnerabilidades confirmadas ni evidencias de explotación. Los cuatro IDs son escenarios de validación. |
| Métricas | 6/6 pruebas unitarias PASS; MTTD, MTTR, falsos positivos operacionales y riesgo residual medido: N/D. |
| Gobierno | Políticas, riesgos y Zero Trust son propuestas documentadas; no se afirma certificación ni implantación institucional. |

## Fase 0 · Planeación, alcance y bitácora

El repositorio Git oficial del proyecto es [https://github.com/Alexandracleto/defensa_de_un_entorno](https://github.com/Alexandracleto/defensa_de_un_entorno).

### Alcance y autorización

El segmento definido en Compose es `172.28.0.0/24`, con gateway `172.28.0.1` y `internal: true`. La tabla describe direcciones de servicios configuradas o incluidas como valores de escenario, no activos examinados.

| Dirección | Servicio en Compose | Rol y exposición configurada |
|---|---|---|
| `172.28.0.10` | `event-simulator` | Emisor de mensajes baseline; Syslog interno hacia el colector. |
| `172.28.0.20` | `web-log-source` | Emisor de marcadores web sintéticos; no ejecuta Apache ni DVWA. |
| `172.28.0.30` | `auth-log-source` | Emisor de marcadores auth/host; no ofrece SSH ni representa un host con sudoers. |
| `172.28.0.40` | `siem-collector` | Receptor Syslog UDP/TCP 514 en la red; dashboard HTTP publicado solo en `127.0.0.1:5000`. |

La red Compose no publica puertos para los emisores y se declara interna. La carta del repositorio es una solicitud/plantilla: la autorización firmada y la comprobación de que el segmento no colisiona con otra red no se encuentran acreditadas en la evidencia revisada. No debe conectarse el laboratorio a sistemas ajenos ni ampliarse el alcance sin aprobación expresa. El diseño no requiere ataques, acceso a Internet ni pruebas de disponibilidad destructivas.

### Responsabilidades incluidas en este informe

| Autora/autor | Responsabilidad reflejada |
|---|---|
| Cleto Garduño Alexandra Paulette | Liderazgo del proyecto, arquitectura del laboratorio, equipo azul, SIEM, reglas y trazabilidad. |
| Cárdenas Gómez Christopher | Equipo rojo en calidad de escenarios de prueba, reconocimiento documentado y análisis de evidencias simuladas. |

La atribución anterior delimita exclusivamente este informe y no modifica la composición general del equipo que pueda figurar en otros documentos del repositorio.

### Cronología del proyecto

Las fechas siguientes son los hitos del cronograma consignados en el repositorio. La bitácora no acredita por sí sola que cada actividad se ejecutara en esa fecha; los resultados se describen según la evidencia técnica disponible.

| Fecha del cronograma | Hito y entregable asociado | Estado sustentable |
|---|---|---|
| 14 sep | Fase 0: registro del equipo, solicitud de autorización, creación del repositorio y propuesta. | Documentación de alcance y propuesta; no se presenta una firma de autorización como evidencia. |
| 29 sep | Fase 1: diseño del laboratorio reproducible, topología y documentación de escenarios Red Team. | Compose y emisores sintéticos presentes; despliegue Docker no verificado. |
| 3 nov | Fase 2: reglas de detección, matriz de trazabilidad y playbooks. | Colector y pruebas unitarias presentes; la fecha de ejecución no se demuestra con los resultados de test. |
| 8 dic | Fase 3: políticas, análisis de riesgos y arquitectura Zero Trust; integración de reportes. | Artefactos documentales presentes; controles preventivos no desplegados ni aprobados institucionalmente. |
| 10 dic | Exposición final: demostración de evento, detección, respuesta y gobierno. | Guion documentado; no se aporta evidencia de una ejecución de la exposición. |

Fuentes: [README del repositorio](../README.md), [bitácora](../BITACORA.md), [carta de autorización](../00-administrativo/carta-autorizacion.md) y [propuesta](../00-administrativo/propuesta.md).

## Fase 1 · Arquitectura del laboratorio y Equipo Rojo

### Infraestructura reproducible declarada

El archivo [`docker-compose.yml`](../01-entorno-lab/infraestructura/docker-compose.yml) configura `lab_net` como bridge `internal: true`, subred `172.28.0.0/24`. Los tres perfiles emisores se construyen desde `event-simulator`; el colector usa su propio contexto. La configuración endurece los contenedores con filesystem de solo lectura, eliminación de capacidades y `no-new-privileges`; el colector conserva `NET_BIND_SERVICE` para abrir 514.

```text
172.28.0.0/24 (bridge interna, gateway 172.28.0.1)
  .10 event-simulator ─────────┐
  .20 web-log-source ──────────┼── Syslog UDP/TCP 514 ──> .40 siem-collector
  .30 auth-log-source ─────────┘                            │
                                                           └── HTTP :5000
                                                               publicado en
                                                               127.0.0.1:5000
```

El diagrama es una representación del Compose, no evidencia de contenedores ejecutándose. Para revisar el procedimiento previsto, véase la [guía de despliegue](../01-entorno-lab/despliegue.md).

| Componente | Dirección | Protocolo/puerto | Función observada en el código/configuración |
|---|---:|---|---|
| `event-simulator` | `.10` | Syslog UDP 514 saliente | Emite dos mensajes baseline; puede seleccionarse un perfil sintético por variable de entorno. |
| `web-log-source` | `.20` | Syslog UDP 514 saliente | Emite marcadores web, incluido texto de firmas SQLi y shell, con `outcome=simulated`. |
| `auth-log-source` | `.30` | Syslog UDP 514 saliente | Emite cinco fallos SSH sintéticos y una línea sintética sudo por ciclo. |
| `siem-collector` | `.40` | UDP/TCP 514 interno; HTTP 5000 local | Recibe eventos, ejecuta reglas, expone dashboard/API y health check. |

No hay un contenedor Kali, una aplicación web DVWA, un servicio SSH objetivo, una base de datos vulnerable ni un sidecar Apache en el Compose vigente. El endpoint `/ingest` acepta JSON para eventos web u otros canales permitidos; esto no equivale a reenviar logs de Apache real.

### Reconocimiento, explotación y post-explotación: resultado

El [inventario de servicios](../02-red-team/01-reconocimiento/inventario-servicios.md), las [evidencias controladas](../02-red-team/02-explotacion/evidencias-controladas.md), las [evidencias post-explotación](../02-red-team/03-post-explotacion/evidencias.md) y el [registro de escenarios](../02-red-team/04-hallazgos/registro-hallazgos.md) organizan los casos didácticos. No se encontró salida verificable de `nmap`, sesión SSH, extracción SQL, reverse shell o escalada local. No se reportan resultados de escaneo o comandos ofensivos como si hubieran ocurrido.

| ID de escenario | Caso de prueba defensiva | MITRE ATT&CK de referencia | Regla | CVSS v3.1 y resultado |
|---|---|---|---|---|
| VULN-01 / SIM-01 | Cinco registros `Failed password` dentro de 60 segundos. | Credential Access · **T1110.001 Password Guessing** (subtécnica de T1110 Brute Force). | RULE-01 · High | **N/A**: no se evaluó un servicio SSH vulnerable. Umbral probado unitariamente. |
| VULN-02 / SIM-02 | Firma `UNION SELECT` dentro de un evento web sintético. | Initial Access · **T1190 Exploit Public-Facing Application**. | RULE-02 · High | **N/A**: no se evaluó aplicación, consulta ni base de datos vulnerable. Firma probada localmente. |
| VULN-03 / SIM-03 | Firma `/bin/sh` dentro de un evento web sintético. | Execution · **T1059.004 Unix Shell**. | RULE-03 · Critical | **N/A**: no se observó ejecución de comandos ni shell. Firma probada localmente. |
| VULN-04 / SIM-04 | Registro sintético `sudo` combinado con `find`. | Privilege Escalation · **T1548.003 Sudo and Sudo Caching**. | RULE-04 · High | **N/A**: no se evaluó host ni política sudoers. Firma probada localmente. |

ATT&CK representa la técnica a la que se asocia una detección; una coincidencia de texto no prueba que la técnica haya ocurrido. Las prioridades High/Critical son severidades configuradas para las alertas, no puntajes CVSS.

## Fase 2 · Equipo Azul, detección y respuesta

### SIEM e ingestión

El colector [`app.py`](../01-entorno-lab/infraestructura/siem-collector/app.py) carga patrones desde [`rules.json`](../01-entorno-lab/infraestructura/siem-collector/rules.json). Recibe Syslog por UDP/TCP 514 y eventos JSON por `POST /ingest`; ofrece `/health`, `/api/alerts` y un dashboard de actualización periódica en `/`. El servicio limita tamaño de entrada y cantidad de alertas retenidas; las alertas se mantienen en memoria y se pierden al reiniciar. El endpoint de mitigación solo registra una confirmación simulada: no bloquea IPs ni cambia la configuración de los emisores.

El simulador envía mensajes con marcadores explícitos de simulación. El colector extrae IPs indicadas en esos mensajes para construir alertas; por tanto, `.10`, `.20` y `.30` son valores de escenario y no acreditan el origen de un ataque de red. Las fuentes implementadas hablan directamente con el colector por Syslog; no hay integración verificada con Apache ni con logs de producción.

### Reglas implementadas

| Regla | Lógica efectiva en `rules.json` | Canal / severidad | Playbook |
|---|---|---|---|
| RULE-01 | Acumula fallos de autenticación por IP y genera alerta al quinto evento dentro de 60 s; suprime nuevas alertas de esa clave durante la ventana. | `auth` / High | PB-01 |
| RULE-02 | Busca firmas de `OR 1=1` o `UNION SELECT` en mensajes clasificados como web. | `web` / High | PB-02 |
| RULE-03 | Busca firmas `; nc`, `| bash` o `/bin/sh` en mensajes web. | `web` / Critical | PB-03 |
| RULE-04 | Busca `sudo` junto con `find` o comandos privilegiados definidos en la expresión de la regla. | `auth` o `host` / High | PB-04 |

Los cuatro archivos Sigma de `03-blue-team/02-reglas-deteccion/` son artefactos de portabilidad que requieren adaptar campos y agregaciones al backend receptor. El colector Python usa `rules.json`; no compila reglas Sigma directamente. Las detecciones por patrón pueden producir coincidencias en texto citado o pruebas legítimas y deben calibrarse con datos benignos representativos.

### Matriz consolidada de trazabilidad

| Escenario | ATT&CK | Fuente probada | Regla → alerta | Playbook | Estado de validación |
|---|---|---|---|---|---|
| VULN-01 / SIM-01 | T1110.001 Password Guessing | Perfil sintético `auth` / canal auth | RULE-01 → múltiples fallos SSH | PB-01 | PASS unitario; ejecución SSH real no realizada. |
| VULN-02 / SIM-02 | T1190 Exploit Public-Facing Application | Perfil sintético `web` / test client Flask | RULE-02 → firma SQLi web | PB-02 | PASS unitario y endpoint; no acredita SQLi explotada. |
| VULN-03 / SIM-03 | T1059.004 Unix Shell | Perfil sintético `web` / motor en memoria | RULE-03 → firma shell web | PB-03 | PASS unitario; no se ejecutó shell. |
| VULN-04 / SIM-04 | T1548.003 Sudo and Sudo Caching | Perfil sintético `auth` / canal host | RULE-04 → firma sudo privilegiado | PB-04 | PASS unitario; no hubo cambio de privilegios. |
| BASE-01 | No aplica | Perfil sintético baseline | Sin alerta | No aplica | PASS para los mensajes baseline incluidos en las pruebas. |

Véase la [matriz de trazabilidad detallada](../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md).

### Respuesta a incidentes

Los playbooks PB-01 a PB-04 se organizan con el ciclo de NIST SP 800-61: preparación; detección y análisis; contención, erradicación y recuperación; y actividad post-incidente. Las acciones de bloqueo, revocación de credenciales, corrección de consultas, revisión de sudoers y recuperación son procedimientos propuestos para sistemas autorizados, no acciones ejecutadas durante estas pruebas.

| Playbook | Escenario relacionado | Respuesta documentada (resumen) |
|---|---|---|
| PB-01 Fuerza bruta SSH | VULN-01 | Validar fuente y alcance, proteger la cuenta, revisar autenticaciones, retirar credenciales expuestas y endurecer acceso. |
| PB-02 SQL Injection | VULN-02 | Preservar evidencia, retirar temporalmente la ruta afectada si procede, corregir consultas con parametrización y verificar exposición de datos. |
| PB-03 Command Injection / Reverse Shell | VULN-03 | Aislar el activo autorizado, preservar registros, detener procesos no confiables, eliminar la ruta de ejecución y revisar persistencia. |
| PB-04 Escalada sudo | VULN-04 | Contener la cuenta, revisar auditoría y sudoers, retirar privilegios excesivos y validar integridad del host. |

Referencias: [plan maestro](../03-blue-team/04-respuesta-incidentes/plantilla-playbook.md) y [directorio de playbooks](../03-blue-team/04-respuesta-incidentes/).

## Fase 3 · Gobierno, riesgos y Zero Trust

### Programa de seguridad

El programa documentado propone gobernanza proporcional al laboratorio y mapeo a ISO/IEC 27001:2022 y NIST CSF 2.0. La referencia a estándares no significa certificación, auditoría de conformidad ni aprobación formal.

| Política propuesta | Control/resultado esperado | Alineación principal |
|---|---|---|
| Control de accesos y privilegios mínimos | Identidades individuales, revisión de privilegios, autenticación fuerte y permisos temporales. | ISO A.5; A.8.2 · NIST Govern, Protect |
| Gestión de vulnerabilidades y parches | Inventario, priorización, corrección, validación y excepciones aprobadas. | ISO A.5, A.8.8 · NIST Identify, Protect |
| Monitoreo y registro de eventos | Fuentes autorizadas, timestamps, acceso restringido, retención y revisión. | ISO A.8.15, A.8.20 · NIST Detect, Respond |
| Desarrollo seguro | Validación de entradas, APIs seguras, revisión de código, pruebas y control de cambios. | ISO A.8.28 · NIST Protect, Detect |

NIST CSF 2.0 se refleja en las seis funciones: **Govern, Identify, Protect, Detect, Respond y Recover**. El detalle está en el [programa de seguridad y políticas](../04-gobierno-arquitectura/01-politicas-iso-nist/README.md).

### Riesgo inherente y residual objetivo

La matriz del repositorio usa `P × I`, escalas de 1 a 5, y clasifica 1–4 bajo, 5–9 moderado, 10–16 alto y 17–25 crítico. Los valores residuales son objetivos condicionales a controles preventivos implementados y verificados; el riesgo residual operativo no está medido.

| Escenario | Inherente P×I | Residual objetivo P×I | Tratamiento | Condición principal |
|---|---:|---:|---|---|
| VULN-01: acceso SSH | 4×4 = **16 Alto** | 2×3 = **6 Moderado** | Mitigar | MFA/llaves, mínimo privilegio y detección afinada; no existe SSH en Compose. |
| VULN-02: SQLi | 4×5 = **20 Crítico** | 2×4 = **8 Moderado** | Mitigar | Consultas parametrizadas y cuenta de base de datos limitada; no hay aplicación/base de datos vulnerable desplegada. |
| VULN-03: ejecución de comandos | 3×5 = **15 Alto** | 1×4 = **4 Bajo** | Mitigar | Evitar shell, allowlists y egreso mínimo; no se observó ejecución. |
| VULN-04: privilegios sudo | 4×5 = **20 Crítico** | 2×4 = **8 Moderado** | Mitigar | Revisar sudoers y privilegios temporales; no hay host sudoers en Compose. |
| Fuga de datos | 3×5 = **15 Alto** | 1×3 = **3 Bajo** | Mitigar | Minimización, sanitización, clasificación y revisión de contenido; no se verificó un conjunto de datos real. |
| Movimiento lateral | 3×5 = **15 Alto** | 1×4 = **4 Bajo** | Mitigar | Microsegmentación y telemetría; despliegue y rutas Docker no se verificaron. |

La suma de puntuaciones pasa de 101 a 33 en los **objetivos** de la matriz, equivalente a una reducción objetivo estimada de **67.3%** sobre esa suma semicuantitativa. No representa reducción observada ni sustituye la evaluación de cada riesgo; la reducción operativa actual es **N/D**. Consulte el [registro de riesgos](../04-gobierno-arquitectura/02-matriz-riesgos/registro-riesgos.md).

### Arquitectura Zero Trust propuesta

La arquitectura de referencia sigue NIST SP 800-207:

- **Policy Engine (PE):** decide si permitir acceso con base en identidad, estado del dispositivo, contexto y política.
- **Policy Administrator (PA):** traduce la decisión del PE en instrucciones de sesión para los puntos de aplicación.
- **Policy Enforcement Point (PEP):** aplica permitir, denegar, terminar o limitar el flujo en el recurso.

El diseño objetivo añade microsegmentación por flujo, MFA y llaves SSH, eliminación de contraseñas débiles y `sudo NOPASSWD` innecesario, WAF/proxy para aplicaciones, identidades de servicio de mínimo privilegio y telemetría continua al SIEM. Ninguno de estos componentes Zero Trust se declara desplegado en el Compose vigente. Consulte el [diseño Zero Trust y catálogo de controles](../04-gobierno-arquitectura/03-arquitectura-zero-trust/README.md).

## Tablero consolidado de métricas y KPIs

| KPI | Resultado | Base y lectura correcta |
|---|---:|---|
| Pruebas unitarias | **6/6 PASS (100%)** | Suite del colector ejecutada localmente; no es prueba de red Docker. |
| Reglas que alertaron en los perfiles sintéticos | **4/4 (100%)** | Cobertura de los cuatro casos definidos en la suite; no es cobertura general de ATT&CK. |
| Vulnerabilidades confirmadas | **0** | No se ejecutó una evaluación de activos vulnerables. |
| Severidad CVSS v3.1 confirmada | Crítica 0 · Alta 0 · Media 0 | CVSS N/A para los cuatro escenarios sin vulnerabilidad reproducida. |
| Prioridad de alertas configurada | Critical 1 · High 3 · Medium 0 | Severidad interna de RULE-01 a RULE-04; no equivale a CVSS. |
| Eventos baseline del test sin alerta | **0 alertas** en mensajes baseline probados | Muestra unitaria pequeña; no permite estimar tasa operacional de falsos positivos. |
| MTTD end-to-end | **N/D** | Faltan timestamps sincronizados de evento y alerta desde un despliegue integrado. |
| MTTR | **N/D** | No se gestionó un incidente ni se recuperó un activo; la acción del panel es simulada. |
| Tasa de falsos positivos operacional | **N/D** | No se usó una muestra representativa de logs benignos. |
| Reducción de riesgo | **67.3% objetivo estimado; N/D observada** | Comparación de sumas P×I de la matriz; residual operativo sujeto a implementar y probar controles. |

```text
Estado de evidencia
Pruebas unitarias       [##########] 6/6
Reglas en casos sint.   [##########] 4/4
Runtime Docker          [..........] No verificado
MTTD / MTTR             [..........] N/D
Riesgo residual medido  [..........] N/D
```

### Conclusión ejecutiva y próximos pasos

El entregable constituye una demostración defensiva a nivel de código: cuatro patrones de detección se conectan con cuatro referencias ATT&CK y playbooks, y pasan las pruebas unitarias disponibles. Para avanzar a una validación de laboratorio se requiere autorización formal, confirmación de que la subred está libre, ejecución controlada del Compose, verificación de aislamiento/egreso y captura de evidencia fechada. Después deberán medirse latencias, falsos positivos con datos benignos aprobados y eficacia de controles preventivos antes de declarar riesgo residual.

No se deben presentar los escenarios VULN-01–VULN-04 como hallazgos de una aplicación real, ni los valores objetivo como reducción alcanzada. El estado actual no acredita escaneo, explotación, contención, certificación ISO/NIST o despliegue Zero Trust.

### Firmas

| Autora/autor | Firma |
|---|---|
| Cleto Garduño Alexandra Paulette | ____________________________________ |
| Cárdenas Gómez Christopher | ____________________________________ |

### Referencias del repositorio

- [Configuración Docker Compose](../01-entorno-lab/infraestructura/docker-compose.yml)
- [Emisor de eventos sintéticos](../01-entorno-lab/infraestructura/event-simulator/simulator.py)
- [Colector SIEM](../01-entorno-lab/infraestructura/siem-collector/app.py) y [reglas cargables](../01-entorno-lab/infraestructura/siem-collector/rules.json)
- [Pruebas unitarias](../01-entorno-lab/infraestructura/siem-collector/test_app.py)
- [Registro de escenarios](../02-red-team/04-hallazgos/registro-hallazgos.md), [matriz de trazabilidad](../03-blue-team/03-validacion-y-trazabilidad/matriz-trazabilidad.md) y [playbooks](../03-blue-team/04-respuesta-incidentes/)
- [Programa de seguridad](../04-gobierno-arquitectura/01-politicas-iso-nist/README.md), [riesgos](../04-gobierno-arquitectura/02-matriz-riesgos/registro-riesgos.md) y [Zero Trust](../04-gobierno-arquitectura/03-arquitectura-zero-trust/README.md)
