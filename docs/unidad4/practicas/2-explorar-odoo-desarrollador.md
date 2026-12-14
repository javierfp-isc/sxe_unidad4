# Práctica: Odoo por dentro: exploración del entorno de desarrollo

## Objetivos

Al terminar esta práctica serás capaz de:

- Poner en marcha el laboratorio `odoo-dev-lab` con Docker Compose: Odoo 19 con el depurador `debugpy` y PostgreSQL 17.
- Identificar desde el modo desarrollador los elementos de Odoo: modelos, campos, vistas, acciones, menús, usuarios, grupos, derechos de acceso, reglas de registro e identificadores externos.
- Comprobar en PostgreSQL que modelos, vistas, acciones, menús, permisos y módulos se guardan como registros de la base de datos.
- Obtener información del entorno con el log, `odoo.conf`, el `addons_path` y `odoo-bin shell`.
- Depurar el servidor Odoo de forma remota con `debugpy` y Visual Studio Code.
- Añadir un campo personalizado y una vista heredada desde la interfaz.
- Crear, instalar y examinar un módulo de prueba generado con `odoo-bin scaffold`.

Toda la práctica gira en torno a una idea: Odoo es autocontenido. Casi todo lo que ves en la interfaz es un registro guardado en la base de datos, desde los menús, las acciones, las vistas y los permisos hasta la lista de módulos instalados y la definición de los propios modelos. Los archivos Python y XML de un módulo describen esos registros, y Odoo los carga al instalarlo.

## Requisitos previos

- Haber estudiado los apartados de la unidad sobre [arquitectura, ORM y modelos](../contenidos/3-orm-modelos-odoo.md), [vistas](../contenidos/4-vistas-odoo.md), [menús y acciones](../contenidos/5-menus-acciones-odoo.md) y [seguridad](../contenidos/6-seguridad-odoo.md).
- Conocer los elementos de Python de los apartados [1](../contenidos/1-introduccion-python.md) y [2](../contenidos/2-python-para-odoo.md): clases, decoradores y módulos. Los practicas en [Fundamentos de Python para el desarrollo en Odoo](1-fundamentos-python-odoo.md).
- Manejo básico de Docker Compose (`up`, `ps`, `logs`, `exec`).
- Docker Engine y Docker Compose instalados, y Visual Studio Code con la extensión **Python Debugger** (`ms-python.debugpy`), que permite conectarse a `debugpy`.
- Las imágenes Docker de Odoo 19 y PostgreSQL 17 que indica `.env.example` y las fuentes OCB 19 en tu equipo, por defecto en `~/odoo/src/OCB`.

## Escenario

El laboratorio `odoo-dev-lab` es un stack de Docker Compose con dos servicios. El contenedor de Odoo ejecuta el servidor con `debugpy`, un depurador de Python que admite conexiones remotas. El código lo lee de dos carpetas de tu equipo: las fuentes OCB 19, en solo lectura, y `addons/`, donde crearás tu módulo. El contenedor de PostgreSQL guarda las bases de datos.

```mermaid
flowchart LR
    subgraph equipo["Tu equipo"]
        nav["Navegador<br/>127.0.0.1:8069"]
        vsc["Visual Studio Code<br/>depurador en 127.0.0.1:15678"]
        ocb["~/odoo/src/OCB"]
        add["addons/"]
    end
    subgraph stack["Docker Compose"]
        odoo["odoo-dev-lab<br/>Odoo 19 + debugpy"]
        db["postgres-dev-lab<br/>PostgreSQL 17"]
    end
    nav -- "HTTP 8069" --> odoo
    vsc -- "debugpy 5678" --> odoo
    ocb -. "/opt/odoo/src/OCB (solo lectura)" .-> odoo
    add -. "/opt/odoo/src/extra-addons" .-> odoo
    odoo -- "db:5432" --> db
```

*Figura 1. Contenedores, montajes y puertos del laboratorio `odoo-dev-lab`.*

| Servicio | Contenedor | Función | Puertos en tu equipo |
|---|---|---|---|
| `odoo` | `odoo-dev-lab` | Servidor Odoo 19, gestionado con `/etc/init.d/odoo.sh` | `8069` web, `8072` longpolling, `15678` depurador |
| `db` | `postgres-dev-lab` | Base de datos PostgreSQL 17 | `15432` |

Todos los puertos se publican solo en `127.0.0.1`, así que los demás equipos de la red no pueden acceder a tu laboratorio, tampoco al depurador. Las bases de datos se guardan en el volumen `postgres-dev-data` y los adjuntos de Odoo, en `odoo-dev-fs`.

