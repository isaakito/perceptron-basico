<h1 align="center">Perceptrón básico — Compuerta lógica AND</h1>

<p align="center">
  Implementación desde cero de un <b>perceptrón</b>, el modelo más simple de red neuronal,<br>
  entrenado para aprender la compuerta lógica AND. Sin librerías externas: solo Python puro.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-000000?style=for-the-badge&logo=python&logoColor=3776AB" alt="Python" />
  <img src="https://img.shields.io/badge/Sin%20dependencias-000000?style=for-the-badge" alt="Sin dependencias" />
  <img src="https://img.shields.io/badge/Machine%20Learning-000000?style=for-the-badge&logo=scikitlearn&logoColor=F7931E" alt="Machine Learning" />
  <img src="https://img.shields.io/badge/Compuerta%20AND-000000?style=for-the-badge" alt="Compuerta AND" />
</p>

<p align="center">
  <a href="https://github.com/isaakito/perceptron-basico"><img src="https://img.shields.io/badge/Repositorio-000000?style=for-the-badge&logo=github&logoColor=white" alt="Repositorio" /></a>
  <a href="https://github.com/isaakito"><img src="https://img.shields.io/badge/Perfil-000000?style=for-the-badge&logo=github&logoColor=9ECE6A" alt="Perfil" /></a>
</p>

---

<p align="center">
  El objetivo es demostrar el funcionamiento interno del aprendizaje automático: pesos, sesgo,
  función de activación escalón y la regla de aprendizaje del perceptrón.
</p>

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

---

<p align="center">
  <b>Isaac Aparicio Bravo</b><br>
  <sub>Estudiante de Ingeniería en Ciencias de la Computación</sub>
</p>

<p align="center">
  <a href="https://github.com/isaakito"><img src="https://img.shields.io/badge/GitHub-000000?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://github.com/isaakito?tab=repositories"><img src="https://img.shields.io/badge/Repositorios-000000?style=for-the-badge&logo=github&logoColor=58A6FF" alt="Repositorios" /></a>
  <a href="https://github.com/isaakito/isaakito"><img src="https://img.shields.io/badge/Perfil-000000?style=for-the-badge&logo=github&logoColor=9ECE6A" alt="Perfil" /></a>
</p>
