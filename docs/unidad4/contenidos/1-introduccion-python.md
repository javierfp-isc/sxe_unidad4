# Unidad 4.1 · Introducción a Python

Todo el servidor de Odoo está escrito en Python, y también los módulos que vas a desarrollar: los modelos, los campos calculados, las restricciones y la lógica de los botones son código Python. Antes de estudiar cómo funciona Odoo por dentro necesitas manejar lo básico del lenguaje. En este apartado verás qué es Python, cómo se ejecuta, qué tipos de datos tiene y cómo se escriben condiciones, bucles y funciones.

!!! note "Objetivos de este apartado"
    - Explicar qué tipo de lenguaje es Python y qué papel tiene en Odoo.
    - Ejecutar código en el intérprete interactivo y como script.
    - Usar variables y los tipos de datos básicos.
    - Escribir condiciones y bucles con `if`, `for` y `while`.
    - Definir funciones con parámetros, valores por defecto y argumentos con nombre.

## Qué es Python y por qué lo usa Odoo

Python es un lenguaje de programación de **muy alto nivel**. La documentación oficial destaca tres rasgos que hacen que sus programas sean más cortos que los equivalentes en C, C++ o Java:

- Incorpora tipos de datos de alto nivel, como listas flexibles y diccionarios, que permiten expresar operaciones complejas en una sola sentencia.
- Las sentencias se agrupan mediante **sangría**, no con llaves ni con palabras de inicio y fin de bloque.
- No hace falta declarar las variables ni el tipo de los argumentos.

Python es además un lenguaje **interpretado**: no hay fase de compilación ni de enlazado, lo que ahorra tiempo durante el desarrollo. Permite dividir un programa en **módulos** reutilizables e incluye una amplia biblioteca estándar con módulos para trabajar con archivos, llamadas al sistema o *sockets*.

En Odoo, Python ocupa la capa de **lógica de negocio**: según la documentación de Odoo, esa capa está escrita exclusivamente en Python, mientras que la presentación usa HTML5, JavaScript y CSS, y los datos se guardan en PostgreSQL. Lo verás con detalle en el apartado 4.3.

!!! note "Versión de Python"
    Este apartado se basa en la documentación de Python 3. Según la guía de instalación desde el código fuente, Odoo 19 necesita Python 3.10 o posterior.

## El intérprete y la ejecución de programas

El **intérprete** es el programa que lee y ejecuta el código Python. Se puede usar de dos maneras.

En **modo interactivo**, el intérprete muestra el indicador `>>>` y ejecuta cada sentencia al pulsar Intro. Cuando una sentencia ocupa varias líneas, como un bloque sangrado, muestra `...` en las líneas de continuación. Este modo sirve para probar funciones del lenguaje, hacer pruebas rápidas o usarlo como calculadora:

```pycon
>>> 17 / 3
5.666666666666667
>>> 17 // 3
5
>>> 2 ** 10
1024
```

El operador `/` devuelve siempre un número decimal, `//` hace la división entera y `**` calcula potencias. Las líneas sin `>>>` son la respuesta del intérprete.

En **modo script**, el código se guarda en un archivo con extensión `.py` y se ejecuta pasándoselo al intérprete:

```bash
python3 saludo.py
```

Así se ejecuta el archivo `saludo.py` de principio a fin. Odoo funciona de esta segunda manera: el servidor es un programa Python que se arranca con `odoo-bin` y que carga el código de los módulos instalados.

Los comentarios empiezan por `#` y llegan hasta el final de la línea. El intérprete los ignora.

## Variables y tipos de datos básicos

Una **variable** es un nombre que se asocia a un valor mediante el signo `=`. No se declara el tipo: lo determina el valor asignado.

```python
titulo = "Don Quijote"      # str: cadena de texto
paginas = 1100              # int: número entero
precio = 19.95              # float: número decimal
disponible = True           # bool: verdadero o falso
isbn = None                 # None: ausencia de valor
```

Cada línea crea una variable de un tipo distinto. El comentario indica el tipo resultante.

Los tipos básicos que usarás constantemente son:

| Tipo | Ejemplo | Uso habitual |
|---|---|---|
| `int` | `42` | Contadores, cantidades enteras |
| `float` | `3.14` | Importes, medidas |
| `str` | `'texto'` o `"texto"` | Nombres, descripciones |
| `bool` | `True`, `False` | Condiciones, indicadores |
| `None` | `None` | Valor ausente o sin definir |

Las cadenas (`str`) se pueden escribir con comillas simples o dobles. Se concatenan con `+`, se repiten con `*` y se puede acceder a sus caracteres por posición, empezando en 0. Las cadenas **f** (con el prefijo `f`) insertan valores dentro del texto:

```python
titulo = "Don Quijote"
paginas = 1100
print(f"{titulo} tiene {paginas} páginas")
print(titulo[0])
```

La primera llamada a `print()` muestra `Don Quijote tiene 1100 páginas` y la segunda, `D`, el primer carácter.

Para saber de qué tipo es un valor se usa `type()`. Para convertirlo a otro tipo se usan las funciones con el nombre del tipo: `int()`, `float()` y `str()`. La conversión hace falta, por ejemplo, cuando un número llega como texto:

```python
cantidad = "3"
print(type(cantidad))
total = int(cantidad) * 2
print("Total: " + str(total))
```

`type(cantidad)` muestra `<class 'str'>`. Sin `int()`, la expresión `cantidad * 2` no daría `6`, sino la cadena `'33'`, porque `*` repite las cadenas. Y para unir un número a un texto con `+` hay que convertirlo antes con `str()`: `"Total: " + 6` produce un error `TypeError`. Una cadena f evita esa conversión.

Las cadenas tienen sus propios métodos, que se llaman con un punto: `titulo.upper()` la pasa a mayúsculas, `titulo.strip()` quita los espacios de los extremos y `titulo.replace("a", "o")` sustituye un texto por otro. Las cadenas son **inmutables**: estos métodos no cambian la cadena original, sino que devuelven una nueva. Por eso se pueden encadenar, como en `titulo.strip().lower()`.

## Control de flujo

El control de flujo decide qué sentencias se ejecutan y cuántas veces. En Python los bloques se marcan con **dos puntos** al final de la línea que los abre y con **sangría** en las líneas que contienen. Por convención, la sangría es de cuatro espacios.

### Condiciones con `if`

La sentencia `if` ejecuta un bloque solo si se cumple una condición. Puede ir seguida de cero o más partes `elif` (abreviatura de *else if*) y de una parte `else` opcional:

```python
paginas = 350

if paginas < 100:
    print("Libro corto")
elif paginas < 500:
    print("Libro de extensión media")
else:
    print("Libro largo")
```

Con `paginas = 350` se cumple la segunda condición y se muestra `Libro de extensión media`. Las condiciones se combinan con `and`, `or` y `not`, y se comparan valores con `==`, `!=`, `<`, `<=`, `>` y `>=`. El operador `in` comprueba si un valor está dentro de una secuencia: `if "base" in dependencias:`.

!!! tip "Valores verdaderos y falsos"
    Una condición no tiene por qué ser una comparación: Python puede evaluar cualquier valor como verdadero o falso. Se consideran falsos `None` y `False`, el cero de cualquier tipo numérico (`0`, `0.0`) y las secuencias y colecciones vacías (`''`, `[]`, `()`, `{}`). Todo lo demás es verdadero. Por eso `if titulos:` se lee como «si la lista no está vacía» y `if not isbn:`, como «si no hay ISBN».

### Bucles con `for` y `while`

La sentencia `for` de Python recorre los elementos de cualquier secuencia, como una lista o una cadena, en el orden en que aparecen. Para repetir algo un número fijo de veces se usa `range()`:

```python
titulos = ["Don Quijote", "La Regenta", "Fortunata y Jacinta"]

for titulo in titulos:
    print(titulo)

for i in range(3):
    print(i)
```

El primer bucle muestra los tres títulos y el segundo, los números 0, 1 y 2. `range(3)` genera la progresión del 0 al 2: el valor final nunca se incluye.

