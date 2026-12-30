# Práctica 4 - Modelo SIR en Java

Proyecto de simulación epidemiológica basado en el modelo SIR (Susceptible, Infectado, Recuperado). La aplicación está desarrollada en Java y se ejecuta desde la carpeta raíz del proyecto `Practica4/`.

> Este repositorio se trabaja desde la carpeta `Practica4`, y los ejemplos y rutas de salida están adaptados a ese nombre.

La aplicación permite ejecutar la simulación, visualizar la evolución en consola, exportar los resultados a CSV y generar una gráfica de los estados a lo largo del tiempo.

## Descripción

El proyecto simula una población cerrada en pasos discretos, donde cada individuo puede pasar por los estados:

- Susceptible (S)
- Infectado (I)
- Recuperado (R)

La lógica principal está en el paquete `sir`, y el flujo puede resumirse como:

1. se cargan los parámetros del modelo
2. se genera la población inicial
3. se ejecutan los pasos de la simulación
4. se exporta el resultado a CSV
5. se genera una gráfica y, opcionalmente, se muestra la interfaz

## Estructura del proyecto

```text
.
├── src/
│   └── sir/
│       ├── Main.java
│       ├── controller/
│       │   └── ControladorSIR.java
│       ├── model/
│       │   ├── Estado.java
│       │   ├── Individuo.java
│       │   ├── ParametrosSIR.java
│       │   ├── ResultadoPaso.java
│       │   └── SimulacionSIR.java
│       └── view/
│           ├── GraficaSIR.java
│           └── VistaConsola.java
├── NetLogo/
│   ├── modelo_sir_netlogo.nlogo
│   └── modelo_sir_netlogo.nlogox
├── pom.xml
├── requirements.txt
└── README.md
```

## Tecnologías utilizadas

- Java 11+ (compatible con `javac` y con `pom.xml`)
- Maven opcional para compilar y empaquetar
- Swing/AWT para la gráfica y vista local
- NetLogo opcional para visualización y comparación de resultados
- CSV para exportar la evolución temporal

## Requisitos previos

- JDK 11 o superior instalado y con `java` y `javac` disponibles en `PATH`. Se puede comprobar con:

  ```bash
  java -version
  javac -version
  ```

- Maven 3.6+ **solo si** se elige la alternativa con `pom.xml`.
- NetLogo 7.x (o 6.x para el archivo `.nlogo`) opcional, solo si quieres abrir la visualización del modelo.
- No hay dependencias externas que instalar con `pip`, `npm` ni similares: basta con el JDK.

## Compilar el proyecto

Los comandos se ejecutan desde la raíz del proyecto (`Practica4/`). La forma más directa, sin Maven, es compilar las fuentes a `out/`.

**Linux o macOS:**

```bash
cd Practica4
mkdir -p out
javac -d out $(find src -name "*.java")
```

**Windows (PowerShell):**

```powershell
cd Practica4
New-Item -ItemType Directory -Force -Path out | Out-Null
javac -d out (Get-ChildItem -Recurse src\*.java).FullName
```

**Windows (CMD):**

```bat
cd Practica4
if not exist out mkdir out
dir /s /b src\*.java > fuentes.txt
javac -d out @fuentes.txt
```

### Alternativa con Maven (opcional)

Si tienes Maven instalado, desde `Practica4/`:

```bash
mvn clean package
```

Esto compila y genera el JAR `target/sir-simulacion.jar`. Para compilar sin empaquetar:

```bash
mvn clean compile
```

Si `mvn` no está instalado o no se reconoce, usa la compilación directa con `javac` mostrada arriba.

## Ejecutar la simulación

### Opción 1: con Java directo

Requiere haber compilado antes con `javac` en `out/`. Desde `Practica4/`:

```bash
cd Practica4
java -cp out sir.Main
```

El comando es idéntico en Linux, macOS, Windows PowerShell y Windows CMD.

### Opción 2: con el JAR generado

