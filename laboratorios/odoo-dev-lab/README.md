# Odoo Dev Lab — Laboratorio de exploración de Odoo 19

Laboratorio de la unidad 4 para explorar Odoo 19 como desarrollador: modo desarrollador, base de datos, `odoo-bin shell`, depuración remota con `debugpy` y un primer módulo de prueba. Es la carpeta `laboratorios/odoo-dev-lab/` del repositorio de la unidad; todas las órdenes se ejecutan desde ella.

```bash
cd laboratorios/odoo-dev-lab
```

## Servicios

| Servicio | Contenedor | Imagen | Puertos (solo en `127.0.0.1`) |
|---|---|---|---|
| `odoo` | `odoo-dev-lab` | `ODOO_IMAGE`, construida desde `odoo/Dockerfile` sobre `ODOO_BASE_IMAGE` | `8069` web, `8072` longpolling, `15678` depurador `debugpy` |
| `db` | `postgres-dev-lab` | `POSTGRES_IMAGE` | `15432` PostgreSQL |

Los datos persisten en los volúmenes `postgres-dev-data` (bases de datos) y `odoo-dev-fs` (filestore). El laboratorio usa los mismos puertos que el de la unidad 5 (`odoo-ai-lab`): no arranques los dos a la vez.

## Montajes

| Equipo | Contenedor | Uso |
|---|---|---|
| `${ODOO_SRC}` (por defecto `~/odoo/src/OCB`) | `/opt/odoo/src/OCB` | Fuentes OCB 19, en solo lectura |
| `./addons` | `/opt/odoo/src/extra-addons` | Módulos propios |
| `./odoo.conf` | `/opt/odoo/odoo.conf` | Configuración de Odoo |

## Estructura

```text
laboratorios/odoo-dev-lab/
├── README.md
├── .gitignore
├── docker-compose.yml
├── .env.example
├── odoo.conf.example
├── odoo/
│   ├── Dockerfile      # imagen de desarrollo: añade debugpy y odoo.sh
│   └── odoo.sh         # arranca, para y reinicia Odoo dentro del contenedor
└── addons/
    └── .gitkeep
```

## Puesta en marcha

Crea `.env` y `odoo.conf` **antes** de arrancar el stack. Si `odoo.conf` no existe, Docker crea en su lugar un directorio vacío con ese nombre y Odoo no arranca.

```bash
cp .env.example .env
cp odoo.conf.example odoo.conf
docker compose up -d --build
docker compose ps
docker compose logs -f odoo
```

Si las fuentes OCB 19 no están en `~/odoo/src/OCB`, indica su ruta en `ODOO_SRC` dentro de `.env`. Si cambias la contraseña de la base de datos, cámbiala en `POSTGRES_PASSWORD` (`.env`) y en `db_password` (`odoo.conf`).

## Gestión de Odoo dentro del contenedor

`/etc/init.d/odoo.sh` arranca Odoo como el usuario `odoo` con `python3 -m debugpy --listen 0.0.0.0:5678`, así que el depurador está siempre disponible en el puerto `15678` del equipo:

```bash
docker compose exec odoo /etc/init.d/odoo.sh status
docker compose exec odoo /etc/init.d/odoo.sh restart
```

Otras órdenes del script: `start`, `stop`, `force-restart` y `force-stop`.

## Detener y limpiar

| Orden | Efecto |
|---|---|
| `docker compose stop` / `docker compose start` | Detiene y vuelve a arrancar los contenedores |
| `docker compose down` | Elimina contenedores y red; conserva los volúmenes |
| `docker compose down -v` | Elimina además los volúmenes: se pierden todas las bases de datos |

## Resolución de problemas

- **Odoo no arranca y existe un directorio `odoo.conf`:** se arrancó el stack sin crear antes el archivo. Para el stack, borra el directorio vacío, crea `odoo.conf` y vuelve a arrancar.
- **`docker compose logs odoo` no muestra nada:** comprueba que `odoo.conf` define `logfile = /var/log/odoo/odoo.log` y que el proceso está en marcha con `odoo.sh status`.
- **No conecta con PostgreSQL:** revisa las variables de `.env` y `db_host`, `db_user` y `db_password` en `odoo.conf`.
- **El log avisa de `invalid addons directory '/opt/odoo/src/extra-addons', skipped`:** es normal mientras `addons/` no contenga ningún módulo. Tras crear uno, reinicia Odoo con `odoo.sh restart`.
- **El puerto 8069 está ocupado:** comprueba con `docker ps` que no está en marcha otro laboratorio de Odoo.
