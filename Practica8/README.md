# Transformada inversa para variables exponenciales (Práctica 8)

## 1. Descripción del proyecto

- **Objetivo:** Generar 10 000 valores uniformes en \([0,1]\) y transformarlos, mediante el método de la transformada inversa, en variables aleatorias con distribución exponencial para \(\lambda = 0.5\), \(\lambda = 1.0\) y \(\lambda = 2.0\).
- **Propósito:** Comparar la media y la varianza experimentales de cada muestra con sus valores teóricos y observar el ajuste de las distribuciones generadas.
- **Problema resuelto:** Automatizar la generación de las muestras, el cálculo de estadísticas, la presentación de resultados en consola y la generación de gráficas, con implementaciones equivalentes en Python y Java organizadas con el patrón MVC.

### Fundamento teórico

Si \(U \sim U(0,1)\), entonces la variable

$$
X = -\frac{\ln(1 - U)}{\lambda}
$$

tiene distribución exponencial con tasa \(\lambda > 0\). El código usa `log1p(-value)`, equivalente a \(\ln(1-U)\), para conservar precisión cuando \(U\) es cercana a cero.

Propiedades teóricas de la distribución exponencial:

| Propiedad | Fórmula |
|---|---|
| Función de densidad | \(f(x) = \lambda e^{-\lambda x}\), \(x \ge 0\) |
| Media | \(E[X] = 1/\lambda\) |
| Varianza | \(\operatorname{Var}(X) = 1/\lambda^2\) |

Para la distribución uniforme \(U(0,1)\): \(E[U] = 0.5\) y \(\operatorname{Var}(U) = 1/12 \approx 0.083333\).

Las tres muestras exponenciales se obtienen a partir del **mismo conjunto** de 10 000 valores uniformes; por eso sus errores porcentuales son iguales entre sí. La varianza que se reporta se calcula dividiendo entre \(n\) (varianza poblacional de la muestra), no entre \(n-1\).

### Parámetros predeterminados

| Parámetro | Valor |
|---|---|
| Tamaño de muestra | 10 000 |
| Tasas \(\lambda\) | 0.5, 1.0 y 2.0 |
| Semilla | 42 |

Cada implementación usa su propio generador de números aleatorios (`random.Random` en Python y `java.util.Random` en Java). Con la misma semilla, cada lenguaje reproduce siempre sus propios resultados, pero los valores numéricos de Python y Java no son idénticos entre sí.

## 2. Tecnologías utilizadas

- **Python 3.9 o superior:** solo requiere `matplotlib>=3.8` para guardar las gráficas PNG. El backend `Agg` se selecciona en el código, por lo que no necesita entorno gráfico ni Tkinter.
- **Java (JDK 17 o superior):** no requiere bibliotecas externas. Utiliza `record`, `Stream.toList()`, `Path.of()` y Java2D/`ImageIO` para dibujar y guardar las gráficas PNG.
- **Arquitectura MVC:** modelos, controlador y vistas están separados en ambas implementaciones.
- No requiere bases de datos, servidores, Docker ni variables de entorno.

## 3. Instalación

### 3.1. Obtener el proyecto

```bash
git clone https://github.com/Dan-San837/Simulacion.git
cd Simulacion/Practica8
```

### 3.2. Preparar Python

**Linux o macOS:**

```bash
cd Python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r MVC/requirements.txt
```

**Windows (PowerShell):**

```powershell
cd Python
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r MVC\requirements.txt
```

Si el comando `py` no está disponible, usa `python` en su lugar. No es obligatorio activar el entorno: los comandos con `.\.venv\Scripts\python.exe` funcionan directamente. Para activarlo manualmente se usa `.\.venv\Scripts\Activate.ps1`.

> **Importante:** la implementación de Python se ejecuta con `python -m MVC.main` **desde la carpeta `Python`**. Ejecutar `python MVC/main.py` no funciona, porque los imports esperan que `MVC` sea un paquete importable desde esa carpeta.

### 3.3. Preparar Java

Instala un JDK 17 o superior y verifica que `java` y `javac` estén disponibles en el `PATH`:

```bash
java -version
javac -version
```

No se requieren dependencias externas.

## 4. Uso

### 4.1. Ejecutar en Python

Desde la carpeta `Python`:

```bash
# Linux/macOS con el entorno activado, o Windows con el entorno activado
python -m MVC.main
```

