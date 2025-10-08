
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

## Argumentos disponibles

- `--bucket` (**requerido**): Nombre del bucket S3 donde se encuentran los objetos.
- `--prefix` (**requerido**): Prefijo o ruta dentro del bucket cuyos objetos se desean restaurar.

## ¿Qué hace Defrost?

Por cada objeto bajo el prefijo indicado, Defrost:

- Detecta si está en clase GLACIER o DEEP_ARCHIVE y solicita su restauración (7 días, tier Standard).
- Informa si el objeto ya está disponible o si la restauración está en curso.
- Registra el proceso en consola y en `logs/defrost.log`.

## Estructura del proyecto

El código principal se encuentra en la carpeta `defrost/`, mientras que los tests, scripts y archivos auxiliares están organizados por carpetas temáticas.
