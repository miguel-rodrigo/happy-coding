# Roadmap y progreso · LeetCode

8 semanas · Python · 4 horas semanales · 27 ejercicios y 5 simulacros.

De lunes a jueves, dedica 45 minutos al problema del día. El viernes, reserva 20 minutos para rehacer un fallo y 40 para el reto aplicado. Marca ✓ al resolver sin ayuda. Anota los minutos y la ayuda recibida en el primer intento. Si necesitaste una pista, repite el ejercicio a los 2, 7 y 21 días.

**Primera sesión.** Intenta Two Sum durante 20 minutos. Prueba tu código, justifica el coste en tiempo y espacio y explica en inglés por qué funciona. Si te atascas, anota en `notes.md` qué te faltó.

Para preparar un ejercicio nuevo desde este laboratorio, pide `$preparar-leetcode` seguido del número o del enunciado. [Instrucciones locales](.agents/skills/preparar-leetcode/SKILL.md).

## 1 · Diccionarios y conjuntos

| Ejercicio                                                                                                                                               | Nivel  | ✓   | Min | Ayuda | +2  | +7  | +21 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | --- | --- | ----- | --- | --- | --- |
| [1 · Two Sum](https://leetcode.com/problems/two-sum/) · [local](problems/c01_hashmaps_sets/p0001_two_sum/problem.md)                                    | Easy   |     |     |       |     |     |     |
| [217 · Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) · [local](problems/c01_hashmaps_sets/p0217_contains_duplicate/problem.md) | Easy   |     |     |       |     |     |     |
| [242 · Valid Anagram](https://leetcode.com/problems/valid-anagram/) · [local](problems/c01_hashmaps_sets/p0242_valid_anagram/problem.md)                | Easy   |     |     |       |     |     |     |
| [49 · Group Anagrams](https://leetcode.com/problems/group-anagrams/) · [local](problems/c01_hashmaps_sets/p0049_group_anagrams/problem.md)              | Medium |     |     |       |     |     |     |

- [ ] **Viernes · Deduplicar resultados.** Implementa `dedup(ids)` conservando el orden de la primera aparición. Para `[7, 2, 7, 5, 2]` debes obtener `[7, 2, 5]`. Explica qué pierdes si devuelves directamente un conjunto.

## 2 · Dos punteros y ventana deslizante

| Ejercicio                                                                                                                           | Nivel  | ✓   | Min | Ayuda | +2  | +7  | +21 |
| ----------------------------------------------------------------------------------------------------------------------------------- | ------ | --- | --- | ----- | --- | --- | --- |
| [125 · Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)                                                           | Easy   |     |     |       |     |     |     |
| [167 · Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)                         | Medium |     |     |       |     |     |     |
| [3 · Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium |     |     |       |     |     |     |
| [209 · Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)                                         | Medium |     |     |       |     |     |     |

- [ ] **Viernes · Presupuesto de contexto.** Dada una secuencia de fragmentos con costes positivos en tokens, devuelve la mayor cantidad de fragmentos contiguos que caben en el presupuesto. Con costes `[4, 2, 3, 1]` y límite `6`, deben caber tres. Prueba también un límite inferior al coste de cualquier fragmento.

## 3 · Búsqueda binaria e intervalos

| Ejercicio                                                                            | Nivel  | ✓   | Min | Ayuda | +2  | +7  | +21 |
| ------------------------------------------------------------------------------------ | ------ | --- | --- | ----- | --- | --- | --- |
| [704 · Binary Search](https://leetcode.com/problems/binary-search/)                  | Easy   |     |     |       |     |     |     |
| [35 · Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy   |     |     |       |     |     |     |
| [56 · Merge Intervals](https://leetcode.com/problems/merge-intervals/)               | Medium |     |     |       |     |     |     |
| [875 · Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)      | Medium |     |     |       |     |     |     |

- [ ] **Viernes · Unir evidencias.** AutoRAG devuelve rangos de páginas inclusivos y desordenados. Fusiona solo los que compartan al menos una página. Con `[(8, 9), (2, 4), (4, 6), (7, 7)]` debes obtener `[(2, 6), (7, 7), (8, 9)]`. Explica el coste de ordenar.

## 4 · Heaps y selección de los k mejores

| Ejercicio                                                                                               | Nivel  | ✓   | Min | Ayuda | +2  | +7  | +21 |
| ------------------------------------------------------------------------------------------------------- | ------ | --- | --- | ----- | --- | --- | --- |
| [703 · Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy   |     |     |       |     |     |     |
| [215 · Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium |     |     |       |     |     |     |
| [347 · Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/)                 | Medium |     |     |       |     |     |     |
| [692 · Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/)                       | Medium |     |     |       |     |     |     |

- [ ] **Viernes · Ranking en streaming.** Recibe pares únicos de documento y puntuación, un documento por fila. Conserva los k mejores sin guardar todo el flujo. En empate gana el ID menor. Para `[(7, .8), (2, .8), (5, .9)]` y `k=2`, devuelve `[5, 2]`. Comprueba qué sucede si k supera el total de documentos.

## 5 · Pilas, listas enlazadas y árboles

| Ejercicio                                                                                                   | Nivel  | ✓   | Min | Ayuda | +2  | +7  | +21 |
| ----------------------------------------------------------------------------------------------------------- | ------ | --- | --- | ----- | --- | --- | --- |
| [20 · Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)                                  | Easy   |     |     |       |     |     |     |
| [206 · Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)                             | Easy   |     |     |       |     |     |     |
| [104 · Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)           | Easy   |     |     |       |     |     |     |
| [102 · Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium |     |     |       |     |     |     |

- [ ] **Viernes · Estructura de un documento.** Representa un informe como un árbol de secciones. Devuelve los títulos agrupados por profundidad. Con una raíz «Informe», dos hijos «Ventas» y «Costes» y un hijo «Europa» bajo «Ventas», la última capa contiene solo «Europa». Explica el coste de un árbol muy ancho.

## 6 · Grafos, distancias y dependencias

| Ejercicio                                                                   | Nivel  | ✓   | Min | Ayuda | +2  | +7  | +21 |
| --------------------------------------------------------------------------- | ------ | --- | --- | ----- | --- | --- | --- |
| [733 · Flood Fill](https://leetcode.com/problems/flood-fill/)               | Easy   |     |     |       |     |     |     |
| [200 · Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium |     |     |       |     |     |     |
| [994 · Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)     | Medium |     |     |       |     |     |     |
| [207 · Course Schedule](https://leetcode.com/problems/course-schedule/)     | Medium |     |     |       |     |     |     |

- [ ] **Viernes · Dependencias de AutoRAG.** Dadas parejas `(paso, requisito)`, devuelve un orden válido de ejecución o informa de un ciclo. Prueba `[("extraer", "detectar"), ("indexar", "extraer")]` y añade después `("detectar", "indexar")`. Incluye un paso independiente y comprueba que aparece.

## 7 · Programación dinámica básica y sumas prefijas

| Ejercicio                                                                           | Nivel  | ✓   | Min | Ayuda | +2  | +7  | +21 |
| ----------------------------------------------------------------------------------- | ------ | --- | --- | ----- | --- | --- | --- |
| [70 · Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)              | Easy   |     |     |       |     |     |     |
| [198 · House Robber](https://leetcode.com/problems/house-robber/)                   | Medium |     |     |       |     |     |     |
| [560 · Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium |     |     |       |     |     |     |

El jueves haz el primer simulacro de la tabla de abajo.

- [ ] **Viernes · Medir la recuperación.** Implementa Recall@k para una consulta como la fracción de documentos relevantes distintos presentes en las primeras k posiciones. Con relevantes `{2, 5}`, ranking `[2, 2, 8, 5]` y `k=3`, el resultado debe ser `0.5`. Decide cómo tratar consultas sin etiquetas relevantes y explica cómo afecta a la media.

## 8 · Entrevistas en inglés

Resuelve los simulacros 2 a 5. Si conoces un ejercicio, cámbialo por un Medium nuevo de [LeetCode 75](https://leetcode.com/studyplan/leetcode-75/). Evita mirar las etiquetas.

Reserva 5 minutos para aclarar el enunciado en inglés, 20 para implementar, 10 para comprobar dos casos límite y explicar la complejidad, y 10 para revisar errores. Cuenta como aprobado si a los 35 minutos funciona y puedes defenderlo sin pistas ni IA.

| Simulacro                                                                    | Semana y día  | Min | ¿Aprobado? | Qué repetir |
| ---------------------------------------------------------------------------- | ------------- | --- | ---------- | ----------- |
| [Simulacro 1](https://leetcode.com/problems/find-all-anagrams-in-a-string/)  | 7 · jueves    |     |            |             |
| [Simulacro 2](https://leetcode.com/problems/k-closest-points-to-origin/)     | 8 · lunes     |     |            |             |
| [Simulacro 3](https://leetcode.com/problems/clone-graph/)                    | 8 · martes    |     |            |             |
| [Simulacro 4](https://leetcode.com/problems/search-in-rotated-sorted-array/) | 8 · miércoles |     |            |             |
| [Simulacro 5](https://leetcode.com/problems/non-overlapping-intervals/)      | 8 · jueves    |     |            |             |

Con 4 de 5 aprobados, pasa a un problema nuevo y un repaso por semana. Si no llegas, refuerza el fallo más repetido y vuelve a medir con ejercicios nuevos.

- [ ] **Viernes · Defender una decisión técnica.** Dedica 20 minutos a revisar el peor simulacro. Después, en 40 minutos, compara dos versiones de un buscador sobre tres consultas inventadas. Calcula Recall@3 para ambas y analiza una consulta que haya empeorado. Explica en inglés qué medirías antes de desplegar el cambio, incluida la latencia. Identifica los datos del ejemplo como sintéticos.
