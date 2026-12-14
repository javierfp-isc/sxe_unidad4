# Unidad 4.2 · Elementos de Python para desarrollar módulos en Odoo

Con las variables, las condiciones, los bucles y las funciones del apartado anterior ya puedes leer código sencillo. Un módulo de Odoo usa además otras construcciones de Python en casi cada línea: el manifiesto es un diccionario, un dominio de búsqueda es una lista de tuplas, cada modelo es una clase y los campos calculados se marcan con decoradores. En este apartado verás esas construcciones y dónde aparecen en Odoo.

!!! note "Objetivos de este apartado"
    - Usar listas, tuplas, diccionarios y conjuntos, y reconocerlos en el código de Odoo.
    - Organizar el código en módulos y paquetes e importarlo.
    - Definir clases con atributos y métodos, y heredar de otras clases.
    - Reconocer qué hace un decorador.
    - Capturar y lanzar excepciones.
    - Aplicar las convenciones de estilo de Python y de Odoo.

## Estructuras de datos (listas, tuplas, diccionarios y conjuntos)

Python incorpora cuatro estructuras de datos que se usan continuamente:

| Estructura | Sintaxis | Características | Dónde la verás en Odoo |
|---|---|---|---|
| Lista (`list`) | `[1, 2, 3]` | Ordenada y mutable | Lista `data` del manifiesto, dominios |
| Tupla (`tuple`) | `('estado', '=', 'nuevo')` | Ordenada e inmutable | Condiciones de un dominio, opciones de un campo `Selection` |
| Diccionario (`dict`) | `{'name': 'Biblioteca'}` | Pares clave-valor | Manifiesto, valores de `create()` y `write()`, contexto |
| Conjunto (`set`) | `{'a', 'b'}` | Sin orden y sin duplicados | Eliminar duplicados, comprobar pertenencia |

Las **listas** admiten métodos como `append()` para añadir un elemento al final, y se accede a sus elementos por posición:

```python
campos = ['name', 'autor_id']
campos.append('paginas')
print(campos[0], len(campos))
```

El código añade `'paginas'` a la lista y muestra `name 3`: el primer elemento y la longitud.

Los **diccionarios** se indexan por claves en lugar de por posiciones. La clave debe ser de un tipo inmutable, normalmente una cadena. El método `get()` devuelve un valor por defecto si la clave no existe:

```python
manifiesto = {
    'name': 'Biblioteca',
    'depends': ['base'],
    'application': True,
}
print(manifiesto['name'])
print(manifiesto.get('version', '1.0'))
```

Este diccionario tiene la misma forma que el archivo `__manifest__.py` de un módulo. La primera línea muestra `Biblioteca`; la segunda, `1.0`, porque la clave `version` no existe.

Para recorrer un diccionario y obtener a la vez cada clave y su valor se usa el método `items()`. De forma parecida, `enumerate()` devuelve la posición y el elemento al recorrer una lista:

```python
for clave, valor in manifiesto.items():
    print(clave, valor)

for posicion, campo in enumerate(campos):
    print(posicion, campo)
```

El primer bucle muestra cada clave del manifiesto con su valor, y el segundo, cada campo precedido de su posición, empezando en 0.

En Odoo recibirás muchos datos como diccionarios. Por ejemplo, el método `create()` de un modelo recibe una **lista de diccionarios**, uno por cada registro que hay que crear: `[{'campo': valor, ...}, ...]`.

Una **comprensión de lista** crea una lista a partir de otra en una sola expresión:

```python
paginas = [120, 640, 85, 300]
largos = [p for p in paginas if p > 200]
```

`largos` vale `[640, 300]`: contiene los elementos de `paginas` mayores que 200.

!!! warning "Asignar no es copiar"
    Una asignación como `otra = campos` no copia la lista: crea un segundo nombre para el mismo objeto. La documentación de Python advierte de que esto afecta a los objetos **mutables**, como las listas y los diccionarios: si se modifica el objeto a través de un nombre, el cambio se ve también desde el otro. Lo mismo ocurre al pasar una lista o un diccionario a una función: si la función lo modifica, quien la llamó ve el cambio. Cuando necesites trabajar sobre una copia, créala de forma explícita, con `list(campos)` o `dict(manifiesto)`. Con los tipos inmutables (números, cadenas y tuplas) este problema no existe.

