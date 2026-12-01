# Unidad 4.3 · Arquitectura de Odoo, ORM y modelos

Si has usado Odoo como usuario, ya conoces sus menús, formularios y listados. Detrás de cada uno hay datos guardados en una base de datos y código Python que los gestiona. En este apartado verás cómo se organiza Odoo por dentro: sus capas, sus módulos y el **ORM**, la pieza que convierte las clases de Python en tablas de la base de datos. Con estos conceptos podrás entender, en la unidad 5, el código de un modelo completo.

!!! note "Objetivos de este apartado"
    - Describir la arquitectura multicapa de Odoo y el papel de los módulos.
    - Explicar qué es un ORM y qué hace el de Odoo.
    - Definir qué es un modelo y distinguir los tipos de modelo.
    - Diferenciar campos simples, relacionales y calculados.
    - Explicar qué son los recordsets y el entorno.
    - Distinguir los tres mecanismos de herencia de modelos.

## Arquitectura de Odoo y concepto de módulo

Odoo sigue una **arquitectura multicapa**: la presentación, la lógica de negocio y el almacenamiento de datos están separados. Usa tres capas:

- **Presentación:** una combinación de HTML5, JavaScript y CSS que se ejecuta en el navegador.
- **Lógica:** escrita exclusivamente en Python.
- **Datos:** PostgreSQL es el único sistema gestor de bases de datos que admite.

Según lo que quieras construir, el desarrollo afecta a una o a varias de estas capas. En este módulo profesional trabajarás sobre todo en la capa lógica, con modelos en Python, y en los archivos de datos y vistas, en XML y CSV.

Dentro de esta arquitectura, las ampliaciones del servidor y del cliente se empaquetan como **módulos**. Un módulo es una colección de funciones y datos que persigue un único propósito. Puede añadir lógica de negocio completamente nueva o modificar y extender la existente: un módulo puede incorporar las reglas contables de un país al soporte contable genérico de Odoo, y otro puede añadir la visualización en tiempo real de una flota de autobuses. La documentación lo resume así: en Odoo todo empieza y termina en módulos.

Tres términos se usan casi como sinónimos:

- **Módulo:** la unidad de empaquetado que escribe el desarrollador.
- **App:** un módulo de cara al usuario que Odoo expone como aplicación. La mayoría de los módulos no son Apps.
- **Addon:** otro nombre para un módulo. Los directorios donde el servidor los busca forman el `addons_path`.

Los módulos se instalan de forma independiente en cada **base de datos**. Una misma instancia de Odoo puede ejecutar varias bases de datos en paralelo dentro del mismo proceso de Python, y cada una puede tener instalados módulos distintos. Por eso el código de un módulo no debe apoyarse en variables globales mutables que dependan de los módulos instalados.

![Tres capas: el navegador con el cliente web; el servidor Odoo, que carga los módulos de las carpetas del addons_path; y PostgreSQL con dos bases de datos que tienen instalados módulos distintos](img/4-3-arquitectura.svg)

En la figura, el servidor localiza los módulos en las carpetas del `addons_path`, pero cada base de datos tiene su propio conjunto de módulos instalados: la base de datos A usa `biblioteca` y la B no. La capa de presentación se ejecuta en el navegador y se comunica con el servidor.

Organizar el sistema en módulos tiene tres consecuencias prácticas: cada módulo agrupa lo que pertenece a una misma función de negocio, un módulo puede apoyarse en otros y aprovechar sus modelos y vistas, y se puede instalar o actualizar sin tocar el código del resto del sistema.

!!! note "Ediciones de Odoo"
    Odoo Enterprise ofrece funcionalidades extra respecto a Odoo Community. Técnicamente, son módulos nuevos instalados encima de los que aporta Community.

## Concepto de ORM

Una aplicación orientada a objetos trabaja con clases y objetos, mientras que una base de datos relacional trabaja con tablas y filas. Un **ORM** (*Object-Relational Mapping*, mapeo objeto-relacional) es la capa que traduce entre los dos mundos: convierte las clases de Python en tablas y las operaciones de Python en consultas SQL.

