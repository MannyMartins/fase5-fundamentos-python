# Fase 5 - Evaluación Final POA: Evaluación de Nivel de Compromiso de Clientes (Problema 1)

## Información académica

- **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD).
- **Curso:** Fundamentos de Programación (213022).
- **Grupo:** 213022_322.
- **Autor:** Johan Manuel Martínez Flórez.

## Descripción

Programa en Python que clasifica el nivel de compromiso de los clientes a partir de la duración de sus sesiones, en segundos, y la cantidad de clics realizados. Utiliza una lista de listas, funciones, condicionales, un ciclo y un diccionario para generar un informe por cliente y un resumen general.

## Reglas de clasificación

| Nivel | Condición |
| --- | --- |
| Alto | Duración mayor a 180 segundos **y** más de 8 clics. |
| Bajo | Duración menor a 60 segundos **o** menos de 3 clics. |
| Medio | Cualquier otra combinación. |

Las comparaciones son estrictas: 180 segundos o 8 clics no cumplen por sí solos la condición de compromiso alto; 60 segundos o 3 clics no cumplen por sí solos la condición de compromiso bajo.

## Requisitos

Python 3.6 o superior. No requiere dependencias externas.

## Ejecución

Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
python problema1_compromiso_clientes.py
```

## Resultados esperados

Los seis registros incluidos producen las siguientes clasificaciones:

| Cliente | Duración (s) | Clics | Compromiso |
| --- | --- | --- | --- |
| CLI-001 | 240 | 12 | Alto |
| CLI-002 | 45 | 5 | Bajo |
| CLI-003 | 150 | 6 | Medio |
| CLI-004 | 210 | 2 | Bajo |
| CLI-005 | 195 | 10 | Alto |
| CLI-006 | 120 | 4 | Medio |

El resumen muestra **2 sesiones de compromiso alto, 2 de compromiso medio y 2 de compromiso bajo**.

## Archivos

- `problema1_compromiso_clientes.py`: solución del problema e informe en consola.
- `README.md`: documentación e instrucciones de ejecución.
- `.gitignore`: exclusiones básicas de archivos generados por Python.

Proyecto desarrollado para la Fase 5 - Evaluación Final POA del curso Fundamentos de Programación.
