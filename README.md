
# Defrost ❄️

Defrost es una herramienta CLI y librería Python para automatizar la restauración de objetos archivados en frío (Glacier, Deep Archive) dentro de Amazon S3. Permite solicitar la restauración de todos los objetos bajo un prefijo específico de un bucket, facilitando la gestión de grandes volúmenes de datos almacenados en clases de almacenamiento de bajo costo.

## Instalación

Instalación en entorno local:

```bash
pip install -r requirements.txt
```

O bien, para instalar como paquete y habilitar el comando `defrost-cli`:

```bash
pip install .
```

## Desinstalación

Si instalaste con pip:

```bash
pip uninstall defrost
```

## Uso

### Como CLI (recomendado)

```bash
defrost-cli --bucket NOMBRE_BUCKET --prefix "ruta/del/prefijo/"
```

### Como script Python

```bash
python -m defrost.main --bucket NOMBRE_BUCKET --prefix "ruta/del/prefijo/"
```

### Ejemplo completo

```bash
defrost-cli --bucket mi-bucket --prefix "archivos/2023/"
```

## Requisitos de ejecución

- Credenciales AWS configuradas en el entorno (por ejemplo, variables de entorno o perfil en `~/.aws/credentials`).
- Permisos sobre S3 para listar objetos, consultar metadatos y solicitar restauraciones (`s3:ListBucket`, `s3:HeadObject`, `s3:RestoreObject`).

## Argumentos disponibles

- `--bucket` (**requerido**): Nombre del bucket S3 donde se encuentran los objetos.
- `--prefix` (**requerido**): Prefijo o ruta dentro del bucket cuyos objetos se desean restaurar.

## ¿Qué hace Defrost?

Por cada objeto bajo el prefijo indicado, Defrost:

- Detecta si está en clase GLACIER o DEEP_ARCHIVE y solicita su restauración (7 días, tier Standard).
- Informa si el objeto ya está disponible o si la restauración está en curso.
- Muestra el estado del proceso por consola.

## Parámetros actuales de restauración

- Duración de restauración: 7 días.
- Tier de restauración: Standard.
- Estos valores están fijos en la implementación actual.

## Tests

Ejecutar tests:

```bash
pytest tests
```

También puedes usar el script auxiliar incluido en el proyecto:

```bash
./scripts/run_defrost.sh
```

## Estructura del proyecto

El código principal se encuentra en la carpeta `defrost/`, mientras que los tests, scripts y archivos auxiliares están organizados por carpetas temáticas.
