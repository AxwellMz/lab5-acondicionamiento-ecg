<div align="center">

# Cadena de acondicionamiento de un ECG
### Amplificador de instrumentación y filtro activo pasa-bajos

**Informe de Laboratorio N.º 5 · Instrumentación Biomédica III · Sección L13 · Grupo G02**<br>
Escuela Profesional de Ingeniería Biomédica · Facultad de Ingeniería Electrónica y Eléctrica<br>
**Universidad Nacional Mayor de San Marcos**<br>
Modalidad: simulación en LTspice

![LTspice](https://img.shields.io/badge/LTspice-26.1.1-0067B9)
![Op-amp](https://img.shields.io/badge/Op--amps-4×%20UniversalOpAmp2%20(±12%20V)-6F42C1)
![Gd](https://img.shields.io/badge/Gd-1010-CC0000)
![Python](https://img.shields.io/badge/Python-3.12.6-3776AB?logo=python&logoColor=white)
![Atenuación](https://img.shields.io/badge/atenuación%201%20kHz-37.15%20dB-2EA44F)
![FC](https://img.shields.io/badge/FC%20medida-64.00%20lpm%20(Δ%20=%200.00)-2EA44F)
![Control](https://img.shields.io/badge/puntos%20de%20control-cumplidos-2EA44F)
![Licencia](https://img.shields.io/badge/licencia-MIT-lightgrey)

<img src="docs/img/etapaC/etapaC_ina_vs_out_G02.png" width="85%" alt="V(ina) con ruido de 1 kHz frente a V(out) filtrada">

<sub>V(ina) a la salida del amplificador de instrumentación (gris, con ruido de 1 kHz) y V(out) tras el filtro Sallen-Key (azul), entre 1 s y 3 s (Figura 6 del informe).</sub>

</div>

---

## Contenido

1. [Resumen](#1-resumen)
2. [Objetivos](#2-objetivos)
3. [Marco teórico y contexto de aplicación](#3-marco-teórico-y-contexto-de-aplicación)
4. [Desarrollo de la simulación](#4-desarrollo-de-la-simulación)
5. [Resultados y discusión](#5-resultados-y-discusión)
6. [Cuestionario y preguntas de ampliación](#6-cuestionario-y-preguntas-de-ampliación)
7. [Conclusiones](#7-conclusiones)
8. [Software y archivos de simulación](#8-software-y-archivos-de-simulación) · **Tablas S1 y S2**
9. [Referencias bibliográficas](#9-referencias-bibliográficas)

Además: [Resultados en un vistazo](#resultados-en-un-vistazo) · [Estructura del repositorio](#estructura-del-repositorio) · [Cómo reproducir la simulación](#cómo-reproducir-la-simulación) · [Integrantes](#integrantes)

---

## Resultados en un vistazo

<div align="center">

| Punto de control | Criterio de la guía | Resultado | Estado |
|---|:--:|:--:|:--:|
| Etapa A · V(inp) pico a pico | ≈ 2 Vpp | **2.001 V** | ✅ |
| Etapa A · Pico R en V(inp) − V(inm) | 1.0 – 1.2 mV | **1.098 mV** | ✅ |
| Etapa B · Vmax_ina | 1.05 – 1.15 V | **1.109 V** | ✅ |
| Etapa B · Pico de 1 kHz en la FFT de V(ina) | Pico aislado | **−22.94 dB** | ✅ |
| Etapa C · Vmax_out | 0.90 – 1.02 V | **1.012 V** | ✅ |
| Etapa C · Atenuación del tono de 1 kHz | ≥ 30 dB | **37.15 dB** | ✅ |
| Etapa C · Frecuencia cardiaca medida | 64 lpm asignados | **64.00 lpm (Δ = 0.00)** | ✅ |

</div>

---

## 1. Resumen

Se simuló en **LTspice 26.1.1** (directivas `.tran 0 6 0 20u` y `.options plotwinsize=0`) una cadena completa de acondicionamiento para recuperar una señal de ECG sintética de **1 mV** (`ECG_G02.txt`, frecuencia cardiaca asignada de **64 lpm**) contaminada con una interferencia de red en modo común de **60 Hz y 1 V** de amplitud (Vcm) y ruido diferencial de **1 kHz y 0.2 mV pico a pico** (Vruido).

La cadena usa cuatro UniversalOpAmp2 a ±12 V: un **amplificador de instrumentación de tres operacionales** con ganancia diferencial teórica **Gd = 1010** (Rg = 200 Ω, R1a = R1b = R2a = R2b = 10 kΩ, R3a = R3b = 100 kΩ) conectado al **filtro activo pasa-bajos Sallen-Key** de segundo orden del grupo G02 (R1 = R2 = 9.1 kΩ, C1 = 220 nF, C2 = 100 nF, fc = 123.39 Hz). Todas las mediciones se hicieron en régimen permanente, desde t = 1 s:

- **Etapa A:** V(inp) respecto de tierra está dominada por la senoidal de 60 Hz (**2.001 Vpp**); el ECG solo aparece en V(inp) − V(inm), con picos R de **1.098 mV**.
- **Etapa B:** el amplificador rechazó los 60 Hz y entregó **Vmax_ina = 1.109 V**, con un pico espectral en 1 kHz de **−22.94 dB**.
- **Etapa C:** el filtro atenuó el ruido de 1 kHz en **37.15 dB** (hasta −60.08 dB), en concordancia con los −37.14 dB medidos a 1000 Hz en el [Laboratorio 4](https://github.com/AxwellMz/lab4-filtro-sallen-key-pasa-bajos). La salida limpia tiene **Vmax_out = 1.012 V** y cinco picos R separados por un **RR promedio de 0.9375 s**, es decir, **64.00 lpm** (0.00 lpm de diferencia con la asignada).

---

## 2. Objetivos

**Objetivo general.** Recuperar, mediante simulación en LTspice, una señal de ECG de 1 mV contaminada por interferencia de red de modo común y por ruido de alta frecuencia, con una cadena formada por un amplificador de instrumentación y un filtro activo pasa-bajos.

**Objetivos específicos.**

- Comprobar que, medida respecto de tierra, la señal simulada en un electrodo está dominada por la interferencia de 60 Hz y que el ECG solo aparece en la diferencia entre los dos electrodos.
- Verificar que el amplificador de instrumentación, con ganancia diferencial de 1010, elimina la interferencia de modo común y amplifica el ECG junto con el ruido de 1 kHz.
- Verificar que el filtro pasa-bajos atenúa el ruido de 1 kHz y medir la frecuencia cardiaca a partir del ECG acondicionado.

---

## 3. Marco teórico y contexto de aplicación

**El ECG.** Registra en la superficie corporal los biopotenciales de la despolarización y repolarización del miocardio: onda P (despolarización auricular), complejo QRS (despolarización ventricular, < 120 ms y ≈ 1 mV en el pico R) y onda T (repolarización ventricular) (Webster, 2010). El QRS concentra la energía de alta frecuencia, por lo que las guías clínicas piden un ancho de banda diagnóstico de al menos **150 Hz** (Kligfield et al., 2007). La frecuencia cardiaca se obtiene del intervalo entre picos R:

$$FC\ (\text{lpm}) = \frac{60}{RR\ (\text{s})}$$

**Interferencia de modo común.** El cuerpo se acopla capacitivamente a la red de 60 Hz y a tierra, lo que induce una tensión igual en todos los electrodos que puede llegar al voltio, más de tres órdenes de magnitud sobre el ECG (Metting van Rijn et al., 1990; Webster, 2010). La información fisiológica está solo en la tensión diferencial; el ruido de 1 kHz, al ser diferencial, se amplifica con el ECG y debe eliminarse por filtrado:

$$V_d = V_{inp} - V_{inm}, \qquad V_{cm} = \frac{V_{inp} + V_{inm}}{2}$$

**Amplificador de instrumentación de tres op-amps** (Franco, 2015; Kitchin y Counts, 2006; Laiton, 2018). La etapa de entrada (dos no inversores unidos por Rg) da alta impedancia, amplifica $V_d$ por $A$ y pasa $V_{cm}$ con ganancia unitaria. El restador (ganancia $\beta$) cancela $V_{cm}$ si R2a = R2b y R3a = R3b:

$$G_d = \left(1 + \frac{2R_1}{R_g}\right)\cdot\frac{R_3}{R_2}$$

**Filtro Sallen-Key de segundo orden** (Karki, 2002). Atenúa a −40 dB/década el ruido de 1 kHz y conserva la banda útil del ECG:

$$H(s) = \frac{1}{s^2 R_1 R_2 C_1 C_2 + s\,C_2 (R_1 + R_2) + 1}, \qquad f_0 = 117.91\ \text{Hz},\quad Q = 0.7416,\quad f_c = 123.39\ \text{Hz}$$

**FFT.** Aplicada en régimen permanente, cuantifica en decibelios la eliminación de cada interferencia (Pallás-Areny y Webster, 1999).

---

## 4. Desarrollo de la simulación

Cadena completa para el grupo **G02** (R1 = R2 = 9.1 kΩ, FC asignada = 64 lpm) en LTspice 26.1.1, integrando las Etapas A, B y C de la guía y evaluando los nodos **inp, inm, ina y out**.

### 4.1 Diagrama de bloques

<p align="center"><img src="docs/img/diagrama_bloques_G02.png" width="100%" alt="Diagrama de bloques"><br><sub><b>Figura 1.</b> Diagrama de bloques de la cadena de acondicionamiento de ECG y nodos de medición (Grupo G02).</sub></p>

```mermaid
flowchart LR
    A["Etapa A · Fuentes en serie<br/>Vcm SINE(0 1 60)<br/>VECG PWL FILE=ECG_G02.txt<br/>Vruido SINE(0 0.1m 1k)"] -->|"inp / inm"| B["Etapa B · INA<br/>U1, U2, U3 · Gd = 1010"]
    B -->|"ina"| C["Etapa C · Sallen-Key<br/>U4 · fc = 123.39 Hz"]
    C -->|"out"| D["Lectura 1–6 s<br/>.meas · FFT · RR → lpm"]
```

### 4.2 Esquemático en LTspice

El circuito se guardó como [`Lab5_G02.asc`](simulacion/Lab5_G02.asc) en la misma carpeta que [`ECG_G02.txt`](simulacion/ECG_G02.txt). Los cuatro op-amps son UniversalOpAmp2 a ±12 V (VCC = +12 V, VEE = −12 V), con `.tran 0 6 0 20u` (50 muestras por periodo del ruido de 1 kHz) y `.options plotwinsize=0` para evitar la compresión de datos.

<p align="center"><img src="simulacion/esquematico_Lab5_G02.png" width="100%" alt="Esquemático Lab5_G02.asc en LTspice"><br><sub><b>Figura 2.</b> Esquemático completo simulado en LTspice 26.1.1 (Lab5_G02.asc) con nodos rotulados y directivas.</sub></p>

Detalle de nodos, netlist y mediciones: [`simulacion/README.md`](simulacion/README.md).

### 4.3 Etapa A — Señal en los electrodos

**Procedimiento seguido.** Rama serie de tres fuentes con el positivo hacia inp y tierra abajo: **Vcm = SINE(0 1 60)** entre tierra e inm (interferencia de red), **VECG = PWL FILE=ECG_G02.txt** sobre inm (6 s de ECG con pico R de 1 mV) y **Vruido = SINE(0 0.1m 1k)** hasta inp (1 kHz, 0.2 mVpp). Así Vcm eleva por igual a inp e inm, y V(inp) − V(inm) contiene solo el ECG y el ruido. Se simuló de 0 a 6 s con paso máximo de 20 µs, se observaron las señales entre 1 s y 3 s y se midió con `.meas` entre 1 s y 6 s.

**Tabla 1. Señal en los electrodos (Guía, Etapa A, paso 5)**

| Magnitud | Valor |
|---|:--:|
| Valor pico a pico de V(inp) (V) | **2.001 V** |
| Pico R en V(inp) − V(inm) (mV) | **1.098 mV** |

**Evidencia.** V(inp) es una senoidal de 60 Hz de 2.001 Vpp (≈ 2 Vpp) en la que el ECG es imperceptible; V(inp) − V(inm) muestra el ECG completo con el ruido de 1 kHz y picos R de 1.098 mV (rango esperado: 1.0 a 1.2 mV).

<p align="center"><img src="docs/img/etapaA/etapaA_senales_G02.png" width="80%"><br><sub><b>Figura 3.</b> Etapa A: señal en un electrodo V(inp) respecto de tierra y señal diferencial V(inp) − V(inm) entre 1 s y 3 s.</sub></p>

### 4.4 Etapa B — Amplificador de instrumentación

**Procedimiento seguido.** Tres UniversalOpAmp2 a ±12 V. En la entrada, inp va a la no inversora de **U1** e inm a la de **U2**; entre sus inversoras está **Rg = 200 Ω** y la realimentación es **R1a = R1b = 10 kΩ**. En el restador **U3**, la salida de U1 entra por la no inversora con **R2a = 10 kΩ** y **R3a = 100 kΩ** a tierra, y la de U2 por la inversora con **R2b = 10 kΩ** y **R3b = 100 kΩ** de realimentación hasta **ina**. El resultado es una salida no invertida con **Gd = 1010**.

**Tabla 2. Contraste con el procedimiento de Wilaeba Electrónica (Guía, Etapa B, paso 2)**

| Resistencia en la Figura 2 de la guía | Resistencia equivalente en Wilaeba | Valor |
|:--:|---|:--:|
| R1 | R1 (dos resistencias de realimentación en U1/U2) | 10 kΩ |
| Rg | Rg (resistencia compartida entre entradas inversoras) | 200 Ω |
| R2 | R2 (resistencias de entrada del sumador-restador) | 10 kΩ |
| R3 | R3 (resistencias de realimentación / referencia a tierra) | 100 kΩ |

En [Wilaeba Electrónica](https://wilaebaelectronica.blogspot.com/2018/02/amplificador-de-instrumentacion.html) (Laiton, 2018) la ecuación de diseño es $v_o = A\beta(v_2 - v_1) + v_{ref}$, con $A = 1 + 2R_1/R_g$ y $\beta = R_3/R_2$. Allí +IN (v2) está abajo y −IN (v1) arriba, al revés que en la Figura 2 de la guía, y $v_{ref} = 0$ V al conectar R3a a tierra. Despejando Rg para A = 101:

$$R_g = \frac{2R_1}{A-1} = \frac{2\,(10\ \text{k}\Omega)}{101-1} = \frac{20\ \text{k}\Omega}{100} = 200\ \Omega, \qquad \beta = \frac{100\ \text{k}\Omega}{10\ \text{k}\Omega} = 10, \qquad G_d = 101 \cdot 10 = 1010$$

**Tabla 3. Mediciones en el nodo ina (Guía, Etapa B, pasos 3 y 4)**

| Magnitud | Valor |
|---|:--:|
| Vmax_ina (V) | **1.109 V** |
| Pico de 1 kHz en el espectro de V(ina) (dB) | **−22.94 dB** |

**Evidencia.** Desaparece la oscilación de 60 Hz, el ECG aparece amplificado con el ruido de 1 kHz encima, Vmax_ina = 1.109 V (rango 1.05–1.15 V) y la FFT muestra un pico aislado de −22.94 dB en 1 kHz.

<table>
<tr>
<td align="center" width="50%"><img src="docs/img/etapaB/etapaB_tiempo_ina_G02.png" width="100%"><br><sub><b>Figura 4.</b> Etapa B: señal amplificada V(ina) entre 1 s y 3 s con detalle del complejo QRS y ruido de 1 kHz superpuesto.</sub></td>
<td align="center" width="50%"><img src="docs/img/etapaB/etapaB_fft_ina_G02.png" width="100%"><br><sub><b>Figura 5.</b> Etapa B: espectro FFT de V(ina) en el intervalo de 1 s a 6 s con el pico aislado de 1 kHz en −22.94 dB.</sub></td>
</tr>
</table>

### 4.5 Etapa C — Filtro y lectura del ECG

**Procedimiento seguido.** A la salida ina se conectó el Sallen-Key de ganancia unitaria del Laboratorio 4: **R1 = R2 = 9.1 kΩ** en serie, **C1 = 220 nF** de realimentación positiva hacia out y **C2 = 100 nF** a tierra en la entrada no inversora de **U4** (seguidor a ±12 V). Tras simular de 0 a 6 s se midió Vmax_out con `.meas`, se obtuvo la FFT de V(out) entre 1 s y 6 s y se ubicaron cinco picos R consecutivos desde t = 1 s.

**Tabla 4. Mediciones en el nodo out (Guía, Etapa C, pasos 2 y 3)**

| Magnitud | Valor |
|---|:--:|
| Vmax_out (V) | **1.012 V** |
| Pico de 1 kHz en el espectro de V(out) (dB) | **−60.08 dB** |

**Tabla 5. Instantes de los picos R en V(out) (Guía, Etapa C, paso 4)**

| Pico | Instante t (s) | Intervalo RR (s) |
|:--:|:--:|:--:|
| 1 | 1.4396 | — |
| 2 | 2.3768 | 0.9371 |
| 3 | 3.3146 | 0.9379 |
| 4 | 4.2518 | 0.9371 |
| 5 | 5.1896 | 0.9379 |

**Evidencia.** En V(out) desaparece el ruido de 1 kHz, el pico espectral cae a −60.08 dB (37.15 dB bajo ina, por encima de los 30 dB exigidos), Vmax_out = 1.012 V está dentro de [0.90; 1.02] V y la FC medida es 64.00 lpm.

<p align="center"><img src="docs/img/etapaC/etapaC_ina_vs_out_G02.png" width="80%"><br><sub><b>Figura 6.</b> Etapa C: comparación temporal de V(ina) y V(out) superpuestas entre 1 s y 3 s con detalle del QRS limpio.</sub></p>

<table>
<tr>
<td align="center" width="50%"><img src="docs/img/etapaC/etapaC_fft_out_G02.png" width="100%"><br><sub><b>Figura 7.</b> Etapa C: espectro FFT de V(out) frente a V(ina) en [1 s, 6 s], mostrando 37.15 dB de atenuación a 1 kHz.</sub></td>
<td align="center" width="50%"><img src="docs/img/etapaC/etapaC_picosR_RR_G02.png" width="100%"><br><sub><b>Figura 8.</b> Etapa C: detección de los cinco picos R consecutivos en V(out) e intervalos RR entre 1 s y 6 s.</sub></td>
</tr>
</table>

<p align="center"><img src="docs/img/resultados/ltspice_meas_log_G02.png" width="80%"><br><sub><b>Figura 9.</b> Registro consolidado de mediciones automáticas (.meas TRAN), niveles FFT a 1 kHz e intervalos RR en LTspice 26.1.1.</sub></p>

Galería con las 9 figuras: [`docs/galeria.md`](docs/galeria.md).

---

## 5. Resultados y discusión

**Tabla 6. Resultados derivados (Guía, sección 7)**

| Magnitud | Valor | Referencia |
|---|:--:|---|
| RR promedio (s) | **0.9375 s** | — |
| Frecuencia cardiaca medida (lpm) | **64.00 lpm** | Asignada: 64 lpm (Δ = 0.00 lpm) |
| Atenuación del ruido de 1 kHz entre ina y out (dB) | **37.15 dB** | Lab 4 a 1000 Hz: −37.14 dB (.tran) / −37.13 dB (.ac) |
| Cociente Vmax_out / (Gd · 1 mV) | **1.0016 (100.16 %)** | — |

1. **Frecuencia cardiaca.** Los intervalos RR fueron 0.9371, 0.9379, 0.9371 y 0.9379 s: RR_prom = 0.9375 s y FC = 60 / 0.9375 = **64.00 lpm**, sin error frente a la asignada. La alternancia de ±0.37 ms se debe a que cada latido contiene 937.5 ciclos del residuo de 1 kHz (fase opuesta en latidos pares e impares), lo que desplaza levemente la cresta sin cambiar la media. El filtro añade un retardo de grupo cercano a 2 ms (p. ej., 1.4375 s → 1.4396 s), igual en todos los latidos, que se cancela al restar instantes.
2. **Atenuación del ruido de 1 kHz.** La diferencia entre ina (−22.94 dB) y out (−60.08 dB) es **37.15 dB**. En el Laboratorio 4 el mismo filtro dio −37.14 dB (.tran) y −37.13 dB (.ac) a 1000 Hz. La discrepancia de 0.01–0.02 dB se debe al residuo espectral del ECG cerca de 1 kHz, a la interpolación uniforme en la ventana FFT de 1 a 6 s y al paso finito de 20 µs.
3. **Rechazo de la interferencia de red.** Los 2.001 Vpp de 60 Hz de V(inp) desaparecen en V(ina). Con el mismo Vcm en inp e inm no circula corriente por Rg, y U1 y U2 copian Vcm con ganancia unitaria. La cancelación ocurre en U3 si se cumple R3a/R2a = R3b/R2b (aquí, pares idénticos). Si 1 V de interferencia se amplificara por 1010, la salida teórica sería de ±1010 V y el op-amp se saturaría contra ±12 V, inutilizando el ECG.
4. **Efecto del filtro sobre el complejo QRS.** El cociente 1.0116 V / 1.010 V = **1.0016** indica que el pico R conserva prácticamente el 100 % de su amplitud ideal. La mayor parte de la energía del QRS sintético (~60 ms) está por debajo de 40–60 Hz, donde Q = 0.7416 (> 0.7071 de Butterworth) da un realce leve (+0.03 dB a 40 Hz), y queda además un residuo de 1 kHz (~1.4 mVpp) sobre el vértice. Aun así, con fc = 123.39 Hz < 150 Hz el filtro no cumple estrictamente el criterio AHA/ACC/HRS para ECG diagnóstico y suaviza ligeramente la pendiente del pico R. Bajar fc rechaza más ruido pero redondea el QRS; subirla preserva la morfología pero deja pasar más ruido.

**Análisis complementario.** En un amplificador de instrumentación discreto, el CMRR depende de la tolerancia del restador: con un desapareamiento ΔR/R en el peor caso, CMRR ≈ Gd / (4·ΔR/R) (Pallás-Areny y Webster, 1999; Kitchin y Counts, 2006). Con resistencias al 1 % y Gd = 1010 puede caer a ~25 250 (≈ 88 dB). Por eso los equipos biomédicos usan INA monolíticos ajustados por láser (INA128, AD620) o resistencias de 0.01 %, junto con un circuito de pierna derecha (DRL).

---

## 6. Cuestionario y preguntas de ampliación

<details>
<summary><b>1. Investigar en qué casos los electrocardiógrafos incorporan un filtro rechaza-banda (notch) de 60 Hz y qué efecto puede tener sobre la morfología del ECG.</b></summary>

<br>Se incorpora un notch de 60 Hz (o 50 Hz, según la red) cuando la interferencia de línea se convierte en tensión diferencial que el amplificador de instrumentación no puede cancelar. Esto ocurre sobre todo con desequilibrios de impedancia electrodo-piel (electrodos secos o mal adheridos, que convierten la corriente de modo común en caída diferencial por el efecto divisor descrito por Metting van Rijn et al., 1990), con acoplamiento magnético en el bucle de cables del paciente o en entornos con alta interferencia (quirófanos, UCI). Como el QRS tiene componentes importantes entre 20 Hz y 100 Hz, un notch demasiado ancho o de fase no lineal atenúa sus deflexiones rápidas y genera oscilaciones (ringing) tras el complejo, que pueden alterar el punto J, desviar el segmento ST o simular muescas y potenciales tardíos (Kligfield et al., 2007; Webster, 2010). En registro diagnóstico se prefiere limitar su uso o emplear canceladores adaptativos de fase lineal.
</details>

<details>
<summary><b>2. Si la señal V(out) se digitalizara, determinar la frecuencia de muestreo mínima que evitaría el aliasing de las componentes que el filtro del grupo no atenúa al menos 40 dB. Justificar con la curva de respuesta del laboratorio anterior.</b></summary>

<br>Con la curva del Laboratorio 4 (`Lab4_G02_AC.csv`, R1 = R2 = 9.1 kΩ, C1 = 220 nF, C2 = 100 nF), la ganancia cruza −40 dB en **f(−40 dB) = 1179.64 Hz** (interpolación logarítmica entre 1174.90 Hz a −39.93 dB y 1202.26 Hz a −40.33 dB; valor teórico 1179.65 Hz). Para que ninguna componente atenuada menos de 40 dB (f ≤ 1179.64 Hz) se pliegue en el espectro digital se requiere fs/2 ≥ f(−40 dB):

$$f_{s,min} = 2 \cdot 1179.64\ \text{Hz} = 2359.28\ \text{Hz} \approx 2.36\ \text{kHz}\quad(\text{en la práctica, 2.5 kHz o más})$$

Con un criterio relajado, que solo exija que esas componentes no caigan en la banda de paso [0, fc = 123.39 Hz], bastaría fs ≥ 1179.64 + 123.39 = 1303.03 Hz. Para evitar aliasing en todo el espectro según Nyquist-Shannon se adopta **fs,min = 2359.28 Hz** (Pallás-Areny y Webster, 1999).
</details>

<details>
<summary><b>3. Investigar qué medidas de aislamiento y de limitación de corriente de fuga exigen los equipos de ECG para la seguridad del paciente y en qué norma se establecen.</b></summary>

<br>Se establecen en la norma general **IEC 60601-1** (requisitos generales de seguridad básica y funcionamiento esencial) y en la particular **IEC 60601-2-25** (electrocardiógrafos). Los electrodos son partes aplicables **tipo CF** (Cardiac Floating), con frecuencia a prueba de desfibrilación. Medidas obligatorias:

- **(a) Aislamiento galvánico reforzado** entre la etapa flotante del paciente y los circuitos referidos a tierra/red: convertidores DC-DC aislados, optoacopladores o aisladores capacitivos/inductivos, con ensayos dieléctricos de hasta 4000 Vrms en aislamiento doble o reforzado.
- **(b) Limitación de corriente** con resistencias de protección en serie y descargadores de gas o diodos TVS frente a pulsos de desfibrilación.
- **(c) Supresión del modo común** con un circuito de pierna derecha (DRL) de corriente auxiliar limitada.

Límites para partes tipo CF: la corriente de fuga del paciente y la corriente auxiliar de paciente (AC y DC) no deben superar **10 µA en condición normal** ni **50 µA en primer defecto**, y con tensión de red sobre la parte aplicada (mains on applied part) también **≤ 50 µA** (Webster, 2010).
</details>

---

## 7. Conclusiones

1. En la **Etapa A** se demostró que la señal de un solo electrodo V(inp) queda dominada por la interferencia de 60 Hz (**2.001 Vpp**) y oculta el ECG de 1 mV, mientras que V(inp) − V(inm) recupera el latido con el ruido de 1 kHz y picos R de **1.098 mV**.
2. En la **Etapa B** el amplificador de instrumentación de tres operacionales con **Gd = 1010** (contrastado con Wilaeba Electrónica: Rg = 200 Ω) rechazó los 60 Hz en su etapa diferencial equilibrada y amplificó el ECG y el ruido de 1 kHz hasta **Vmax_ina = 1.109 V**, con un pico aislado de **−22.94 dB** a 1 kHz.
3. En la **Etapa C** el Sallen-Key del grupo G02 (R1 = R2 = 9.1 kΩ, fc = 123.39 Hz) atenuó el ruido de 1 kHz en **37.15 dB** (de −22.94 a −60.08 dB), en acuerdo con los −37.14 dB del Laboratorio 4, y entregó una señal limpia con **Vmax_out = 1.012 V** (cociente QRS = 1.0016).
4. Con cinco picos R consecutivos en V(out) desde t = 1 s se obtuvo un **RR promedio de 0.9375 s** y una **FC de 64.00 lpm**, idéntica a la asignada al grupo G02.

---

## 8. Software y archivos de simulación

Herramientas, modelos y archivos generados para reproducir la experiencia.

**Tabla S1. Software y modelos utilizados**

| Software / modelo | Versión | Uso en el laboratorio |
|---|:--:|---|
| LTspice (Analog Devices) | 26.1.1 | Captura esquemática (`Lab5_G02.asc`), simulación transitoria (`.tran`) y mediciones `.meas` |
| UniversalOpAmp2 (level2) | Librería nativa LTspice | Modelo de los 4 op-amps alimentados con ±12 V (3 para INA y 1 para Sallen-Key) |
| Python (NumPy, SciPy, Matplotlib, python-docx) | 3.12.6 | Lectura del archivo binario `.raw`, cálculo FFT, detección de picos R, exportación CSV y figuras |

**Tabla S2. Archivos y repositorio**

| Archivo | Descripción | Enlace |
|---|---|---|
| `Lab5_G02.asc` | Esquemático completo de la cadena ECG en LTspice (Grupo G02) | [`simulacion/Lab5_G02.asc`](simulacion/Lab5_G02.asc) |
| `ECG_G02.txt` | Señal sintética PWL de ECG de 6 s a 64 lpm (pico R de 1 mV) | [`simulacion/ECG_G02.txt`](simulacion/ECG_G02.txt) |
| `Lab5_G02_ondas_1_6s.csv` / `Lab5_G02_FFT_1_6s.csv` | Datos exportados de formas de onda (1–6 s) y espectros FFT de ina y out | [`data/Lab5_G02_ondas_1_6s.csv`](data/Lab5_G02_ondas_1_6s.csv) · [`data/Lab5_G02_FFT_1_6s.csv`](data/Lab5_G02_FFT_1_6s.csv) |
| `run_lab5_g02.py` / `resultados_G02.json` | Script de automatización, análisis FFT/RR y registro JSON de mediciones | [`analysis/run_lab5_g02.py`](analysis/run_lab5_g02.py) · [`data/resultados_G02.json`](data/resultados_G02.json) |

Archivos complementarios: [registro `.meas`](simulacion/Lab5_G02.log) · [netlist](simulacion/Lab5_G02.net) · [resultados `.raw`](simulacion/Lab5_G02.raw.xz) · [filtro del Lab 4](simulacion/referencia_lab4/Lab4_G02.asc) · [script del informe](analysis/build_informe_lab5.py) · [verificación sin LTspice](analysis/verificar_resultados.py).

---

## Estructura del repositorio

```
lab5-acondicionamiento-ecg/
├── simulacion/
│   ├── Lab5_G02.asc                 ← esquemático LTspice de la cadena completa (G02)
│   ├── ECG_G02.txt                  ← señal PWL de entrada (debe estar junto al .asc)
│   ├── esquematico_Lab5_G02.png     ← captura del esquemático en LTspice (Figura 2)
│   ├── Lab5_G02.net                 ← netlist exportada por LTspice
│   ├── Lab5_G02.log                 ← registro de la corrida con las 4 mediciones .meas
│   ├── Lab5_G02.raw.xz              ← resultados binarios del .tran (0–6 s), comprimidos
│   ├── Lab5_G02.op.raw · Lab5_G02.db← punto de operación y base de mediciones de LTspice
│   ├── referencia_lab4/Lab4_G02.asc ← filtro Sallen-Key original del Lab 4
│   └── README.md
├── data/
│   ├── Lab5_G02_ondas_1_6s.csv      ← V(inp), V(inm), V(inp)−V(inm), V(ina), V(out) cada 100 µs
│   ├── Lab5_G02_FFT_1_6s.csv        ← FFT de V(ina) y V(out), 0–5 kHz
│   ├── resultados_G02.json          ← todas las mediciones del informe
│   ├── tabla1 … tabla6 (.csv)       ← Tablas 1 a 6 del informe
│   └── README.md
├── analysis/
│   ├── run_lab5_g02.py              ← LTspice por lotes, lectura .raw, FFT, picos R, CSV, JSON y figuras
│   ├── build_informe_lab5.py        ← vuelca resultados y figuras en el informe .docx
│   ├── verificar_resultados.py      ← verificación independiente sin LTspice (cualquier SO)
│   └── requirements.txt
├── docs/
│   ├── galeria.md                   ← Figuras 1 a 9 del informe
│   └── img/                         ← figuras por etapa
├── LICENSE
└── README.md
```

---

## Cómo reproducir la simulación

<details open>
<summary><b>En LTspice (Windows)</b></summary>

1. Descargar la carpeta [`simulacion/`](simulacion/): `ECG_G02.txt` **debe estar en la misma carpeta** que `Lab5_G02.asc`, porque la fuente usa `PWL FILE=ECG_G02.txt`.
2. Abrir `Lab5_G02.asc` en LTspice 26.1.1 y ejecutar. Las directivas ya están en el esquemático:
   ```spice
   .tran 0 6 0 20u
   .options plotwinsize=0
   .meas TRAN Vinp_pp   PP  V(inp)     FROM 1 TO 6
   .meas TRAN Vdiff_max MAX V(inp,inm) FROM 1 TO 6
   .meas TRAN Vmax_ina  MAX V(ina)     FROM 1 TO 6
   .meas TRAN Vmax_out  MAX V(out)     FROM 1 TO 6
   ```
3. Revisar **View → SPICE Error Log**; los valores deben coincidir con [`Lab5_G02.log`](simulacion/Lab5_G02.log).
4. FFT: en la ventana de formas de onda, **View → FFT** sobre V(ina) y V(out), intervalo de 1 s a 6 s.
</details>

<details>
<summary><b>Automatización completa con Python (Windows + LTspice)</b></summary>

```bash
pip install -r analysis/requirements.txt
# Editar WORKDIR al inicio del script con la carpeta que contiene Lab5_G02.asc y ECG_G02.txt
python analysis/run_lab5_g02.py
python analysis/build_informe_lab5.py   # opcional: genera el informe .docx a partir de la plantilla
```
</details>

<details>
<summary><b>Verificación sin LTspice (cualquier sistema operativo)</b></summary>

```bash
pip install numpy scipy matplotlib
python analysis/verificar_resultados.py             # verificación + Tablas 1 a 6 en CSV
python analysis/verificar_resultados.py --figuras   # además regenera las figuras
```

Lee `simulacion/Lab5_G02.raw.xz` y recalcula todo con el algoritmo de `run_lab5_g02.py`. Salida esperada:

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
</details>

---

## 9. Referencias bibliográficas

- Franco, S. (2015). *Design with operational amplifiers and analog integrated circuits* (4.ª ed.). McGraw-Hill Education.
- Kitchin, C., y Counts, L. (2006). *A designer's guide to instrumentation amplifiers* (3.ª ed.). Analog Devices.
- Kligfield, P., Gettes, L. S., Bailey, J. J., Childers, R., Deal, B. J., Hancock, E. W., et al. (2007). Recommendations for the standardization and interpretation of the electrocardiogram: Part I. *Circulation, 115*(10), 1306–1324.
- Laiton, W. (2018). *Amplificador de instrumentación*. Wilaeba Electrónica. https://wilaebaelectronica.blogspot.com/2018/02/amplificador-de-instrumentacion.html
- Metting van Rijn, A. C., Peper, A., y Grimbergen, C. A. (1990). High-quality recording of bioelectric events. Part 1: Interference reduction, theory and practice. *Medical and Biological Engineering and Computing, 28*(5), 389–397.
- Pallás-Areny, R., y Webster, J. G. (1999). *Analog signal processing*. John Wiley & Sons.
- Webster, J. G. (Ed.). (2010). *Medical instrumentation: Application and design* (4.ª ed.). John Wiley & Sons. Capítulos 4 y 6.
- International Electrotechnical Commission. (2012). *Medical electrical equipment — Part 1: General requirements for basic safety and essential performance* (IEC 60601-1:2005+AMD1:2012). IEC.
- International Electrotechnical Commission. (2011). *Medical electrical equipment — Part 2-25: Particular requirements for the basic safety and essential performance of electrocardiographs* (IEC 60601-2-25:2011). IEC.
- Karki, J. (2002). *Analysis of the Sallen-Key architecture* (Application Report SLOA024B). Texas Instruments.

---

## Integrantes

| N.º | Apellidos y nombres | Código |
|:--:|---|:--:|
| 1 | Aguilar Anamaria, Samuel Alessandro | 23190362 |
| 2 | Fernández Cuevas, Jesús Alberto | 23190372 |
| 3 | Laurente Caldas, Gabriel Alexander | 23190376 |
| 4 | Mora Zeña, Axel Tadeo Uriel | 23190381 |
| 5 | Pantoja Iturrizaga, Diego Felipe | 23190127 |

| Dato | Valor |
|---|---|
| Grupo (representante) | Grupo de Fernández (Fernández Cuevas, Jesús Alberto) |
| Código de grupo | G02 (Sección L13) |
| R1 = R2 del filtro | 9.1 kΩ |
| Frecuencia cardiaca asignada | 64 lpm |
| Fecha de entrega | 05/12/2026 |
| Docente | Dra. María Elisia Armas Alvarado |

<div align="center"><sub>UNMSM · Instrumentación Biomédica III · 2026 · Licencia MIT · <a href="https://github.com/AxwellMz/lab1-acondicionamiento-alta-impedancia">Laboratorio N.º 1</a> · <a href="https://github.com/AxwellMz/lab2-etapa-ganancia-calibracion">Laboratorio N.º 2</a> · <a href="https://github.com/AxwellMz/lab3-amplificador-instrumentacion-cmrr">Laboratorio N.º 3</a> · <a href="https://github.com/AxwellMz/lab4-filtro-sallen-key-pasa-bajos">← Laboratorio N.º 4</a></sub></div>