!!! warning "Antes de empezar"
    - `docker compose down -v` elimina los volúmenes y, con ellos, todas las bases de datos y adjuntos. Úsalo solo si quieres empezar desde cero.
    - Crea `odoo.conf` **antes** de arrancar el stack. Si no existe, Docker crea en su lugar un directorio vacío con ese nombre y Odoo no arranca.
    - Lo que cambias desde el menú Técnico se guarda directamente en la base de datos. No modifiques las vistas, acciones ni permisos originales de Odoo: crea registros nuevos, como se indica en la práctica.
    - No modifiques las fuentes OCB de `~/odoo/src/OCB`. En la práctica solo las abres para leerlas y poner puntos de ruptura.
    - Este laboratorio usa los mismos puertos que `odoo-ai-lab` de la unidad 5. No tengas los dos en marcha a la vez.

## Puesta en marcha

El laboratorio está en la carpeta `laboratorios/odoo-dev-lab/` del repositorio de la unidad. Todas las órdenes de la práctica se ejecutan en tu equipo desde esa carpeta:

```bash title="anfitrión"
cd laboratorios/odoo-dev-lab
```

El stack necesita dos archivos que no están en Git: `.env`, con las variables de Docker Compose, y `odoo.conf`, con la configuración de Odoo. Los ejemplos ya funcionan juntos, así que basta con copiarlos:

```bash title="anfitrión"
cp .env.example .env
cp odoo.conf.example odoo.conf
```

Si las fuentes OCB 19 no están en `~/odoo/src/OCB`, indica su ruta en la variable `ODOO_SRC` de `.env`.

Valida la configuración y arranca el stack. La primera vez, `--build` construye la imagen de desarrollo, que añade `debugpy` y el script `odoo.sh` a la imagen base:

```bash title="anfitrión"
docker compose config
docker compose up -d --build
docker compose ps
```

`docker compose ps` debe mostrar `odoo-dev-lab` y `postgres-dev-lab` en ejecución.

**Comprueba:** `http://127.0.0.1:8069` responde en el navegador.

Órdenes de gestión del laboratorio:

| Orden | Para qué sirve |
|---|---|
| `docker compose ps` | Ver qué servicios están en marcha |
| `docker compose logs -f odoo` | Seguir el log de Odoo (`Ctrl+C` deja de seguirlo sin parar nada) |
| `docker compose exec odoo /etc/init.d/odoo.sh restart` | Reiniciar Odoo dentro del contenedor tras cambiar código Python |
| `docker compose exec odoo /etc/init.d/odoo.sh status` | Ver si el proceso de Odoo está en marcha y con qué orden se lanzó |
| `docker compose stop` / `docker compose start` | Detener el laboratorio y continuar más tarde |

!!! tip "Dejar la práctica a medias"
    `docker compose stop` detiene los contenedores y `docker compose start` los vuelve a arrancar con todo su estado. Aunque elimines los contenedores con `docker compose down`, la base de datos sigue en su volumen y tu módulo en `addons/`. Al volver, ejecuta `docker compose up -d`. El depurador se desconecta cada vez que Odoo se reinicia: vuelve a conectarlo desde Visual Studio Code.

## Modo desarrollador y elementos de Odoo

El modo desarrollador muestra herramientas avanzadas que la interfaz normal oculta. Con él verás que cada pantalla se construye con registros: una acción, unas vistas y un modelo.

### Paso 1. Crea la base de datos de la práctica

Crea la base de datos `sxe_u4` con el módulo Contactos (`contacts`) y datos de demostración. Usa una instancia puntual de Odoo con la misma configuración que el servidor:

```bash title="anfitrión"
docker compose exec -u odoo odoo \
  python3 /opt/odoo/src/OCB/odoo-bin --config=/opt/odoo/odoo.conf \
  -d sxe_u4 --with-demo -i contacts --stop-after-init
```

- `-u odoo` (de `docker compose exec`) ejecuta la orden con el usuario `odoo`, el mismo que usa el servidor.
- `-d sxe_u4` indica la base de datos; si no existe, se crea.
- `--with-demo` carga los datos de demostración, que en Odoo 19 no se instalan por defecto.
- `-i contacts` instala el módulo y sus dependencias, y `--stop-after-init` termina la instancia al acabar.

La instancia escribe en el log del servidor. Revisa el final:

```bash title="anfitrión"
docker compose logs --tail=50 odoo
```

**Comprueba:** en `http://127.0.0.1:8069` puedes entrar en `sxe_u4` con el usuario `admin` y la contraseña `admin`, y aparece la aplicación **Contacts**.

La base de datos está en inglés, el idioma por defecto, así que los menús se llaman igual que en el XML de OCB y es fácil localizarlos en el código.

### Paso 2. Activa el modo desarrollador

Activa el modo desarrollador de una de estas formas:

- En **Settings**, baja hasta la sección **Developer Tools** y pulsa **Activate the developer mode**.
- Añade `?debug=1` al final de la dirección, por ejemplo `http://127.0.0.1:8069/odoo?debug=1`. Con `?debug=0` se desactiva.

