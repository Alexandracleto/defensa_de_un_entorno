# Guion de exposición final — 12 minutos

**ESCOM - IPN · Computer Security · Grupo 6CV1 · Semestre 27/1**  
**Presentación del cronograma:** 10 dic (año del calendario por confirmar)  
**Flujo:** Evento sintético → Detección SIEM → Respuesta simulada → Gobierno/Zero Trust

> **Seguridad y exactitud:** no usar Kali ni ejecutar ataques. VULN-01–04 son referencias no confirmadas; la demo solo reinicia emisores de eventos sintéticos. Ejecutar comandos únicamente después de aprobación, comprobación del rango y ensayo. Si Docker no está disponible, presentar capturas/resultados de pruebas reales previamente generados; no inventarlos.

## Preparación antes de presentar

- Tener aprobación escrita y demostrar que `172.28.0.0/24` no colisiona.
- En terminal Linux/WSL2, desde la raíz del repositorio:

  ```bash
  cd 01-entorno-lab/infraestructura
  docker compose config
  docker compose up --build -d
  docker compose ps
  curl --fail http://127.0.0.1:5000/health
  ```

- Abrir `http://127.0.0.1:5000` en el navegador y confirmar que las alertas tienen etiqueta `SINTÉTICO`.
- Mantener el dashboard ligado a loopback; no publicar Syslog ni conectar otra red.
- Tener alternativa documental y salida validada de una ejecución anterior, si disponible.

## Guion minuto a minuto

| Tiempo | Responsable | Demostración / mensaje |
|---|---|---|
| 00:00–01:00 | **Cleto Garduño Alexandra Paulette** | Presentar objetivo, equipo y límites autorizados. Aclarar que VULN-01–04 son escenarios de referencia y que no se ejecutan exploits. |
| 01:00–02:00 | **Cleto** | Mostrar arquitectura y red `lab_net` interna. Ejecutar `docker compose ps` y `curl --fail http://127.0.0.1:5000/health`. Indicar que el dashboard solo se publica en loopback. |
| 02:00–03:00 | **Cleto** | Mostrar tabla inicial del SIEM en `http://127.0.0.1:5000`; explicar reglas, metadatos y que no se guardan logs completos en alertas. |
| 03:00–04:00 | **Cárdenas Gómez Christopher** | Explicar los cuatro escenarios sintéticos y su mapeo ATT&CK de referencia. No abrir Kali ni reproducir ataques. |
| 04:00–05:00 | **Christopher** | Reproducir el caso auth reiniciando solo el emisor: `docker compose restart auth-log-source`. Explicar que vuelve a emitir líneas sintéticas de test, no intenta autenticarse. |
| 05:00–06:00 | **Christopher** | Reproducir casos web: `docker compose restart web-log-source`. Explicar que son marcadores de log y no peticiones contra DVWA. |
| 06:00–07:00 | **Cleto** | Mostrar alertas actualizadas: `curl --fail http://127.0.0.1:5000/api/alerts`. Identificar RULE-01 a RULE-04, IPs de escenario, regla y ATT&CK de referencia. |
| 07:00–08:00 | **Ramirez Gomez Arturo** | Mostrar `docker compose logs --tail=20 siem-collector`. Distinguir evaluación unitaria, correlación sintética y telemetría real. No afirmar MTTD end-to-end. |
| 08:00–09:00 | **Ramirez** | En el dashboard, presionar **Mitigar (simulado)** sobre una alerta. Confirmar cambio de estado en memoria; aclarar que no bloquea IP ni cambia el host. |
| 09:00–10:00 | **Lanza Rodríguez Irving** | Presentar matriz P×I, supuestos, objetivos residuales y estado no verificado. Mostrar decisiones Zero Trust: PE, PA, PEP, microsegmentación, MFA/llaves y mínimo privilegio como objetivo. |
| 10:00–11:00 | **Lanza** | Resumir políticas ISO/IEC 27001:2022 A.5/A.8.2/A.8.15/A.8.20/A.8.28 y NIST CSF 2.0; enfatizar que no equivale a certificación. |
| 11:00–12:00 | **Equipo** | Presentar próximos pasos, límites, responder preguntas y cerrar con `docker compose down` cuando termine la demostración. |

## Comandos seguros incluidos en la demo

Ejecutar desde `01-entorno-lab/infraestructura/`:

```bash
docker compose ps
curl --fail http://127.0.0.1:5000/health
docker compose restart auth-log-source
docker compose restart web-log-source
curl --fail http://127.0.0.1:5000/api/alerts
docker compose logs --tail=20 siem-collector
docker compose down
```

El reinicio solo repite eventos sintéticos configurados en el simulador. **No ejecutar comandos de Kali, escaneo, fuerza bruta, SQLi, shell inversa, escalada ni bloqueo de firewall.** La única acción de contención demostrada es el cambio de estado simulado del dashboard.

## Preguntas frecuentes

**¿Se confirmaron las cuatro vulnerabilidades?**  
No. Son referencias de escenarios; el entorno construido no incluye los objetivos vulnerables y no hay evidencia de explotación. Las puntuaciones CVSS no aplican sin verificación técnica.

**¿Por qué no se usa Kali o DVWA?**  
La demostración valida ingestión, reglas y respuesta con emisores inocuos. No se solicitó ni verificó una autorización específica para desplegar objetivos vulnerables o realizar pruebas ofensivas; la arquitectura actual evita esos servicios.

**¿El evento sintético prueba que ATT&CK detecta un ataque real?**  
No. Prueba que el prototipo reconoce un marcador de texto; el mapeo ATT&CK es una referencia analítica.

**¿Cuál es el MTTD/MTTR y cuántos falsos positivos hubo?**  
No están medidos end-to-end. Docker no estaba disponible durante la validación de este workspace y no se conectaron logs reales. Se reportarán solo con timestamps, muestras y resultados revisados.

**¿El botón bloquea la IP o contiene el incidente?**  
No. Solo marca una alerta como “mitigación simulada” en memoria; ninguna regla de firewall ni host se modifica.

**¿Esto es Zero Trust o cumple ISO/NIST?**  
Es una arquitectura objetivo y una propuesta de políticas mapeada a referencias. No se implementó PE/PA/PEP completo ni se realizó auditoría/certificación.

## Registro de cierre de la exposición

Después de la sesión, anotar fecha/año real, asistentes, aprobación, comandos efectivamente ejecutados, resultados observados, comentarios, incidentes y confirmación de apagado. No completar este registro con resultados estimados.

## Material de respaldo

- [Reporte ejecutivo](reporte-ejecutivo.md)
- [Reporte técnico](reporte-tecnico.md)
- [Plan Maestro de Respuesta a Incidentes](../03-blue-team/04-respuesta-incidentes/plantilla-playbook.md)
- [Arquitectura Zero Trust](../04-gobierno-arquitectura/03-arquitectura-zero-trust/README.md)
