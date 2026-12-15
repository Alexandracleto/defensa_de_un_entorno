# Plan Maestro de Respuesta a Incidentes

**Referencia:** ciclo de respuesta a incidentes NIST SP 800-61 Rev. 2  
**Ámbito:** laboratorio defensivo autorizado; adaptar y aprobar antes de aplicarlo a sistemas reales.  
**Responsable del plan:** Ramirez Gomez Arturo (Respuesta a Incidentes)  
**Coordinación:** Cleto Garduño Alexandra Paulette (Líder de Proyecto)

> Los cuatro escenarios VULN-01 a VULN-04 son referencias no confirmadas. La infraestructura vigente solo emite registros sintéticos. Ningún comando de este plan autoriza pruebas ofensivas, cambios de firewall o intervención de sistemas fuera del alcance firmado.

## 1. Preparación

1. Mantener autorización, contactos, activos, ventana, exclusiones y criterios de suspensión vigentes.
2. Conservar diagrama, inventario, versiones, configuración y copias de recuperación aprobadas.
3. Confirmar que el dashboard está limitado a `127.0.0.1:5000`, Syslog no está publicado en el host y la red Docker sigue siendo interna.
4. Asignar responsable de incidente, suplente, revisor de evidencias y aprobador de contención.
5. Ensayar los playbooks como ejercicio de mesa o con eventos sintéticos; no provocar incidentes reales.
6. Usar cuentas individuales y canales aprobados para comunicaciones y almacenamiento de evidencias.

## 2. Detección y análisis

1. Registrar ID, hora UTC de recepción, alerta, regla y fuente.
2. Validar formato, canal, IP afirmada por el evento y activo destino; tratar campos de logs como datos no confiables.
3. Determinar si el evento está marcado `SINTÉTICO`. Una coincidencia de regla no prueba ejecución ni compromiso.
4. Correlacionar solo fuentes autorizadas, minimizar datos y redactar secretos, cookies y datos personales.
5. Asignar severidad conforme al impacto y al contexto; ATT&CK orienta la clasificación, no confirma la técnica.
6. Escalar al responsable del activo y al profesor/autoridad correspondiente si hay impacto, salida de alcance o posible exposición.
7. Registrar la decisión, incertidumbre, hipótesis descartadas y criterio de suspensión.

## 3. Contención, erradicación y recuperación

1. En la demo vigente, la acción disponible solo marca la alerta como `mitigación simulada`; no ejecuta bloqueos.
2. Para un incidente real, solicitar aprobación del dueño del servicio y del responsable designado antes de aislar, bloquear, deshabilitar cuentas o interrumpir servicio.
3. Contener de forma proporcional y reversible usando mecanismos administrados existentes. Preservar evidencia antes de cambios cuando sea seguro.
4. Erradicar la causa raíz (parche, configuración segura, credenciales comprometidas, reglas de acceso), no solo el indicador.
5. Recuperar desde una fuente conocida, validar integridad, monitorear recurrencia y confirmar el servicio con su propietario.
6. Registrar comandos autorizados, operador, hora, salida, ticket y plan de reversión. No ejecutar comandos de remediación en esta topología sintética: no hay SSH, DVWA, Apache ni hosts comprometidos.

## 4. Post-incidente

1. Confirmar cierre, alcance final, servicios recuperados y aceptación del dueño.
2. Completar cronología, evidencias sanitizadas, impacto, decisiones, MTTD/tiempo de respuesta y limitaciones.
3. Revisar falsos positivos con muestras benignas y aprobación del dueño de la regla; versionar cualquier ajuste.
4. Identificar acciones correctivas con responsable, fecha objetivo y criterio de verificación.
5. Actualizar riesgos, matriz de trazabilidad y este plan; realizar revisión posterior y registrar lecciones.
6. Eliminar copias temporales según política de retención y confirmar su eliminación.

## Criterios de suspensión y escalamiento

Suspender de inmediato si hay conectividad fuera de `lab_net`, conflicto de subred, exposición de datos, impacto no previsto, pérdida de evidencia o instrucción del profesor. No reanudar hasta una nueva aprobación. Contactos, ventana y ruta de escalamiento deben completarse en la autorización antes de cualquier intervención.

## Registro mínimo del incidente

| Campo | Registro |
|---|---|
| ID / severidad / estado | |
| Hora de evento / detección / escalamiento (UTC) | |
| Activo y alcance autorizado | |
| Regla / alerta / evento sintético o real | |
| Responsable / aprobadores | |
| Decisiones y acciones autorizadas | |
| Evidencia sanitizada / ubicación controlada | |
| Recuperación y confirmación del dueño | |
| Lecciones / tareas / fecha de revisión | |