En Windows, sin activar el entorno:

```powershell
.\.venv\Scripts\python.exe -m MVC.main
```

El programa imprime en consola las estadísticas de la uniforme, los primeros 10 valores exponenciales para \(\lambda=0.5\) y la tabla comparativa de media y varianza teóricas frente a experimentales. Además guarda **tres gráficas PNG** en `Python/MVC/outputs/`:

| Archivo | Contenido |
|---|---|
| `uniform_histogram.png` | Histograma de los valores uniformes con la densidad teórica \(= 1\). |
| `exponential_fit_lambda_0.5.png` | Histograma exponencial para \(\lambda=0.5\) y su densidad teórica. |
| `lambda_comparison.png` | Comparación de los histogramas y densidades para las tres tasas \(\lambda\). |

Las gráficas se sobrescriben en cada ejecución y se pueden abrir con cualquier visor de imágenes.

### 4.2. Ejecutar en Java

Los comandos se ejecutan **desde la carpeta `Java`**, porque el programa guarda las gráficas en la ruta relativa `MVC/outputs` (es decir, `Java/MVC/outputs/`).

**Linux o macOS:**

```bash
cd Java
mkdir -p build/java
javac -d build/java $(find MVC/src/main/java -name '*.java')
java -cp build/java practica8.Main
```

**Windows (PowerShell):**

```powershell
cd Java
New-Item -ItemType Directory -Force -Path build\java | Out-Null
$files = Get-ChildItem -Recurse -Filter *.java MVC\src\main\java | ForEach-Object { $_.FullName }
javac -d build\java $files
java -cp build\java practica8.Main
```

**Windows (CMD):**

```bat
cd Java
mkdir build\java
dir /s /b MVC\src\main\java\*.java > sources.txt
javac -d build\java @sources.txt
java -cp build\java practica8.Main
```

Los comandos con `$(find ...)` y `mkdir -p` corresponden a Linux/macOS y no funcionan en PowerShell; en Windows usa la variante correspondiente.

Java imprime el mismo tipo de reporte y guarda las tres gráficas PNG en `Java/MVC/outputs/`, con los mismos nombres que la versión de Python: `uniform_histogram.png`, `exponential_fit_lambda_0.5.png` y `lambda_comparison.png`.

### 4.3. Cambiar los parámetros

- **Python:** edita `SimulationConfig` en `Python/MVC/model/simulation.py` (`sample_size`, `lambdas` y `seed`).
- **Java:** edita `SimulationConfig.defaults()` en `Java/MVC/src/main/java/practica8/model/SimulationConfig.java`.

Ambas implementaciones validan que el tamaño de muestra sea mayor que cero y que todas las tasas \(\lambda\) sean positivas.

### 4.4. Resultados esperados

Con los valores predeterminados (semilla 42, 10 000 observaciones) se obtienen errores porcentuales pequeños frente a los valores teóricos. Algunos valores observados al ejecutar:

| Implementación | Media uniforme | Varianza uniforme | \(\lambda=0.5\): media exp. | \(\lambda=0.5\): varianza exp. | Error media | Error varianza |
|---|---|---|---|---|---|---|
| Python | 0.500251 | 0.082759 | 1.999042 | 4.005809 | 0.0479 % | 0.1452 % |
| Java | 0.503481 | 0.082308 | 2.011358 | 3.962462 | 0.5679 % | 0.9385 % |

Para \(\lambda=1.0\) y \(\lambda=2.0\), la media teórica es 1.0 y 0.5, y la varianza teórica es 1.0 y 0.25, respectivamente. La media experimental se divide entre 2 al duplicar \(\lambda\), y la varianza entre 4, porque las tres muestras se derivan de las mismas uniformes.

## 5. Estructura del proyecto

```text
Practica8/
├── .gitignore
├── README.md
├── Python/
│   └── MVC/
│       ├── main.py
│       ├── requirements.txt
│       ├── controller/
│       │   ├── __init__.py
│       │   └── simulation_controller.py
│       ├── model/
│       │   ├── __init__.py
│       │   └── simulation.py
│       └── view/
│           ├── __init__.py
│           ├── chart_view.py
│           └── console_view.py
└── Java/
    └── MVC/
        └── src/
            └── main/
                └── java/
                    └── practica8/
                        ├── Main.java
                        ├── controller/
                        │   └── SimulationController.java
                        ├── model/
                        │   ├── DescriptiveStatistics.java
                        │   ├── SimulationConfig.java
                        │   ├── SimulationResult.java
                        │   └── SimulationService.java
                        └── view/
                            ├── ChartView.java
                            └── ConsoleView.java
```