El ORM de Odoo evita escribir a mano la mayor parte del SQL y aporta servicios de extensibilidad y seguridad. Cada clase que extiende `models.Model` queda integrada en este sistema de persistencia automático. La correspondencia es directa:

| Python | Base de datos |
|---|---|
| Modelo (`_name = 'biblioteca.libro'`) | Tabla `biblioteca_libro` |
| Campo (`fields.Char`) | Columna (`VARCHAR`) |
| Registro | Fila |

Como en el tutorial oficial, donde el modelo `estate.property` genera la tabla `estate_property`, los puntos del nombre se convierten en guiones bajos. Además de los campos que declares, el ORM añade columnas propias a cada tabla: `id`, `create_uid`, `create_date`, `write_uid` y `write_date`. Las cuatro últimas registran quién creó y modificó cada registro, y cuándo.

![Arriba, la clase Libro con dos campos y la tabla biblioteca_libro con sus columnas: id y las de auditoría las añade el ORM, name y paginas salen de los campos. Abajo, una búsqueda en tres pasos: el código llama a search, el ORM genera la consulta SQL y devuelve un recordset](img/4-3-orm-modelo-tabla.svg)

La parte inferior de la figura muestra por qué no escribes SQL: llamas a un método del ORM, que genera la consulta, comprueba los permisos y te devuelve los registros como objetos de Python.

!!! warning "Saltarse el ORM"
    Escribir consultas SQL a mano evita las comprobaciones de seguridad del ORM, como verás en el apartado 4.6. Usa los métodos del ORM salvo que haya un motivo justificado.

## Modelos y tipos de modelo

Un **modelo** es una clase de Python que describe una entidad de negocio, como un libro, un socio o un préstamo. Hereda de una de las clases base del ORM, y sus campos se declaran como atributos de la clase:

```python
from odoo import models, fields


class Libro(models.Model):
    _name = 'biblioteca.libro'
    _description = 'Libro de la biblioteca'

    name = fields.Char(string='Título')
```

El atributo `_name` es obligatorio: da nombre al modelo dentro del sistema. Con él, el ORM ya puede generar la tabla correspondiente. `_description` es una etiqueta legible del modelo. Odoo instancia cada modelo una vez por base de datos, y esa instancia representa los registros disponibles según los módulos instalados en ella.

Hay tres clases base, según el papel del modelo:

| Clase base | Uso |
|---|---|
| `Model` | Modelo persistente, guardado en la base de datos. Es el caso habitual. |
| `TransientModel` | Datos temporales que se guardan en la base de datos, pero que Odoo elimina periódicamente. Se usa para asistentes. |
| `AbstractModel` | Clase base abstracta, pensada para que la compartan varios modelos que la heredan. |

Los atributos del modelo cuyo nombre empieza por guion bajo, como `_name`, `_description` u `_order`, configuran su comportamiento. Los estudiarás en la unidad 5.

## Campos de un modelo

Los **campos** definen qué puede guardar el modelo. Se declaran como atributos de la clase con los tipos del paquete `fields`. Hay tres familias:

- **Campos simples:** guardan un valor atómico directamente en la tabla del modelo. Por ejemplo, `Char` (texto corto), `Text` (texto largo), `Integer`, `Float`, `Boolean`, `Date` o `Selection` (un valor de una lista cerrada).
- **Campos relacionales:** enlazan registros del mismo modelo o de otros. `Many2one` apunta a un único registro de otro modelo; `One2many` es su inversa y muestra los registros que apuntan al actual; `Many2many` relaciona varios registros de un lado con varios del otro.
- **Campos calculados:** su valor no se lee de la base de datos, sino que lo calcula un método del modelo a partir de otros campos.

```python
autor_id = fields.Many2one('biblioteca.autor', string='Autor')
```

