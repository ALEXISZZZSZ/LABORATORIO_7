import math


def calcular_area_cuadrado(lado: float) -> float:
    if lado < 0:
        raise ValueError("El lado no puede ser negativo.")
    return lado ** 2


def calcular_area_circulo(radio: float) -> float:
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return math.pi * (radio ** 2)


def calcular_area_triangulo(base: float, altura: float) -> float:
    if base < 0 or altura < 0:
        raise ValueError("La base y la altura deben ser valores positivos.")
    return (base * altura) / 2


if __name__ == "__main__":
    print(f"Área cuadrado: {calcular_area_cuadrado(5):.2f}")
    print(f"Área círculo: {calcular_area_circulo(3):.2f}")
    print(f"Área triángulo: {calcular_area_triangulo(4, 6):.2f}")