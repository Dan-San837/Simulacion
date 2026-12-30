# Simulación por aceptación-rechazo (Práctica 9)

## 1. Descripción del proyecto

- **Objetivo:** Aplicar el método de aceptación-rechazo para generar muestras aleatorias de la densidad objetivo $f(x) = 2x$ en el intervalo $[0,1]$ y, opcionalmente, de $f(x) = 3x^2$.
- **Propósito:** Comparar la eficiencia experimental del algoritmo con la eficiencia teórica $1/M$ y observar que el histograma de las muestras aceptadas se aproxima a la densidad objetivo.
- **Problema resuelto:** Automatizar la simulación para distintos tamaños de muestra, presentar una tabla con candidatos, aceptados, rechazados, eficiencia y diferencia respecto a la eficiencia teórica, y guardar una gráfica con la curva de densidad y el histograma de las muestras aceptadas.

### Fundamento teórico

Se usa una propuesta uniforme $g(x) = 1$ en $[0,1]$. Para que $f(x) \le M g(x)$, se elige $M = \max f(x)$:

| Distribución | Densidad objetivo $f(x)$ | Propuesta $g(x)$ | $M$ | Eficiencia teórica $1/M$ | Condición de aceptación |
|---|---|---|---|---|---|
| Lineal (predeterminada) | $2x$ | Uniforme(0,1) | 2 | 50 % | $U \le x$ |
| Cuadrática | $3x^2$ | Uniforme(0,1) | 3 | 33.33 % | $U \le x^2$ |

Para cada candidato se generan dos valores uniformes: $x$, que es la propuesta, y $u$, que decide la aceptación. El candidato $x$ se acepta si

$$
u \le \frac{f(x)}{M g(x)}.
$$

La distribución resultante tiene función de distribución acumulada $F(x) = x^2$ para $f(x)=2x$ (es decir, Beta(2,1)) y $F(x) = x^3$ para $f(x)=3x^2$ (Beta(3,1)).

### Parámetros predeterminados

| Parámetro | Valor |
|---|---|
| Distribución | Lineal, $f(x) = 2x$ |
| Cantidades de candidatos | 1 000, 5 000 y 10 000 |
| Semilla | 42 |
| Carpeta de salida | `graficas` |
| Formato | PNG |

La ejecución predeterminada realiza las tres simulaciones requeridas para $f(x)=2x$, imprime la tabla en la terminal y guarda tres gráficas PNG. La semilla predeterminada es 42 para que la ejecución sea reproducible.

## 2. Tecnologías utilizadas

- **Python 3.10 o superior:** el modelo usa tipos de unión con `|`, por lo que no funciona en versiones anteriores.
- **Matplotlib 3.8 o superior (menor que 4):** declarada en `requirements.txt`; genera las gráficas. El código fija el backend `Agg`, así que no requiere ventana ni Tkinter.
- **Biblioteca estándar:** `argparse`, `random`, `dataclasses`, `pathlib`, `typing` y `unittest`.
- **Arquitectura MVC:** modelo, controlador y vista están separados en el paquete `simulacion`.
- No requiere dependencias externas de estadística, bases de datos ni servidores.

## 3. Instalación

### 3.1. Obtener el proyecto

```bash
git clone https://github.com/Dan-San837/Simulacion.git
cd Simulacion/Practica9
```

Todos los comandos de instalación y ejecución se realizan **desde la carpeta `Practica9`**, donde están `requirements.txt` y el paquete `simulacion/`.

### 3.2. Linux o macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Si en Ubuntu aparece un error de `ensurepip` o falta `venv`, instala el paquete correspondiente (por ejemplo, `sudo apt install python3-venv` o `python3.11-venv` según tu versión de Python). No hace falta instalar `python3-tk`, porque las gráficas se guardan sin abrir ventanas.

### 3.3. Windows (PowerShell)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Si `py` no está disponible, usa `python` en su lugar (`python -m venv .venv`). No es obligatorio activar el entorno: los comandos con `.\.venv\Scripts\python.exe` funcionan directamente. Si prefieres activarlo, usa `.\.venv\Scripts\Activate.ps1`; si PowerShell bloquea la activación, ejecuta directamente el intérprete del entorno.