| Carpeta/Archivo | Descripción |
|---|---|
| `Python/MVC/main.py` | Punto de entrada de Python; crea el controlador con la carpeta de salida `MVC/outputs`. |
| `Python/MVC/requirements.txt` | Declara `matplotlib>=3.8`. |
| `Python/MVC/controller/simulation_controller.py` | Coordina el servicio de simulación con las vistas de consola y gráficas. |
| `Python/MVC/model/simulation.py` | Configuración, generación de uniformes, transformada inversa y estadísticas. |
| `Python/MVC/view/console_view.py` | Imprime el reporte y las rutas de las gráficas. |
| `Python/MVC/view/chart_view.py` | Genera las tres gráficas PNG con Matplotlib (backend `Agg`). |
| `Java/MVC/src/main/java/practica8/Main.java` | Punto de entrada de Java; define la salida en `MVC/outputs`. |
| `Java/.../controller/SimulationController.java` | Coordina servicio, consola y gráficas. |
| `Java/.../model/SimulationConfig.java` | Valores predeterminados y validación de parámetros. |
| `Java/.../model/SimulationService.java` | Genera los valores uniformes y aplica la transformada inversa. |
| `Java/.../model/DescriptiveStatistics.java` | Calcula media y varianza poblacional de una muestra. |
| `Java/.../model/SimulationResult.java` | Contenedor inmutable de los resultados. |
| `Java/.../view/ConsoleView.java` | Presenta el reporte en consola. |
| `Java/.../view/ChartView.java` | Dibuja y guarda las tres gráficas PNG con Java2D. |

Las carpetas `Python/MVC/outputs/` y `Java/MVC/outputs/` se generan al ejecutar y están excluidas del repositorio, igual que `Java/build/`, los `__pycache__` y los entornos virtuales. La carpeta `Python/MVC/` funciona como paquete de espacio de nombres (no necesita `__init__.py` propio) gracias a Python 3.3 o superior.

## 6. Información adicional

- **Funcionalidades:** generación reproducible de valores uniformes, transformada inversa para tres tasas \(\lambda\), cálculo de media y varianza experimentales, comparación con valores teóricos, reporte en consola y tres gráficas PNG por implementación.
- **Salidas generadas:** tres PNG en `Python/MVC/outputs/` y tres PNG en `Java/MVC/outputs/`. No se versionan; se regeneran al ejecutar el programa.

### 6.1. Declaración de uso de IA

**Herramienta utilizada:** OpenCode

**Forma de uso:** La herramienta fue utilizada como apoyo para revisar, corregir e identificar errores en la estructura del código desarrollado.

**Alcance de su intervención:** Medio

### Flujo del proyecto

1. **Configuración:** se define el tamaño de muestra, la semilla y las tasas \(\lambda\).
2. **Generación uniforme:** se producen 10 000 valores \(U(0,1)\) con la semilla fija.
3. **Transformada inversa:** se calcula \(X = -\ln(1-U)/\lambda\) para cada tasa.
4. **Análisis:** se obtienen la media y la varianza experimentales, y se comparan con \(1/\lambda\) y \(1/\lambda^2\).
5. **Presentación:** se imprime el reporte en consola y se guardan las gráficas PNG en la carpeta de salida de cada lenguaje.

### Solución de problemas frecuentes

| Problema | Qué revisar |
|---|---|
| `ModuleNotFoundError: No module named 'MVC'` | Ejecuta `python -m MVC.main` desde la carpeta `Python`; no ejecutes `python MVC/main.py`. |
| `No module named 'matplotlib'` | Instala las dependencias con `python -m pip install -r MVC/requirements.txt` dentro del entorno virtual. |
| `javac: invalid flag` o error por `$(find ...)` en Windows | Usa la variante de PowerShell o CMD indicada en la sección 4.2. |
| No aparecen los PNG de Java en `Java/MVC/outputs/` | Verifica que ejecutaste `java -cp build/java practica8.Main` desde la carpeta `Java`. |
| No aparecen ventanas de gráficas | Es el comportamiento esperado: las gráficas se guardan como archivos PNG y no se muestran en pantalla. |
