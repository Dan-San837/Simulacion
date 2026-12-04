# Práctica 10: Análisis y generación computacional de distribuciones de probabilidad

Implementación en **Python** de la generación de variables aleatorias de nueve
distribuciones de probabilidad, con semilla fija, arquitectura por capas y el
patrón **Modelo-Vista-Controlador (MVC)**.

Asignatura de **Simulación**, Universidad Nacional de Loja, FEIRNNR, Carrera de
Computación, quinto ciclo. Unidad 2: generación de números pseudoaleatorios y de
variables aleatorias.

---

## 1. Descripción de la práctica

El programa genera **10 000 muestras de cada una de nueve distribuciones**
(90 000 observaciones en total) a partir de una semilla fija. Con esas muestras
calcula la media, la varianza y la desviación estándar experimentales, las compara
con los valores teóricos y dibuja el histograma de cada distribución junto a su
densidad (o función de masa) teórica.

Las variables se generan con tres familias de métodos, tres distribuciones por
cada una:

| Método | Distribuciones |
|--------|----------------|
| Transformada inversa | Uniforme, Exponencial, Triangular |
| Generación directa | Erlang (convolución), Normal (Box-Muller), Johnson SU (SciPy) |
| Aceptación-rechazo | Beta, Gamma, Poisson |

El programa permite, desde un menú en la terminal:

1. Generar las muestras de las nueve distribuciones o de una sola.
2. Ejecutar el algoritmo de aceptación-rechazo y ver su registro (candidatos,
   aceptados, rechazados, tasa y eficiencia).
3. Calcular las medidas estadísticas y repetir el experimento con
   n = 100, 1 000, 10 000 y 100 000 (ley de los grandes números).
4. Comparar los valores teóricos con los experimentales.
5. Generar y visualizar los nueve gráficos.
6. Ejecutar la simulación completa de una sola vez.
7. Cambiar el tamaño de muestra y la semilla.

## 2. Objetivos

- Generar variables aleatorias con transformada inversa, generación directa y
  aceptación-rechazo.
- Reproducir exactamente los mismos resultados a partir de una semilla fija.
- Calcular x̄, s² (con n − 1) y s, y compararlos con E[X] y Var(X).
- Justificar la constante M de cada envolvente y verificarla numéricamente.
- Comprobar que las estimaciones mejoran al aumentar el tamaño de muestra.
- Aplicar una arquitectura por capas con el patrón MVC.
- Validar el programa con pruebas automatizadas.

## 3. Fundamento matemático

### Transformada inversa

Si `U ~ U(0, 1)` y `F` es la función de distribución acumulada, entonces:

```
X = F⁻¹(U)
```

- Uniforme(a, b): `X = a + (b − a)·U`
- Exponencial(λ): `X = −ln(1 − U)/λ`
- Triangular(a, c, b): inversa por tramos, a la izquierda o a la derecha de la moda c.

### Generación directa

- **Erlang(k, λ):** suma de k exponenciales, `X = −(1/λ)·Σ ln(1 − Uᵢ)`.
- **Normal(μ, σ):** Box-Muller, `Z = √(−2 ln U₁)·cos(2πU₂)`, y `X = μ + σZ`.
- **Johnson SU(a, b, loc, scale):** `scipy.stats.johnsonsu`, con
  `X = loc + scale·sinh((Z − a)/b)`, `Z ~ N(0, 1)`.

### Aceptación-rechazo

1. Definir la densidad objetivo f(x).
2. Elegir una propuesta g(x) fácil de generar.
3. Encontrar M tal que f(x) ≤ M·g(x) en todo el soporte.
4. Generar Y ~ g y U ~ U(0, 1).
5. Aceptar Y si `U ≤ f(Y)/(M·g(Y))`; si no, rechazarlo.
6. Repetir hasta reunir n valores aceptados.

Cada candidato se acepta con probabilidad **1/M** (eficiencia teórica).

### Medidas estadísticas

```
Media:                x̄  = Σxᵢ / n
Varianza insesgada:   s² = Σ(xᵢ − x̄)² / (n − 1)
Desviación estándar:  s  = √s²
Error porcentual:     |experimental − teórico| / |teórico| × 100
```

Para saber si una diferencia es grande se usa el error estándar (EE):

```
EE(x̄)  = σ / √n
EE(s²) = σ²·√(γ₂/n + 2/(n − 1))      (γ₂ = curtosis en exceso)
z      = (experimental − teórico) / EE
```

Con |z| ≤ 2 la diferencia se explica por el azar de una muestra finita.

