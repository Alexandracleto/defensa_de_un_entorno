# 01 — Entorno de laboratorio

Documentar un laboratorio reproducible, aislado y limitado a los activos de la autorización vigente.

- [`despliegue.md`](despliegue.md): requisitos, pasos, validación, restauración y cierre.
- [`diagramas/`](diagramas/README.md): topología y flujos aprobados.
- [`infraestructura/`](infraestructura/README.md): IaC y configuraciones revisadas. No versionar secretos, imágenes de VM ni datos de estado.

No conectar el laboratorio a redes compartidas o públicas para realizar pruebas. Confirmar con el responsable del curso toda configuración de red antes de desplegar.
