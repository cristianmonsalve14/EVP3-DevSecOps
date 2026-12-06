# OWASP ZAP

## Herramienta utilizada

OWASP ZAP (Zed Attack Proxy)

## Objetivo

Detectar vulnerabilidades de seguridad de manera automatizada durante el ciclo de vida del desarrollo.

## Vulnerabilidad Identificada

SQL Injection

## Severidad

Alta

## Evidencia

La aplicación construía consultas SQL mediante concatenación directa de datos entregados por el usuario.

## Riesgo

Un atacante puede manipular consultas SQL y acceder a información sensible.

## Mitigación Implementada

Se reemplazó la concatenación directa por consultas parametrizadas.

## Resultado Final

La vulnerabilidad de SQL Injection fue mitigada mediante el uso de consultas seguras.
