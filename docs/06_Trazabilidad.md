# Trazabilidad de Actividades

| Fecha | Actividad | Evidencia | Resultado |
|---|---|---|---|
| 05/12/2026 | Revisión SQL Injection | `src/vulnerable_sql_injection.py`, `evidencias/01_codigo_vulnerable.txt` | Vulnerabilidad identificada |
| 05/12/2026 | Mitigación SQL Injection | `src/secure_sql_injection.py`, `src/app.py`, `evidencias/02_codigo_mitigado.txt` | Consulta parametrizada implementada |
| 05/12/2026 | Pruebas automatizadas | `tests/test_app.py` | 2 pruebas aprobadas |
| 05/12/2026 | Gestión de dependencias | `.github/dependabot.yml`, `requirements.txt`, `evidencias/pip-audit-report.json` | Flask actualizado a 3.1.3; 0 vulnerabilidades conocidas |
| 05/12/2026 | Pipeline Jenkins | `jenkins/Jenkinsfile` | Build, Test, Dependency Check, Security Review, Docker, Deploy y ZAP implementados |
| 05/12/2026 | Contenedorización | `docker/Dockerfile`, `docker-compose.yml` | Imagen construida correctamente |
| 05/12/2026 | OWASP ZAP | `evidencias/zap_report.html`, `evidencias/04_zap.txt` | 67 controles aprobados, 0 fallos, 1 advertencia de no almacenamiento |
| 05/12/2026 | Monitoreo | `monitoring/prometheus.yml`, `docs/05_Monitoreo_Grafana.md` | Prometheus y Grafana configurados; `/metrics` expuesta |
| 05/12/2026 | Documentación | Carpeta `docs/` e `evidencias/` | Informe y registros preparados |

## Evidencias visuales

- `evidencias/capturas/jenkins_success.png`
- `evidencias/capturas/docker_validacion.png`
- `evidencias/capturas/zap.png`
- `evidencias/capturas/zap2.png`
- `evidencias/capturas/dependabot_configurado.png`
- `evidencias/capturas/grafana_install.png`
- `evidencias/capturas/grafana_dashboard.png`

## Cierre

Los hallazgos críticos fueron corregidos y existe evidencia verificable en código, reportes automatizados y capturas del repositorio.
