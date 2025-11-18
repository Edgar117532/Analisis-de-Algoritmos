Universidad Da Vinci de Guatemala
Análisis de Algoritmos
Edgar Andrés Samayoa Natareno
202300903
18/11/2025

El objetivo:
Comprender los árboles el tema de árboles de desiciones. al realizar la clasificación de números enteros en dos categorías:

"Alto" si el número es mayor o igual al umbral.

"Bajo" si el número es menor.

Además, el proyecto:

Genera el archivo data/numeros_1000.txt si no existe.

Carga los 1000 números.

Los clasifica.

Imprime ejemplos, conteos y tiempo total de ejecución.

               ┌───────────────┐
               │   Número X    │
               └───────┬───────┘
                       │
              ┌────────┴────────┐
       X < UMBRAL        X ≥ UMBRAL
         → "Bajo"           → "Alto"

Donde el umbral por defecto es 50
=== EJEMPLOS (10 primeros) ===
73 → Alto
21 → Bajo
50 → Alto
44 → Bajo
...

=== CONTEOS ===
Altos: 501
Bajos: 499

=== TIEMPO TOTAL ===
0.004251 segundos