Requiere haber ejecutado `mvn clean package`. Desde `Practica4/`:

```bash
cd Practica4
java -jar target/sir-simulacion.jar
```

### Opciones disponibles

```bash
cd Practica4
java -cp out sir.Main --semilla 42
java -cp out sir.Main --csv NetLogo/resultados_java.csv
java -cp out sir.Main --sin-grafica
java -cp out sir.Main --ayuda
```

Parámetros principales:

- `--semilla <numero>`: fija la semilla aleatoria y hace reproducible la simulación
- `--csv <ruta>`: define la ruta del archivo CSV de salida
- `--sin-grafica`: ejecuta la simulación sin abrir la ventana de Swing; **la imagen PNG se guarda igualmente**
- `--ayuda` o `-h`: muestra la ayuda del programa

## Parámetros por defecto del modelo

Los valores efectivos definidos en `ParametrosSIR.java` son:

- Población: 100
- Infectados iniciales: 5
- Beta: 0.50
- Gamma: 0.10
- Tiempo de simulación: 100
- Contactos por infectado: 1

La fórmula del número reproductivo nominal base se calcula como:

```text
R0 = beta / gamma
```

Con los valores por defecto, `R0 = 0.50 / 0.10 = 5.00`.

> Nota: el texto impreso por `--ayuda` y el archivo `requirements.txt` todavía muestran `beta=0.30` y `R0=3`; los valores que realmente aplica el programa son los de `ParametrosSIR.java` (`beta=0.50` y `R0=5.00`).

## Salidas generadas

La ejecución genera, por defecto, los siguientes artefactos:

- `NetLogo/resultados_java.csv`: archivo con la evolución de S, I y R (cabecera y 101 filas, de `t=0` a `t=100`)
- `grafica_sir_java.png`: imagen con la gráfica del modelo, generada incluso con `--sin-grafica`
- salida en consola con la evolución, el resumen final, el pico de infectados y la semilla utilizada

Formato del CSV:

```csv
tiempo,susceptibles,infectados,recuperados
0,95,5,0
1,90,10,0
```

## Visualización con NetLogo

La carpeta `NetLogo/` contiene los archivos del modelo para visualización. Si deseas comparar la salida Java con la representación del modelo en NetLogo, puedes abrir los archivos `.nlogo` o `.nlogox` desde NetLogo y cargar el CSV generado por la simulación.

## Ejemplo de ejecución completa

**Linux o macOS:**

```bash
cd Practica4
mkdir -p out
javac -d out $(find src -name "*.java")
java -cp out sir.Main --semilla 42 --sin-grafica
```

**Windows (PowerShell):**

```powershell
cd Practica4
New-Item -ItemType Directory -Force -Path out | Out-Null
javac -d out (Get-ChildItem -Recurse src\*.java).FullName
java -cp out sir.Main --semilla 42 --sin-grafica
```

**Alternativa con Maven (si está instalado):**

```bash
mvn clean package
java -jar target/sir-simulacion.jar --semilla 42 --sin-grafica
```

Este ejemplo ejecuta la simulación con una semilla fija y sin abrir la interfaz gráfica, pero guarda el CSV y la imagen PNG. Si se omite `--sin-grafica` y el sistema tiene entorno gráfico, se abre además una ventana con la gráfica.

## Observaciones

- El proyecto no usa dependencias externas de Python ni librerías de terceros para la lógica principal.
- El archivo `requirements.txt` no es requerido para ejecutar este proyecto Java; contiene una guía de requisitos y comandos.
- El resultado del programa queda guardado en la carpeta `NetLogo/` por defecto, lo que facilita la integración con NetLogo.
- En un servidor Linux sin entorno gráfico, usa `--sin-grafica` para evitar intentar abrir una ventana Swing.

## Autoría y contexto

Este repositorio corresponde a la práctica 4 del modelo SIR en Java, con integración opcional a NetLogo para la representación visual de la evolución de la epidemia.