> En Windows, `python3` puede ser un alias de la Microsoft Store que no ejecuta Python. Usa `py` o `python` según lo que tengas instalado.

## 4. Uso

### 4.1. Ejecución predeterminada

**Linux o macOS** (con el entorno virtual activado):

```bash
python -m simulacion
```

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\python.exe -m simulacion
```

También funciona `python -m simulacion` si el entorno está activado o Python está en el `PATH`.

La ejecución predeterminada simula la distribución $f(x)=2x$ con 1 000, 5 000 y 10 000 candidatos. La tabla de resultados se muestra en la terminal y se guardan tres gráficas PNG en `graficas/`:

| Archivo | Contenido |
|---|---|
| `graficas/lineal_1000.png` | Curva de $2x$ e histograma de las muestras aceptadas con 1 000 candidatos. |
| `graficas/lineal_5000.png` | Igual, con 5 000 candidatos. |
| `graficas/lineal_10000.png` | Igual, con 10 000 candidatos. |

Cada gráfica contiene dos paneles: la curva de la densidad objetivo y el histograma normalizado de las muestras aceptadas junto a la densidad teórica. La carpeta incluye imágenes de ejemplo generadas previamente; al ejecutar se sobrescriben los archivos con el mismo nombre.

### 4.2. Opciones

Elegir la distribución cuadrática $f(x) = 3x^2$:

```bash
python -m simulacion --distribucion cuadratica
```

Ejecutar ambas distribuciones (genera seis gráficas: `lineal_*` y `cuadratica_*`):

```bash
python -m simulacion --distribucion ambas
```

Cambiar los tamaños de muestra, la semilla aleatoria o la carpeta de salida:

```bash
python -m simulacion --conteos 1000 5000 10000 --semilla 42 --salida graficas
```

Guardar las gráficas como JPEG en lugar de PNG:

```bash
python -m simulacion --formato jpeg
```

Consultar todas las opciones:

```bash
python -m simulacion --help
```

| Opción | Descripción |
|---|---|
| `--distribucion` | `lineal` (por defecto), `cuadratica` o `ambas`. |
| `--conteos` | Lista de cantidades de candidatos; por defecto `1000 5000 10000`. Cada valor debe ser un entero mayor que cero. |
| `--semilla` | Semilla del generador aleatorio; por defecto `42`. |
| `--salida` | Directorio donde guardar las gráficas; por defecto `graficas`, relativo al directorio actual. |
| `--formato` | `png` (por defecto) o `jpeg`. El formato también define la extensión del archivo. |

Con la misma semilla y los mismos argumentos se obtienen las mismas muestras aceptadas y la misma tabla. La carpeta de salida se crea automáticamente si no existe.

### 4.3. Resultados esperados

Con la semilla 42 y la ejecución predeterminada se obtiene una tabla similar a la siguiente:

| Distribución | Candidatos | Aceptados | Rechazados | Eficiencia | Teórica | Diferencia |
|---|---:|---:|---:|---:|---:|---:|
| $f(x)=2x$ | 1 000 | 515 | 485 | 51.50 % | 50.00 % | +1.50 % |
| $f(x)=2x$ | 5 000 | 2 485 | 2 515 | 49.70 % | 50.00 % | -0.30 % |
| $f(x)=2x$ | 10 000 | 4 942 | 5 058 | 49.42 % | 50.00 % | -0.58 % |

Para $f(x)=3x^2$ la eficiencia teórica es $1/3 \approx 33.33\%$. Las eficiencias experimentales fluctúan alrededor de ese valor porque el número de aceptados es aleatorio.

### 4.4. Pruebas automatizadas

Desde la carpeta `Practica9`:

```bash
python -m unittest discover -s tests -v
```

En Windows, si el entorno está activado, el mismo comando funciona; si no, usa `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`. Las pruebas usan solo `unittest` y no requieren instalar `pytest`.

Las 4 pruebas de `tests/test_modelo.py` verifican el criterio de aceptación para ambas densidades, los contadores de aceptados y rechazados, el rechazo de cantidades no positivas y los valores de eficiencia teórica.

## 5. Estructura del proyecto

```text
Practica9/
├── README.md
├── requirements.txt
├── .gitignore
├── graficas/
│   ├── cuadratica_1000.jpeg
│   ├── lineal_1000.png
│   ├── lineal_5000.png
│   └── lineal_10000.png
├── simulacion/
│   ├── __init__.py
│   ├── __main__.py
│   ├── modelo.py
│   ├── controlador.py
│   └── vista.py
└── tests/
    ├── __init__.py
    └── test_modelo.py
