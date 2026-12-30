# Practica 8: Transformada inversa

La práctica genera 10 000 valores uniformes y los transforma a distribuciones
exponenciales para `lambda = 0.5`, `1.0` y `2.0`. Ambas implementaciones siguen
el patrón MVC; la generación y las estadísticas están separadas de los reportes
y las gráficas.

## Python

Requiere Python 3.9 o posterior.

```bash
cd Python
python -m pip install -r MVC/requirements.txt
python -m MVC.main
```

Las tres gráficas PNG se guardan en `Python/MVC/outputs/`.

## Java

Requiere JDK 17 o posterior. Ejecuta los comandos desde la carpeta `Java`:

```bash
mkdir -p build/java
javac -d build/java $(find MVC/src/main/java -name '*.java')
java -cp build/java practica8.Main
```

Las tres gráficas PNG se guardan en `MVC/outputs/` (es decir, `Java/MVC/outputs/`).

Las dos versiones usan una semilla fija para que los resultados de cada
implementación sean reproducibles.
