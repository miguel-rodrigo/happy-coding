---
name: preparar-leetcode
description: Prepara ejercicios de LeetCode en este laboratorio de Python cuando se solicite un problema por número, nombre, URL, enunciado o como siguiente paso del roadmap. Crea el enunciado, la firma y los tests sin revelar la solución.
---

Trabaja desde la raíz del repositorio, tres niveles por encima de esta carpeta. Sigue `ROADMAP.local.md` si existe y, en caso contrario, `ROADMAP.md`. Respeta los nombres que ya existen.

1. Identifica el ejercicio solicitado. Para «el siguiente», elige el primero pendiente sin preparar, salvo que el usuario indique otro. Busca su número en todas las categorías para evitar duplicados. Copia `templates/problem/` en `problems/cNN_categoria/pNNNN_nombre_en_snake_case/`. Si falta el título para construir la ruta, confirma primero la identidad en el paso 2. Conserva todo archivo con contenido, especialmente el código y las notas del usuario. Si ya está preparado, indica la ruta y el comando de prueba.
2. Si el usuario pegó el enunciado, úsalo directamente sin buscar en internet. Si solo dio una referencia, consulta el enunciado oficial en LeetCode. Evita las pistas, editoriales y soluciones. Si faltan datos imprescindibles y no puedes verificarlos, pide el texto que falta. No inventes restricciones ni enlaces.
3. Completa `problem.md` con el título, enlace si está disponible, un resumen fiel en español, uno o dos ejemplos y las restricciones. Mantén en `solution.py` la interfaz Python de LeetCode con tipos y `raise NotImplementedError`. Deja `notes.md` para el alumno. No incluyas algoritmos, pistas, pseudocódigo ni código resuelto.
4. Adapta `test_solution.py` con pytest y la importación relativa de la plantilla. Crea normalmente entre 4 y 8 casos pequeños, deterministas y distintos. Cubre ejemplos, límites válidos y errores plausibles según el contrato. Comprueba a mano las salidas. Acepta cualquier respuesta válida, conserva multiplicidades y comprueba mutaciones si se exigen. Evita aleatoriedad, límites de tiempo y casos fuera de contrato.
5. Comprueba que no queden marcadores de plantilla. Desde la raíz ejecuta `uv run pytest -q <ruta_del_problema>` si el entorno ya está preparado, o `python -m pytest -q <ruta_del_problema>` con el entorno de pip activo. Con la firma vacía, confirma que los únicos fallos sean por `NotImplementedError`. Si no hay entorno, comunica que falta ejecutar los tests sin inicializar uv. No marques el problema como resuelto ni rellenes métricas. Si falta en el plan elegido, añade su fila pendiente. Devuelve la ruta, el número de casos y el comando exacto.

Prepara solo lo solicitado. No crees README por categoría ni modifiques `implementation_cheatsheets/`.
