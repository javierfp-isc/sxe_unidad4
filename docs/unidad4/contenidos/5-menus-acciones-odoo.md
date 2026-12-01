# Unidad 4.5 · Menús y acciones en Odoo

Ya sabes que un modelo guarda los datos y que una vista los muestra. Falta saber cómo llega el usuario hasta esa vista: alguien tiene que decir **qué vista abrir**, **sobre qué modelo** y **con qué filtros**. Esa función la cumple una **acción**, y el usuario la lanza normalmente desde un **menú**. En este apartado verás qué es una acción, qué tipos existen, cómo se organizan los menús y de qué formas puede lanzarse una acción.

!!! note "Objetivos de este apartado"
    - Explicar el papel de la acción como enlace entre menú, modelo y vistas.
    - Situar la acción dentro del patrón MVC.
    - Distinguir los tipos de acción de Odoo.
    - Describir la jerarquía de menús y su relación con las acciones.
    - Enumerar las formas de lanzar una acción.

## Concepto de acción y papel dentro del patrón MVC

Las **acciones** definen el comportamiento del sistema en respuesta a lo que hace el usuario: iniciar sesión, pulsar un botón, seleccionar una factura. Todas comparten dos atributos obligatorios:

- `type`: la categoría de la acción, que determina qué campos pueden usarse y cómo se interpreta.
- `name`: una descripción corta y legible que el cliente puede mostrar.

Las acciones pueden guardarse en la base de datos, como registros declarados en archivos XML, o devolverse directamente como diccionarios desde el método de un botón.

### La acción dentro del patrón MVC

!!! note "Marco conceptual"
    Este apartado usa el patrón MVC como forma de ordenar las ideas. No forma parte de la documentación de Odoo: es una explicación general de arquitectura que sirve para situar la acción. Lo que Odoo hace en concreto es lo que se describe en el resto del apartado.

El patrón **MVC** (modelo, vista, controlador) separa una aplicación en tres responsabilidades:

- **Modelo:** los datos y sus reglas.
- **Vista:** cómo se presentan esos datos al usuario.
- **Controlador:** el intermediario que recibe lo que hace el usuario y decide qué modelo y qué vista intervienen.

En Odoo, el modelo es la clase Python del apartado 4.3 y la vista es el XML del apartado 4.4. La **acción** es el elemento que los une: un menú la lanza, y la acción indica sobre qué modelo se actúa (`res_model`) y con qué tipos de vista (`view_mode`). Juega, por tanto, un papel parecido al del controlador en MVC. Odoo tiene además otro componente llamado *controlador*, los controladores web, que atienden peticiones HTTP; no debes confundirlos con este papel.

```mermaid
flowchart LR
    U["Usuario<br/>pulsa un menú"] --> MN["Menú<br/>ir.ui.menu"]
    MN -->|"action"| AC["Acción de ventana<br/>ir.actions.act_window"]
    AC -->|"res_model"| MO["Modelo<br/>datos y reglas"]
    AC -->|"view_mode"| VI["Vistas<br/>list, form..."]
    VI -->|"model"| MO
    VI -->|"muestran registros al"| U
```

El diagrama sitúa la acción entre el menú, el modelo y las vistas. El menú solo señala una acción. La acción indica qué modelo se muestra y con qué tipos de vista, y cada vista apunta al mismo modelo.

!!! tip "Idea clave"
    Un menú, una vista y un modelo no se conocen entre sí. La acción es la pieza que los conecta.

## Tipos de acciones

Cada tipo de acción es un modelo distinto de Odoo. Los principales son:

| Tipo | Modelo | Qué hace |
|---|---|---|
| Ventana | `ir.actions.act_window` | Abre vistas de un modelo. Es el tipo más habitual. |
| Servidor | `ir.actions.server` | Ejecuta lógica en el servidor: código Python, crear o modificar registros, o varias acciones seguidas. |
| Informe | `ir.actions.report` | Genera un informe imprimible, en PDF o HTML, a partir de una plantilla QWeb. |
| URL | `ir.actions.act_url` | Abre una dirección web. |
| Cliente | `ir.actions.client` | Lanza una acción implementada en el cliente web. |
| Programada | `ir.cron` | Se ejecuta automáticamente con una periodicidad. |

