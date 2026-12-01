# Unidad 4.6 · Seguridad en Odoo: conceptos y ámbitos de aplicación

Un módulo puede funcionar perfectamente y, aun así, dar acceso a datos que no debería ver nadie. La seguridad de Odoo decide **quién** puede hacer **qué** sobre **qué registros**. En este apartado verás cómo se organizan los usuarios en grupos, qué mecanismos protegen los modelos, los registros, los campos y la interfaz, por qué ocultar algo no equivale a protegerlo y qué errores debilitan la seguridad de un módulo. En la unidad 5 configurarás estos mecanismos en archivos CSV y XML.

!!! note "Objetivos de este apartado"
    - Explicar la relación entre usuarios, grupos y roles.
    - Distinguir los ámbitos de la seguridad: modelos, registros, campos e interfaz.
    - Diferenciar las funciones de visibilidad de las funciones de seguridad.
    - Reconocer las formas de saltarse la seguridad y los errores frecuentes.

## Usuarios, grupos y roles

Sería poco práctico asignar reglas de seguridad a cada usuario por separado cada vez que algo cambia. Por eso Odoo usa **grupos**: los grupos enlazan las reglas de seguridad con los usuarios. Un usuario pertenece a cualquier número de grupos, y los mecanismos de seguridad se asocian a los grupos, no a los usuarios.

Cada grupo corresponde a un **rol** que se puede asignar a los empleados. Para la mayoría de aplicaciones, la documentación de Odoo propone como punto de partida dos roles:

- **Usuario:** usa la aplicación.
- **Responsable** (*manager*): además, cambia la configuración de la aplicación y supervisa todo su uso.

En coherencia con el diseño de Odoo, basado en datos, un grupo no es más que un registro del modelo `res.groups`. Los grupos se definen en los archivos de datos de un módulo.

Un grupo puede **implicar** a otros mediante su campo `implied_ids`: quien recibe el grupo recibe también los grupos implicados. Así se construyen **roles escalonados**, en los que cada rol incluye los permisos del anterior.

```mermaid
flowchart LR
    AD["Administrador de la biblioteca"] -->|"implied_ids"| BI["Bibliotecario"]
    BI -->|"implied_ids"| BU["base.group_user<br/>usuarios internos"]
    DER["Derechos de acceso<br/>ir.model.access"] -->|"grupo"| BI
    DER -->|"grupo"| AD
    REG["Reglas de registro<br/>ir.rule"] -->|"grupos"| BI
```

El diagrama muestra los roles como una cadena de grupos. El administrador incluye al bibliotecario y este al usuario interno (`base.group_user`), así que quien reciba el grupo de administrador tendrá los tres. Los mecanismos de seguridad se asocian a los grupos.

## Ámbitos de la seguridad (modelos, registros, campos e interfaz)

Además de gestionar el acceso con código propio, Odoo ofrece **dos mecanismos basados en datos** para controlar el acceso a la información:

- **Derechos de acceso (`ir.model.access`):** conceden permiso sobre un **modelo** completo para un conjunto de operaciones: leer, modificar, crear y borrar. Si ningún derecho concede la operación al usuario, a través de alguno de sus grupos, no tiene acceso.
- **Reglas de registro (`ir.rule`):** son condiciones que deben cumplir los **registros** para que una operación se permita. Se evalúan registro a registro, después de los derechos de acceso. Permiten, por ejemplo, que cada usuario vea solo los registros que tiene asignados.

Los dos mecanismos se comportan de forma opuesta por defecto:

| Mecanismo | Si no se define nada | Cómo se combinan |
|---|---|---|
| Derechos de acceso | **Denegado**: sin derechos, el usuario no accede. | Acumulativos: el usuario recibe la unión de los permisos de todos sus grupos. |
| Reglas de registro | **Permitido**: si los derechos conceden acceso y ninguna regla se aplica, el acceso se concede. | Depende de si la regla es global o de grupo. |

```mermaid
flowchart TD
    U["Usuario"] --> GR["Pertenece a grupos<br/>res.groups"]
    GR --> A{"¿Algún derecho de acceso<br/>ir.model.access sobre el modelo<br/>para la operación?"}
    A -->|No| X["Acceso denegado"]
    A -->|Sí| R{"¿Se aplica alguna regla de registro<br/>ir.rule a este registro?"}
    R -->|"Ninguna se aplica"| OK["Operación permitida"]
    R -->|"Se aplican y se cumplen"| OK
    R -->|"Se aplican y no se cumplen"| X
```

