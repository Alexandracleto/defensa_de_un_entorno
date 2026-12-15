# SIEM ligero: arquitectura, despliegue y operación

## Alcance y arquitectura de ingestión

El colector de [`app.py`](../../01-entorno-lab/infraestructura/siem-collector/app.py) implementa un motor de reglas local con Flask, sin persistencia. Carga las detecciones en `rules.json` al arrancar.

| Entrada | Protocolo | Uso |
|---|---|---|
| Syslog `:514/UDP` | RFC 5424 / texto por datagrama | Eventos de autenticación y host desde la red Docker interna. |
| Syslog `:514/TCP` | Texto separado por nueva línea | Fuentes que requieren transporte TCP dentro del laboratorio. |
| `POST /ingest` en `:5000` | JSON HTTP | Adaptador para eventos de Apache u otra fuente web autorizada. Requiere `{"channel":"web","message":"...","source_ip":"...","destination":"..."}`. |
| Dashboard `/` y API `/api/alerts` | HTTP | Consulta local de alertas; Compose publica el puerto solo en `127.0.0.1:5000`. |

El motor retiene hasta 500 alertas en memoria. Para la regla SSH mantiene contadores por IP de origen durante la ventana configurada. Las otras reglas buscan firmas en eventos de canal web o host. En la alerta solo se conservan metadatos de clasificación, IP origen/destino, hora y estado; el texto completo del registro no se almacena en la lista de alertas. Para HTTP, `source_ip` y `destination` son valores declarados por la fuente de log y no una identidad verificada a nivel de red; `request.remote_addr` se usa como origen solo cuando falta un campo válido. El acceso a Syslog y a `/ingest` se limita a la red de laboratorio `internal: true`; no hay aplicación DVWA ni servidor SSH vulnerable en esta topología.

Las fuentes actuales son emisores sintéticos:

- `event-simulator` (`172.28.0.10`) genera marcadores base de prueba.
- `web-log-source` (`172.28.0.20`) emite eventos web sintéticos que modelan firmas.
- `auth-log-source` (`172.28.0.30`) emite eventos de autenticación/host sintéticos.
- `siem-collector` (`172.28.0.40`) evalúa reglas y ofrece dashboard.

No conectar registros de Apache real o DVWA de manera automática. Una futura fuente debe estar autorizada, sanitizada y enviar JSON por el adaptador interno `/ingest`; evitar capturar credenciales, cookies, parámetros sensibles o cuerpos de petición.

## Reglas

1. **RULE-01**: cinco eventos de fallo de SSH por origen dentro de 60 s.
2. **RULE-02**: firmas simples de SQLi en telemetría web; coincidencia de patrones, no validación de explotación.
3. **RULE-03**: firmas de inyección de comandos en telemetría web; coincidencia de patrones, no ejecución.
4. **RULE-04**: firmas de comandos `sudo` privilegiados en eventos host/auth; coincidencia de texto, no cambio real de privilegios.

Las reglas de motor son demostrativas y las reglas Sigma son artefactos de detección portables; no existe un compilador Sigma integrado en este prototipo. Severidades, umbral y limitaciones están en [plantilla-regla.md](../02-reglas-deteccion/plantilla-regla.md).

## Despliegue

Con Docker Compose instalado y después de revisar la autorización y la disponibilidad de `172.28.0.0/24`:

```bash
cd 01-entorno-lab/infraestructura
docker compose config
docker compose up --build -d
docker compose ps
curl --fail http://127.0.0.1:5000/health
curl --fail http://127.0.0.1:5000/api/alerts
```

Abrir `http://127.0.0.1:5000`. El perfil de fuentes sintéticas emite eventos de prueba cada 30 segundos. Confirmar las cuatro reglas por sus IDs, revisar las etiquetas `SINTÉTICO` y registrar resultados observados; los casos no representan vulnerabilidades ejecutadas.

Verificar logs y detener:

```bash
docker compose logs --tail=100 siem-collector
docker compose down
```

El botón **Mitigar (simulado)** solo cambia el estado de la alerta en memoria a `mitigación simulada`; no bloquea una IP ni modifica servicios. Las alertas se pierden al reiniciar.

## Limitaciones y controles

- Prototipo académico servido con Waitress, no SIEM de producción: sin autenticación del panel, cifrado de Syslog, persistencia, retención configurable, alta disponibilidad ni gestión de usuarios.
- El mapeo MITRE ATT&CK es contexto analítico, no prueba de ejecución de una técnica.
- Las firmas pueden producir falsos positivos y evasiones; no usar como único control.
- Mantener dashboard en loopback, Syslog no publicado en el host y red interna sin salidas externas.
- Para fuentes futuras, usar credenciales protegidas, sanitización y autorización del responsable de datos; nunca añadir secrets a Git.