Este campo enlaza cada libro con un autor. El primer parámetro es el nombre del modelo destino.

Todos los campos admiten parámetros comunes, como `string` (la etiqueta que ve el usuario), `required` (obligatorio) o `default` (valor por defecto). Algunos nombres de campo tienen un significado reservado: `name` es el nombre representativo de cada registro y `active` controla si el registro aparece en las búsquedas.

## Recordsets y entorno

El ORM no devuelve objetos sueltos, sino **recordsets**: colecciones ordenadas de registros de un mismo modelo. Un registro individual es un recordset de un único elemento, y por eso los mismos métodos sirven para uno o para varios registros.

Los métodos de un modelo reciben el recordset en `self`. Por eso un método que trabaja con registros los recorre con `for`:

```python
def action_marcar_prestado(self):
    for libro in self:
        libro.estado = 'prestado'
    return True
```

El método puede llamarse sobre uno o sobre varios libros: en ambos casos recorre `self` y cambia el estado de cada uno.

El **entorno**, `self.env`, da acceso al resto del sistema desde cualquier método:

- `self.env['biblioteca.libro']`: el modelo por su nombre, para buscar o crear registros.
- `self.env.user`: el usuario actual.
- `self.env.context`: el contexto, un diccionario con datos adicionales de la operación.
- `self.env.cr`: el cursor de la base de datos.

Las operaciones de consulta, alta, modificación y borrado (*CRUD*) se hacen con métodos del ORM como `search()`, `create()`, `write()` y `unlink()`. Todas comprueban los permisos del usuario.

## Herencia de modelos

Odoo es modular: un módulo puede modificar modelos definidos por otro sin tocar su código. Para ello usa tres mecanismos de herencia, que se distinguen por cómo se combinan los atributos `_name`, `_inherit` e `_inherits`:

| Mecanismo | Atributos | Resultado |
|---|---|---|
| Extensión | `_inherit` sin `_name` | No se crea un modelo nuevo: el existente se amplía en el sitio con campos o métodos nuevos. Es el mecanismo más usado. |
| Herencia clásica | `_inherit` con `_name` | Se crea un modelo nuevo que copia campos, métodos y metadatos del modelo base, y puede sobrescribirlos. |
| Delegación | `_inherits` | El modelo nuevo enlaza con otro mediante un `Many2one` obligatorio y accede a sus campos como si fueran propios. Es una composición: el modelo *tiene un* elemento del otro. |

![Tres paneles. Extensión: res.users gana el campo carnet y su tabla una columna. Herencia clásica: biblioteca.revista copia la estructura de biblioteca.documento y cada uno tiene su tabla. Delegación: biblioteca_lector enlaza con biblioteca_pantalla mediante pantalla_id, y el tamaño se guarda en la pantalla](img/4-3-herencia-modelos.svg)

La figura compara los tres mecanismos por lo que generan en la base de datos. La extensión amplía la tabla existente. La herencia clásica crea una tabla nueva con la misma estructura que la base. La delegación mantiene dos tablas enlazadas por un `Many2one`: el campo `tamano` se lee desde el lector, pero se guarda en la pantalla.

La extensión se apoya en la herencia de clases de Python del apartado 4.2: al sobrescribir un método, se llama a `super()` para conservar el comportamiento del modelo original.

!!! warning "Límites de la delegación"
    Con `_inherits` solo se heredan los campos, no los métodos. La documentación oficial señala que está implementada solo en parte y que conviene evitarla si es posible.

## Documentación oficial

- [Capítulo 1: Architecture Overview](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/01_architecture.html): arquitectura multicapa y módulos.
- [Capítulo 3: Models And Basic Fields](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/03_basicmodel.html): ORM, modelos y campos básicos.
- [API del ORM](https://www.odoo.com/documentation/19.0/developer/reference/backend/orm.html): modelos, campos, recordsets, entorno y herencia.
- [Capítulo 12: Inheritance](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/12_inheritance.html): herencia de modelos.
