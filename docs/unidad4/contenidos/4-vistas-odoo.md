# Unidad 4.4 · Vistas en Odoo: concepto, tipos y tecnologías

Un modelo guarda datos, pero el usuario necesita verlos y editarlos. Eso lo hacen las **vistas**. En este apartado verás qué es una vista, qué tipos hay y para qué sirve cada uno, con qué tecnologías se construyen y cómo un módulo puede modificar las vistas de otro. En la unidad 5 escribirás vistas completas en XML.

!!! note "Objetivos de este apartado"
    - Explicar qué es una vista y cómo se relaciona con un modelo.
    - Distinguir los tipos de vista y elegir el adecuado para cada uso.
    - Identificar las tecnologías que intervienen en la interfaz: XML, XPath, QWeb, JavaScript y Owl.
    - Describir en qué consiste la herencia de vistas.

## Concepto de vista y relación con el modelo

Una **vista** define cómo se muestran los registros de un modelo. En Odoo, las vistas no se programan en Python: se describen en archivos de datos XML, junto con las acciones y los menús. Cada vista es un registro del modelo `ir.ui.view`, que guarda tres datos principales:

- `name`: nombre técnico de la vista.
- `model`: el modelo cuyos registros muestra.
- `arch`: la estructura de la vista, escrita en XML.

```xml
<record id="libro_view_list" model="ir.ui.view">
    <field name="name">biblioteca.libro.list</field>
    <field name="model">biblioteca.libro</field>
    <field name="arch" type="xml">
        <list string="Libros">
            <field name="name"/>
            <field name="autor_id"/>
        </list>
    </field>
</record>
```

Este registro define una vista de lista del modelo `biblioteca.libro` con dos columnas. El elemento raíz de `arch` (`list`) determina el tipo de vista, y cada elemento `field` se refiere por nombre a un campo del modelo.

Cada vista pertenece a un único modelo, y un mismo modelo puede tener varias vistas. Los campos que aparecen en la vista deben existir en el modelo. Si un modelo no tiene ninguna vista definida, Odoo genera vistas por defecto, aunque pocas veces son aceptables en una aplicación real.

```mermaid
flowchart LR
    M["Modelo<br/>biblioteca.libro<br/>campos: name, autor_id, paginas"] -->|"model"| F["Vista form"]
    M -->|"model"| L["Vista list"]
    M -->|"model"| S["Vista search"]
    F -->|"field name=..."| CF["campos del modelo"]
    L -->|"field name=..."| CF
    S -->|"field name=..."| CF
```

El diagrama representa la relación entre las vistas y su modelo. Todas apuntan al mismo modelo mediante `model`, y cada elemento `field` hace referencia a un campo de ese modelo.

!!! warning "La interfaz no es seguridad"
    Una vista decide qué se muestra, no qué datos puede leer o modificar el usuario. El apartado 4.6 explica por qué ocultar un campo no lo protege.

## Tipos de vista y usos

El elemento raíz de la vista indica su tipo. Los principales son:

| Tipo | Elemento raíz | Qué muestra | Uso típico |
|---|---|---|---|
| Lista | `list` | Muchos registros en filas, un campo por columna | Consultar y comparar registros |
| Formulario | `form` | Un único registro | Ver y editar los datos de un registro |
| Búsqueda | `search` | Nada por sí misma | Filtrar y agrupar los registros de otras vistas |
| Kanban | `kanban` | Registros como tarjetas, agrupables en columnas | Seguir un flujo de trabajo por etapas |
| Calendario | `calendar` | Registros como eventos en un calendario | Datos con fechas: reservas, préstamos |
| Gráfico | `graph` | Agregaciones en barras, líneas o sectores | Análisis visual |
| Tabla dinámica | `pivot` | Agregaciones en una tabla | Resúmenes numéricos |

La referencia oficial incluye además otros tipos, como actividad, cohorte, cuadrícula, Gantt y mapa.

![Los mismos libros mostrados de seis formas: lista, formulario, tarjetas kanban por estado, calendario de préstamos, gráfico de barras de libros por autor y tabla dinámica con totales. Encima, la barra de búsqueda con un filtro y una agrupación](img/4-4-tipos-vista.svg)

En la figura, todas las vistas muestran los mismos cinco libros. La vista de búsqueda, arriba, es distinta de las demás porque no presenta datos: filtra y agrupa los que muestran las otras.