**Comprueba:** en la barra superior aparece el icono del bicho (menú de depuración) y en **Settings** aparece el menú **Technical**.

### Paso 3. Recorre el menú de depuración desde un contacto

Abre **Contacts**, entra en cualquier contacto y despliega el menú de depuración. Sus opciones dependen de la pantalla; en un formulario encontrarás, entre otras:

| Opción | Qué muestra | Modelo del registro |
|---|---|---|
| **Action** | La acción que ha abierto la pantalla | `ir.actions.act_window` |
| **Fields** | Los campos del modelo `res.partner` | `ir.model.fields` |
| **Model** | La definición del modelo | `ir.model` |
| **View** | La vista de formulario que se está mostrando | `ir.ui.view` |
| **Access Rights** | Los derechos de acceso sobre el modelo | `ir.model.access` |
| **Record Rules** | Las reglas de registro del modelo | `ir.rule` |
| **Metadata** | El ID del registro, su identificador externo (XML ID) y quién lo creó y modificó | `ir.model.data` |

Abre **Action** y anota el modelo de destino (`res_model`), los modos de vista (`view_mode`) y, con **Metadata**, su identificador externo. Abre después **View** y localiza el campo `website` en el XML.

**Comprueba:** la acción tiene como modelo `res.partner` y su identificador externo es `contacts.action_contacts`; la vista de formulario es `res.partner.form`.

### Paso 4. Localiza los mismos elementos en el menú Technical

El menú **Settings > Technical** agrupa por tipo todos esos registros. Recorre estas entradas y, en cada una, busca lo relacionado con `res.partner`:

| Entrada del menú | Elementos |
|---|---|
| **Database Structure > Models** y **Fields** | Modelos y sus campos |
| **User Interface > Views** y **Menu Items** | Vistas y menús |
| **Actions > Window Actions** y **Server Actions** | Acciones |
| **Security > Access Rights** y **Record Rules** | Derechos de acceso y reglas de registro |
| **Sequences & Identifiers > External Identifiers** | Identificadores externos |

Los usuarios y los grupos están en **Settings > Users & Companies > Users** y **Groups**. Abre el usuario `admin` y revisa sus permisos.

En **Record Rules**, filtra por el modelo **Contact** y abre la regla `res.partner company`. Su campo **Domain** es la condición que debe cumplir cada contacto para que un usuario pueda verlo cuando trabaja con varias compañías.

**Comprueba:** en **Menu Items** encuentras el menú **Contacts / Contacts** y su campo **Action** apunta a la acción que viste en el paso anterior.

## Todo está en la base de datos

Lo que has visto en el menú Technical son tablas de PostgreSQL. Vas a consultarlas con `psql`, el cliente que incluye el contenedor `db`. El ORM traduce el nombre de cada modelo a una tabla cambiando los puntos por guiones bajos (el modelo `ir.ui.view` se guarda en `ir_ui_view`), salvo cuando el modelo define otro nombre de tabla, como las acciones de ventana (`ir_act_window`).

Los campos traducibles, como el nombre de un menú, se guardan en formato JSON con un valor por idioma. Por eso las consultas usan `name->>'en_US'` para obtener el texto en inglés.

### Paso 5. Consulta los modelos y los módulos instalados

Cuenta los modelos registrados y lista los relacionados con contactos:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "SELECT count(*) FROM ir_model;"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT model, name->>'en_US' AS descripcion, state
  FROM ir_model WHERE model LIKE 'res.partner%' ORDER BY model;"
```

La columna `state` vale `base` en los modelos definidos en Python. Consulta después qué módulos están instalados:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT name, latest_version FROM ir_module_module
  WHERE state = 'installed' ORDER BY name;"
```

**Comprueba:** `base`, `web`, `mail` y `contacts` figuran como instalados. `mail` lo ha instalado Odoo porque `contacts` depende de él.

### Paso 6. Sigue la cadena menú, acción y vistas

Busca el menú **Contacts** de la aplicación Contactos. Su columna `action` guarda una referencia con el formato `modelo,id`:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT id, name->>'en_US' AS menu, action FROM ir_ui_menu
  WHERE parent_id = (SELECT res_id FROM ir_model_data
                     WHERE module = 'contacts' AND name = 'menu_contacts');"
```

Consulta ahora las acciones de ventana del modelo `res.partner` y localiza la que tiene el `id` que indicaba el menú:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT id, name->>'en_US' AS accion, res_model, view_mode
  FROM ir_act_window WHERE res_model = 'res.partner' ORDER BY id;"
```

Por último, lista las vistas de formulario del modelo. Las que tienen `inherit_id` son vistas heredadas que otros módulos usan para modificar la original:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT id, name, mode, inherit_id FROM ir_ui_view
  WHERE model = 'res.partner' AND type = 'form' ORDER BY id;"
