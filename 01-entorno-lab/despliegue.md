# Despliegue reproducible del laboratorio defensivo

Este despliegue crea emisores de **eventos sintéticos** y un colector SIEM ligero. No incluye objetivos vulnerables, herramientas de ataque ni credenciales. Ejecutar solo después de obtener la aprobación del profesor.

## Requisitos

- Linux o WSL2 con Docker Engine y el complemento `docker compose`; el build descarga Python y Flask desde los repositorios configurados.
- Al menos 1 GB de RAM disponible.
- Confirmar que `172.28.0.0/24` no se superpone con redes Docker, VPN o redes locales usadas por el anfitrión: `docker network ls` y `docker network inspect <red>`.
- Docker necesita acceso al registro de imágenes durante la primera construcción para descargar `python:3.11-slim-bookworm`. Los contenedores del laboratorio no tendrán salida a Internet.

## Archivos

Desde la raíz del repositorio, los archivos Compose y Dockerfiles están en `01-entorno-lab/infraestructura/`.

## Despliegue

En una terminal Bash de Linux/WSL2:

```bash
cd 01-entorno-lab/infraestructura
docker compose config
docker compose up --build -d
docker compose ps
```

`docker compose config` debe completar sin error. Si la subred está ocupada, no continuar; elegir otra requiere actualizar Compose, el diagrama y la autorización.

## Verificación

Inspeccionar las cuatro direcciones asignadas:

```bash
docker network inspect lab_net --format '{{range .Containers}}{{.Name}} {{.IPv4Address}}{{println}}{{end}}'
```

El resultado esperado debe incluir:

```text
event-simulator 172.28.0.10/24
web-log-source 172.28.0.20/24
auth-log-source 172.28.0.30/24
siem-collector 172.28.0.40/24
```

Comprobar salud y dashboard desde el anfitrión:

```bash
docker compose ps
curl --fail http://127.0.0.1:5000/health
curl --fail http://127.0.0.1:5000/api/alerts
```

La página de alertas estará disponible en `http://127.0.0.1:5000`. Los emisores publican eventos sintéticos periódicamente. Revisar registros:

```bash
docker compose logs --tail=50 siem-collector
docker compose logs --tail=20 event-simulator web-log-source auth-log-source
```

Verificar límites: Compose declara una red `internal`; el único puerto publicado en el host es `127.0.0.1:5000`. No agregar `ports` para Syslog, no habilitar modo bridge a una interfaz física y no adjuntar contenedores a otras redes.

## Operación y limpieza

```bash
docker compose down
```

La aplicación mantiene alertas solo en memoria; al reiniciar, el estado se vacía. No se persisten eventos en volúmenes. Para eliminar también la red creada por Compose, `docker compose down` la retira cuando ya no está en uso.

## Diagnóstico

- **Error de subred/overlap:** detener; identificar la red conflictiva y solicitar autorización antes de cambiar el rango.
- **Dashboard inaccesible:** revisar `docker compose ps` y `docker compose logs siem-collector`; confirmar que el puerto local 5000 esté libre.
- **Sin alertas:** revisar salud de colector y emisores, y confirmar conectividad interna sin añadir interfaces externas.
- **Parada inmediata:** ejecutar `docker compose down` si se detecta conectividad inesperada, exposición fuera de loopback o actividad no contemplada.
