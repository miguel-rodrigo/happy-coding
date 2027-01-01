## Key idea

## Time and space complexity

- Tiempo: recorremos el array 1 vez completa así que imagino que O(n). En el peor caso se recorre completo y en el mejor en el segundo elemento ya lo tenemos, pero en promedio se recorre medio array. Luego, las búsquedas y comprobaciones son O(1) cada una n/2 veces en promedio, por lo que también O(n). Es decir, en global, es O(n).
- Espacio: guardamos un hashmap de, en el peor caso posible, la misma longitud del array - 1. Por tanto es O(n).

## Mistakes and review

Pequeños truquitos opcionales:

- Usar `compliment = target - num` hace que la suma se haga sólo una vez, y es más legible.
- Devolver `i` en segundo lugar hace que los íncides sean ascendentes, que da lo mismo porque la solución dice que dan igual, pero es más limpio y legible.
