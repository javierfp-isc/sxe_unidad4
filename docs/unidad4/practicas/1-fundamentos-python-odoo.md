# Práctica: Fundamentos de Python para el desarrollo en Odoo

## Objetivos

Al terminar esta práctica serás capaz de:

- Poner en marcha el laboratorio `python-lab` con Docker Compose y usar el intérprete de Python en modo interactivo y como script.
- Usar variables, tipos básicos, conversiones y cadenas f.
- Escribir condiciones, bucles y funciones con valores por defecto, argumentos con nombre y número variable de argumentos.
- Manipular listas, tuplas, conjuntos y diccionarios sin modificar por error los datos recibidos.
- Filtrar registros representados como diccionarios con un dominio de búsqueda simplificado.
- Definir clases con atributos de clase y de instancia, y heredar de ellas ampliando métodos con `super()`.
- Usar un decorador, lanzar y capturar excepciones, y reconocer estas construcciones en el código de Odoo.

La práctica son ocho ejercicios cortos repartidos en dos sesiones. Cada uno trabaja un fundamento del lenguaje con datos parecidos a los de Odoo: el manifiesto de un módulo, los valores que recibe `create()`, un dominio de búsqueda o un modelo que hereda de otro. Al final leerás código real de Odoo y reconocerás en él lo que has programado.

## Requisitos previos

- Haber estudiado los apartados [Introducción a Python](../contenidos/1-introduccion-python.md) y [Elementos de Python para desarrollar módulos en Odoo](../contenidos/2-python-para-odoo.md).
- Manejo básico de Docker Compose (`up`, `ps`, `exec`).
- Docker Engine y Docker Compose instalados, y un editor de código, por ejemplo Visual Studio Code.
- Las fuentes OCB 19 en tu equipo, por defecto en `~/odoo/src/OCB`. Solo se usan en el último apartado.

## Escenario

El laboratorio `python-lab` es un stack de Docker Compose con un único servicio, `python`, que contiene el intérprete de Python. No tiene base de datos ni publica puertos. La carpeta del laboratorio está montada en el contenedor, en `/lab`: editas los ejercicios con tu editor, en tu equipo, y los ejecutas dentro del contenedor, que ve los cambios al momento.

```mermaid
flowchart LR
    subgraph equipo["Tu equipo"]
        ed["Editor de código"]
        lab["laboratorios/python-lab/<br/>ejercicios/ · pruebas/ · comprobar.py"]
        ocb["~/odoo/src/OCB"]
    end
    subgraph stack["Docker Compose"]
        py["python-lab<br/>Python 3.12"]
    end
    ed -- "edita" --> lab
    lab -. "/lab" .-> py
    ocb -. "/opt/odoo/src/OCB (solo lectura)" .-> py
```

*Figura 1. Contenedor y montajes del laboratorio `python-lab`.*

| Elemento | Qué contiene |
|---|---|
| `ejercicios/` | Los ocho archivos que vas a completar, de `ej01_variables.py` a `ej08_decoradores_excepciones.py` |
| `pruebas/` | Las pruebas automáticas de cada ejercicio, escritas con `unittest` |
| `soluciones/` | Una solución de cada ejercicio. Consúltala después de intentarlo |
| `comprobar.py` | El comprobador: ejecuta las pruebas y te dice qué funciones están bien |
| `/opt/odoo/src/OCB` | Las fuentes de Odoo 19, en solo lectura, para el último apartado |

Odoo 19 necesita Python 3.10 o posterior. La imagen del laboratorio usa Python 3.12, así que todo lo que escribas aquí funcionaría igual dentro de un módulo.

!!! warning "Antes de empezar"
    - No modifiques la carpeta `pruebas/`. Si cambias una prueba para que pase, el comprobador deja de decirte la verdad sobre tu código.
    - Si las fuentes OCB no están en `~/odoo/src/OCB`, indica su ruta antes de arrancar (ver «Puesta en marcha»). Si no lo haces, Docker crea en su lugar un directorio vacío, propiedad de root.