Una acción de ventana mínima solo necesita un nombre, el modelo y los tipos de vista:

```xml
<record id="libro_action" model="ir.actions.act_window">
    <field name="name">Libros</field>
    <field name="res_model">biblioteca.libro</field>
    <field name="view_mode">list,form</field>
</record>
```

La acción `libro_action` abre los libros en vista de lista y permite pasar al formulario. El primer tipo de `view_mode` es el que se abre por defecto. Una acción de ventana puede además limitar los registros con un `domain` o pasar datos a las vistas con un `context`. Configurarás todos estos campos en la unidad 5.

## Menús y su relación con las acciones

Los menús son registros del modelo `ir.ui.menu`. Un menú no hace nada por sí mismo: o agrupa a otros menús, o ejecuta una acción al pulsarlo. En los archivos XML se declaran con el elemento `menuitem`, un atajo para crear registros de `ir.ui.menu`.

Los menús de una aplicación siguen una arquitectura de tres niveles:

1. El **menú raíz**, que aparece en el selector de aplicaciones.
2. El **menú de primer nivel**, que aparece en la barra superior de la aplicación.
3. Los **menús de acción**, que abren una acción.

```xml
<menuitem id="menu_biblioteca" name="Biblioteca">
    <menuitem id="menu_catalogo" name="Catálogo">
        <menuitem id="menu_libros" action="libro_action"/>
    </menuitem>
</menuitem>
```

Los `menuitem` anidados forman la jerarquía. El menú de tercer nivel no tiene `name`: toma el nombre de la acción `libro_action`.

![Selector de aplicaciones con el icono Biblioteca (nivel 1); la aplicación abierta con Catálogo y Préstamos en la barra superior (nivel 2); el desplegable de Catálogo con Libros y Autores (nivel 3), y la lista de libros que abre libro_action. Debajo, el XML con cada menuitem marcado con su nivel](img/4-5-menus-tres-niveles.svg)

La figura muestra dónde aparece cada nivel en la interfaz. Solo los menús del tercer nivel tienen una acción asociada; los niveles superiores agrupan.

Como la acción se declara en un archivo de datos y el menú hace referencia a ella, la acción debe aparecer **antes** que el menú: los archivos de datos de Odoo se procesan en orden, y un elemento solo puede referirse a otros definidos antes.

## Formas de lanzar una acción

Una acción se puede lanzar de varias maneras:

- **Desde un menú:** el atributo `action` del `menuitem` indica la acción. Es la forma habitual de abrir las vistas de un modelo.
- **Desde un botón de una vista:** un botón de tipo `action` ejecuta una acción por su identificador. Un botón de tipo `object` ejecuta un método público del modelo, y ese método puede devolver a su vez una acción.
- **Como acción contextual:** una acción vinculada a un modelo aparece en el menú de acciones de sus vistas, por ejemplo en el menú Imprimir en el caso de los informes.
- **Devuelta por un método de Python:** un método puede devolver un diccionario con la descripción de la acción, que el cliente ejecuta.

```xml
<button name="action_marcar_prestado" type="object" string="Prestar"/>
```

Este botón llama al método público `action_marcar_prestado` del modelo cuando el usuario lo pulsa. Los métodos que se llaman desde la interfaz no pueden empezar por guion bajo.

!!! warning "Un menú oculto no protege los datos"
    Que un usuario no vea un menú no impide que acceda a los registros del modelo por otra vía. Lo verás en el apartado 4.6.

## Documentación oficial

- [Acciones](https://www.odoo.com/documentation/19.0/developer/reference/backend/actions.html): tipos de acción y sus campos.
- [Archivos de datos XML y CSV](https://www.odoo.com/documentation/19.0/developer/reference/backend/data.html): el atajo `menuitem` y el orden de carga.
- [Capítulo 5: Finally, Some UI To Play With](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/05_firstui.html): primera acción y estructura de menús.
- [Capítulo 9: Ready For Some Action?](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/09_actions.html): botones que ejecutan métodos y acciones.