!!! example "Un dominio de Odoo es una lista de tuplas"
    En Odoo, los registros se buscan con un **dominio**: una lista cuyos elementos son tuplas de tres valores (campo, operador, valor). Por ejemplo, `[('disponible', '=', True), ('paginas', '>', 300)]` selecciona los libros disponibles de más de 300 páginas.

## Módulos, paquetes e importaciones

En Python, un **módulo** es un archivo `.py`. Su contenido se usa desde otro archivo con la sentencia `import`. Hay varias formas:

```python
import datetime
from datetime import date
from odoo import models, fields
```

La primera importa el módulo completo, y sus elementos se usan con la notación `datetime.date`. La segunda y la tercera importan nombres concretos, que se usan directamente. La tercera línea aparece al principio de casi todos los archivos de modelos de Odoo.

Las sentencias de un módulo se ejecutan solo la **primera vez** que se importa. Por eso, al cambiar un archivo, hay que reiniciar el intérprete para que se vuelva a cargar. En Odoo ocurre lo mismo: tras modificar un archivo Python de un módulo hay que reiniciar el servidor.

Un **paquete** es un directorio que agrupa módulos y que contiene un archivo `__init__.py`. Ese archivo se ejecuta al importar el paquete y suele importar a su vez los módulos que contiene. Dentro de un paquete, las **importaciones relativas** usan un punto para referirse al paquete actual:

```python
from . import models
```

Esta es la línea que contiene el `__init__.py` de la raíz de un módulo Odoo: importa la carpeta `models`, que es otro paquete con su propio `__init__.py`. Un módulo de Odoo es, por tanto, un paquete de Python.

!!! warning "Importar con asterisco"
    La documentación de Python desaconseja `from modulo import *` en el código, porque introduce nombres desconocidos y puede ocultar otros ya definidos. Importa solo los nombres que uses.

## Clases, objetos y herencia

Una **clase** es una plantilla que agrupa datos (**atributos**) y funciones (**métodos**). A partir de una clase se crean **instancias** u **objetos**. La clase se define con `class`, y los atributos que se escriben directamente en el cuerpo son **atributos de clase**:

```python
class Documento:
    """Documento genérico de la biblioteca."""
    tipo = 'documento'

    def __init__(self, titulo):
        self.titulo = titulo

    def describir(self):
        return f"{self.tipo}: {self.titulo}"


doc = Documento('Manual de Python')
print(doc.describir())
```

El código crea un objeto de la clase `Documento` y muestra `documento: Manual de Python`. Fíjate en tres detalles:

- `__init__()` es un método especial que Python llama automáticamente al crear la instancia. Los argumentos de `Documento('Manual de Python')` se pasan a `__init__()`.
- El primer parámetro de cada método, por convención `self`, es el propio objeto. Con `self.titulo` se accede a sus atributos.
- `tipo` es un atributo de clase: lo comparten todas las instancias.

!!! warning "Listas y diccionarios como atributos de clase"
    Los atributos de instancia guardan los datos propios de cada objeto, y los de clase, lo que comparten todos. Si declaras una lista en el cuerpo de la clase (`etiquetas = []`), habrá una sola lista para todas las instancias, y lo que añada un objeto lo verán los demás. La documentación de Python usa este caso como ejemplo de error. Crea en `__init__()` las listas y diccionarios propios de cada objeto: `self.etiquetas = []`.

La **herencia** permite definir una clase derivada a partir de una clase base, indicando la base entre paréntesis. La clase derivada recibe los atributos y métodos de la base y puede **sobrescribir** los que necesite. Con `super()` se llama al método de la clase base desde el método sobrescrito:

```python
class Revista(Documento):
    tipo = 'revista'

    def describir(self):
        texto = super().describir()
        return texto.upper()


print(Revista('Investigación y Ciencia').describir())
```