## Puesta en marcha

El laboratorio está en la carpeta `laboratorios/python-lab/` del repositorio de la unidad. Todas las órdenes de la práctica se ejecutan en tu equipo desde esa carpeta:

```bash title="anfitrión"
cd laboratorios/python-lab
```

El laboratorio funciona sin archivo `.env`. Solo lo necesitas si las fuentes OCB están en otra ruta o quieres otra imagen de Python: en ese caso, copia el ejemplo y ajusta `ODOO_SRC` o `PYTHON_IMAGE`.

```bash title="anfitrión"
cp .env.example .env
```

Arranca el laboratorio y comprueba que el contenedor está en marcha:

```bash title="anfitrión"
docker compose up -d
docker compose ps
```

La primera vez, Docker descarga la imagen de Python. `docker compose ps` debe mostrar el contenedor `python-lab` en ejecución.

**Comprueba:** `docker compose exec python python3 --version` muestra una versión 3.12.

Órdenes que usarás durante la práctica:

| Orden | Para qué sirve |
|---|---|
| `docker compose exec python python3` | Abrir el intérprete interactivo |
| `docker compose exec python python3 -i -m ejercicios.ej03_listas` | Cargar un ejercicio y quedarse en el intérprete para probarlo |
| `docker compose exec python python3 comprobar.py 3` | Comprobar el ejercicio 3 |
| `docker compose exec python python3 comprobar.py` | Comprobar todos los ejercicios |
| `docker compose stop` / `docker compose start` | Detener el laboratorio y continuar más tarde |

!!! tip "Dejar la práctica a medias"
    Tus ejercicios son archivos de tu equipo, no del contenedor: no se pierden aunque detengas o elimines el contenedor. Para continuar otro día basta con `docker compose up -d` desde la carpeta del laboratorio.

## Primer contacto con el laboratorio y el intérprete

Antes de programar, conviene conocer las dos formas de ejecutar Python y la herramienta que comprobará tu trabajo.

### Paso 1. Prueba el intérprete interactivo

Abre el intérprete dentro del contenedor. Esta orden es interactiva: ejecútala en un terminal.

```bash title="anfitrión"
docker compose exec python python3
```

Aparece el indicador `>>>`. Escribe estas líneas una a una y observa la respuesta del intérprete a cada una:

```pycon title="python-lab"
>>> modulo = "biblioteca"
>>> type(modulo)
<class 'str'>
>>> f"Módulo {modulo.upper()} versión {1 + 0.5}"
'Módulo BIBLIOTECA versión 1.5'
>>> 7 // 2, 7 % 2
(3, 1)
```

En modo interactivo no hace falta `print()`: el intérprete muestra el valor de cada expresión. La última línea devuelve dos valores separados por coma, y Python los agrupa en una **tupla**. Sal con `exit()` o `Ctrl+D`.

**Comprueba:** puedes crear variables, consultar su tipo con `type()` y salir del intérprete.

### Paso 2. Abre un ejercicio y cárgalo en el intérprete

Abre `ejercicios/ej01_variables.py` en tu editor. Cada ejercicio tiene la misma estructura:

```python title="python-lab · /lab/ejercicios/ej01_variables.py"
def precio_con_iva(precio, iva=21):
    """Devuelve el precio con el IVA aplicado, redondeado a 2 decimales.
    ...
    >>> precio_con_iva(100)
    121.0
    """
    raise NotImplementedError("Completa precio_con_iva")
```

La *docstring* es el enunciado: dice qué recibe la función, qué debe devolver y trae ejemplos con el formato del intérprete (`>>>`). La última línea lanza `NotImplementedError`, una excepción que indica que la función aún no está hecha. Tu trabajo consiste en sustituir esa línea por el código que resuelve el enunciado.

Para probar a mano las funciones de un ejercicio, cárgalo en el intérprete con `-i -m`. La opción `-m` ejecuta el archivo como módulo del paquete `ejercicios` y `-i` deja el intérprete abierto después:

```bash title="anfitrión"
docker compose exec python python3 -i -m ejercicios.ej01_variables
```

```pycon title="python-lab"
>>> precio_con_iva(100)
Traceback (most recent call last):
  ...
NotImplementedError: Completa precio_con_iva
```

**Comprueba:** al llamar a una función sin completar aparece `NotImplementedError` con su nombre.

### Paso 3. Ejecuta el comprobador

`comprobar.py` ejecuta las pruebas de `pruebas/` y resume el resultado de cada una:

```bash title="anfitrión"
docker compose exec python python3 comprobar.py 1
```

```text title="anfitrión · salida"
[PENDIENTE] Ej. 1 · a_entero: convierte texto en int
[PENDIENTE] Ej. 1 · ficha_producto: texto con el precio a dos decimales
...
0 de 5 pruebas correctas · pendientes: 5 · fallan: 0 · con error: 0
```

| Resultado | Significado |
|---|---|
| `OK` | La función hace lo que pide el enunciado |
| `PENDIENTE` | La función todavía lanza `NotImplementedError` |
| `FALLA` | La función devuelve otra cosa; debajo aparece lo obtenido frente a lo esperado (`obtenido != esperado`) |
| `ERROR` | Se produce una excepción inesperada, o el archivo tiene un error de sintaxis; debajo aparecen el archivo, la línea y la causa |

Sin número, `comprobar.py` revisa todos los ejercicios. Al principio casi todas las pruebas salen como `PENDIENTE`. Hay dos excepciones: una prueba del ejercicio 7 sale como `OK` porque solo comprueba código que ya viene hecho, y otra del ejercicio 8 sale como `FALLA` hasta que pongas un decorador que te pide ese ejercicio.

**Comprueba:** el comprobador lista las cinco pruebas del ejercicio 1 como `PENDIENTE`.

## Sesión 1: datos, decisiones y colecciones

En esta sesión trabajarás con los tipos básicos, las funciones y las colecciones. Para cada ejercicio: lee la *docstring* de cada función, complétala, pruébala a mano si lo necesitas y ejecuta el comprobador hasta que todas las pruebas den `OK`.

### Paso 4. Ejercicio 1: variables, tipos y cadenas

Completa las cinco funciones de `ej01_variables.py`. Practicarás:

- `type()` para conocer el tipo de un valor y el atributo `__name__` de una clase.
- La conversión de texto a número con `int()`.
- Operaciones con `float` y `round()`.
- Las cadenas f con formato: `{valor:.2f}` escribe un número con dos decimales.
- Los métodos de las cadenas: `strip()`, `lower()` y `replace()`. Los métodos de una cadena no la modifican, sino que **devuelven una cadena nueva**, así que se pueden encadenar: `texto.strip().lower()`.

La función `nombre_tecnico()` convierte un nombre legible en un nombre técnico con puntos, como los nombres de modelo de Odoo (`res.partner`, `sale.order.line`).

**Comprueba:** `comprobar.py 1` muestra `5 de 5 pruebas correctas`.

### Paso 5. Ejercicio 2: control de flujo y funciones

Completa `ej02_flujo_funciones.py`. Las funciones de este ejercicio repasan:

- `if`, `elif` y `else` para elegir entre varios casos (`estado_stock()`).
- Los **valores que se consideran falsos**: `None`, `False`, el cero de cualquier tipo numérico y las secuencias y colecciones vacías (`''`, `[]`, `()`, `{}`, `set()`). En una condición, `if not lineas:` es la forma habitual de preguntar si una lista está vacía (`esta_vacio()`).
- Los parámetros especiales: `minimo=5` tiene un valor por defecto, y en `total_pedido(*precios, descuento=0)` el parámetro `*precios` recoge todos los argumentos posicionales en una tupla. Como `descuento` va detrás de `*precios`, solo se puede pasar con su nombre: `total_pedido(10, 20, descuento=5)`.
- `for` con `break` para dejar de recorrer una lista en cuanto se cumple una condición (`servir_pedidos()`).
- `enumerate()`, que devuelve a la vez la posición y el elemento al recorrer una lista (`numerar()`).

