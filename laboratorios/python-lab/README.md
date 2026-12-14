# Python Lab — Laboratorio de fundamentos de Python para Odoo

Laboratorio de la unidad 4 para practicar los fundamentos de Python que se usan al desarrollar módulos de Odoo: variables y tipos, control de flujo, funciones, listas, diccionarios, tuplas, clases, herencia, decoradores y excepciones. Es la carpeta `laboratorios/python-lab/` del repositorio de la unidad; todas las órdenes se ejecutan desde ella.

```bash
cd laboratorios/python-lab
```

## Servicio

| Servicio | Contenedor | Imagen | Puertos |
|---|---|---|---|
| `python` | `python-lab` | `PYTHON_IMAGE` (por defecto `python:3.12-slim`) | Ninguno |

El contenedor no ejecuta ningún programa propio: queda en espera y los ejercicios se lanzan con `docker compose exec`. No usa base de datos ni volúmenes de Docker.

## Montajes

| Equipo | Contenedor | Uso |
|---|---|---|
| `./` (esta carpeta) | `/lab` | Ejercicios, pruebas y comprobador. Lo que editas en tu equipo lo ve el contenedor al momento |
| `${ODOO_SRC}` (por defecto `~/odoo/src/OCB`) | `/opt/odoo/src/OCB` | Fuentes OCB 19, en solo lectura, para leer código real de Odoo |

## Estructura

```text
laboratorios/python-lab/
├── README.md
├── .gitignore
├── .env.example            # opcional: imagen de Python y ruta de OCB
├── docker-compose.yml
├── comprobar.py            # comprobador automático de los ejercicios
├── ejercicios/             # los archivos que completa el alumno
│   ├── __init__.py
│   ├── ej01_variables.py
│   ├── ej02_flujo_funciones.py
│   ├── ej03_listas.py
│   ├── ej04_diccionarios.py
│   ├── ej05_tuplas_dominios.py
│   ├── ej06_clases.py
│   ├── ej07_herencia.py
│   └── ej08_decoradores_excepciones.py
├── pruebas/                # pruebas unittest que usa comprobar.py (no se modifican)
└── soluciones/             # una solución por ejercicio, con el mismo nombre de archivo
```

## Puesta en marcha

```bash
docker compose up -d
docker compose ps
```

Sin `.env` se usan los valores por defecto. Si las fuentes OCB 19 no están en `~/odoo/src/OCB` o quieres otra imagen de Python, copia `.env.example` como `.env` y ajústalo.

## Uso

| Orden | Para qué sirve |
|---|---|
| `docker compose exec python python3` | Abrir el intérprete interactivo (`exit()` o `Ctrl+D` para salir) |
| `docker compose exec python python3 comprobar.py 3` | Comprobar el ejercicio 3 |
| `docker compose exec python python3 comprobar.py` | Comprobar todos los ejercicios |
| `docker compose exec python python3 -i -m ejercicios.ej03_listas` | Cargar un ejercicio y quedarse en el intérprete para probar sus funciones |

Resultados del comprobador: `OK` (correcto), `PENDIENTE` (la función aún lanza `NotImplementedError`), `FALLA` (resultado distinto del esperado; se muestra lo obtenido frente a lo esperado) y `ERROR` (excepción inesperada o archivo que no se puede cargar).

Los ejercicios 7 y 8 importan funciones y clases de los anteriores: hazlos en orden.

La carpeta `soluciones/` tiene una solución de cada ejercicio. Intenta resolverlo antes de mirarla y, cuando la consultes, compárala con tu versión: suele haber más de una forma correcta. Para probar una solución en el intérprete: `docker compose exec python python3 -i -m soluciones.ej03_listas`.

## Detener y limpiar

| Orden | Efecto |
|---|---|
| `docker compose stop` / `docker compose start` | Detiene y vuelve a arrancar el contenedor |
| `docker compose down` | Elimina el contenedor y la red. Tus ejercicios siguen en `ejercicios/` |

## Resolución de problemas

- **`/opt/odoo/src/OCB` está vacío:** las fuentes OCB no están en `~/odoo/src/OCB`. Indica su ruta en `ODOO_SRC` dentro de `.env` y recrea el contenedor con `docker compose up -d`. Si Docker creó un directorio vacío `~/odoo/src/OCB`, propiedad de root, bórralo.
- **`ERROR` al cargar un ejercicio:** hay un error de sintaxis, de sangría o de importación en el archivo. El comprobador muestra el archivo, la línea y la causa.
- **Los ejercicios 7 u 8 dan `PENDIENTE` o `ERROR` aunque estén hechos:** revisa antes los ejercicios 5 y 7, de los que importan código.
