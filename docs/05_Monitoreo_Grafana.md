# Monitorización con Grafana

## Objetivo

Supervisar continuamente el entorno de producción.

## Métricas monitoreadas

- CPU
- Memoria
- Uso de disco
- Disponibilidad del servicio
- Eventos de seguridad

## Arquitectura

Aplicación → Prometheus → Grafana

## Beneficios

- Detección temprana de incidentes.
- Visibilidad operacional.
- Respuesta rápida ante amenazas.

## Resultado

La monitorización permite identificar comportamientos anómalos y apoyar la respuesta ante incidentes de seguridad.

## Implementación efectiva

El entorno incluye los siguientes servicios mediante Docker Compose:

- Aplicación SecureDev.
- Prometheus para recolección de métricas.
- Grafana para visualización.

Comando de despliegue:

```bash
docker compose up -d
```

Servicios:

- Aplicación: `http://localhost:5000`
- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000`

Credenciales iniciales de Grafana:

- Usuario: `admin`
- Contraseña: `admin`

## Métricas

La aplicación expone `/metrics` con la métrica `securedev_app_up`, que permite comprobar disponibilidad. Prometheus consulta el servicio mediante `app:5000`.

## Incidentes y respuesta

Durante la validación inicial no se detectaron incidentes críticos. Ante una caída se deben registrar la hora, revisar logs y métricas, reiniciar el servicio y documentar la acción correctiva.

## Evidencias

- Capturas de instalación y dashboard en `evidencias/capturas/`.
- Configuración de Prometheus en `monitoring/prometheus.yml`.