Fíjate en que `servir_pedidos()` devuelve **dos valores**. En Python se escribe `return servidos, stock`, y quien llama recibe una tupla que puede desempaquetar: `servidos, resto = servir_pedidos(10, [3, 4])`.

**Comprueba:** `comprobar.py 2` muestra `5 de 5 pruebas correctas`.

### Paso 6. Ejercicio 3: listas, tuplas y conjuntos

Completa `ej03_listas.py`. Aquí usarás comprensiones de lista, `sorted()` con el argumento `key`, `set()` para eliminar duplicados y el desempaquetado de tuplas dentro de un `for`.

La función `anadir_dependencia()` merece atención. Recibe una lista como la clave `depends` de un manifiesto y debe devolver una lista **nueva**. Prueba esto en el intérprete para ver por qué:

```pycon title="python-lab"
>>> depends = ["base"]
>>> otra = depends
>>> otra.append("mail")
>>> depends
['base', 'mail']
```

La asignación `otra = depends` no copia la lista: crea un segundo nombre para el **mismo objeto**. La documentación de Python llama a esto *aliasing* y advierte de que afecta a los objetos mutables, como las listas y los diccionarios. Lo mismo ocurre al pasar una lista a una función: si la función la modifica, quien la llamó ve el cambio. Para trabajar sobre una copia, usa `list(depends)`.

**Comprueba:** `comprobar.py 3` muestra `6 de 6 pruebas correctas`, incluida la prueba que verifica que la lista original no cambia.

### Paso 7. Ejercicio 4: diccionarios

Completa `ej04_diccionarios.py`. Los diccionarios son la estructura que más verás en Odoo: el archivo `__manifest__.py` de un módulo contiene un único diccionario, y `create()` recibe los valores de los registros como diccionarios `{'campo': valor}`.

- `crear_manifiesto()` construye un diccionario con claves reales del manifiesto: `name`, `version`, `depends` y `license`. Su parámetro `depends=None` evita un error clásico: si el valor por defecto fuera una lista, se crearía una sola vez, al definir la función, y todos los manifiestos la compartirían. Una de las pruebas lo comprueba.
- `valores_create()` añade una clave solo cuando hay valor para ella.
- `aplicar_write()` imita lo que hace `write()`: combinar los valores actuales con los nuevos. Usa una copia y `update()`.
- `resumen()` recorre el diccionario con `items()`, que devuelve los pares (clave, valor).
- `contar_por_estado()` usa `get(clave, 0)` para contar sin comprobar antes si la clave existe.

**Comprueba:** `comprobar.py 4` muestra `6 de 6 pruebas correctas`.

## Sesión 2: dominios, clases y excepciones

En esta sesión construirás, paso a paso, una versión muy reducida de lo que hace un modelo de Odoo: filtrar registros con un dominio, definir clases, heredar de ellas y validar datos. Los ejercicios 7 y 8 importan código de los anteriores, así que hazlos en orden.

### Paso 8. Ejercicio 5: tuplas y dominios

Completa `ej05_tuplas_dominios.py`. En Odoo, un **dominio** es una lista de condiciones, y cada condición es una tupla de tres elementos: nombre de campo, operador y valor. Si no se indica otra cosa, las condiciones se combinan con un AND implícito: el registro debe cumplirlas todas. Por ejemplo, `[('disponible', '=', True), ('paginas', '>', 100)]` selecciona los libros disponibles de más de 100 páginas.