## 4. Arquitectura seleccionada y sus capas

Se eligió una **arquitectura por capas sencilla**, donde cada capa tiene una única
responsabilidad:

| Capa | Responsabilidad | Carpeta |
|------|-----------------|---------|
| Configuración | Semilla, tamaño de muestra, parámetros y rutas | `config/` |
| Modelo | Distribuciones, aceptación-rechazo y estadísticas | `models/` |
| Vista | Menú, lectura de datos, tablas y gráficos | `views/` |
| Controlador | Estado de la simulación y coordinación del menú | `controllers/` |
| Pruebas | Verificación automática de cada capa | `tests/` |

Reglas respetadas:

- La lógica matemática vive **solo** en el modelo.
- La vista **no calcula nada**: solo muestra y lee datos.
- El controlador **no contiene fórmulas**: solo coordina.
- No hay bases de datos, interfaces gráficas propias ni servidores.

## 5. Aplicación del patrón MVC

- **Modelo** (`distributions.py`, `acceptance_rejection.py`,
  `statistics_model.py`): genera las muestras, aplica aceptación-rechazo y calcula
  las medidas teóricas y experimentales.
- **Vista** (`terminal_view.py`, `graph_view.py`): muestra el menú, lee y valida
  la opción del usuario, imprime las tablas y dibuja los gráficos.
- **Controlador** (`menu_controller.py`, `simulation_controller.py`): recibe la
  opción del menú, pide al modelo las muestras y las estadísticas, y envía los
  resultados a la vista.

Flujo de la opción "Mostrar comparación teórica vs experimental":

```
Vista (menú) → MenuController → SimulationController → Modelo (muestras y estadísticas)
                              → Vista (tablas de medias y varianzas)
```

## 6. Estructura del proyecto

```
ape-10-codigo/
│
├── README.md
│
└── Simulacion_DistribucionesDeProbabilidad/
    ├── main.py                          Punto de entrada: python3 main.py
    ├── requirements.txt                 Dependencias
    │
    ├── config/
    │   └── settings.py                  Semilla, n, parámetros de las 9 distribuciones y rutas
    │
    ├── models/                          MODELO
    │   ├── distributions.py             Las nueve distribuciones (clase base y una clase por cada una)
    │   ├── acceptance_rejection.py      Algoritmo genérico y verificación de la envolvente
    │   └── statistics_model.py          x̄, s², s, errores, errores estándar y z
    │
    ├── views/                           VISTA
    │   ├── terminal_view.py             Menú, lectura validada, mensajes y tablas
    │   └── graph_view.py                Histogramas y densidades con Matplotlib
    │
    ├── controllers/                     CONTROLADOR
    │   ├── menu_controller.py           Opciones del menú
    │   └── simulation_controller.py     Estado de la simulación, generación y gráficos
    │
    ├── tests/                           97 pruebas automatizadas
    │
    └── outputs/
        └── graphs/                      uniforme.png … normal.png (generados)
```

## 7. Responsabilidad de cada módulo y clase principal

| Módulo / clase | Responsabilidad |
|----------------|-----------------|
| `main.py` | Crea `MenuController` y lo ejecuta; si la configuración es inválida, muestra el error y termina. |
| `config/settings.py` | Semilla (42), n (10 000), límites, tamaños del experimento de convergencia, parámetros de las distribuciones y carpeta de gráficos. |
| `models/distributions.py` (`Distribution`) | Clase base: valida los parámetros y ofrece la densidad teórica vía SciPy. |
| `models/distributions.py` (`UniformModel`, `ExponentialModel`, `TriangularModel`) | Transformada inversa. |
| `models/distributions.py` (`ErlangModel`, `NormalModel`, `JohnsonSUModel`) | Generación directa. |
| `models/distributions.py` (`BetaModel`, `GammaModel`, `PoissonModel`) | Aceptación-rechazo: definen f, g, el generador de g y M. |
| `models/acceptance_rejection.py` | `acceptance_rejection` (algoritmo y registro) y `verify_envelope` (comprueba f ≤ M·g en una malla). |
| `models/statistics_model.py` | `summarize` (medidas, errores y z) y `average_errors` (error medio por n). |
| `views/terminal_view.py` | Menú, `read_int` con validación, submenús, mensajes y tablas alineadas con 6 decimales. |
| `views/graph_view.py` | Histograma normalizado, densidad o masa teórica, medias experimental y teórica; guarda el PNG y abre la ventana si hay entorno gráfico. |
| `controllers/simulation_controller.py` (`SimulationController`) | Guarda semilla, n, muestras y registros; genera, calcula estadísticas, convergencia, caso de control y gráficos. |
| `controllers/menu_controller.py` (`MenuController`) | Ciclo del menú, ejecuta cada opción y envía los resultados a la vista. |

