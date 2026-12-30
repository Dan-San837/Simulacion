# Simulacion de aceptacion-rechazo

Aplicacion de consola en Python para simular el metodo de aceptacion-rechazo,
mostrar los resultados de cada ejecucion y guardar una curva de densidad junto
con el histograma de las muestras aceptadas.

## Requisitos

- Python 3.10 o superior
- pip

## Preparar el entorno

Desde la carpeta del proyecto, crea y activa un entorno virtual e instala las
dependencias:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

En Windows (PowerShell), activa el entorno con:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Ejecutar

La ejecucion predeterminada realiza las tres simulaciones requeridas (1 000,
5 000 y 10 000 candidatos) para la densidad objetivo `f(x) = 2x`:

```bash
python -m simulacion
```

La tabla de resultados se muestra en la terminal. Se guardan tres graficas PNG
en la carpeta `graficas/`; cada archivo contiene la curva de la densidad
objetivo y el histograma de las muestras aceptadas.

### Opciones

Elegir la distribucion cuadratica complementaria `f(x) = 3x^2`:

```bash
python -m simulacion --distribucion cuadratica
```

Ejecutar ambas distribuciones:

```bash
python -m simulacion --distribucion ambas
```

Cambiar los tamanos de muestra, la semilla aleatoria o la carpeta de salida:

```bash
python -m simulacion --conteos 1000 5000 10000 --semilla 42 --salida graficas
```

Guardar las graficas como JPEG en lugar de PNG:

```bash
python -m simulacion --formato jpeg
```

Las eficiencias experimentales se comparan con la eficiencia teorica
correspondiente (50 % para `2x` y 33.33 % para `3x^2`). La semilla
predeterminada es `42` para que la ejecucion sea reproducible.