- `etiqueta()` trabaja con una lista de tuplas `(clave, etiqueta)`, la forma que tienen las opciones de un campo `Selection`. `dict()` convierte esa lista en un diccionario.
- `cumple()` evalúa una condición sobre un registro (un diccionario). Empieza por desempaquetar la tupla: `campo, operador, valor = condicion`. Si el operador no es uno de los admitidos, lanza `ValueError`.
- `buscar()` devuelve los registros que cumplen todas las condiciones. La función `all()` recibe una secuencia y devuelve `True` si todos sus elementos son verdaderos (y también si está vacía).

!!! note "Los dominios reales de Odoo"
    Odoo admite muchos más operadores (`like`, `ilike`, `child_of`, `any`…), combina condiciones con `'&'`, `'|'` y `'!'` en notación prefija y, en Odoo 19, ofrece además la clase `Domain` para construirlos. Tu versión solo admite los operadores de comparación, `in` y `not in`, y siempre los combina con AND.

**Comprueba:** `comprobar.py 5` muestra `5 de 5 pruebas correctas`.

### Paso 9. Ejercicio 6: clases y objetos

Completa `ej06_clases.py`. La clase `Producto` tiene un **atributo de clase**, `_name`, compartido por todos los productos (como el `_name` de un modelo de Odoo), y varios **atributos de instancia**, propios de cada objeto, que se crean en `__init__()` con `self.atributo = valor`.

La lista `etiquetas` debe crearse en `__init__()`. La documentación de Python pone este mismo caso como ejemplo de error: si la lista se declarara en el cuerpo de la clase, sería un atributo de clase y **todos los productos compartirían una única lista**. Una de las pruebas añade una etiqueta a un producto y comprueba que otro no la recibe.

El método especial `__str__()` define el texto que muestran `print(producto)` y `str(producto)`. La clase `Almacen` guarda una lista de objetos `Producto` y la recorre en sus métodos.

**Comprueba:** `comprobar.py 6` muestra `8 de 8 pruebas correctas`.

### Paso 10. Ejercicio 7: herencia y `super()`

Completa `ej07_herencia.py`. La primera línea del archivo importa la función `buscar()` del ejercicio 5:

```python title="python-lab · /lab/ejercicios/ej07_herencia.py"
from ejercicios.ej05_tuplas_dominios import buscar
```

Esa importación funciona porque `ejercicios/` es un paquete: una carpeta con un archivo `__init__.py`. Los módulos de Odoo se organizan del mismo modo.

`Modelo` imita a la clase base de los modelos de Odoo. Su método `create()` recibe, como en Odoo, una **lista de diccionarios**, uno por registro, aunque por compatibilidad acepta también un único diccionario. Completa `Modelo.create()` primero.

`Libro` hereda de `Modelo` y sobrescribe `create()` para completar los valores antes de crear los registros. Al final debe llamar a `super().create(...)`, que ejecuta el `create()` de `Modelo`. Es el mismo esquema que propone el tutorial de Odoo para añadir lógica al crear registros:

```python title="Esquema de Odoo (tutorial Server Framework 101, capítulo 12)"
@api.model_create_multi
def create(self, vals_list):
    for vals in vals_list:
        ...
    return super().create(vals_list)
```

La documentación de Odoo insiste en llamar **siempre** a `super()` para no romper el flujo y en devolver lo mismo que el método original. Las pruebas comprueban ambas cosas: que los libros se guardan y que `create()` devuelve la lista de registros.

**Comprueba:** `comprobar.py 7` muestra `8 de 8 pruebas correctas`.

### Paso 11. Ejercicio 8: decoradores y excepciones

Completa `ej08_decoradores_excepciones.py`. El archivo define `ValidationError`, una excepción propia que deriva de `Exception`, como recomienda la documentación de Python. Odoo define la suya, con el mismo nombre, en `odoo.exceptions`.

Un **decorador** es una función que recibe otra función. Escribir `@decorador` en la línea anterior a un `def` equivale a escribir, tras la definición, `funcion = decorador(funcion)`. En Odoo no escribirás decoradores, solo usarás los que ya existen, como `@api.constrains`, que marca un método como restricción. Aquí escribirás uno muy sencillo que también marca un método.