```

La arquitectura XML de cada vista está en la columna `arch_db`. Muestra las primeras líneas de la vista `res.partner.form`:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -At -c "
  SELECT arch_db->>'en_US' FROM ir_ui_view
  WHERE id = (SELECT res_id FROM ir_model_data
              WHERE module = 'base' AND name = 'view_partner_form');" | head -20
```

Compáralas con el archivo del que procede, `odoo/addons/base/views/res_partner_views.xml` de las fuentes OCB.

**Comprueba:** has relacionado el menú **Contacts** con la acción `Contacts`, el modelo `res.partner` y su vista `res.partner.form`.

### Paso 7. Consulta los permisos y las reglas de registro

Los derechos de acceso conceden operaciones sobre un modelo completo a un grupo. Si el grupo está vacío, el derecho se aplica a todos los usuarios:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT a.name, g.name->>'en_US' AS grupo,
         a.perm_read, a.perm_write, a.perm_create, a.perm_unlink
  FROM ir_model_access a
  JOIN ir_model m ON m.id = a.model_id
  LEFT JOIN res_groups g ON g.id = a.group_id
  WHERE m.model = 'res.partner';"
```

Las reglas de registro filtran, después, qué registros concretos del modelo se pueden tratar:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT r.name, r.domain_force FROM ir_rule r
  JOIN ir_model m ON m.id = r.model_id
  WHERE m.model = 'res.partner';"
```

**Comprueba:** reconoces en la salida la regla `res.partner company` que abriste en el paso 4, con el mismo dominio.

### Paso 8. Resuelve un identificador externo

Un identificador externo (XML ID) tiene la forma `módulo.nombre` y permite referirse a un registro sin conocer su `id` en la base de datos. Odoo no añade una columna para él en cada tabla: lo guarda en `ir_model_data`, junto con el modelo y el `id` del registro:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT module, name, model, res_id FROM ir_model_data
  WHERE module = 'contacts' ORDER BY model, name;"
```

**Comprueba:** el `res_id` de `action_contacts` coincide con el `id` de la acción que encontraste en el paso 6.

## Información del entorno para el desarrollador

### Paso 9. Revisa la configuración, el log y los montajes

Muestra la configuración con la que arranca Odoo y las líneas del log que la resumen:

```bash title="anfitrión"
docker compose exec odoo cat /opt/odoo/odoo.conf
docker compose logs odoo | grep -E "Odoo version|addons paths|database:"
```

`addons_path` contiene dos carpetas: `/opt/odoo/src/OCB/addons`, con los módulos de OCB, y `/opt/odoo/src/extra-addons`, que es tu carpeta `addons/`. La línea `addons paths` del log muestra las rutas que Odoo usa de verdad: añade la de los módulos del núcleo (`/opt/odoo/src/OCB/odoo/addons`) y una carpeta de datos, y omite `extra-addons`. Odoo descarta una carpeta de módulos que todavía no contiene ninguno, y lo avisa con un `WARNING ... invalid addons directory '/opt/odoo/src/extra-addons', skipped`. Cuando crees tu módulo y reinicies el servidor, la ruta aparecerá.

Comprueba qué orden ejecuta el servidor:

```bash title="anfitrión"
docker compose exec odoo /etc/init.d/odoo.sh status
```

**Comprueba:** la línea de órdenes del proceso incluye `-m debugpy --listen 0.0.0.0:5678`. Ese es el depurador al que te conectarás más adelante.

### Paso 10. Explora el ORM con `odoo-bin shell`

`odoo-bin shell` arranca Odoo como una consola de Python con la variable `env` preparada para usar el ORM. Ábrela en un terminal, porque es interactiva:

```bash title="anfitrión"
docker compose exec -u odoo odoo \
  python3 /opt/odoo/src/OCB/odoo-bin shell --config=/opt/odoo/odoo.conf -d sxe_u4
