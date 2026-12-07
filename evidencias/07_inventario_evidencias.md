# Inventario de Evidencias

| ID | Evidencia | Archivo o ubicación | Estado |
|---|---|---|---|
| 1 | Código vulnerable | `evidencias/01_codigo_vulnerable.txt`, `src/vulnerable_sql_injection.py` | Disponible |
| 2 | Código mitigado | `evidencias/02_codigo_mitigado.txt`, `src/secure_sql_injection.py`, `src/app.py` | Disponible |
| 3 | Pipeline Jenkins y Docker | `evidencias/03_pipeline.txt`, `jenkins/Jenkinsfile`, `docker/Dockerfile`, `docker-compose.yml` | Disponible |
| 4 | OWASP ZAP | `evidencias/04_zap.txt`, `evidencias/zap_report.html`, `evidencias/zap.yaml` | Disponible; ejecución real generada |
| 5 | Gestión de dependencias | `.github/dependabot.yml`, `requirements.txt`, `evidencias/05_dependencias.txt`, `evidencias/pip-audit-report.json` | Disponible; 0 vulnerabilidades conocidas |
| 6 | Monitoreo | `evidencias/06_grafana.txt`, `monitoring/prometheus.yml`, `docker-compose.yml` | Disponible |
| 7 | Trazabilidad | `docs/06_Trazabilidad.md`, `docs/01_Informe_Final.md` | Disponible |

## Evidencias visuales disponibles

- `evidencias/capturas/jenkins_success.png`
- `evidencias/capturas/docker_validacion.png`
- `evidencias/capturas/zap.png`
- `evidencias/capturas/zap2.png`
- `evidencias/capturas/dependabot_configurado.png`
- `evidencias/capturas/grafana_install.png`
- `evidencias/capturas/grafana_dashboard.png`
