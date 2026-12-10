# Perceptron basico — compuerta logica AND

Implementacion desde cero de un **perceptron**, el modelo mas simple de red neuronal, entrenado para aprender la compuerta logica AND. Sin librerias externas: solo Python puro.

El objetivo es demostrar el funcionamiento interno del aprendizaje automatico: pesos, sesgo, funcion de activacion escalon y la regla de aprendizaje del perceptron.

## Como funciona

1. Los pesos (`w1`, `w2`) y el sesgo (`b`) inician en 0.
2. Para cada ejemplo se calcula `z = w1*x1 + w2*x2 + b`.
3. La funcion de activacion devuelve `1` si `z >= 0`, si no `0`.
4. Si la prediccion falla, se ajustan los pesos con la regla:
   `w = w + (error * x)` y `b = b + error`.
5. El proceso se repite hasta que no hay errores.

## Resultado esperado

```
Pesos entrenados: w1=1, w2=1, b=-1

Predicciones:
  0 AND 0 = 0
  0 AND 1 = 0
  1 AND 0 = 0
  1 AND 1 = 1
```

## Ejecutar

```bash
python perceptron_and.py
```

## Conceptos practicados

- Perceptron y neurona artificial
- Pesos y sesgo
- Funcion de activacion escalon
- Regla de aprendizaje del perceptron
- Convergencia sobre datos linealmente separables

## Autor

**Isaac Aparicio Bravo** — Estudiante de Ingenieria en Ciencias de la Computacion.