```

Escribe estas órdenes una a una y observa el resultado:

```python title="odoo-bin shell"
env.uid
env['ir.model'].search_count([])
empresas = env['res.partner'].search([('is_company', '=', True)], limit=5)
empresas.mapped('name')
vista = env.ref('base.view_partner_form')
vista.name, vista.model, vista.type
print(vista.arch[:300])
env['ir.model.data'].search([('module', '=', 'contacts'), ('model', '=', 'ir.ui.menu')]).mapped('name')
```

- `env.uid` vale `1`: el shell trabaja con el superusuario, `OdooBot`.
- `search` devuelve un recordset y `mapped` extrae un campo de todos sus registros.
- `env.ref` busca un registro por su identificador externo, igual que hiciste con SQL en el paso 8.

El shell trabaja dentro de una transacción: al salir se deshacen los cambios que no hayas confirmado con `env.cr.commit()`. En esta práctica no lo uses. Sal con `exit()`.

**Comprueba:** `search_count` sobre `ir.model` devuelve el mismo número que la consulta SQL del paso 5.

## Depuración remota con debugpy

El script `odoo.sh` arranca Odoo con `python3 -m debugpy --listen 0.0.0.0:5678`. `debugpy` deja que el servidor funcione con normalidad y espera conexiones de un depurador en el puerto `5678` del contenedor, publicado en `127.0.0.1:15678`. Visual Studio Code puede conectarse a él, detener Odoo en un punto de ruptura e inspeccionar sus variables.

Cualquiera que se conecte a ese puerto puede ejecutar código en el proceso depurado. Por eso el laboratorio lo publica solo en `127.0.0.1`.

### Paso 11. Crea la configuración de depuración

Abre en Visual Studio Code **la carpeta `laboratorios/odoo-dev-lab/`**. Las configuraciones de depuración se guardan en `.vscode/launch.json`, dentro de la carpeta abierta. Créalo con esta orden:

```bash title="anfitrión"
mkdir -p .vscode
cat > .vscode/launch.json <<'EOF'
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Odoo (odoo-dev-lab)",
      "type": "debugpy",
      "request": "attach",
      "connect": { "host": "127.0.0.1", "port": 15678 },
      "pathMappings": [
        { "localRoot": "${workspaceFolder}/addons", "remoteRoot": "/opt/odoo/src/extra-addons" },
        { "localRoot": "${userHome}/odoo/src/OCB", "remoteRoot": "/opt/odoo/src/OCB" }
      ],
      "justMyCode": false
    }
  ]
}
EOF
```

- `"request": "attach"` conecta el depurador a un proceso que ya está en marcha, en lugar de lanzarlo.
- `connect` indica la dirección y el puerto publicados por el contenedor.
- `pathMappings` relaciona cada ruta del contenedor con la misma carpeta en tu equipo. Sin ella, Visual Studio Code no sabría qué archivo local corresponde al código que ejecuta Odoo. Si tus fuentes OCB no están en `~/odoo/src/OCB`, cambia la segunda entrada.
- `"justMyCode": false` permite detenerse también fuera de tu propio código.

**Comprueba:** en la vista **Run and Debug** (`Ctrl+Shift+D`) aparece la configuración **Odoo (odoo-dev-lab)**.

### Paso 12. Detén Odoo al crear un contacto

Si aún no la tienes, instala en Visual Studio Code la extensión **Python Debugger** (`ms-python.debugpy`) desde la vista **Extensions** (`Ctrl+Shift+X`); sin ella no puede conectarse a `debugpy`.

Selecciona **Odoo (odoo-dev-lab)** y pulsa `F5`. La vista **Call Stack** mostrará los hilos del servidor.

Abre con **File > Open File** el archivo `~/odoo/src/OCB/odoo/addons/base/models/res_partner.py`. Busca `def create(self, vals_list)` dentro de la clase `ResPartner` y haz clic en el margen izquierdo de la primera línea del cuerpo del método para poner un punto de ruptura.

En el navegador, crea un contacto nuevo y guárdalo. El navegador se queda esperando y Visual Studio Code se detiene en el punto de ruptura. En la vista **Variables** examina `vals_list`, la lista de diccionarios con los valores que envía el formulario. En la **Debug Console** puedes evaluar expresiones en ese punto:

```python title="Debug Console"
self._name
self.env.user.name
vals_list[0].get('name')
self.env['ir.model'].search_count([])
```

Pulsa `F5` para que Odoo continúe y quita el punto de ruptura.

**Comprueba:** `self.env.user.name` devuelve el usuario con el que has entrado en el navegador (con los datos de demostración, `admin` se llama `Mitchell Admin`), no el superusuario `OdooBot` del shell, y el contacto queda guardado al continuar.

## Desarrollo apoyado en la interfaz

El modo desarrollador permite añadir campos y vistas sin escribir un módulo. Sirve para hacer prototipos, pero el resultado solo existe en la base de datos.

### Paso 13. Crea un campo personalizado

En **Settings > Technical > Database Structure > Fields**, crea un campo con estos datos y guárdalo:

| Campo | Valor |
|---|---|
| **Field Name** | `x_aficion` |
| **Field Label** | `Afición` |
| **Model** | `Contact` (`res.partner`) |
| **Field Type** | `char` |

Los campos creados desde la interfaz tienen que empezar por `x_`; Odoo rechaza otro nombre.

**Comprueba:** en **Settings > Technical > Database Structure > Models**, el modelo `res.partner` muestra `x_aficion` en su lista de campos.

### Paso 14. Muestra el campo con una vista heredada

No edites la vista original: crea una vista heredada que la modifique. En **Settings > Technical > User Interface > Views**, crea una vista con estos datos:

| Campo | Valor |
|---|---|
| **View Name** | `res.partner.form.aficion` |
| **View Type** | `Form` |
| **Model** | `res.partner` |
| **Inherited View** | `res.partner.form` |
| **View inheritance mode** | `Extension View` |

El modo `Extension View` hace que la vista heredada se aplique siempre sobre la original. Si la dejas como `Base view`, el cambio no se muestra en el formulario por defecto.

En la arquitectura de la vista escribe este fragmento. La expresión XPath localiza el campo `website` de la vista original y `position="after"` inserta el campo nuevo a continuación:

```xml title="Architecture"
<xpath expr="//field[@name='website']" position="after">
    <field name="x_aficion"/>
