# Gestión de Dependencias

## Herramienta utilizada

pip-audit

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

Evidencia asociada:

../capturas/dependabot_configurado.png

