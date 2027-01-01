## Key idea

Agrupar las palabras usando un diccionario (`defaultdict(list)`) donde la clave sea una **clave canónica** que represente a todos los anagramas de un mismo grupo:

- **Ordenando cada palabra (`"".join(sorted(s))`):** lo más básico y limpio; si dos palabras son anagramas, ordenadas son idénticas.
- **Contando frecuencias (alternativa sin ordenar):** no compararías `Counter`s entre sí (eso sería $O(N^2)$), sino que usarías la tabla de frecuencias como clave del diccionario. Como `Counter` es mutable y no es hasheable, se convierte en clave de dos formas:
  - **Tupla de 26 enteros** (aprovechando que las restricciones garantizan solo `a-z`): `count = [0] * 26`, incrementas `count[ord(c) - 97] += 1` y usas `tuple(count)` como clave.
  - **`frozenset(Counter(s).items())`:** funciona con cualquier alfabeto (Unicode incluido).

## Time and space complexity

Llamamos $N$ al número de palabras en `strs` (hasta $10^4$) y $K$ a la longitud máxima de una palabra (hasta $100$).

### Solución con `sorted` (la implementada)

- **Tiempo: $O(N \cdot K \log K)$**
  - Recorremos las $N$ palabras una sola vez (bucle de $N$ iteraciones).
  - En cada iteración procesamos una palabra de hasta $K$ caracteres:
    - `sorted(s)` ordena $K$ caracteres por comparación (Timsort) -> **$O(K \log K)$**.
    - `"".join(...)` recorre esos $K$ caracteres para crear el string clave -> **$O(K)$**.
    - Buscar/insertar la clave en el diccionario **no es $O(1)$ aquí, sino $O(K)$ promedio**: acceder a la tabla hash es $O(1)$ en número de saltos, pero para calcular el hash de un string (y compararlo si hay colisión) Python tiene que leer sus $K$ caracteres.
    - Hacer `.append(s)` en la lista del grupo sí es **$O(1)$ amortizado** (solo guarda la referencia al string).
  - Sumando lo que cuesta una palabra: $O(K \log K) + O(K) + O(K) + O(1) = O(K \log K)$ (en Big-O nos quedamos con el término dominante, y $K \log K$ crece más rápido que $K$).
  - Como hacemos esto para las $N$ palabras -> $N \times O(K \log K) =$ **$O(N \cdot K \log K)$**.
  - Al final `list(groups.values())` recorre los grupos creados (como mucho $N$) -> $O(N)$, que queda totalmente absorbido por $O(N \cdot K \log K)$.
- **Espacio: $O(N \cdot K)$**
  - **Claves del diccionario:** en el peor caso ninguna palabra es anagrama de otra, así que se generan $N$ strings clave distintos, cada uno de longitud hasta $K$ -> $O(N \cdot K)$.
  - **Valores del diccionario:** contienen las $N$ palabras originales repartidas en listas -> $O(N \cdot K)$ (aunque en Python las listas guarden referencias a los strings de entrada, el tamaño total de los datos/salida es $O(N \cdot K)$).
  - **Memoria temporal:** `sorted(s)` crea una lista auxiliar de $K$ caracteres que se descarta en cada vuelta -> $O(K)$, despreciable frente a $O(N \cdot K)$.
  - Total: **$O(N \cdot K)$**.

### Alternativa con frecuencias (`tuple` de 26 / `Counter`)

- **Tupla de 26 enteros — Tiempo: $O(N \cdot (K + 26)) = O(N \cdot K)$**
  - Para cada palabra hacemos tres cosas, **sin ordenar nada**:
    - Crear `count = [0] * 26` -> **$O(26)$** (inicializar 26 ceros).
    - Recorrer cada letra de `s` e incrementar `count[ord(c) - 97] += 1` -> **$O(K)$** (1 acceso a array $O(1)$ por cada una de las $K$ letras).
    - Convertir `tuple(count)` y hashearla para el diccionario -> **$O(26)$** (hay que recorrer los 26 enteros para crear la tupla y calcular su hash).
  - Por palabra cuesta $O(26) + O(K) + O(26) = O(K + 26)$.
  - Repetido $N$ veces -> **$O(N \cdot (K + 26))$**.
  - **¿Por qué se simplifica a $O(N \cdot K)$?** Porque $26$ es el tamaño del alfabeto ($\Sigma = 26$), una constante fija que no depende de la entrada, y en Big-O las constantes aditivas se eliminan cuando $K$ crece. Aun así, dejar explícito $O(N \cdot (K + 26))$ es útil porque muestra que aunque una palabra sea cortísima (ej. 2 letras o `""`), igual pagas ese coste fijo de 26 operaciones.
- **Tupla de 26 enteros — Espacio: $O(N \cdot (K + 26)) = O(N \cdot K)$**
  - En el peor caso (todas distintas) guardas $N$ claves que son tuplas de 26 enteros ($O(N \cdot 26)$) más las $N$ palabras de longitud hasta $K$ en los valores ($O(N \cdot K)$).
- **`frozenset(Counter(s).items())` — Tiempo y espacio: $O(N \cdot K)$ promedio**
  - `Counter(s)` recorre las $K$ letras e incrementa su contador en un dict ($O(1)$ promedio por letra) -> $O(K)$.
  - Como una palabra de longitud $K$ tiene como mucho $K$ letras distintas, `Counter(s).items()` tiene como mucho $K$ pares `(letra, frecuencia)`. Construir y hashear el `frozenset` cuesta $O(K)$ promedio.
  - Multiplicado por $N$ palabras -> **$O(N \cdot K)$** en tiempo promedio y **$O(N \cdot K)$** en espacio.

### ¿`sorted` o `Counter`/frecuencias?

- **Asintóticamente (teoría / entrevistas / $K$ grande):** El conteo en tupla de 26 posiciones ($O(N \cdot K)$) es estrictamente mejor que ordenar ($O(N \cdot K \log K)$), porque elimina el factor $\log K$.
- **En la práctica en Python con $K \le 100$:** `"".join(sorted(s))` suele ganar en velocidad real porque `sorted` y `join` corren en C y $\log_2(100) \approx 6.6$ es diminuto, mientras que construir `Counter` o hacer un bucle en Python con `ord()` añade más overhead.
- **En entrevista:** Implementar tu solución con `sorted` y comentar este trade-off ($O(N \cdot K \log K)$ vs $O(N \cdot (K + \Sigma))$ con tupla de frecuencias, y qué cambia si el alfabeto fuera Unicode) es una respuesta sobresaliente.

## Mistakes and review

- **Union-Find (mi primer instinto):** Como en el Advent of Code acabo de ver Union-Find, mi primer instinto fue ese, pero es una solución absurda para este problema. Básicamente el criterio para hacer una `union` es el mismo que para comparar strings en la hash table (generar una clave canónica), así que no te ahorras nada, pero añades complejidad extra y encima más operaciones (y si intentaras no usar clave canónica, tendrías que comparar pares de palabras entre sí en $O(N^2 \cdot K)$).
- **Por qué no sirven los `set`:** Usar un `set` + longitud de la string como clave no sirve porque si una palabra tiene letras repetidas y otra palabra tiene las mismas letras pero las repetidas son otras, o el número de repeticiones cambia entre una y otra (ej. `"aab"` vs `"abb"`), van a tener la misma clave sin ser anagramas. Además, un `set` no es hasheable como clave de diccionario en Python (tendría que ser `frozenset`).