</xpath>
```

Guarda la vista y recarga el formulario de un contacto.

**Comprueba:** el campo **Afición** aparece debajo de **Website** y puedes guardar un valor en él.

### Paso 15. Comprueba los registros creados

Consulta el campo, la columna que el ORM ha añadido a la tabla y la vista nueva:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT name, ttype, state FROM ir_model_fields
  WHERE model = 'res.partner' AND name = 'x_aficion';"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT column_name, data_type FROM information_schema.columns
  WHERE table_name = 'res_partner' AND column_name = 'x_aficion';"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT v.id, v.name, v.mode, v.inherit_id, d.module, d.name AS xml_id
  FROM ir_ui_view v
  LEFT JOIN ir_model_data d ON d.model = 'ir.ui.view' AND d.res_id = v.id
  WHERE v.name = 'res.partner.form.aficion';"
```

El campo tiene `state` igual a `manual`, a diferencia de los definidos en Python (`base`). La vista tiene `mode` igual a `extension` y no tiene módulo ni identificador externo: no pertenece a ningún módulo, así que no se puede instalar en otra base de datos. Para eso hay que escribir un módulo, que es lo que harás a continuación.

**Comprueba:** la columna `x_aficion` existe en `res_partner` y la vista no tiene `module` ni `xml_id`.

## Primer módulo de prueba

`odoo-bin scaffold` genera el esqueleto de un módulo con la estructura habitual. La plantilla deja casi todo comentado como ejemplo, y tú lo completarás.

### Paso 16. Genera el esqueleto

Genera el módulo `sxe_prueba` en una carpeta temporal del contenedor y extráelo en `addons/` con `tar`. Así los archivos son tuyos y puedes editarlos, uses Docker con o sin privilegios de root:

```bash title="anfitrión"
docker compose exec -T odoo sh -c \
  'cd /tmp && python3 /opt/odoo/src/OCB/odoo-bin scaffold sxe_prueba /tmp && tar -c sxe_prueba && rm -rf /tmp/sxe_prueba' \
  | tar -x -C addons
find addons/sxe_prueba -type f | sort
```

Revisa `__manifest__.py` y `models/models.py`. El manifiesto declara las dependencias (`depends`) y los archivos que se cargan al instalar (`data`) o solo con datos de demostración (`demo`).

**Comprueba:** existen `__init__.py`, `__manifest__.py` y las carpetas `controllers/`, `demo/`, `models/`, `security/` y `views/`.

### Paso 17. Completa el módulo

Sustituye cinco archivos del esqueleto por sus versiones completas. El manifiesto activa el archivo de permisos, que debe cargarse antes que las vistas:

```bash title="anfitrión"
cat > addons/sxe_prueba/__manifest__.py <<'EOF'
{
    'name': "SXE Prueba",
    'summary': "Módulo de prueba de la unidad 4",
    'author': "Alumnado SXE",
    'version': '0.1',
    'category': 'Uncategorized',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
}
EOF
```

El modelo `sxe_prueba.sxe_prueba` tiene tres campos almacenados y uno calculado. `@api.depends` indica que `value2` se recalcula cuando cambia `value`:

```bash title="anfitrión"
cat > addons/sxe_prueba/models/models.py <<'EOF'
from odoo import api, fields, models


class SxePrueba(models.Model):
    _name = 'sxe_prueba.sxe_prueba'
    _description = 'Registro de prueba'

    name = fields.Char(string='Nombre', required=True)
    value = fields.Integer(string='Valor')
    value2 = fields.Float(string='Porcentaje', compute='_value_pc', store=True)
    description = fields.Text(string='Descripción')

    @api.depends('value')
    def _value_pc(self):
        for record in self:
            record.value2 = float(record.value) / 100
EOF
```

Los derechos de acceso dan a los usuarios internos (`base.group_user`) todas las operaciones sobre el modelo. Sin esta línea, nadie salvo el superusuario podría usarlo:

```bash title="anfitrión"
cat > addons/sxe_prueba/security/ir.model.access.csv <<'EOF'
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_sxe_prueba_sxe_prueba,sxe_prueba.sxe_prueba,model_sxe_prueba_sxe_prueba,base.group_user,1,1,1,1
EOF
```

El archivo de vistas define la vista de lista, la acción de ventana y tres menús: el de la aplicación, una categoría y la entrada que abre la acción. No define un formulario: si no existe, Odoo genera uno por defecto:

```bash title="anfitrión"
cat > addons/sxe_prueba/views/views.xml <<'EOF'
<odoo>
    <record id="sxe_prueba_view_list" model="ir.ui.view">
        <field name="name">sxe_prueba.sxe_prueba.list</field>
        <field name="model">sxe_prueba.sxe_prueba</field>
        <field name="arch" type="xml">
            <list>
                <field name="name"/>
                <field name="value"/>
                <field name="value2"/>
            </list>
        </field>
    </record>

    <record id="sxe_prueba_action" model="ir.actions.act_window">
        <field name="name">Registros de prueba</field>
        <field name="res_model">sxe_prueba.sxe_prueba</field>
        <field name="view_mode">list,form</field>
    </record>

    <menuitem id="menu_root" name="SXE Prueba"/>
    <menuitem id="menu_registros" name="Registros" parent="menu_root"/>
    <menuitem id="menu_registros_lista" name="Lista" parent="menu_registros"
              action="sxe_prueba_action"/>
</odoo>
EOF
```

Los datos de demostración crean cinco registros:

```bash title="anfitrión"
cat > addons/sxe_prueba/demo/demo.xml <<'EOF'
<odoo>
    <record id="registro_1" model="sxe_prueba.sxe_prueba">
        <field name="name">Registro 1</field>
        <field name="value">10</field>
    </record>
    <record id="registro_2" model="sxe_prueba.sxe_prueba">
        <field name="name">Registro 2</field>
        <field name="value">20</field>
    </record>
    <record id="registro_3" model="sxe_prueba.sxe_prueba">
        <field name="name">Registro 3</field>
        <field name="value">30</field>
    </record>
    <record id="registro_4" model="sxe_prueba.sxe_prueba">
        <field name="name">Registro 4</field>
        <field name="value">40</field>
    </record>
    <record id="registro_5" model="sxe_prueba.sxe_prueba">
        <field name="name">Registro 5</field>
        <field name="value">50</field>
    </record>
</odoo>
EOF
```

`views/templates.xml` y `controllers/` se quedan como los generó `scaffold`: su contenido está comentado y no afecta a la instalación.

**Comprueba:** cada archivo XML y CSV del módulo aparece en `data` o en `demo` del manifiesto.

### Paso 18. Instala el módulo

Instala el módulo en `sxe_u4` y reinicia el servidor para que cargue el código Python nuevo:

```bash title="anfitrión"
docker compose exec -u odoo odoo \
  python3 /opt/odoo/src/OCB/odoo-bin --config=/opt/odoo/odoo.conf \
  -d sxe_u4 -i sxe_prueba --stop-after-init
docker compose exec odoo /etc/init.d/odoo.sh restart
docker compose logs --tail=50 odoo
```

Como `sxe_u4` se creó con datos de demostración, la instalación carga también `demo/demo.xml`.

Si hay un error, lee el traceback desde el final: la última línea dice qué ha fallado. Corrige el archivo y repite la orden con `-u` en lugar de `-i`.

**Comprueba:** al recargar el navegador aparece la aplicación **SXE Prueba**, con cinco registros en **Registros > Lista**, y la línea `addons paths` del log ya incluye `/opt/odoo/src/extra-addons`.

### Paso 19. Examina lo que ha creado el módulo

Consulta los identificadores externos del módulo:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "
  SELECT model, name, res_id FROM ir_model_data
  WHERE module = 'sxe_prueba' ORDER BY model, name;"
