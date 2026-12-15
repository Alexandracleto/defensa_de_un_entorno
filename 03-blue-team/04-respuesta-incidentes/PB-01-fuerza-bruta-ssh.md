# PB-01 — Alerta de fallos SSH repetidos

**Regla:** `RULE-01-ssh-bruteforce` · **ATT&CK de referencia:** T1110.001  
**Caso:** VULN-01 (escenario no confirmado) · **Responsable:** Ramirez Gomez Arturo

## Preparación

- Confirmar activo, IP, ventana y propietario autorizados; los registros sintéticos de esta demo no implican servicio SSH.
- Acordar umbral de escalamiento, contacto del propietario y aprobación necesaria para bloquear o deshabilitar una cuenta.
- Preservar registros de autenticación con acceso controlado y redactar nombres/datos innecesarios.

## Detección y análisis

1. Verificar conteo de eventos, timestamps UTC, IP origen, destino, usuarios afectados y si la alerta está marcada `SINTÉTICO`.
2. Correlacionar con autenticaciones exitosas, cambios de cuenta y mantenimiento aprobado; no asumir compromiso por una alerta aislada.
3. Para validar lectura en un host Linux autorizado, el operador puede consultar:

   ```bash
   sudo journalctl -u ssh --since "30 minutes ago"
   ```

   En distribuciones que registran en archivo, consultar el archivo de autenticación conforme a la política local. No copiar registros sin sanitizar.

## Contención y recuperación

- **Solo en sistemas administrados y con autorización:** aplicar bloqueo de origen en el firewall existente o limitar SSH a un bastión/VPN; revisar impacto antes de hacer cambios.
- Si hay cuenta comprometida confirmada, coordinar bloqueo temporal y rotación de credenciales mediante el procedimiento corporativo.
- No habilitar ni reiniciar servicios en el laboratorio actual: `auth-log-source` solo genera eventos sintéticos y no ejecuta SSH.
- Validar desde el propietario la recuperación y observar recurrencia tras la medida.

## Cierre

Cerrar cuando el origen/alcance esté explicado, el dueño confirme la medida, no haya recurrencia durante la ventana acordada y las acciones tengan evidencia sanitizada. Registrar MTTD y falsos positivos reales; no estimarlos desde la demo.
