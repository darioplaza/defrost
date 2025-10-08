#!/bin/bash

# Establece el directorio del proyecto como raíz del PYTHONPATH
export PYTHONPATH=$(pwd)

# Ejecuta los tests
pytest tests "$@"