```

Hay un registro por elemento: el modelo, sus campos (incluidos los automáticos, como `create_date`), la vista, la acción, los menús, el derecho de acceso y los cinco registros de demostración. A diferencia de la vista del paso 14, todos pertenecen al módulo `sxe_prueba` y se reconstruyen en cualquier base de datos al instalarlo. El ORM ha creado además la tabla del modelo:

```bash title="anfitrión"
docker compose exec -T db psql -U odoo -d sxe_u4 -c "SELECT id, name, value, value2 FROM sxe_prueba_sxe_prueba;"
```

**Comprueba:** la tabla `sxe_prueba_sxe_prueba` contiene los cinco registros, con `value2` igual a `value` dividido entre 100.

### Paso 20. Depura el cálculo de un campo del módulo

El reinicio del paso 18 desconectó el depurador. Vuelve a conectarlo con `F5` en Visual Studio Code.

Abre `addons/sxe_prueba/models/models.py` y pon un punto de ruptura en la línea `record.value2 = float(record.value) / 100`. En el navegador, abre un registro de **SXE Prueba**, cambia su **Valor** y guarda.

**Comprueba:** la ejecución se detiene en tu método. En **Variables** aparecen `record` y `self`, y en la **Debug Console** `record.value` devuelve el valor nuevo. Pulsa `F5` para continuar.

## Verificación final

- [ ] `docker compose ps` muestra `odoo-dev-lab` y `postgres-dev-lab` en ejecución.
- [ ] El modo desarrollador está activo en `sxe_u4` y localizas la acción, la vista, los derechos de acceso y las reglas de registro de `res.partner`.
- [ ] Las consultas SQL relacionan el menú **Contacts** con su acción y su vista, y resuelven el identificador externo `contacts.action_contacts`.
- [ ] `odoo-bin shell` devuelve el número de modelos y el registro de `base.view_partner_form`.
- [ ] Visual Studio Code se detiene en `ResPartner.create` al crear un contacto.
- [ ] El campo `x_aficion` aparece en el formulario de contacto gracias a la vista heredada `res.partner.form.aficion`.
- [ ] El módulo `sxe_prueba` está instalado y sus elementos figuran en `ir_model_data`.
- [ ] Visual Studio Code se detiene en `_value_pc` al cambiar el valor de un registro de prueba.

## Ejercicios propuestos

### Ejercicio 1. Las etiquetas de contacto

Localiza en la interfaz y en la base de datos la vista de formulario, la acción y el menú del modelo de etiquetas de contacto (`res.partner.category`).

??? tip "Pista"
    En el modo desarrollador, abre el menú de configuración de **Contacts** y usa el menú de depuración. Después filtra `ir_model_data` por `model` y por el nombre del modelo.

### Ejercicio 2. Un formulario propio

Añade al módulo `sxe_prueba` una vista de formulario propia y un campo de tipo fecha, y actualiza el módulo.

??? tip "Pista"
    Sigue la estructura genérica de una vista de formulario de la documentación de registros de vistas. Un campo nuevo exige actualizar el módulo con `-u` y reiniciar el servidor.

### Ejercicio 3. Qué recibe `write`

Pon un punto de ruptura en el método `write` de `res.partner` y averigua qué valores recibe al cambiar el teléfono de un contacto.

??? tip "Pista"
    El método está en la misma clase que `create`.

## Qué debes entregar

- La carpeta `addons/sxe_prueba/` completa.
- Una captura de Visual Studio Code detenido en un punto de ruptura, con las variables visibles.
- Una captura del formulario de contacto con el campo **Afición**.
- La salida de las consultas SQL de los apartados «Todo está en la base de datos» y «Primer módulo de prueba».

## Limpieza

Para detener el laboratorio sin perder nada:

```bash title="anfitrión"
docker compose stop
```

Para eliminar los contenedores y la red, conservando las bases de datos y los adjuntos en sus volúmenes:

```bash title="anfitrión"
docker compose down
```

La siguiente orden elimina también los volúmenes y, con ellos, todas las bases de datos y adjuntos del laboratorio. Ejecútala solo si quieres empezar desde cero:

```bash title="anfitrión"
docker compose down -v
```

## Documentación oficial

- [Modo desarrollador](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html): activación y desactivación.
- [Tutorial Server Framework 101](https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101.html): arquitectura, primer módulo, modelos, seguridad y primera interfaz (capítulos 1 a 5).
- [Preparación del entorno de desarrollo](https://www.odoo.com/documentation/19.0/developer/tutorials/setup_guide.html): arranque con `odoo-bin`, acceso y depuración de Python.
- [Seguridad](https://www.odoo.com/documentation/19.0/developer/reference/backend/security.html): derechos de acceso y reglas de registro.
- [Acciones](https://www.odoo.com/documentation/19.0/developer/reference/backend/actions.html): acciones de ventana.
- [Registros de vistas](https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_records.html): estructura de una vista y herencia.
- [Definir datos del módulo](https://www.odoo.com/documentation/19.0/developer/tutorials/define_module_data.html): identificadores externos e `ir.model.data`.
- [API RPC externa](https://www.odoo.com/documentation/19.0/developer/reference/external_rpc_api.html): `ir.model` e `ir.model.fields`, modelos y campos personalizados.
- [Interfaz de línea de comandos](https://www.odoo.com/documentation/19.0/developer/reference/cli.html): opciones `-d`, `-i`, `-u`, `--with-demo` y `--stop-after-init`, y órdenes `shell` y `scaffold`.
- [Depuración de Python en Visual Studio Code](https://code.visualstudio.com/docs/python/debugging): configuraciones `attach` y depuración remota.
- [debugpy](https://github.com/microsoft/debugpy): opciones `--listen` y `--wait-for-client`.
