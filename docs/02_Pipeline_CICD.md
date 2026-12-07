# Pipeline CI/CD Seguro

## Objetivo

Implementar un pipeline CI/CD con controles de seguridad integrados.

## Etapas

### Build

Construcción de la aplicación.

### Security Review

Revisión de vulnerabilidades identificadas durante el desarrollo.

### Dependency Check

Validación de dependencias vulnerables.

### OWASP ZAP Scan

Análisis dinámico de seguridad de la aplicación.

### Docker Build

Generación de imagen Docker para despliegue.

### Deploy

Despliegue de la aplicación en entorno controlado.

## Beneficios

- Integración continua.
- Seguridad continua.
- Automatización.
- Trazabilidad.
- Reducción de vulnerabilidades.

## Implementación efectiva

El pipeline se encuentra definido en `jenkins/Jenkinsfile` e incluye:

1. Build: compilación de archivos Python.
2. Test: ejecución de pruebas automatizadas.
3. Dependency Check: generación de reporte con pip-audit.
4. Security Review: revisión de patrones inseguros.
5. Docker Build: construcción de la imagen.
6. Deploy: despliegue temporal del contenedor.
7. OWASP ZAP: escaneo dinámico contra la aplicación desplegada.

También se incluye `.github/dependabot.yml` para la gestión continua de dependencias Python.

## Artefactos

- `pip-audit-report.json`: vulnerabilidades detectadas.
- `evidencias/zap_report.html`: reporte dinámico de OWASP ZAP.
- Log de ejecución y estado SUCCESS/FAILURE de Jenkins.

### Flujo

Desarrollador → Jenkins → Build → Test → Security Review → Dependency Check → Docker Build → Deploy → OWASP ZAP
