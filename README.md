# LeetCode en Python

Un laboratorio para preparar entrevistas técnicas con 27 ejercicios, 5 simulacros y retos de búsqueda y ranking. En la rama principal encontrarás la base para practicar desde cero, con enunciados, tests y las funciones por implementar. Iré subiendo mis propias soluciones a la rama `solutions`.

## 1. Ajusta el roadmap a tu tiempo

El [roadmap](ROADMAP.md) está pensado para **2–3 meses**, con aproximadamente **una hora de estudio al día, cinco días a la semana**. Son ocho semanas de sesiones de 45–60 minutos. Puedes dedicar alguna semana extra a repetir los problemas que más te cuesten.

Si tienes más o menos tiempo, adapta el ritmo. Puedes hacerlo a mano o abrir la raíz del repo en Codex y escribir lo siguiente en el chat.

> $generar-roadmap-leetcode

La [skill](.agents/skills/generar-roadmap-leetcode/SKILL.md) te preguntará cuántos días puedes estudiar y cuánto dura cada sesión. También puedes darle esos datos directamente.

> $generar-roadmap-leetcode Tengo 30 minutos de lunes a jueves y una hora los sábados. Mi entrevista es dentro de seis semanas.

Recibirás un calendario con ejercicios, repasos y simulacros en `ROADMAP.local.md`. Git ignora ese archivo para que puedas llevar tu progreso sin cambiar el plan compartido.

**IMPORTANTE**: una vez adaptado el roadmap, léete bien las instrucciones.

## 2. Instala las dependencias

Ejecuta los comandos desde la raíz del repo. El proyecto usa Python 3.15 o posterior y pytest.

### Con uv

Si todavía no lo tienes, [instala uv](https://docs.astral.sh/uv/getting-started/installation/). La primera vez, ejecuta este comando para crear el entorno e instalar las versiones de `uv.lock`, incluido pytest.

```sh
uv sync --locked
```

### Si de verdad de verdad que te resistes a usar uv

Con [Python 3.15 o posterior](https://www.python.org/downloads/), crea un entorno virtual y actívalo.

**Windows · PowerShell**

```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS y Linux**

```sh
python3 -m venv .venv
source .venv/bin/activate
```

En ambos casos, instala las dependencias de desarrollo del proyecto.

```sh
python -m pip install --upgrade pip
python -m pip install --group dev
```

Cada vez que abras una terminal, vuelve a activar el entorno. En los comandos de abajo, sustituye `uv run pytest` por `python -m pytest`.

Pero de verdad, deberías usar uv. Es la mejor herramienta que existe. 😉

## 3. Resuelve tu primer ejercicio

Lee [Two Sum](problems/c01_hashmaps_sets/p0001_two_sum/problem.md), escribe tu respuesta en [solution.py](problems/c01_hashmaps_sets/p0001_two_sum/solution.py) y ejecuta sus tests.

```sh
uv run pytest -v problems/c01_hashmaps_sets/p0001_two_sum
```

Si todos los casos indican `PASSED`, has superado las pruebas locales. Para probar todos los ejercicios juntos, ejecuta `uv run pytest -q problems`. Los que sigan pendientes fallarán con `NotImplementedError`.

Los prefijos `c` (categoría) y `p` (problema) evitan errores de importación en `ty` y al probar varios ejercicios juntos.

Los cuatro primeros ejercicios ya están en [problems/](problems/). Cuando llegues a uno que falte, pide a Codex `$preparar-leetcode 125 Valid Palindrome` o sustituye el ejemplo por el número o enunciado que te toque. La [skill de ejercicios](.agents/skills/preparar-leetcode/SKILL.md) prepara el enunciado y los tests sin darte la solución. También puedes copiar la [plantilla](templates/problem/) a mano.

Happy coding 😉
