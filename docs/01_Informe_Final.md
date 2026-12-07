# Evaluación Parcial N°3

# Explotación y Mitigación de Vulnerabilidades Web

## Asignatura

OCY1102 – Ciberseguridad en Desarrollo

## Alumno

CRISTIAN ANDRES MONSALVE BUDROVICH

---

# 1. Introducción

La empresa SecureDev requiere fortalecer su proceso de desarrollo de software mediante la implementación de prácticas DevSecOps integradas en todas las etapas del ciclo de vida del desarrollo.

Durante la auditoría realizada se identificaron debilidades relacionadas con:

- Pruebas de seguridad insuficientes.
- Vulnerabilidades presentes en el código fuente.
- Gestión deficiente de dependencias.
- Falta de monitoreo continuo.
- Escasa trazabilidad de las actividades de seguridad.

Para abordar estos problemas se diseñó una solución basada en Jenkins, Docker, OWASP ZAP, Grafana y prácticas de codificación segura.

---

# 2. Vulnerabilidad Identificada

## Nombre

SQL Injection

## Archivo Analizado

vulnerable_sql_injection.py

## Descripción

La aplicación construía consultas SQL utilizando información proporcionada directamente por el usuario mediante concatenación de cadenas.

Código vulnerable:

```python
query = f"SELECT * FROM users WHERE username = '{username}'"
```

Esta práctica permite que un atacante modifique la consulta SQL original.

## Riesgo

Alto.

## Impacto

- Acceso no autorizado a información.
- Manipulación de registros.
- Divulgación de datos sensibles.
- Compromiso de la integridad de la base de datos.

---

# 3. Mitigación Aplicada

Se implementaron consultas parametrizadas para evitar la ejecución de instrucciones SQL maliciosas.

Código corregido:

```python
query = "SELECT * FROM users WHERE username = ?"

cursor.execute(query, (username,))
```

## Beneficios

- Prevención de SQL Injection.
- Validación segura de entradas.
- Cumplimiento de buenas prácticas OWASP.

---

# 4. Pipeline CI/CD Seguro

Se implementó un pipeline CI/CD utilizando Jenkins.

## Etapas

1. Build.
2. Security Review.
3. Dependency Check.
4. OWASP ZAP Scan.
5. Docker Build.
6. Deploy.

### Flujo

Desarrollador
→ Jenkins
→ Build
→ Security Review
→ Dependency Check
→ OWASP ZAP
→ Docker Build
→ Deploy

---

# 5. Integración de OWASP ZAP

## Herramienta Utilizada

OWASP ZAP (Zed Attack Proxy)

## Objetivo

Realizar análisis automatizado de seguridad sobre la aplicación.

## Vulnerabilidad Detectada

SQL Injection.

## Severidad

Alta.

## Acción Correctiva

Implementación de consultas parametrizadas.

## Resultado

La vulnerabilidad fue mitigada exitosamente.

---

# 6. Gestión de Dependencias

## Herramienta

pip-audit

## Objetivo

Identificar dependencias vulnerables.

## Procedimiento

1. Inventario de dependencias.
2. Revisión de vulnerabilidades conocidas.
3. Aplicación de actualizaciones.
4. Validación posterior.

## Beneficios

- Reducción de riesgos.
- Mejor mantenimiento.
- Mayor estabilidad del software.

---

# 7. Contenedorización con Docker

Se creó una imagen Docker para la aplicación.

## Beneficios

- Portabilidad.
- Despliegue consistente.
- Facilidad de integración en CI/CD.

---

# 8. Monitoreo con Grafana

## Objetivo

Monitorear continuamente el entorno de producción.

## Métricas Consideradas

- CPU.
- Memoria.
- Disco.
- Disponibilidad.
- Eventos de seguridad.

## Arquitectura

Aplicación
→ Prometheus
→ Grafana

## Beneficios

- Detección temprana de incidentes.
- Observabilidad.
- Respuesta rápida ante eventos de seguridad.

---

# 9. Trazabilidad

| Fecha | Actividad | Resultado |
|---------|---------|---------|
| 05/12/2026 | Revisión de código | Vulnerabilidad encontrada |
| 05/12/2026 | Mitigación | SQL Injection corregida |
| 05/12/2026 | Pipeline Jenkins | Implementado en `jenkins/Jenkinsfile` |
| 05/12/2026 | OWASP ZAP | Ejecutado; reporte HTML generado |
| 05/12/2026 | Gestión de dependencias | Dependabot y pip-audit configurados; 0 vulnerabilidades finales |
| 05/12/2026 | Grafana | Docker Compose con Prometheus y métrica `/metrics` implementado |
| 05/12/2026 | Documentación | Finalizada |

---

# 10. Resultados de Validación

- Pruebas unitarias: 2 aprobadas.
- Auditoría de dependencias: 0 vulnerabilidades conocidas después de actualizar Flask a 3.1.3.
- Construcción Docker: exitosa.
- OWASP ZAP: 67 controles aprobados y 0 fallos nuevos.
- Advertencia ZAP restante: contenido marcado deliberadamente como no almacenable mediante `Cache-Control: no-store`.

## Conclusión

La solución implementada aborda las vulnerabilidades identificadas, integra automatización de seguridad y mantiene trazabilidad y artefactos verificables. Los indicadores de la rúbrica se justifican mediante código, pipeline, reporte ZAP, auditoría de dependencias y configuración de monitoreo.

---

# 11. Conclusiones

La vulnerabilidad SQL Injection fue identificada y mitigada utilizando consultas parametrizadas.

Además, se diseñó un pipeline DevSecOps que incorpora automatización, análisis de seguridad, gestión de dependencias, monitoreo y trazabilidad.

La solución propuesta permite mejorar significativamente la seguridad del ciclo de vida del desarrollo de software y cumplir con los requerimientos establecidos por la empresa SecureDev.
