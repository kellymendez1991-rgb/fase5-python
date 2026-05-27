# Evaluación Final - Fase 5: Fundamentos de Programación

**Estudiante:** Kely Jhojana Mendez Erazo  
**Programa:** Ingeniería de Sistemas  
**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)  

## Descripción del Proyecto
Este repositorio contiene la solución al **Problema 1** del banco de problemas de la Fase 5. El programa está desarrollado en Python y tiene como objetivo evaluar y clasificar el nivel de compromiso de las sesiones de los clientes utilizando matrices y funciones.

### Lógica de Negocio Implementada
El sistema clasifica las sesiones en tres niveles basados en la duración (en segundos) y la cantidad de eventos/clics:
* **Alto:** Duración > 180s y Clics > 8.
* **Bajo:** Duración < 60s o Clics < 3.
* **Medio:** Cualquier otro caso que no cumpla las condiciones anteriores.

## Tecnologías Utilizadas
* Python 3.x
* Entorno de desarrollo: Visual Studio Code

## Instrucciones de Ejecución
Para probar este programa localmente, clona el repositorio y ejecuta el archivo principal desde la terminal:

```bash
python programafase5.py
