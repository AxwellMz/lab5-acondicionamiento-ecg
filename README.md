<div align="center">

# Cadena de acondicionamiento de un ECG
### Amplificador de instrumentación (Gd = 1010) + filtro activo pasa-bajos Sallen-Key para recuperar un ECG de 1 mV oculto bajo 1 V de interferencia de 60 Hz

**Laboratorio N.º 5 · Instrumentación Biomédica III · Sección L13 · Grupo G02**<br>
Escuela Profesional de Ingeniería Biomédica · Facultad de Ingeniería Electrónica y Eléctrica<br>
**Universidad Nacional Mayor de San Marcos**

![LTspice](https://img.shields.io/badge/LTspice-26.1.1-0067B9)
![Op-amp](https://img.shields.io/badge/Op--amps-4×%20UniversalOpAmp2%20(±12%20V)-6F42C1)
![Gd](https://img.shields.io/badge/Gd-1010-CC0000)
![Python](https://img.shields.io/badge/Python-3.12.6-3776AB?logo=python&logoColor=white)
![Atenuación](https://img.shields.io/badge/atenuación%201%20kHz-37.15%20dB-2EA44F)
![FC](https://img.shields.io/badge/FC%20medida-64.00%20lpm%20(Δ%20=%200.00)-2EA44F)
![Control](https://img.shields.io/badge/puntos%20de%20control-5%2F5-2EA44F)
![Estado](https://img.shields.io/badge/estado-completado-2EA44F)
![Licencia](https://img.shields.io/badge/licencia-MIT-lightgrey)

<img src="docs/img/etapaC/etapaC_ina_vs_out_G02.png" width="85%" alt="V(ina) con ruido de 1 kHz frente a V(out) filtrada">

<sub><b>Figura 6.</b> V(ina) a la salida del amplificador de instrumentación (gris, con ruido de 1 kHz) y V(out) tras el filtro Sallen-Key (azul). La interferencia de 60 Hz ya no aparece y el ruido de 1 kHz cae 37.15 dB.</sub>

</div>

---

## Contenido

- [Descripción](#descripción)
- [Resultados en un vistazo](#resultados-en-un-vistazo)
- [Fundamento teórico](#fundamento-teórico)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Archivos y repositorio (Tabla S2)](#archivos-y-repositorio-tabla-s2)
- [Software y modelos (Tabla S1)](#software-y-modelos-tabla-s1)
- [Circuito simulado](#circuito-simulado)
- [Cómo reproducir la simulación](#cómo-reproducir-la-simulación)
- [Resultados por etapa](#resultados-por-etapa)
- [Resultados y discusión](#resultados-y-discusión)
- [Cuestionario](#cuestionario)
- [Conclusiones](#conclusiones)
- [Referencias](#referencias)
- [Integrantes](#integrantes)

---

## Descripción

Este laboratorio integra los bloques de los cuatro laboratorios anteriores en una sola **cadena de acondicionamiento de ECG**: el buffer de alta impedancia ([Lab 1](https://github.com/AxwellMz/lab1-acondicionamiento-alta-impedancia)), la etapa de ganancia ([Lab 2](https://github.com/AxwellMz/lab2-etapa-ganancia-calibracion)), el amplificador de instrumentación con alto CMRR ([Lab 3](https://github.com/AxwellMz/lab3-amplificador-instrumentacion-cmrr)) y el filtro activo Sallen-Key ([Lab 4](https://github.com/AxwellMz/lab4-filtro-sallen-key-pasa-bajos)).

El problema es el de cualquier electrocardiógrafo real: un ECG de **1 mV** (`ECG_G02.txt`, **64 lpm** asignados) llega a los electrodos montado sobre una interferencia de red de **60 Hz y 1 V** en modo común, más mil veces mayor que la señal, y con un **ruido diferencial de 1 kHz y 0.2 mVpp**. La cadena se simuló en LTspice 26.1.1 con cuatro UniversalOpAmp2 a ±12 V y se evaluó en régimen permanente (t ≥ 1 s) en tres etapas:

1. **Etapa A — Señal en los electrodos.** V(inp) respecto de tierra es una senoidal de 60 Hz de **2.001 Vpp** que oculta el ECG; la diferencia V(inp) − V(inm) lo revela con picos R de **1.098 mV**.
2. **Etapa B — Amplificador de instrumentación.** Tres op-amps con **Gd = 1010** (Rg = 200 Ω) rechazan los 60 Hz y entregan **Vmax_ina = 1.109 V**, con un pico de 1 kHz de **−22.94 dB** en la FFT.
3. **Etapa C — Filtro y lectura del ECG.** El Sallen-Key del Lab 4 (fc = 123.39 Hz) baja el tono de 1 kHz a **−60.08 dB** (**37.15 dB** de atenuación); con cinco picos R se mide **RR = 0.9375 s** y **FC = 64.00 lpm**.

```mermaid
flowchart LR
    subgraph A["Etapa A · Electrodos simulados"]
        direction TB
        VR["Vruido<br/>SINE(0 0.1m 1k)"] --- VE["VECG<br/>PWL FILE=ECG_G02.txt"] --- VC["Vcm<br/>SINE(0 1 60)"]
    end
    A -->|"inp"| B
    A -->|"inm"| B
    subgraph B["Etapa B · Amplificador de instrumentación"]
        direction TB
        IN["U1 + U2 · entrada<br/>A = 1 + 2R1/Rg = 101"] --> DF["U3 · restador<br/>β = R3/R2 = 10"]
    end
    B -->|"ina · Gd = 1010"| C
    subgraph C["Etapa C · Sallen-Key (Lab 4)"]
        SK["U4 · R1 = R2 = 9.1 kΩ<br/>C1 = 220 nF · C2 = 100 nF<br/>fc = 123.39 Hz"]
    end
    C -->|"out"| L["Lectura (1–6 s)<br/>.meas · FFT · picos R<br/>RR → FC = 60/RR"]
    PWR["VCC = +12 V · VEE = −12 V"] -.-> B
    PWR -.-> C
```

> **Modalidad:** simulación en LTspice. Las evidencias de este laboratorio son el esquemático `Lab5_G02.asc`, el registro `.meas`, el archivo binario de resultados `.raw` y las figuras generadas a partir de él.

---

## Resultados en un vistazo

<div align="center">

| Indicador | Criterio de la guía | Resultado | Estado |
|---|:--:|:--:|:--:|
| V(inp) pico a pico (Etapa A) | ≈ 2 V | **2.001 V** | ✅ Cumple |
| Pico R en V(inp) − V(inm) (Etapa A) | 1.0 – 1.2 mV | **1.098 mV** | ✅ Cumple |
| Vmax_ina (Etapa B) | 1.05 – 1.15 V | **1.109 V** | ✅ Cumple |
| Vmax_out (Etapa C) | 0.90 – 1.02 V | **1.012 V** | ✅ Cumple |
| Atenuación del tono de 1 kHz entre ina y out | ≥ 30 dB | **37.15 dB** | ✅ Cumple |
| Frecuencia cardiaca medida | 64 lpm asignados | **64.00 lpm (Δ = 0.00)** | ✅ Cumple |

</div>

---

## Fundamento teórico

**Modo común y modo diferencial.** El cuerpo se acopla capacitivamente a la red de 60 Hz y adquiere una tensión que aparece igual en todos los electrodos. La información fisiológica está solo en la diferencia:

$$V_d = V_{inp} - V_{inm}, \qquad V_{cm} = \frac{V_{inp} + V_{inm}}{2}$$

**Amplificador de instrumentación de tres op-amps.** La etapa de entrada (U1, U2) amplifica $V_d$ por $A$ y deja pasar $V_{cm}$ con ganancia unitaria; el restador (U3) multiplica por $\beta$ y cancela $V_{cm}$ si los pares resistivos son iguales:

$$G_d = A\cdot\beta = \left(1 + \frac{2R_1}{R_g}\right)\frac{R_3}{R_2}, \qquad R_g = \frac{2R_1}{A-1} = \frac{2\,(10\ \text{k}\Omega)}{101-1} = 200\ \Omega \;\Rightarrow\; G_d = 101 \cdot 10 = 1010$$

**Filtro Sallen-Key de ganancia unitaria** (mismo diseño del Lab 4, R1 = R2 = 9.1 kΩ, C1 = 220 nF, C2 = 100 nF):

$$H(s) = \frac{1}{s^2 R_1 R_2 C_1 C_2 + s\,C_2 (R_1 + R_2) + 1}, \qquad f_0 = 117.91\ \text{Hz},\quad Q = 0.7416,\quad f_c = 123.39\ \text{Hz}$$

A 1 kHz la respuesta teórica es $|H| = -37.13$ dB, que es la atenuación esperada para el ruido diferencial.

**Frecuencia cardiaca** a partir del intervalo entre picos R consecutivos:

$$FC\ (\text{lpm}) = \frac{60}{RR\ (\text{s})}$$

> **¿Por qué no basta con amplificar?** Si los 2 Vpp de 60 Hz pasaran con Gd = 1010, la salida teórica sería de ±1010 V. Con ±12 V de alimentación el op-amp se saturaría al instante y el ECG quedaría recortado. Por eso el rechazo de modo común tiene que ocurrir **antes** de la ganancia alta y el filtrado.

---

## Estructura del repositorio

```
lab5-acondicionamiento-ecg/
├── simulacion/
│   ├── Lab5_G02.asc                 ← esquemático LTspice de la cadena completa (G02)
│   ├── ECG_G02.txt                  ← señal PWL de entrada (debe estar junto al .asc)
│   ├── Lab5_G02.net                 ← netlist exportada por LTspice
│   ├── Lab5_G02.log                 ← registro de la corrida con las 4 mediciones .meas
│   ├── Lab5_G02.raw.xz              ← resultados binarios del .tran (0–6 s, 336 026 puntos), comprimidos
│   ├── Lab5_G02.op.raw · Lab5_G02.db← punto de operación y base de datos de mediciones de LTspice
│   ├── esquematico_Lab5_G02.png     ← esquemático renderizado desde el .asc
│   ├── referencia_lab4/Lab4_G02.asc ← filtro Sallen-Key original del Lab 4
│   └── README.md                    ← nodos, componentes y directivas
├── data/
│   ├── Lab5_G02_ondas_1_6s.csv      ← V(inp), V(inm), V(inp)−V(inm), V(ina), V(out) cada 100 µs
│   ├── Lab5_G02_FFT_1_6s.csv        ← espectros FFT de V(ina) y V(out), 0–5 kHz
│   ├── resultados_G02.json          ← todas las mediciones e indicadores
│   ├── tabla1 … tabla6 (.csv)       ← tablas del informe
│   └── README.md
├── analysis/
│   ├── run_lab5_g02.py              ← script original: LTspice por lotes, .raw, FFT, picos R, CSV, JSON y figuras
│   ├── build_informe_lab5.py        ← script que vuelca resultados y figuras en el informe .docx
│   ├── verificar_resultados.py      ← verificación independiente sin LTspice (cualquier SO)
│   ├── render_esquematico.py        ← dibuja el esquemático a partir del .asc
│   └── requirements.txt
├── docs/
│   ├── galeria.md                   ← las 9 figuras del informe con leyenda
│   └── img/                         ← diagrama de bloques y figuras por etapa
├── LICENSE
└── README.md
```

---

## Archivos y repositorio (Tabla S2)

Registro de los archivos de simulación del informe, tal como se solicita en la **Tabla S2** (sección 8, Software y archivos de simulación).

| Archivo | Descripción | Enlace |
|---|---|---|
| `Lab5_G02.asc` | Esquemático completo de la cadena ECG en LTspice (Grupo G02) | [`simulacion/Lab5_G02.asc`](simulacion/Lab5_G02.asc) |
| `ECG_G02.txt` | Señal sintética PWL de ECG de 6 s a 64 lpm (pico R de 1 mV) | [`simulacion/ECG_G02.txt`](simulacion/ECG_G02.txt) |
| `Lab5_G02_ondas_1_6s.csv` / `Lab5_G02_FFT_1_6s.csv` | Datos exportados de formas de onda (1–6 s) y espectros FFT de ina y out | [`data/Lab5_G02_ondas_1_6s.csv`](data/Lab5_G02_ondas_1_6s.csv) · [`data/Lab5_G02_FFT_1_6s.csv`](data/Lab5_G02_FFT_1_6s.csv) |
| `run_lab5_g02.py` / `resultados_G02.json` | Script de automatización, análisis FFT/RR y registro JSON de mediciones | [`analysis/run_lab5_g02.py`](analysis/run_lab5_g02.py) · [`data/resultados_G02.json`](data/resultados_G02.json) |
| `Lab4_G02.asc` | Filtro Sallen-Key del Laboratorio 4 reutilizado en la Etapa C | [`simulacion/referencia_lab4/Lab4_G02.asc`](simulacion/referencia_lab4/Lab4_G02.asc) |

Archivos complementarios: [registro `.meas`](simulacion/Lab5_G02.log) · [netlist](simulacion/Lab5_G02.net) · [resultados `.raw`](simulacion/Lab5_G02.raw.xz) · [script de verificación](analysis/verificar_resultados.py) · [galería de figuras](docs/galeria.md).

---

## Software y modelos (Tabla S1)

| Software / modelo | Versión | Uso en el laboratorio |
|---|:--:|---|
| LTspice (Analog Devices) | 26.1.1 | Captura esquemática (`Lab5_G02.asc`), simulación transitoria (`.tran`) y mediciones `.meas` |
| UniversalOpAmp2 (level2) | Librería nativa LTspice | Modelo de los 4 op-amps alimentados con ±12 V (3 para el INA y 1 para el Sallen-Key) |
| Python (NumPy, SciPy, Matplotlib, python-docx) | 3.12.6 | Lectura del `.raw` binario, FFT, detección de picos R, exportación CSV y figuras |

---

## Circuito simulado

<p align="center"><img src="simulacion/esquematico_Lab5_G02.png" width="100%" alt="Esquemático Lab5_G02.asc"><br><sub><b>Figura 2.</b> Esquemático de <code>Lab5_G02.asc</code>, dibujado a partir del propio archivo (coordenadas, componentes, nodos y directivas). Fuentes en serie a la izquierda, INA de tres op-amps al centro y Sallen-Key a la derecha.</sub></p>

<p align="center"><img src="docs/img/diagrama_bloques_G02.png" width="90%" alt="Diagrama de bloques"><br><sub><b>Figura 1.</b> Diagrama de bloques de la cadena y nodos de medición inp, inm, ina y out.</sub></p>

| Etapa | Componente | Valor | Función |
|---|---|:--:|---|
| A | Vcm | `SINE(0 1 60)` | Interferencia de red de 60 Hz y 1 V en modo común (tierra → inm) |
| A | VECG | `PWL FILE=ECG_G02.txt` | ECG sintético de 6 s, pico R de 1 mV, 64 lpm |
| A | Vruido | `SINE(0 0.1m 1k)` | Ruido diferencial de 1 kHz y 0.2 mVpp (hasta inp) |
| B | R1a, R1b | 10 kΩ | Realimentación de U1 y U2 |
| B | Rg | 200 Ω | Resistencia compartida que fija A = 101 |
| B | R2a, R2b | 10 kΩ | Entradas del restador U3 |
| B | R3a, R3b | 100 kΩ | Referencia a tierra y realimentación de U3 (β = 10) |
| C | R1, R2 | 9.1 kΩ | Red resistiva del Sallen-Key (asignada a G02) |
| C | C1 / C2 | 220 nF / 100 nF | Realimentación hacia `out` / a tierra en la entrada de U4 |
| — | U1 – U4 | UniversalOpAmp2 | Avol = 1Meg, GBW = 10Meg, ±12 V |

Detalle de nodos, netlist y directivas: [`simulacion/README.md`](simulacion/README.md).

---

## Cómo reproducir la simulación

<details open>
<summary><b>En LTspice (Windows)</b></summary>

1. Descargar la carpeta [`simulacion/`](simulacion/) completa: `ECG_G02.txt` **debe estar en la misma carpeta** que `Lab5_G02.asc`, porque la fuente usa `PWL FILE=ECG_G02.txt`.
2. Abrir `Lab5_G02.asc` en LTspice 26.1.1 (la librería `UniversalOpAmp2` viene incluida) y ejecutar. Las directivas ya están en el esquemático:
   ```spice
   .tran 0 6 0 20u
   .options plotwinsize=0
   .meas TRAN Vinp_pp   PP  V(inp)       FROM 1 TO 6
   .meas TRAN Vdiff_max MAX V(inp,inm)   FROM 1 TO 6
   .meas TRAN Vmax_ina  MAX V(ina)       FROM 1 TO 6
   .meas TRAN Vmax_out  MAX V(out)       FROM 1 TO 6
   ```
3. Ver los resultados en **View → SPICE Error Log**; deben coincidir con [`Lab5_G02.log`](simulacion/Lab5_G02.log).
4. Para la FFT: en la ventana de formas de onda, **View → FFT**, seleccionar V(ina) y V(out) con el intervalo de 1 s a 6 s.
</details>

<details>
<summary><b>Automatización completa con Python (requiere LTspice en Windows)</b></summary>

```bash
pip install -r analysis/requirements.txt
# Editar WORKDIR al inicio del script con la carpeta que contiene Lab5_G02.asc y ECG_G02.txt
python analysis/run_lab5_g02.py
```

Escribe el `.asc`, ejecuta LTspice en modo por lotes (`-b`), captura el esquemático, lee el `.raw` binario, calcula la FFT (N = 262 144, 1–6 s) y los picos R, y genera los CSV, `resultados_G02.json` y las 8 figuras del informe. Luego `build_informe_lab5.py` vuelca todo en el informe `.docx`.
</details>

<details>
<summary><b>Verificación sin LTspice (cualquier sistema operativo)</b></summary>

```bash
pip install numpy scipy matplotlib
python analysis/verificar_resultados.py             # verificación + tablas CSV
python analysis/verificar_resultados.py --figuras   # además regenera las 8 figuras
```

Lee directamente `simulacion/Lab5_G02.raw.xz` (Python lo descomprime solo) y recalcula todo con el mismo algoritmo. Salida esperada:

```
[Datos  ] Lab5_G02.raw.xz: 336026 puntos, 0.0–6.0 s
[Teoría ] A = 101 | β = 10 | Gd = 1010 | Rg = 2·R1/(A−1) = 200 Ω
[Teoría ] Sallen-Key: f0 = 117.91 Hz | Q = 0.7416 | fc = 123.39 Hz | |H(1 kHz)| = -37.13 dB
[Teoría ] f(−40 dB) = 1179.65 Hz -> fs,min = 2359.30 Hz | retardo de grupo (10 Hz) = 1.84 ms
[Control] Etapa A · V(inp) pico a pico (≈ 2 V) = 2.0013 V    -> CUMPLE (1.9–2.1 V)
[Control] Etapa A · pico R de V(inp)−V(inm)  = 1.0985 mV   -> CUMPLE (1.0–1.2 mV)
[Control] Etapa B · Vmax_ina                 = 1.1093 V    -> CUMPLE (1.05–1.15 V)
[Control] Etapa C · Vmax_out                 = 1.0116 V    -> CUMPLE (0.9–1.02 V)
[Control] Etapa C · atenuación a 1 kHz       = 37.15 dB   -> CUMPLE (≥ 30 dB)
[Control] Etapa C · FC medida                = 64.00 lpm  -> Δ = 0.00 lpm frente a 64 lpm asignados
[FFT    ] pico 1 kHz: V(ina) = -22.94 dB | V(out) = -60.08 dB | atenuación = 37.15 dB (Lab 4: 37.14 dB .tran / 37.13 dB .ac)
[Picos R] 1.4396, 2.3768, 3.3146, 4.2518, 5.1896 s
[RR     ] 0.9371, 0.9379, 0.9371, 0.9379 s -> RR prom = 0.9375 s | FC = 64.00 lpm
[QRS    ] Vmax_out / (Gd·1 mV) = 1.0016
[JSON   ] máxima diferencia frente a resultados_G02.json = 0.00e+00 -> IDÉNTICO
[Resumen] 5/5 puntos de control cumplidos
```

> La tolerancia de ±5 % para "≈ 2 V" es la que usa el script; la guía solo indica un valor aproximado.
</details>

---

## Resultados por etapa

### Etapa A — Señal en los electrodos

Las tres fuentes se conectan en serie: Vcm eleva por igual a inp e inm, mientras que V(inp) − V(inm) contiene solo el ECG y el ruido de 1 kHz.

**Tabla 1 — Señales en los electrodos**

| Magnitud | Valor | Criterio |
|---|:--:|:--:|
| Valor pico a pico de V(inp) | **2.001 V** | ≈ 2 V |
| Pico R en V(inp) − V(inm) | **1.098 mV** | 1.0 – 1.2 mV |

<p align="center"><img src="docs/img/etapaA/etapaA_senales_G02.png" width="80%"><br><sub><b>Figura 3.</b> V(inp) respecto de tierra (arriba, 60 Hz dominante) y V(inp) − V(inm) (abajo, ECG + ruido de 1 kHz) entre 1 s y 3 s.</sub></p>

### Etapa B — Amplificador de instrumentación

**Tabla 2 — Resistencias del amplificador de instrumentación**

| Resistencia (guía) | Función | Valor |
|---|---|:--:|
| R1 | Realimentación de U1 / U2 (R1a, R1b) | 10 kΩ |
| Rg | Compartida entre entradas inversoras | 200 Ω |
| R2 | Entradas del restador (R2a, R2b) | 10 kΩ |
| R3 | Realimentación / referencia a tierra (R3a, R3b) | 100 kΩ |

Contrastado con las ecuaciones de diseño de [Wilaeba Electrónica](https://wilaebaelectronica.blogspot.com/2018/02/amplificador-de-instrumentacion.html) (Laiton, 2018): $v_o = A\beta(v_2 - v_1) + v_{ref}$ con $v_{ref} = 0$ al conectar R3a a tierra, lo que da Rg = 200 Ω y Gd = 1010.

**Tabla 3 — Salida del amplificador**

| Magnitud | Valor | Criterio |
|---|:--:|:--:|
| Vmax_ina | **1.109 V** | 1.05 – 1.15 V |
| Pico de 1 kHz en la FFT de V(ina) | **−22.94 dB** | Pico aislado en 1 kHz |

<table>
<tr>
<td align="center" width="50%"><img src="docs/img/etapaB/etapaB_tiempo_ina_G02.png" width="100%"><br><sub><b>Figura 4.</b> V(ina) entre 1 s y 3 s: sin 60 Hz y con el ruido de 1 kHz sobre el QRS.</sub></td>
<td align="center" width="50%"><img src="docs/img/etapaB/etapaB_fft_ina_G02.png" width="100%"><br><sub><b>Figura 5.</b> FFT de V(ina) (1–6 s): pico aislado de −22.94 dB en 1 kHz.</sub></td>
</tr>
</table>

### Etapa C — Filtro y lectura del ECG

**Tabla 4 — Salida del filtro**

| Magnitud | Valor | Criterio |
|---|:--:|:--:|
| Vmax_out | **1.012 V** | 0.90 – 1.02 V |
| Pico de 1 kHz en la FFT de V(out) | **−60.08 dB** | ≥ 30 dB bajo V(ina) |

**Tabla 5 — Picos R consecutivos en V(out) desde t = 1 s**

| Pico R | Instante (s) | Intervalo RR (s) |
|:--:|:--:|:--:|
| 1 | 1.4396 | — |
| 2 | 2.3768 | 0.9371 |
| 3 | 3.3146 | 0.9379 |
| 4 | 4.2518 | 0.9371 |
| 5 | 5.1896 | 0.9379 |

<table>
<tr>
<td align="center" width="50%"><img src="docs/img/etapaC/etapaC_fft_out_G02.png" width="100%"><br><sub><b>Figura 7.</b> FFT de V(out) frente a V(ina): el tono de 1 kHz baja 37.15 dB.</sub></td>
<td align="center" width="50%"><img src="docs/img/etapaC/etapaC_picosR_RR_G02.png" width="100%"><br><sub><b>Figura 8.</b> Cinco picos R e intervalos RR en V(out): FC = 64.00 lpm.</sub></td>
</tr>
</table>

<p align="center"><img src="docs/img/resultados/ltspice_meas_log_G02.png" width="80%"><br><sub><b>Figura 9.</b> Registro consolidado de las mediciones <code>.meas TRAN</code>, niveles FFT a 1 kHz e intervalos RR.</sub></p>

**Galería completa con leyendas:** [`docs/galeria.md`](docs/galeria.md)

---

## Resultados y discusión

**Tabla 6 — Resumen de resultados**

| Magnitud | Valor | Referencia |
|---|:--:|---|
| RR promedio | **0.9375 s** | — |
| Frecuencia cardiaca medida | **64.00 lpm** | Asignada: 64 lpm (Δ = 0.00 lpm) |
| Atenuación del ruido de 1 kHz entre ina y out | **37.15 dB** | Lab 4 a 1000 Hz: −37.14 dB (.tran) / −37.13 dB (.ac) |
| Cociente Vmax_out / (Gd · 1 mV) | **1.0016 (100.16 %)** | 1 = amplitud ideal sin filtro |

- **Frecuencia cardiaca.** Los cuatro intervalos RR alternan entre 0.9371 s y 0.9379 s (±0.37 ms) porque cada latido dura 937.5 ciclos del residuo de 1 kHz: la fase se invierte entre latidos pares e impares y desplaza levemente la cresta, sin cambiar la media. El filtro añade un retardo de grupo cercano a 2 ms (p. ej., 1.4375 s → 1.4396 s), igual para todos los latidos, que se cancela al restar instantes.
- **Atenuación de 1 kHz.** Los 37.15 dB coinciden con los 37.14 dB (.tran) y 37.13 dB (.ac) del [Lab 4](https://github.com/AxwellMz/lab4-filtro-sallen-key-pasa-bajos). La diferencia de 0.01–0.02 dB se debe al contenido espectral del ECG cerca de 1 kHz, a la interpolación uniforme de la ventana FFT y al paso de 20 µs.
- **Rechazo de 60 Hz.** Con el mismo Vcm en inp e inm no circula corriente por Rg, así que U1 y U2 copian Vcm con ganancia 1 y U3 lo cancela al cumplirse R3a/R2a = R3b/R2b. Amplificado por 1010, el 1 V de interferencia llevaría la salida a ±1010 V y saturaría el op-amp contra ±12 V.
- **Efecto sobre el QRS.** El pico R conserva el 100.16 % de su amplitud ideal porque la energía del QRS sintético está por debajo de 40–60 Hz, donde Q = 0.7416 da un realce leve (+0.03 dB a 40 Hz). Aun así, fc = 123.39 Hz queda por debajo de los 150 Hz recomendados para ECG diagnóstico (Kligfield et al., 2007): bajar fc rechaza más ruido pero redondea el QRS; subirla preserva la morfología pero deja pasar más ruido.
- **Análisis complementario (CMRR real).** En un INA discreto, el CMRR depende de la tolerancia del restador: CMRR ≈ Gd / (4·ΔR/R). Con resistencias al 1 % y Gd = 1010 puede caer a unos 25 250 (≈ 88 dB). Por eso los equipos usan INA monolíticos ajustados por láser (INA128, AD620) o resistencias de 0.01 %, junto con un circuito de pierna derecha (DRL).

---

## Cuestionario

<details>
<summary><b>1. ¿Cuándo incorporan los electrocardiógrafos un filtro notch de 60 Hz y qué efecto tiene sobre el ECG?</b></summary>

Se usa cuando la interferencia de red se convierte en tensión diferencial que el INA no puede cancelar: electrodos secos o mal adheridos que desbalancean la impedancia de contacto (efecto divisor descrito por Metting van Rijn et al., 1990), acoplamiento magnético en el lazo de cables o entornos con mucha interferencia (quirófano, UCI). Como el QRS tiene componentes entre 20 Hz y 100 Hz, un notch ancho o de fase no lineal atenúa sus deflexiones rápidas y genera oscilaciones (ringing) tras el complejo, que pueden alterar el punto J y el segmento ST o simular muescas (Kligfield et al., 2007; Webster, 2010). En registro diagnóstico conviene limitar su uso o emplear canceladores adaptativos de fase lineal.
</details>

<details>
<summary><b>2. Frecuencia de muestreo mínima para evitar aliasing de las componentes que el filtro no atenúa al menos 40 dB</b></summary>

Con la curva del Lab 4 (`Lab4_G02_AC.csv`), la ganancia cruza −40 dB en **f(−40 dB) = 1179.64 Hz** (interpolación entre 1174.90 Hz a −39.93 dB y 1202.26 Hz a −40.33 dB; teórico 1179.65 Hz). Por Nyquist, **fs,min = 2 · 1179.64 = 2359.28 Hz** (≈ 2.36 kHz; en la práctica 2.5 kHz o más). Si solo se exigiera que esas componentes no se plieguen dentro de la banda de paso [0, fc], bastaría fs ≥ 1179.64 + 123.39 = 1303.03 Hz, pero para evitar aliasing en todo el espectro se adopta 2359.28 Hz (Pallás-Areny y Webster, 1999).
</details>

<details>
<summary><b>3. Medidas de aislamiento y límites de corriente de fuga en equipos de ECG, y norma que los establece</b></summary>

Lo establecen la **IEC 60601-1** (requisitos generales de seguridad básica y funcionamiento esencial) y la norma particular **IEC 60601-2-25** (electrocardiógrafos). Los electrodos son partes aplicables **tipo CF**, normalmente a prueba de desfibrilación. Medidas: aislamiento galvánico reforzado entre la etapa flotante y la red (convertidores DC-DC aislados, optoacopladores o aisladores capacitivos/inductivos, con ensayos dieléctricos de hasta 4000 Vrms), limitación de corriente con resistencias de protección y descargadores o TVS frente a desfibrilación, y circuito DRL con corriente auxiliar limitada. Para tipo CF, la corriente de fuga del paciente y la auxiliar no deben superar **10 µA en condición normal** ni **50 µA en primer defecto**, y con tensión de red sobre la parte aplicada también ≤ 50 µA (Webster, 2010).
</details>

---

## Conclusiones

1. **Etapa A.** La señal de un solo electrodo V(inp) queda dominada por la interferencia de 60 Hz (**2.001 Vpp**) y oculta el ECG de 1 mV; la diferencia V(inp) − V(inm) recupera el latido con picos R de **1.098 mV**.
2. **Etapa B.** El INA de tres op-amps con **Gd = 1010** (Rg = 200 Ω, contrastado con Wilaeba Electrónica) rechaza los 60 Hz en su restador balanceado y amplifica el ECG y el ruido de 1 kHz hasta **Vmax_ina = 1.109 V**, con un pico de **−22.94 dB** a 1 kHz.
3. **Etapa C.** El Sallen-Key del grupo (fc = 123.39 Hz) atenúa el ruido de 1 kHz en **37.15 dB** (de −22.94 a −60.08 dB), en acuerdo con los −37.14 dB del Lab 4, y entrega **Vmax_out = 1.012 V** (cociente QRS = 1.0016).
4. **Lectura del ECG.** Con cinco picos R desde t = 1 s se obtuvo **RR = 0.9375 s** y **FC = 64.00 lpm**, idéntica a la asignada al grupo G02.

---

## Referencias

1. Franco, S. (2015). *Design with operational amplifiers and analog integrated circuits* (4.ª ed.). McGraw-Hill Education.
2. International Electrotechnical Commission. (2011). *Medical electrical equipment — Part 2-25: Particular requirements for the basic safety and essential performance of electrocardiographs* (IEC 60601-2-25:2011). https://webstore.iec.ch/en/publication/2636
3. International Electrotechnical Commission. (2012). *Medical electrical equipment — Part 1: General requirements for basic safety and essential performance* (IEC 60601-1:2005+AMD1:2012).
4. Karki, J. (2002). *Analysis of the Sallen-Key architecture* (Application Report SLOA024B). Texas Instruments. https://www.ti.com/lit/an/sloa024b/sloa024b.pdf
5. Kitchin, C., & Counts, L. (2006). *A designer's guide to instrumentation amplifiers* (3.ª ed.). Analog Devices.
6. Kligfield, P., Gettes, L. S., Bailey, J. J., Childers, R., Deal, B. J., Hancock, E. W., et al. (2007). Recommendations for the standardization and interpretation of the electrocardiogram: Part I. *Circulation, 115*(10), 1306–1324. https://doi.org/10.1161/CIRCULATIONAHA.106.180200
7. Laiton, W. (2018). *Amplificador de instrumentación*. Wilaeba Electrónica. https://wilaebaelectronica.blogspot.com/2018/02/amplificador-de-instrumentacion.html
8. Metting van Rijn, A. C., Peper, A., & Grimbergen, C. A. (1990). High-quality recording of bioelectric events. Part 1: Interference reduction, theory and practice. *Medical and Biological Engineering and Computing, 28*(5), 389–397.
9. Pallás-Areny, R., & Webster, J. G. (1999). *Analog signal processing*. John Wiley & Sons.
10. Webster, J. G. (Ed.). (2010). *Medical instrumentation: Application and design* (4.ª ed.). John Wiley & Sons.

---

## Integrantes

**Sección L13 · Grupo G02** (representante: Fernández Cuevas, Jesús Alberto) · Docente: **PhD. María Elisa Armas Alvarado** · Fecha de entrega: 5 de diciembre de 2026

| N.º | Integrante | Código |
|:--:|---|:--:|
| 1 | Aguilar Anamaria, Samuel Alessandro | 23190362 |
| 2 | Fernández Cuevas, Jesús Alberto | 23190372 |
| 3 | Laurente Caldas, Gabriel Alexander | 23190376 |
| 4 | Mora Zeña, Axel Tadeo Uriel | 23190381 |
| 5 | Pantoja Iturrizaga, Diego Felipe | 23190127 |

<div align="center"><sub>UNMSM · Instrumentación Biomédica III · 2026 · Licencia MIT · <a href="https://github.com/AxwellMz/lab1-acondicionamiento-alta-impedancia">Laboratorio N.º 1</a> · <a href="https://github.com/AxwellMz/lab2-etapa-ganancia-calibracion">Laboratorio N.º 2</a> · <a href="https://github.com/AxwellMz/lab3-amplificador-instrumentacion-cmrr">Laboratorio N.º 3</a> · <a href="https://github.com/AxwellMz/lab4-filtro-sallen-key-pasa-bajos">← Laboratorio N.º 4</a></sub></div>
