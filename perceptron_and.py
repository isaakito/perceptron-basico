"""
Perceptron basico entrenado para la compuerta logica AND.

Implementacion desde cero, sin librerias, para practicar los fundamentos de
Machine Learning: pesos, sesgo, funcion de activacion y regla de aprendizaje
del perceptron.

Uso:
    python perceptron_and.py
"""


def activar(z: float) -> int:
    """Funcion de activacion escalon: devuelve 1 si z >= 0, si no 0."""
    return 1 if z >= 0 else 0


def entrenar_perceptron(entradas, salidas_reales, max_epocas=100):
    """Entrena un perceptron y devuelve los pesos (w1, w2, b) finales."""
    w1 = w2 = b = 0.0
    epoca = 0

    while epoca < max_epocas:
        epoca += 1
        hubo_error = False
        print(f"Epoca {epoca}")

        for (x1, x2), y in zip(entradas, salidas_reales):
            z = w1 * x1 + w2 * x2 + b
            y_prediccion = activar(z)
            error = y - y_prediccion

            if error != 0:
                hubo_error = True
                w1 += error * x1
                w2 += error * x2
                b += error
                print(f"  Error={error} -> actualizando: w1={w1}, w2={w2}, b={b}")

        if not hubo_error:
            break

    return w1, w2, b


def main():
    entradas = [(0, 0), (0, 1), (1, 0), (1, 1)]
    salidas_reales = [0, 0, 0, 1]  # tabla de verdad de la compuerta AND

    w1, w2, b = entrenar_perceptron(entradas, salidas_reales)

    print("\nRESULTADOS FINALES")
    print(f"Pesos entrenados: w1={w1}, w2={w2}, b={b}")

    print("\nPredicciones:")
    for x1, x2 in entradas:
        z = w1 * x1 + w2 * x2 + b
        print(f"  {x1} AND {x2} = {activar(z)}")


if __name__ == "__main__":
    main()