Qué vista se abre primero no lo decide la vista, sino la **acción** que la llama, como verás en el apartado 4.5. Lo habitual es que una acción abra la lista y, al pulsar un registro, el formulario.

## Tecnologías asociadas (XML, XPath, QWeb, JavaScript y Owl)

La interfaz de Odoo combina varias tecnologías. Conviene saber qué papel tiene cada una, aunque en este módulo profesional trabajarás sobre todo con las dos primeras.

### XML

**XML** (*Extensible Markup Language*) es un lenguaje de marcas estandarizado por el W3C. En Odoo se usa para los archivos de datos: vistas, acciones, menús, grupos y reglas de seguridad. El elemento raíz de estos archivos es `odoo`, y dentro se declaran registros con `record`. Como XML no permite los caracteres `<` y `&` dentro del contenido, se escriben con las entidades `&lt;` y `&amp;`.

### XPath

**XPath** es un lenguaje, también estandarizado por el W3C, para seleccionar partes de un documento XML. Odoo lo usa en la herencia de vistas para localizar el elemento que se quiere modificar. Por ejemplo, la expresión `//field[@name='paginas']` selecciona cualquier elemento `field` cuyo atributo `name` valga `paginas`.

### QWeb

**QWeb** es el motor de plantillas principal de Odoo. Es un motor de plantillas XML que se usa sobre todo para generar fragmentos y páginas HTML. Lo necesitas cuando la estructura fija de una lista o un formulario no basta: las tarjetas de la vista kanban, los informes en PDF y las páginas del sitio web se construyen con plantillas QWeb.

### JavaScript y Owl

El navegador no entiende el XML de las vistas. Quien lo interpreta es el **cliente web** de Odoo, una aplicación JavaScript disponible en la URL `/web`. El cliente web es una **aplicación de una sola página** (*single-page application*): no pide una página completa al servidor cada vez que el usuario hace algo, sino solo los datos que necesita, y actualiza la pantalla.

El cliente web se construye con **Owl**, el sistema de componentes de Odoo. La documentación indica que todo desarrollo nuevo en el cliente debería hacerse con Owl, si es posible. Escribir componentes propios queda fuera de esta unidad: los módulos que vas a desarrollar usan las vistas estándar, que el cliente web ya sabe mostrar.

!!! note "*Frontend* y *backend* en Odoo"
    En el ecosistema Odoo es habitual usar *frontend* para el sitio web público y *backend* para el cliente web. No hay que confundirlo con el uso general de esos términos, código del navegador frente a código del servidor.

## Herencia de vistas

Un módulo puede necesitar cambiar una vista de otro módulo, por ejemplo para añadir un campo nuevo al formulario de contactos. La vista original no se modifica en su archivo: se crea una **vista de extensión** que se aplica encima de ella.

La vista de extensión enlaza con la original mediante el campo `inherit_id`. En lugar de una vista completa, su `arch` contiene instrucciones que localizan un elemento de la vista original con una expresión XPath y dicen qué hacer con él: insertar contenido antes, después o dentro, reemplazarlo o cambiar sus atributos.

```xml
<xpath expr="//field[@name='paginas']" position="after">
    <field name="isbn"/>
</xpath>
```

Esta instrucción añade el campo `isbn` justo después del campo `paginas` de la vista original. La expresión de `expr` se aplica al primer elemento que coincide, así que debe ser lo bastante precisa para localizar el que buscas.

Gracias a este mecanismo, varios módulos pueden modificar la misma vista sin pisarse, y la vista original sigue intacta. Escribirás vistas de extensión en la unidad 5.

## Documentación oficial

- [Arquitecturas de vistas](https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures.html): tipos de vista, elementos y atributos.
- [Registros de vistas](https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_records.html): el modelo `ir.ui.view` y la herencia de vistas.
- [Archivos de datos XML y CSV](https://www.odoo.com/documentation/19.0/developer/reference/backend/data.html): estructura de los archivos de datos.
- [Plantillas QWeb](https://www.odoo.com/documentation/19.0/developer/reference/frontend/qweb.html): motor de plantillas de Odoo.
- [Framework JavaScript](https://www.odoo.com/documentation/19.0/developer/reference/frontend/framework_overview.html): el cliente web y Owl.
- [XPath 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/): especificación del lenguaje XPath.
