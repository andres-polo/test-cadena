"""
Suma de números primos en una lista.
Manejo de errores para entradas no válidas y eficiente para listas grandes.
"""

import math
from typing import List


def es_primo(n: int) -> bool:
    """
    Indica si un entero es primo.
    Los números menores que 2 (0, 1, negativos) no se consideran primos.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limite = int(math.isqrt(n)) + 1
    for d in range(3, limite, 2):
        if n % d == 0:
            return False
    return True


def suma_primos(numeros: List[int]) -> int:
    """
    Devuelve la suma de todos los números primos en la lista.
    - Acepta enteros positivos; solo se consideran primos los >= 2.
    - Lista vacía devuelve 0.
    - Lanza TypeError si no se recibe una lista.
    - Lanza ValueError si algún elemento no es un entero.
    No modifica la lista original.
    """
    if not isinstance(numeros, list):
        raise TypeError("La entrada debe ser una lista de enteros")

    total = 0
    for valor in numeros:
        if not isinstance(valor, int):
            raise ValueError(f"Todos los elementos deben ser enteros; se encontró: {type(valor).__name__}")
        if es_primo(valor):
            total += valor
    return total


if __name__ == "__main__":
    print("Ingrese una lista de enteros separados por comas, ej: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10):")
    entrada = input().strip()

    if not entrada:
        print("Error: no se ingresó ninguna lista. Salida: 0")
        exit(1)

    try:
        numeros = [int(x.strip()) for x in entrada.split(",")]
    except ValueError as e:
        print(f"Error: todos los elementos deben ser enteros. Entrada no válida: {entrada}")
        exit(1)

    try:
        resultado = suma_primos(numeros)
        print(f"Entrada: {numeros}")
        print(f"Salida: {resultado}")
    except (TypeError, ValueError) as e:
        print(f"Error: {e}")
        exit(1)
