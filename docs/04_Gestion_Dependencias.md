# Gestión de Dependencias

## Herramientas utilizadas

- GitHub Dependabot para revisiones automáticas y Pull Requests.
- pip-audit para análisis de vulnerabilidades conocidas en dependencias Python.

## Objetivo

Identificar dependencias vulnerables y mantener actualizado el software.

## Procedimiento

1. Analizar dependencias instaladas.
2. Detectar vulnerabilidades conocidas.
3. Actualizar componentes vulnerables.
4. Validar nuevamente el entorno.

## Beneficios

- Reducción del riesgo de explotación.
- Mejor mantenimiento del software.
- Cumplimiento de buenas prácticas DevSecOps.

## Implementación de Dependabot

Se implementó Dependabot en GitHub mediante el archivo:

.github/dependabot.yml

La configuración realiza revisiones semanales de dependencias Python, permitiendo detectar componentes vulnerables y generar Pull Requests de actualización.

Beneficios:

- Automatización de actualizaciones.
- Detección temprana de vulnerabilidades.
- Integración con flujo DevSecOps.
- Reducción de riesgo asociado a dependencias obsoletas.

## Configuración

La configuración declarativa se encuentra en `.github/dependabot.yml` y revisa semanalmente el ecosistema `pip` desde la raíz del repositorio.

## Verificación

El pipeline ejecuta:

```bash
python -m pip_audit -r requirements.txt --format json --output pip-audit-report.json
```

Los resultados se archivan como artefacto Jenkins. Cuando existan vulnerabilidades, se actualiza la versión indicada por la fuente de advisory y se vuelve a ejecutar build, pruebas y el escaneo ZAP antes de desplegar.

## Política

1. Revisar el aviso y la versión corregida.
2. Actualizar únicamente la dependencia necesaria.
3. Ejecutar pruebas automatizadas.
4. Realizar revisión de seguridad.
5. Desplegar solo si no se introduce un error crítico.

## Evidencia

La configuración de Dependabot debe aparecer habilitada en la pestaña Security > Dependabot del repositorio GitHub.

Captura de pantalla de la configuración de Dependabot:

../evidencias/capturas/dependabot_configurado.png

## Estado final

La auditoría final no encontró vulnerabilidades conocidas en las dependencias declaradas. El reporte generado se conserva en `evidencias/pip-audit-report.json`.

