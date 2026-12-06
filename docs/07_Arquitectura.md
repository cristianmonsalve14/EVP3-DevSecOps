# Arquitectura DevSecOps Implementada

## Flujo General

Desarrollador
↓
Git Repository
↓
Jenkins
↓
Build
↓
Security Review
↓
Dependency Check
↓
OWASP ZAP
↓
Docker Build
↓
Deploy
↓
Prometheus
↓
Grafana

## Componentes

### Jenkins

Responsable de la integración continua y automatización del pipeline.

### OWASP ZAP

Pruebas automatizadas de seguridad.

### Docker

Empaquetado y despliegue de la aplicación.

### Gestión de Dependencias

Control y actualización segura de librerías utilizadas.

### Prometheus

Recolección de métricas.

### Grafana

Visualización y monitoreo continuo.

## Beneficios

- Automatización.
- Seguridad continua.
- Detección temprana de vulnerabilidades.
- Observabilidad.
- Trazabilidad.