El bucle `while` repite un bloque mientras una condición sea verdadera. Dentro de cualquier bucle, `break` termina el bucle y `continue` salta a la siguiente iteración.

!!! tip "Recorrer es lo habitual en Odoo"
    En Odoo recorrerás registros con `for` continuamente. Un método de un modelo recibe en `self` un conjunto de registros, y lo normal es tratarlos uno a uno con `for registro in self:`.

## Funciones

Una **función** agrupa código reutilizable bajo un nombre. Se define con la palabra clave `def`, seguida del nombre y de la lista de parámetros entre paréntesis. El cuerpo va sangrado en las líneas siguientes y `return` devuelve el resultado:

```python
def precio_final(precio, descuento=0):
    """Devuelve el precio aplicando un descuento en porcentaje."""
    return precio * (1 - descuento / 100)


print(precio_final(20))
print(precio_final(20, 10))
print(precio_final(precio=20, descuento=25))
```

Las tres llamadas devuelven `20.0`, `18.0` y `15.0`. El parámetro `descuento` tiene un **valor por defecto**, así que se puede omitir. La última llamada usa **argumentos con nombre** (`nombre=valor`), que permiten pasar los parámetros en cualquier orden y hacen el código más legible.

La primera línea del cuerpo es una cadena de documentación (*docstring*): describe qué hace la función y la usan las herramientas de documentación.

Una función que no ejecuta ningún `return` devuelve `None`.

Una función puede devolver **varios valores** separados por comas. Python los empaqueta en una tupla, y quien llama puede desempaquetarla en varias variables:

```python
def minimo_y_maximo(precios):
    return min(precios), max(precios)


barato, caro = minimo_y_maximo([12.5, 3.0, 40.0])
```

Tras la llamada, `barato` vale `3.0` y `caro`, `40.0`.

Hay además dos formas especiales de parámetro. Un parámetro con un asterisco, como `*ids`, recoge en una tupla los argumentos posicionales que sobran. Uno con dos asteriscos, como `**opciones`, recoge en un diccionario los argumentos con nombre que no corresponden a ningún otro parámetro:

```python
def registrar(modelo, *ids, **opciones):
    print(modelo, ids, opciones)


registrar("res.partner", 1, 2, 3, activo=True)
```

La llamada muestra `res.partner (1, 2, 3) {'activo': True}`. En muchos programas verás estos parámetros con los nombres `*args` y `**kwargs`, pero lo que cuenta son los asteriscos. En una llamada, los asteriscos hacen lo contrario: `funcion(*lista)` reparte los elementos de una lista como argumentos posicionales y `funcion(**diccionario)` pasa cada pareja del diccionario como un argumento con nombre.

!!! warning "Valores por defecto mutables"
    La documentación de Python advierte que el valor por defecto se evalúa una sola vez, al definir la función. Si es un objeto mutable, como una lista o un diccionario, se comparte entre todas las llamadas. Usa `None` como valor por defecto y crea el objeto dentro de la función.

Python también permite definir funciones pequeñas y anónimas con `lambda`, en una sola expresión. Las verás en Odoo para filtrar registros, por ejemplo `lambda libro: libro.disponible`.

## Documentación oficial

- [Tutorial de Python: motivación](https://docs.python.org/3/tutorial/appetite.html): características del lenguaje.
- [Tutorial de Python: el intérprete](https://docs.python.org/3/tutorial/interpreter.html): modo interactivo y ejecución de scripts.
- [Tutorial de Python: introducción informal](https://docs.python.org/3/tutorial/introduction.html): números, cadenas y listas.
- [Tutorial de Python: control de flujo](https://docs.python.org/3/tutorial/controlflow.html): `if`, `for`, `range`, funciones y argumentos.
- [Tipos integrados de Python](https://docs.python.org/3/builtins/stdtypes.html): valores que se consideran falsos y métodos de las cadenas.
- [Instalación de Odoo desde el código fuente](https://www.odoo.com/documentation/19.0/administration/on_premise/source.html): versión de Python requerida.
- [Arquitectura de Odoo](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/01_architecture.html): capas de Odoo y papel de Python.