```

| Archivo | Descripción |
|---|---|
| `simulacion/__main__.py` | Punto de entrada de consola: procesa los argumentos con `argparse` y ejecuta el controlador. |
| `simulacion/modelo.py` | Define `Distribucion`, `DISTRIBUCIONES`, `ResultadoSimulacion` y `SimuladorAceptacionRechazo`. Implementa la generación de candidatos y el criterio de aceptación. |
| `simulacion/controlador.py` | `ControladorSimulacion` recorre distribuciones y cantidades, invoca al simulador y delega la gráfica y la tabla a la vista. |
| `simulacion/vista.py` | `VistaConsola` guarda las gráficas con Matplotlib e imprime la tabla de resultados con eficiencia experimental, teórica y diferencia. |
| `tests/test_modelo.py` | Cuatro pruebas unitarias del algoritmo con un generador determinista. |
| `requirements.txt` | Dependencias de Python (`matplotlib>=3.8,<4`). |
| `.gitignore` | Excluye entornos virtuales, bytecode y cachés de herramientas. |
| `graficas/` | Carpeta de salida predeterminada con imágenes de ejemplo generadas por el programa. |

Las carpetas `__pycache__/` y `.venv/` se crean localmente y no se versionan.

## 6. Información adicional

- **Funcionalidades:** simulación de aceptación-rechazo con propuesta uniforme para $2x$ y $3x^2$; cantidad de candidatos configurable; semilla reproducible; tabla de resultados con eficiencia experimental, teórica y diferencia; gráficas PNG o JPEG con curva objetivo e histograma de aceptadas; pruebas unitarias del modelo.
- **Cálculo de la eficiencia:** en cada ejecución se procesan exactamente los candidatos indicados (no se detiene al alcanzar un número fijo de aceptados); la eficiencia es `aceptados / candidatos`.
- **Limitaciones:** la eficiencia experimental es aleatoria y se aleja más de la teórica con muestras pequeñas. El histograma usa 30 intervalos en el rango $[0,1]$.

### 6.1. Declaración de uso de IA

**Herramienta utilizada:** OpenCode

**Forma de uso:** La herramienta fue utilizada como apoyo para revisar, corregir e identificar errores en la estructura del código desarrollado.

**Alcance de su intervención:** Medio

### Flujo del proyecto

1. **Configuración:** se eligen la distribución, las cantidades de candidatos, la semilla, la carpeta de salida y el formato de las gráficas.
2. **Simulación:** para cada distribución y cada cantidad se generan pares $(x, u)$ uniformes y se acepta $x$ si $u \le f(x)/(M g(x))$.
3. **Gráficas:** por cada simulación se guarda una imagen con la curva de la densidad objetivo y el histograma de las muestras aceptadas.
4. **Presentación:** se imprime por consola una tabla por distribución con candidatos, aceptados, rechazados, eficiencia experimental, eficiencia teórica y diferencia.
5. **Verificación:** las pruebas unitarias comprueban el criterio de aceptación, los contadores y las eficiencias teóricas con un generador determinista.

### Solución de problemas frecuentes

| Problema | Qué revisar |
|---|---|
| `No module named 'simulacion'` | Ejecuta `python -m simulacion` desde la carpeta `Practica9`, no desde `simulacion/`. |
| `No module named 'matplotlib'` | Activa el entorno correcto e instala con `python -m pip install -r requirements.txt`. |
| `'python3' no se reconoce...` en Windows | Usa `py -3` o `python`, o ejecuta directamente `.\.venv\Scripts\python.exe`. |
| Las gráficas aparecen en otra carpeta | `--salida` es relativo al directorio actual; ejecuta desde `Practica9` o indica una ruta absoluta. |
| No se abren ventanas de gráficas | Es el comportamiento esperado: el backend `Agg` solo guarda los archivos PNG/JPEG. |
