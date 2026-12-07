# OWASP ZAP

## Herramienta utilizada

OWASP ZAP Baseline ejecutado en contenedor Docker.

## Integración en Jenkins

El pipeline despliega temporalmente la aplicación segura en el puerto 5000 y ejecuta el contenedor oficial de ZAP:

```bash
docker run --rm --network host -v "${WORKSPACE}/evidencias:/zap/wrk" ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://localhost:5000 -r zap_report.html
```

El reporte `evidencias/zap_report.html` se archiva como artefacto de Jenkins y `evidencias/zap.yaml` conserva la configuración automatizada.

## Vulnerabilidad analizada

SQL Injection en `src/vulnerable_sql_injection.py`.

## Mitigación aplicada

- Consulta parametrizada en `src/secure_sql_injection.py` y `src/app.py`.
- Prueba automatizada para payload `"' OR '1'='1"` en `tests/test_app.py`.
- Cabeceras de seguridad y servidor Gunicorn en producción.

## Resultado final

- Controles aprobados: 67.
- Fallos nuevos: 0.
- Advertencias nuevas: 1.
- Advertencia restante: contenido marcado deliberadamente como no almacenable mediante `Cache-Control: no-store`.

El reporte completo se conserva en `evidencias/zap_report.html` y el resumen en `evidencias/04_zap.txt`.
