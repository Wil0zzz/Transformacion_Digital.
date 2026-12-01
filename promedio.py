"""Ejemplo sencillo de promedio para la evaluación de Cultura Digital."""


def calcular_promedio(numeros):
    """Calcula el promedio aritmético de una lista de números.

    Args:
        numeros (list): Valores numéricos que se desean promediar.

    Returns:
        float: Promedio de los valores recibidos.

    Raises:
        ValueError: Cuando la lista está vacía.
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")

    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    notas = [8, 9, 10]
    promedio = calcular_promedio(notas)
    print(f"Promedio de {notas}: {promedio:.2f}")