`Revista` hereda `__init__()` de `Documento`, redefine `tipo` y amplía `describir()`. El resultado es `REVISTA: INVESTIGACIÓN Y CIENCIA`. Cuando se busca un atributo que no está en la clase, Python lo busca en la clase base, y así sucesivamente hacia arriba.

En Odoo, cada modelo es una clase que hereda de `models.Model`, y sus campos son atributos de clase:

```python
from odoo import models, fields


class Libro(models.Model):
    _name = 'biblioteca.libro'
    _description = 'Libro de la biblioteca'

    name = fields.Char(string='Título')
```

El apartado 4.3 explica qué hace Odoo con esta clase. Al sobrescribir métodos de un modelo, como `create()`, se llama siempre a `super()` para conservar el comportamiento original.

## Decoradores

Un **decorador** es una expresión que empieza por `@` y se escribe en la línea anterior a la definición de una función o un método. La documentación de Python lo define como una función que devuelve otra función, y lo describe como una forma abreviada de escribir una transformación: estas dos definiciones son equivalentes.

```python
@decorador
def funcion():
    pass


def funcion():
    pass
funcion = decorador(funcion)
```

El primer bloque usa la sintaxis de decorador y el segundo hace lo mismo de forma explícita. Las expresiones del decorador se evalúan al definir la función.

El siguiente ejemplo define un decorador sencillo, `registrar`, que muestra un aviso cada vez que se llama a la función decorada:

```python
def registrar(funcion):
    def envoltorio(titulo):
        print(f"Llamada a {funcion.__name__}()")
        return funcion(titulo)
    return envoltorio


@registrar
def prestar(titulo):
    return f"Prestado: {titulo}"


print(prestar('Manual de Python'))
```

`registrar` recibe la función `prestar` y devuelve otra función, `envoltorio`, que la sustituye. Al llamar a `prestar('Manual de Python')` se ejecuta en realidad `envoltorio`: primero muestra el aviso y después llama a la función original y devuelve su resultado. La salida es:

```text
Llamada a prestar()
Prestado: Manual de Python
```

El código de `prestar` no cambia: el decorador añade comportamiento alrededor de la función sin modificarla.

No necesitas escribir decoradores propios para desarrollar módulos, pero sí usar los que ofrece Odoo en `odoo.api`. Por ejemplo, `@api.depends` declara de qué campos depende un campo calculado:

```python
from odoo import api, fields, models


class Libro(models.Model):
    _name = 'biblioteca.libro'
    _description = 'Libro de la biblioteca'

    precio = fields.Float()
    descuento = fields.Float()
    precio_final = fields.Float(compute='_compute_precio_final')

    @api.depends('precio', 'descuento')
    def _compute_precio_final(self):
        for libro in self:
            libro.precio_final = libro.precio * (1 - libro.descuento / 100)
```

El decorador indica a Odoo que debe recalcular `precio_final` cuando cambie `precio` o `descuento`. Lo desarrollarás en la unidad 5.

## Excepciones

Los errores que se producen durante la ejecución se llaman **excepciones**. Si nadie las trata, el programa se detiene con un mensaje de error. La sentencia `try` permite capturarlas:

```python
texto = "doce"

try:
    paginas = int(texto)
except ValueError:
    print("El número de páginas no es válido")
    paginas = 0
```

Python ejecuta primero el bloque `try`. Si se produce una excepción del tipo indicado en `except`, en este caso `ValueError` porque `"doce"` no es un número, se salta el resto del bloque `try` y se ejecuta el bloque `except`. Si la excepción es de otro tipo, pasa a los `try` exteriores y, si no hay ninguno, el programa se detiene. Un bloque `finally` opcional se ejecuta siempre, haya excepción o no.

La sentencia `raise` **lanza** una excepción a propósito:

```python
def comprobar_paginas(paginas):
    if paginas <= 0:
        raise ValueError("El número de páginas debe ser mayor que cero")
```

Puedes definir tus propias excepciones creando una clase que derive de `Exception`. Por convención, su nombre termina en `Error`, como el de las excepciones estándar:

```python
class PaginasError(Exception):
    pass


try:
    raise PaginasError("El libro no tiene páginas")
except PaginasError as error:
    print(error)
```

Con `as error`, el bloque `except` recibe el objeto de la excepción y puede mostrar su mensaje, en este caso `El libro no tiene páginas`.

En Odoo lanzarás excepciones para impedir operaciones no válidas. El framework define las suyas en `odoo.exceptions`, como `ValidationError` para las restricciones o `UserError` para avisar al usuario, y la interfaz las muestra como mensajes de error.

## Convenciones de estilo

El código se lee muchas más veces de las que se escribe. Por eso Python tiene una guía de estilo oficial, la **PEP 8**, y Odoo añade sus propias directrices. Las reglas que más vas a aplicar son estas:

| Elemento | Convención | Ejemplo |
|---|---|---|
| Sangría | 4 espacios por nivel (PEP 8) | |
| Clases | *PascalCase* (PEP 8 y Odoo) | `class AccountInvoice(models.Model)` |
| Funciones y variables | Minúsculas con guiones bajos (PEP 8) | `precio_final` |
| Nombre de modelo | Notación con puntos, prefijo del módulo y en singular (Odoo) | `biblioteca.libro` |
| Campos `Many2one` | Sufijo `_id` (Odoo) | `autor_id` |
| Campos `One2many` y `Many2many` | Sufijo `_ids` (Odoo) | `libro_ids` |
| Métodos de cálculo | `_compute_<campo>` (Odoo) | `_compute_precio_final` |
| Métodos de restricción | `_check_<restricción>` (Odoo) | `_check_paginas` |
| Métodos de botón | Prefijo `action_` (Odoo) | `action_marcar_prestado` |

Las directrices de Odoo también fijan el **orden** de los elementos dentro de un modelo: primero los atributos privados (`_name`, `_description`, `_inherit`…), después los métodos de valores por defecto, las declaraciones de campos, las restricciones SQL e índices, los métodos de cálculo, los métodos de restricción y *onchange*, los métodos CRUD sobrescritos, los métodos de acción y, al final, el resto de métodos de negocio.

En Python, un nombre que empieza por guion bajo se considera de uso interno. Odoo da a esta convención un efecto real: los métodos cuyo nombre empieza por `_` no se pueden llamar desde la interfaz.

La figura resume el apartado: cada construcción de Python que has visto, un ejemplo de cómo se escribe en un módulo y el elemento de Odoo que representa.

![Siete construcciones de Python (diccionario, paquete, clase, atributo de clase, decorador, lista de tuplas y excepción) con un ejemplo de código de un módulo y el elemento de Odoo correspondiente: manifiesto, carpeta del módulo, modelo, campo, campo calculado, dominio y mensaje de error](img/4-2-python-en-odoo.svg)

## Documentación oficial

- [Tutorial de Python: estructuras de datos](https://docs.python.org/3/tutorial/datastructures.html): listas, tuplas, conjuntos, diccionarios y comprensiones.
- [Tutorial de Python: módulos](https://docs.python.org/3/tutorial/modules.html): importaciones y paquetes.
- [Tutorial de Python: clases](https://docs.python.org/3/tutorial/classes.html): clases, instancias y herencia.
- [Tutorial de Python: errores y excepciones](https://docs.python.org/3/tutorial/errors.html): `try`, `except`, `finally` y `raise`.
- [Glosario de Python](https://docs.python.org/3/glossary.html): definición de decorador y otros términos.
- [Sentencias compuestas](https://docs.python.org/3/reference/compound_stmts.html): sintaxis de funciones, clases y decoradores.
- [PEP 8](https://peps.python.org/pep-0008/): guía de estilo de Python.
- [API del ORM de Odoo 19](https://www.odoo.com/documentation/19.0/developer/reference/backend/orm.html): `create()` y la lista de diccionarios que recibe.
- [Directrices de codificación de Odoo](https://www.odoo.com/documentation/19.0/contributing/development/coding_guidelines.html): convenciones de nombres y orden de los elementos de un modelo.
