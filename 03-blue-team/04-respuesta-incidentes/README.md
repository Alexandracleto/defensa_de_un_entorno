# Respuesta a incidentes

Plan Maestro basado en el ciclo de NIST SP 800-61 Rev. 2: preparación; detección y análisis; contención, erradicación y recuperación; actividades post-incidente.

- [`plantilla-playbook.md`](plantilla-playbook.md): plan maestro, criterios de suspensión y formato de registro.
- [`PB-01-fuerza-bruta-ssh.md`](PB-01-fuerza-bruta-ssh.md): respuesta defensiva a una alerta de fallos repetidos.
- [`PB-02-indicador-sqli-web.md`](PB-02-indicador-sqli-web.md): triage y mitigación de un indicador web SQLi.
- [`PB-03-indicador-command-injection.md`](PB-03-indicador-command-injection.md): respuesta a indicador de comando/shell; no ejecuta ni demuestra una reverse shell.
- [`PB-04-sudo-privesc.md`](PB-04-sudo-privesc.md): revisión y corrección de permisos sudo de riesgo.

Los IDs VULN son referencias no confirmadas; la topología actual usa únicamente fuentes de logs sintéticas. Estos playbooks son guías para ejercicios de mesa. Los cambios reales requieren aprobación del propietario y del responsable de incidentes. La acción de mitigación del dashboard es solo un cambio de estado en memoria.