### Secuencia pseudoaleatoria reproducible

Cada distribución usa su propio generador de NumPy derivado de la semilla:

```python
numpy.random.default_rng([semilla, índice_de_la_distribución])
```

- Semilla por defecto: `42`.
- La misma semilla reproduce exactamente los mismos valores.
- Generar una distribución sola da el mismo resultado que generarlas todas.
- Johnson SU recibe el mismo `rng` (`random_state=rng`), así que también depende
  de la semilla.

## 8. Requisitos de instalación (Ubuntu)

| Tecnología | Versión | Uso |
|------------|---------|-----|
| Python | 3.10 o superior | Lenguaje del proyecto |
| NumPy | 1.24 o superior | Generador `default_rng` y cálculos vectorizados |
| SciPy | 1.10 o superior | Densidades, momentos teóricos y Johnson SU |
| Matplotlib | 3.6 o superior | Histogramas y densidades |
| pytest | 7.0 o superior | Pruebas automatizadas |

1. Instalar Python, el módulo de entornos virtuales y Tkinter (Tkinter hace falta
   para que Matplotlib abra ventanas):

   ```bash
   sudo apt update
   sudo apt install python3 python3-venv python3-tk
   ```

   Si `python3 -m venv` responde que *ensurepip is not available*, instale el
   paquete de su versión, por ejemplo `sudo apt install python3.13-venv`.

2. Crear el entorno virtual e instalar las dependencias:

   ```bash
   cd Simulacion_DistribucionesDeProbabilidad
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

## 9. Cómo ejecutar el programa

Desde la carpeta `Simulacion_DistribucionesDeProbabilidad`, con el entorno activado:

```bash
python3 main.py
```

Menú principal:

```
============================================================
   PRÁCTICA 10 - SIMULACIÓN DE DISTRIBUCIONES DE PROBABILIDAD
============================================================
 Semilla: 42 | n por distribución: 10000 | Muestras válidas: 0/9
------------------------------------------------------------
  1. Generar muestras de las nueve distribuciones.
  2. Generar muestras de una distribución específica.
  3. Ejecutar algoritmo de aceptación-rechazo.
  4. Calcular medidas estadísticas.
  5. Mostrar comparación teórica vs experimental.
  6. Generar los nueve gráficos.
  7. Visualizar un gráfico individual.
  8. Ejecutar simulación completa.
  9. Configurar tamaño de muestra y semilla.
 10. Salir.
