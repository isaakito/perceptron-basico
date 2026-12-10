# Perceptrón básico — compuerta lógica AND

Implementación desde cero de un **perceptrón**, el modelo más simple de red neuronal, entrenado para aprender la compuerta lógica AND. Sin librerías externas: solo Python puro.

El objetivo es demostrar el funcionamiento interno del aprendizaje automático: pesos, sesgo, función de activación escalón y la regla de aprendizaje del perceptrón.

## Cómo funciona

1. Los pesos (`w1`, `w2`) y el sesgo (`b`) inician en 0.
2. Para cada ejemplo se calcula `z = w1*x1 + w2*x2 + b`.
3. La función de activación devuelve `1` si `z >= 0`; de lo contrario, `0`.
4. Si la predicción falla, se ajustan los pesos con la regla:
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

- Perceptrón y neurona artificial
- Pesos y sesgo
- Función de activación escalón
- Regla de aprendizaje del perceptrón
- Convergencia sobre datos linealmente separables

## Autor

**Isaac Aparicio Bravo** — Estudiante de Ingeniería en Ciencias de la Computación.