El diagrama resume cómo se decide si una operación se permite. Primero se comprueban los derechos sobre el modelo, que por defecto deniegan. Después se evalúan las reglas de registro, que por defecto permiten.

Hay dos ámbitos más:

- **Campos:** un campo del modelo puede restringirse a ciertos grupos. Los usuarios que no pertenecen a ellos no pueden leer ni escribir el campo.
- **Interfaz:** los menús, las acciones y los elementos de las vistas pueden mostrarse solo a ciertos grupos.

## Visibilidad frente a seguridad

Algunos elementos de Odoo se pueden asociar directamente a grupos. Antes de usar esa asociación hay que saber si se trata de una función de **seguridad** o de **visibilidad**:

- Una función de **visibilidad** oculta algo en la interfaz web en ciertos contextos, pero el usuario puede seguir accediendo al modelo o al registro por otra parte de la interfaz o mediante llamadas remotas (RPC).
- Una función de **seguridad** impide de verdad que el usuario acceda a registros, campos u operaciones.

| Elemento con grupos | Tipo de función | Efecto |
|---|---|---|
| Campo del modelo (en Python) | Seguridad | Los usuarios fuera del grupo no pueden obtener el campo, ni saber que existe. |
| Elemento de una vista (en XML) | Visibilidad | No ven el elemento en el formulario, pero pueden interactuar con el registro, incluido ese campo. |
| Menú o acción | Visibilidad | No ven el menú o la acción, pero pueden interactuar con el modelo por otras vías. |

Lo mismo ocurre con los atributos de las vistas que hacen un campo invisible o de solo lectura: evitan errores de entrada, pero no se comprueban en el servidor.

!!! warning "Ocultar no es proteger"
    Ocultar un menú, un botón o un campo en la vista mejora la usabilidad, pero no protege los datos. La protección real está en los derechos de acceso, las reglas de registro y los grupos de los campos, que se comprueban en el servidor.

## Saltarse la seguridad y errores frecuentes

Los derechos de acceso y las reglas de registro solo se comprueban **cuando se accede a los datos a través del ORM**: al crear, leer, buscar, modificar o borrar registros con sus métodos. Que un fragmento de código sea Python no significa que se haya comprobado ningún permiso.

Hay dos formas de saltarse las comprobaciones de seguridad, de forma voluntaria o como efecto secundario:

- El método `sudo()` crea un recordset en «modo superusuario», que ignora todos los derechos de acceso y reglas de registro.
- Las consultas SQL escritas a mano se saltan los derechos y las reglas porque se saltan el propio ORM.

La documentación advierte que, en general, hay que evitar ambas y usarlas solo con mucho cuidado, después de comprobar que el usuario y la operación pueden saltarse las validaciones normales. Las operaciones en estos modos deben depender lo menos posible de los datos que introduce el usuario, y validarlos al máximo.

Cuando el código hace operaciones que no son CRUD, se salta legítimamente el ORM o la seguridad, o provoca otros efectos, debe hacer **comprobaciones explícitas**: comprobar quién es el usuario actual (`self.env.user`), si pertenece a un grupo (`self.env.user.has_group(...)`) o si puede hacer una operación sobre unos registros (`check_access(...)`).

La documentación de seguridad señala además estos errores frecuentes:

- **Métodos públicos inseguros:** cualquier método cuyo nombre no empieza por guion bajo se puede ejecutar mediante una llamada RPC, con los parámetros que elija quien llama. En los métodos públicos no hay que fiarse ni del registro ni de los parámetros.
- **Saltarse el ORM:** además de evitar los permisos, el SQL escrito a mano expone a inyecciones SQL.
- **Construir dominios con entradas del usuario:** manipular directamente las listas de un dominio con datos que introduce el usuario puede permitir que este inyecte condiciones.

## Documentación oficial

- [Seguridad en Odoo](https://www.odoo.com/documentation/19.0/developer/reference/backend/security.html): grupos, derechos de acceso, reglas de registro, acceso a campos y errores frecuentes.
- [Tutorial: restringir el acceso a los datos](https://www.odoo.com/documentation/19.0/developer/tutorials/restrict_data_access.html): roles, visibilidad frente a seguridad y formas de saltarse la seguridad.
- [Capítulo 4: Security - A Brief Introduction](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/04_securityintro.html): primeros derechos de acceso de un módulo.
- [Derechos de acceso (usuario)](https://www.odoo.com/documentation/19.0/applications/general/users/access_rights.html): gestión de grupos y permisos desde la interfaz.