============================================================
```

- La **opción 1** genera las nueve distribuciones y muestra método, n, tiempo y,
  para aceptación-rechazo, candidatos y tasa.
- La **opción 2** genera una sola distribución con el tamaño indicado y muestra
  los primeros valores, la media y la varianza.
- La **opción 3** ejecuta aceptación-rechazo para Beta, Gamma, Poisson, el caso de
  control Beta(2, 1) con M = 2 (eficiencia 50 %) o todos a la vez, y verifica
  numéricamente la envolvente.
- La **opción 4** muestra las medidas de las muestras actuales o el experimento
  con n = 100, 1 000, 10 000 y 100 000.
- La **opción 5** muestra las tablas de medias y varianzas teóricas vs
  experimentales con su error absoluto, error porcentual y z.
- La **opción 6** guarda los nueve PNG en `outputs/graphs/`.
- La **opción 7** abre un gráfico en una ventana (si no hay entorno gráfico,
  solo lo guarda).
- La **opción 8** ejecuta todo en orden: muestras, aceptación-rechazo,
  estadísticas, comparación y gráficos.
- La **opción 9** cambia n (10 a 1 000 000) o la semilla (0 a 2³² − 1) y descarta
  las muestras anteriores.

Notas:

- Las entradas incorrectas se rechazan con un mensaje y el menú sigue funcionando.
- En los submenús, `0` vuelve al menú principal.
- Las muestras que ya son válidas se reutilizan: solo se generan las que faltan.
- Los parámetros de las distribuciones se cambian en `config/settings.py`
  (`DISTRIBUTION_PARAMETERS`); los valores inválidos producen un error controlado.

En VS Code: abrir la carpeta `Simulacion_DistribucionesDeProbabilidad`, elegir el
intérprete `.venv/bin/python` y ejecutar `main.py` en la terminal integrada.

## 10. Cómo ejecutar las pruebas

```bash
python3 -m pytest -v
```

Son **97 pruebas** en cinco archivos:

| Archivo | Pruebas | Qué comprueba |
|---------|---------|---------------|
| `test_distribuciones.py` | 31 | Fórmulas frente a SciPy, tamaño, soporte, reproducibilidad con la semilla, ajuste Kolmogorov-Smirnov y parámetros inválidos. |
| `test_estadisticas.py` | 21 | x̄, s² con n − 1, errores porcentuales y estándar, comparación, convergencia, reutilización de muestras y configuración. |
| `test_aceptacion_rechazo.py` | 20 | M analítica, f ≤ M·g, contadores, tasa ≈ 1/M, caso de control del 50 %, ajuste de las muestras y detección de una M inválida. |
| `test_graficos.py` | 20 | Los nueve PNG, histograma normalizado, Poisson con barras discretas, medias dentro del gráfico, título y leyenda. |
| `test_menu.py` | 5 | Las diez opciones con entradas simuladas, entradas incorrectas, opción 0, salida con Ctrl+D y rutas relativas. |

## 11. Distribuciones, parámetros y aceptación-rechazo

| Distribución | Parámetros | E[X] | Var(X) | Valores teóricos |
|--------------|------------|------|--------|------------------|
| Uniforme | a = 2, b = 8 | (a + b)/2 | (b − a)²/12 | 5 · 3 |
| Beta | α = 2, β = 5 | α/(α + β) | αβ/[(α + β)²(α + β + 1)] | 0.285714 · 0.025510 |
| Erlang | k = 4, λ = 2 | k/λ | k/λ² | 2 · 1 |
| Triangular | a = 1, c = 4, b = 9 | (a + b + c)/3 | (a² + b² + c² − ab − ac − bc)/18 | 4.666667 · **49/18** |
| Exponencial | λ = 0.5 | 1/λ | 1/λ² | 2 · 4 |
| Gamma | α = 3.5, θ = 1.2 | αθ | αθ² | 4.2 · 5.04 |
| Poisson | λ = 4 | λ | λ | 4 · 4 |
| Johnson SU | a = −0.5, b = 1.2, loc = 0, scale = 1 | loc − scale·e^(1/(2b²))·sinh(a/b) | (scale²/2)(e^(1/b²) − 1)(e^(1/b²)cosh(2a/b) + 1) | 0.606848 · 1.874416 |
| Normal | μ = 50, σ = 8 | μ | σ² | 50 · 64 |

- **Triangular:** el enunciado indica una varianza de 26/9, pero su propia fórmula
  da (1 + 81 + 16 − 9 − 4 − 36)/18 = **49/18 ≈ 2.722222**, igual que
  `scipy.stats.triang`. El programa usa 49/18.
- **Erlang y Gamma:** la Erlang es una Gamma de forma entera y se genera sumando
  k exponenciales. La Gamma de esta práctica tiene forma 3.5, así que se genera
  con aceptación-rechazo.

| Distribución | Propuesta g | Por qué M es válida | M | 1/M |
|--------------|-------------|---------------------|---|-----|
| Beta(2, 5) | Uniforme(0, 1) | g = 1, así que M = f(moda) = f(0.2) | 2.457600 | 40.69 % |
| Gamma(3.5; 1.2) | Erlang(k = 3, s = 1.4), misma media | f/g tiene un único máximo en x* = 4.2 | 1.084379 | 92.22 % |
| Poisson(4) | Geométrica(p = 0.2) | r(k + 1)/r(k) = 5/(k + 1): crece hasta k = 5 y luego decrece | 2.384849 | 41.93 % |
| Control Beta(2, 1) | Uniforme(0, 1) | f(x) = 2x, máximo en x = 1 | 2 | 50 % |

- Los candidatos se procesan en lotes de NumPy, pero se cuentan en el mismo orden
  que el algoritmo uno a uno, así que los contadores son exactos.
- Si algún candidato cumple f(Y)/(M·g(Y)) > 1, el algoritmo se detiene con un error.
- La eficiencia no es 50 % en general: depende de qué tan parecida es la propuesta
  a la objetivo. Solo es 50 % en el caso de control, donde M = 2.

## 12. Resultados (semilla 42, n = 10 000)

| Distribución | Método | Media teórica | Media exp. | Error % | Varianza teórica | Varianza exp. | Error % |
|--------------|--------|---------------|------------|---------|------------------|---------------|---------|
| Uniforme | Transformada inversa | 5.000000 | 4.982730 | 0.3454 | 3.000000 | 2.990567 | 0.3144 |
| Beta | Aceptación-rechazo | 0.285714 | 0.286796 | 0.3787 | 0.025510 | 0.025648 | 0.5386 |
| Erlang | Generación directa | 2.000000 | 1.984044 | 0.7978 | 1.000000 | 0.972340 | 2.7660 |
| Triangular | Transformada inversa | 4.666667 | 4.696698 | 0.6435 | 2.722222 | 2.744036 | 0.8013 |
| Exponencial | Transformada inversa | 2.000000 | 2.019942 | 0.9971 | 4.000000 | 4.083851 | 2.0963 |
| Gamma | Aceptación-rechazo | 4.200000 | 4.187326 | 0.3018 | 5.040000 | 5.007373 | 0.6474 |
| Poisson | Aceptación-rechazo | 4.000000 | 4.004300 | 0.1075 | 4.000000 | 3.891471 | 2.7132 |
| Johnson SU | Generación directa | 0.606848 | 0.587500 | 3.1884 | 1.874416 | 1.751298 | 6.5684 |
| Normal | Generación directa | 50.000000 | 50.071436 | 0.1429 | 64.000000 | 64.629838 | 0.9841 |

| Aceptación-rechazo | Candidatos | Aceptados | Rechazados | Tasa experimental | Eficiencia 1/M |
|--------------------|------------|-----------|------------|-------------------|----------------|
| Beta | 24 608 | 10 000 | 14 608 | 40.64 % | 40.69 % |
| Gamma | 10 897 | 10 000 | 897 | 91.77 % | 92.22 % |
| Poisson | 23 787 | 10 000 | 13 787 | 42.04 % | 41.93 % |
| Control Beta(2, 1) | 19 892 | 10 000 | 9 892 | 50.27 % | 50.00 % |

| n | Error % promedio de la media | Error % promedio de la varianza |
|---|------------------------------|---------------------------------|
| 100 | 3.07 | 12.94 |
| 1 000 | 1.57 | 5.13 |
| 10 000 | 0.77 | 1.94 |
| 100 000 | 0.12 | 0.47 |

Conclusiones:

- Las 9 medias y las 9 varianzas quedan a menos de 2 errores estándar de su valor
  teórico (|z| ≤ 2).
- Johnson SU tiene las mayores diferencias relativas: es de cola pesada, así que
  su varianza muestral fluctúa más.
- La tasa experimental de aceptación-rechazo se acerca a la eficiencia teórica 1/M.
- Al aumentar n, el error promedio disminuye (ley de los grandes números).

## 13. Dónde se guardan los gráficos

| Archivo | Ubicación |
|---------|-----------|
| Gráficos individuales | `Simulacion_DistribucionesDeProbabilidad/outputs/graphs/uniforme.png`, `beta.png`, `erlang.png`, `triangular.png`, `exponencial.png`, `gamma.png`, `poisson.png`, `johnson_su.png`, `normal.png` |

Cada gráfico incluye el histograma normalizado (o las frecuencias relativas en la
Poisson), la densidad o masa teórica, las líneas de la media experimental y
teórica, y en la leyenda las varianzas experimental y teórica.

| Normal (Box-Muller)                                                          | Gamma (aceptación-rechazo)                                                 |
| ---------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| ![Normal]([Simulacion_DistribucionesDeProbabilidad/outputs/graphs/normal.png](https://github.com/Dan-San837/Simulacion/blob/main/docs/normal.png)) | ![Gamma]([Simulacion_DistribucionesDeProbabilidad/outputs/graphs/gamma.png](https://github.com/Dan-San837/Simulacion/blob/main/docs/gamma.png)) |

| Triangular (transformada inversa)                                                    | Poisson (aceptación-rechazo discreto)                                          |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| ![Triangular]([Simulacion_DistribucionesDeProbabilidad/outputs/graphs/triangular.png](https://github.com/Dan-San837/Simulacion/blob/main/docs/triangular.png)) | ![Poisson]([Simulacion_DistribucionesDeProbabilidad/outputs/graphs/poisson.png](https://github.com/Dan-San837/Simulacion/blob/main/docs/poisson.png)) |
|                                                                                      |                                                                                |

Notas:

- Los tiempos de generación se miden con `time.perf_counter()`.
- Restricciones de aceptación-rechazo: con estas propuestas se exige α, β ≥ 1 en
  la Beta y α ≥ 1 en la Gamma; con valores menores no existe una M finita y el
  programa rechaza los parámetros con un error controlado.
- Mostrar ventanas requiere un entorno gráfico (Tkinter). Sin él, el programa
  avisa y deja los PNG guardados.