Primero completa `marcar_restriccion(metodo)`. Bastan dos líneas: añadir al método el atributo `es_restriccion` con el valor `True` y devolver el mismo método. Después, ponlo en la clase `LibroValidado`, encima de `_check_paginas`:

```python title="python-lab · /lab/ejercicios/ej08_decoradores_excepciones.py"
@marcar_restriccion
def _check_paginas(self, vals):
    ...
```

Respeta ese orden: el decorador se ejecuta al definir la clase, así que si aún lanza `NotImplementedError`, el archivo no se puede cargar. Hasta que lo pongas, la prueba que lo revisa saldrá como `FALLA`.

Después completa las excepciones:

- `comprobar_precio()`, que lanza `ValidationError` con `raise`.
- `_check_paginas()` y `create()` de `LibroValidado`, que hereda de `Libro`: `create()` llama a `_check_paginas()` con cada diccionario antes de `super().create()`.
- `crear_seguro()`, que captura las excepciones con `try` y `except (ValidationError, ValueError) as error` y devuelve el mensaje con `str(error)`.

**Comprueba:** `comprobar.py 8` muestra `5 de 5 pruebas correctas`.

## Lectura de código real de Odoo

Ya conoces todas las construcciones que aparecen en un modelo de Odoo. En este apartado las localizarás en el archivo que define los contactos, `res_partner.py`, dentro del módulo `base`. Solo vas a leerlo: las fuentes están montadas en solo lectura.

### Paso 12. Localiza los modelos de un archivo

Busca las líneas que definen clases y las que asignan `_name`:

```bash title="anfitrión"
docker compose exec python grep -n "^class \|    _name = " /opt/odoo/src/OCB/odoo/addons/base/models/res_partner.py
```

`grep -n` muestra el número de línea delante de cada coincidencia. Verás varias clases, cada una seguida de su `_name`: entre ellas, `ResPartnerCategory` (`res.partner.category`, las etiquetas de contacto) y `ResPartner` (`res.partner`, los contactos). Anota en qué línea empieza cada una.

**Comprueba:** localizas la clase `ResPartnerCategory`, su `_name` y el número de línea en que empieza.

### Paso 13. Reconoce las construcciones de los ejercicios

Muestra las primeras líneas del archivo y las 50 líneas que siguen a la definición de `ResPartnerCategory`. Sustituye `<N>` por el número de línea que anotaste en el paso anterior:

```bash title="anfitrión"
docker compose exec python sed -n '1,20p' /opt/odoo/src/OCB/odoo/addons/base/models/res_partner.py
docker compose exec python sed -n '<N>,+50p' /opt/odoo/src/OCB/odoo/addons/base/models/res_partner.py
```

Localiza también la sobrescritura de `create()` del modelo `res.partner`:

```bash title="anfitrión"
docker compose exec python grep -n -A12 "@api.model_create_multi" /opt/odoo/src/OCB/odoo/addons/base/models/res_partner.py
```

La opción `-A12` muestra las 12 líneas siguientes a cada coincidencia. Con lo que ves, responde a estas preguntas en un archivo de texto:

1. ¿Qué nombres se importan de `odoo` y de `odoo.exceptions`? ¿Cuál de ellos imitaste en el ejercicio 8?
2. En `ResPartnerCategory`, ¿qué atributos de clase empiezan por guion bajo? ¿Qué atributos de clase son campos (`fields.…`)?
3. ¿Qué método lleva el decorador `@api.constrains`? ¿Qué campo comprueba y qué excepción lanza?
4. En el método decorado con `@api.depends`, ¿qué bucles hay? ¿Qué hace `' / '.join(reversed(names))`?
5. En el `create()` de `res.partner`, ¿cómo se recorre `vals_list`? ¿Qué método de diccionario se usa para leer valores sin que falle si la clave no existe? ¿Dónde se llama a `super()`?

**Comprueba:** has respondido a las cinco preguntas señalando las líneas del archivo en que te basas.

## Verificación final

