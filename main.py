"""
main.py - Práctica 3 - Árbol de Decisión
Universidad Da Vinci de Guatemala
Curso: Análisis de Algoritmos
Descripción:
    Árbol de decisión simple (1 nodo) para clasificar números como Alto o Bajo.
    - Genera numeros_1000.txt si no existe.
    - Lee los números.
    - Clasifica con umbral.
    - Imprime ejemplos, conteos y tiempo.
"""

import os
import random
import time
from pathlib import Path

# ==========================
# CONFIGURACIÓN
# ==========================
UMBRAL = 50
DATA_PATH = Path("data/numeros_1000.txt")


def generar_archivo():
    """
    Genera el archivo numeros_1000.txt con 1000 números aleatorios de 1 a 100.
    Imprime la semilla utilizada.
    """
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

    seed = random.randint(1, 999999)
    random.seed(seed)

    print(f"[INFO] Archivo no encontrado. Generando uno nuevo...")
    print(f"[INFO] Semilla utilizada: {seed}")

    with open(DATA_PATH, "w") as f:
        for _ in range(1000):
            f.write(f"{random.randint(1, 100)}\n")


def cargar_numeros():
    """
    Lee los 1000 números del archivo y retorna una lista de enteros.

    Returns:
        list: lista de números enteros.
    """
    with open(DATA_PATH, "r") as f:
        return [int(line.strip()) for line in f.readlines()]


def clasificar(numero, umbral=UMBRAL):
    """
    Clasifica un número como 'Alto' o 'Bajo' según el umbral.

    Args:
        numero (int): número a clasificar.
        umbral (int): valor límite para la clasificación.

    Returns:
        str: "Alto" o "Bajo".
    """
    return "Alto" if numero >= umbral else "Bajo"


def main():
    """Función principal del programa."""
    inicio = time.time()

    # 1. Verificar archivo
    if not DATA_PATH.exists():
        generar_archivo()

    # 2. Cargar números
    numeros = cargar_numeros()

    # 3. Clasificar
    resultados = [clasificar(n) for n in numeros]

    # 4. Conteos
    altos = resultados.count("Alto")
    bajos = resultados.count("Bajo")

    # 5. Imprimir ejemplos
    print("\n=== EJEMPLOS (10 primeros) ===")
    for n, r in list(zip(numeros, resultados))[:10]:
        print(f"{n} → {r}")

    print("\n=== CONTEOS ===")
    print(f"Altos: {altos}")
    print(f"Bajos: {bajos}")

    tiempo_total = time.time() - inicio

    print("\n=== TIEMPO TOTAL ===")
    print(f"{tiempo_total:.6f} segundos\n")


if __name__ == "__main__":
    main()