Comprueba todos los ejercicios de una vez:

```bash title="anfitrión"
docker compose exec python python3 comprobar.py
```

- [ ] El contenedor `python-lab` está en marcha y abres el intérprete interactivo dentro de él.
- [ ] El comprobador termina con `48 de 48 pruebas correctas`.
- [ ] `anadir_dependencia()`, `aplicar_write()` y `Libro.create()` no modifican los datos recibidos.
- [ ] Cada `Producto` tiene su propia lista de etiquetas.
- [ ] `Libro.create()` y `LibroValidado.create()` crean los registros mediante `super().create()`, y `_check_paginas()` lleva el decorador `@marcar_restriccion`.
- [ ] Has respondido a las preguntas sobre `res_partner.py` señalando las líneas en que te basas.

## Ejercicios propuestos

### Ejercicio 1. Reponer stock

Añade a `Almacen` un método `reponer(nombre, cantidad)` que sume la cantidad al producto indicado y lance `ValueError` si el producto no existe.

??? tip "Pista"
    Reutiliza el método `buscar()` de la propia clase.

### Ejercicio 2. El operador `=like`

Amplía `cumple()` del ejercicio 5 con el operador `'=like'` de los dominios de Odoo, limitado a un `%` al final del patrón (por ejemplo, `'Odoo%'`).

??? tip "Pista"
    Los métodos de cadena `endswith()` y `startswith()`.

### Ejercicio 3. Un modelo de préstamos

Escribe un modelo `Prestamo` que herede de `Modelo` y cuyo `create()` rellene el campo `'estado'` con `'borrador'` si no viene en los valores.

??? tip "Pista"
    Sigue el mismo esquema que `Libro.create()`.

## Qué debes entregar

- La carpeta `ejercicios/` con los ocho ejercicios completos.
- La salida de `python3 comprobar.py` con todas las pruebas correctas.
- Tus respuestas a las preguntas del apartado «Lectura de código real de Odoo».

## Limpieza

Para detener el laboratorio:

```bash title="anfitrión"
docker compose stop
```

Para eliminar el contenedor y la red. Tus ejercicios siguen en `ejercicios/`, porque son archivos de tu equipo:

```bash title="anfitrión"
docker compose down
```

## Documentación oficial

- [Tutorial de Python: control de flujo](https://docs.python.org/3/tutorial/controlflow.html): `if`, `for`, `break`, funciones, valores por defecto, argumentos con nombre y `*args`.
- [Tutorial de Python: estructuras de datos](https://docs.python.org/3/tutorial/datastructures.html): listas, tuplas, conjuntos, diccionarios, comprensiones y técnicas para recorrerlos.
- [Tutorial de Python: clases](https://docs.python.org/3/tutorial/classes.html): nombres y objetos, atributos de clase y de instancia, herencia.
- [Tutorial de Python: errores y excepciones](https://docs.python.org/3/tutorial/errors.html): `try`, `except`, `raise` y excepciones propias.
- [Tipos integrados de Python](https://docs.python.org/3/builtins/stdtypes.html): valores que se consideran falsos y métodos de cadenas, listas y diccionarios.
- [unittest](https://docs.python.org/3/library/unittest.html): el sistema de pruebas que usa el comprobador.
- [API del ORM de Odoo 19](https://www.odoo.com/documentation/19.0/developer/reference/backend/orm.html): `create()` con una lista de diccionarios y dominios de búsqueda.
- [Manifiesto de un módulo de Odoo 19](https://www.odoo.com/documentation/19.0/developer/reference/backend/module.html): claves `name`, `version`, `depends` y `license`.
- [Tutorial Server Framework 101: vistas básicas](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/06_basicviews.html): dominios y su AND implícito.
- [Tutorial Server Framework 101: restricciones](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/10_constraints.html): `@api.constrains` y `ValidationError`.
- [Tutorial Server Framework 101: herencia](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/12_inheritance.html): sobrescritura de `create()` y `super()`.
