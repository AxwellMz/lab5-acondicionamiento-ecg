<div align="center">

# Cadena de acondicionamiento de un ECG
### Amplificador de instrumentación y filtro activo pasa-bajos

**Laboratorio N.º 5 · Instrumentación Biomédica III · Grupo G02**<br>
Escuela Profesional de Ingeniería Biomédica · Facultad de Ingeniería Electrónica y Eléctrica<br>
**Universidad Nacional Mayor de San Marcos**<br>
5 de diciembre de 2026

![LTspice](https://img.shields.io/badge/LTspice-filtro%20Lab4-CC0000)
![Python](https://img.shields.io/badge/Python-análisis-3776AB?logo=python&logoColor=white)
![Ganancia](https://img.shields.io/badge/Gd-1010-2EA44F)
![FC](https://img.shields.io/badge/FC-64%20lpm-2EA44F)
![Estado](https://img.shields.io/badge/estado-modelo%20ideal-yellow)

<img src="docs/img/01_diagrama_bloques.png" width="90%" alt="Diagrama de bloques">

<sub>Figura 1. Diagrama funcional de referencia de la cadena de acondicionamiento.</sub>

</div>

---

> [!IMPORTANT]
> El ECG de entrada y el archivo del filtro son datos originales proporcionados al proyecto. Las señales ina y out y las magnitudes derivadas corresponden a una reconstrucción matemática ideal en Python, con ruido diferencial supuesto de 0,1 mV pico a 1 kHz. Las figuras 2–5 se conservan tal como aparecen en el informe: son ilustraciones generadas con apariencia de LTspice, no capturas reales ni evidencia cuantitativa. La simulación integrada de Lab5 queda pendiente de validación.

## Contenido

- [Descripción](#descripción)
- [Resultados en un vistazo](#resultados-en-un-vistazo)
- [Fundamento teórico](#fundamento-teórico)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Archivos de soporte](#archivos-de-soporte)
- [Componentes y esquemático](#componentes-y-esquemático)
- [Cómo reproducir el análisis](#cómo-reproducir-el-análisis)
- [Resultados por etapa](#resultados-por-etapa)
- [Resultados y discusión](#resultados-y-discusión)
- [Cuestionario y preguntas de ampliación](#cuestionario-y-preguntas-de-ampliación)
- [Conclusiones](#conclusiones)
- [Referencias](#referencias)
- [Integrantes](#integrantes)

## Descripción

Se estudia la recuperación de un ECG nominal de 1 mV contaminado por interferencia común de 60 Hz y ruido diferencial de 1 kHz. La cadena combina una etapa de instrumentación de ganancia 1010 y un filtro activo pasa-bajos Sallen-Key de segundo orden, de ganancia unitaria.

**Objetivo general:** recuperar la señal de ECG mediante amplificación diferencial y filtrado. Las etapas de la guía son:

- **Etapa A:** comparar V(inp) respecto a tierra con la diferencia V(inp) − V(inm).
- **Etapa B:** calcular la ganancia diferencial, el rechazo ideal de modo común y la señal amplificada V(ina).
- **Etapa C:** obtener V(out), estudiar la atenuación de 1 kHz y estimar la frecuencia cardiaca mediante intervalos RR.

```mermaid
flowchart LR
    A[ECG PWL + interferencias] --> B[Electrodos inp e inm]
    B --> C[Amplificador de instrumentación Gd = 1010]
    C -->|ina| D[Filtro Sallen-Key]
    D -->|out| E[ECG acondicionado y lectura RR]
```

## Resultados en un vistazo

| Indicador | Resultado | Origen |
|---|---:|---|
| Pico R de entrada | 0,99969 mV | Archivo TXT |
| Frecuencia cardiaca | **64 lpm** | TXT y modelo de salida |
| RR promedio | 0,9375 s | Modelo |
| Ganancia diferencial | **1010** | Diseño nominal |
| Frecuencia de corte −3 dB | **123,39 Hz** | Función de transferencia |
| Atenuación a 1 kHz | **37,13 dB** | Función de transferencia |
| Vmax_ina | 1,10926 V | Modelo con ruido supuesto |
| Vmax_out | 1,01177 V | Modelo con ruido supuesto |

## Fundamento teórico

El ECG contiene las ondas P, QRS y T. La frecuencia cardiaca es FC = 60/RR, con RR en segundos. El amplificador de instrumentación separa la tensión diferencial del modo común; el restador cancela idealmente la señal común cuando coinciden las razones resistivas de sus dos ramas.

$$V_d=V_{inp}-V_{inm},\qquad V_{cm}=\frac{V_{inp}+V_{inm}}{2}$$

$$G_{d1}=1+\frac{2R_1}{R_g}=101,\qquad R_g=\frac{2(10\,000)}{101-1}=200\,\Omega$$

$$G_d=101\times\frac{100\,k\Omega}{10\,k\Omega}=1010$$

Para el filtro del Lab4, con R1 = R2 = 9,1 kΩ, C1 = 220 nF y C2 = 100 nF:

$$H(s)=\frac{1}{1+sC_2(R_1+R_2)+s^2R_1R_2C_1C_2}$$

La frecuencia natural es 117,91 Hz, Q = 0,7416 y el punto de −3 dB es 123,39 Hz. El nivel del tono se expresa como dBV pico respecto a 1 V. La ganancia del filtro en dB es 20 log10 |H(j2πf)|.

## Estructura del repositorio

```text
lab5-acondicionamiento-ecg/
├── README.md
├── .gitignore
├── hardware/
│   ├── README.md
│   └── ltspice/Lab4_G02.asc
├── data/
│   ├── ECG_G02.txt
│   ├── G02_ina_out_modelo.csv
│   ├── tabla_1_electrodos.csv ... tabla_4_out.csv
│   ├── intervalos_RR.csv
│   ├── resultados_resumen.csv
│   └── resultados_recalculados.csv, intervalos_RR_recalculados.csv
├── analysis/
│   ├── analisis_ecg.py
│   └── requirements.txt
└── docs/
    ├── galeria.md
    └── img/ (5 figuras originales del informe)
```

## Archivos de soporte

| Archivo | Descripción | Enlace |
|---|---|---|
| ECG_G02.txt | Fuente ECG, 12 000 muestras | [TXT](data/ECG_G02.txt) |
| Lab4_G02.asc | Esquema original del filtro | [ASC](hardware/ltspice/Lab4_G02.asc) |
| G02_ina_out_modelo.csv | Trazas reconstruidas con y sin ruido | [CSV](data/G02_ina_out_modelo.csv) |
| Tablas de resultados | Datos del informe | [data/](data/) |
| Código de análisis | Reproducción numérica del modelo | [Python](analysis/analisis_ecg.py) |
| Galería | Cinco figuras del informe sin modificaciones visuales | [Galería](docs/galeria.md) |
| Esquemático integrado Lab5 | Pendiente de aportar y validar | — |

## Componentes y esquemático

| Etapa | Componente | Valor nominal |
|---|---|---|
| Instrumentación | Realimentaciones de entrada | 2 × 10 kΩ |
| Instrumentación | Rg | 200 Ω |
| Restador | Pares resistivos | 2 × 10 kΩ y 2 × 100 kΩ |
| Filtro | R1 y R2 | 9,1 kΩ cada una |
| Filtro | C1 y C2 | 220 nF y 100 nF |
| Filtro | Operacional | UniversalOpAmp2 |
| Filtro | Alimentación | ±12 V |

<p align="center"><img src="docs/img/02_esquematico_ltspice.png" width="95%" alt="Ilustración del circuito integrado"><br><sub>Figura 2. Ilustración generada en estilo LTspice. El cableado gráfico no está validado.</sub></p>

Ver [notas del circuito](hardware/README.md).

## Cómo reproducir el análisis

1. Descargar o clonar este repositorio.
2. Instalar Python y las dependencias.

```bash
python -m pip install -r analysis/requirements.txt
python analysis/analisis_ecg.py
```

El script interpola el ECG a 20 µs, añade el tono supuesto de 1 kHz, aplica la ganancia diferencial y calcula la respuesta temporal causal del filtro mediante SciPy. Genera `data/G02_ina_out_recalculado.csv`, `data/resultados_recalculados.csv` e `data/intervalos_RR_recalculados.csv`. No ejecuta LTspice ni regenera las ilustraciones del informe.

Para revisar el filtro por separado, abrir `hardware/ltspice/Lab4_G02.asc` en LTspice, ejecutar el análisis AC y visualizar V(out). Para validar toda la cadena debe aportarse el archivo integrado de Lab5, verificar las fuentes y ejecutar el transitorio con paso máximo suficientemente menor que 1 ms (por ejemplo 20 µs para representar el ruido de 1 kHz), además de la FFT. No conectar el montaje a pacientes.

## Resultados por etapa

### Etapa A — Señal en los electrodos

El modo común nominal es una sinusoide de 60 Hz y 1 V pico. El ECG de referencia alcanza 0,99969 mV y tiene seis picos R. Su intervalo de muestreo es 0,5 ms; para representar el ruido de 1 kHz se requiere una discretización más fina.

| Magnitud | Valor |
|---|---:|
| V(inp) pico a pico | ≈ 2 V (nominal, no medido) |
| Pico R del ECG TXT | 0,99969 mV |

<p align="center"><img src="docs/img/03_etapa_A.png" width="95%" alt="Ilustración de los electrodos"><br><sub>Figura 3. Ilustración cualitativa, no medición.</sub></p>

### Etapa B — Amplificador de instrumentación

La cancelación común es ideal; V(ina) = 1010 × [ECG(t) + 0,1 mV × sen(2π·1000t)].

| Magnitud | Valor del modelo |
|---|---:|
| Vmax_ina sin ruido | 1,00969 V |
| Vmax_ina con ruido | 1,10926 V |
| Tono de 1 kHz | −19,91 dBV pico |

<p align="center"><img src="docs/img/04_etapa_B_ina.png" width="95%" alt="Ilustración de ina y FFT"><br><sub>Figura 4. Ilustración generada; escala no cuantitativa.</sub></p>

### Etapa C — Filtro y lectura del ECG

| Magnitud | Valor del modelo |
|---|---:|
| Vmax_out sin ruido | 1,01057 V |
| Vmax_out con ruido | 1,01177 V |
| Tono de 1 kHz | −57,04 dBV pico |
| Atenuación del tono | 37,13 dB |

| Pico R | Instante (s) | RR (s) |
|---:|---:|---:|
| 1 | 0,50176 | — |
| 2 | 1,43962 | 0,93786 |
| 3 | 2,37676 | 0,93714 |
| 4 | 3,31462 | 0,93786 |
| 5 | 4,25176 | 0,93714 |

<p align="center"><img src="docs/img/05_etapa_C_out.png" width="95%" alt="Ilustración de out y FFT"><br><sub>Figura 5. Ilustración generada; escala no cuantitativa.</sub></p>

La galería completa está en [docs/galeria.md](docs/galeria.md).

## Resultados y discusión

Frecuencia cardiaca. Los cinco picos R consecutivos de la salida modelada arrojan RR medio de 0,9375 s y FC de 64 lpm, igual a la referencia del TXT. El filtro introduce un pequeño retardo y el ruido residual causa variaciones de décimas de milisegundo en los máximos.

Atenuación de 1 kHz. La respuesta ideal del filtro a 1 kHz es |H| = 0,0139201, equivalente a −37,13 dB. La diferencia de niveles del tono entre ina y out es 37,13 dB de atenuación positiva. Este valor se obtiene de los componentes del archivo Lab4_G02.asc, no de una curva de Bode medida; falta contrastar con la exportación de LTspice.

Rechazo de modo común. La cancelación ideal ocurre en la etapa diferencial final, al restar las dos salidas de entrada con razones resistivas iguales (R3/R2 = 10 en ambas ramas). Una diferencia en dichas razones produce ganancia de modo común residual. Si los 2 V pico a pico de interferencia se amplificaran por 1010, se exigirían 2020 V pico a pico: un operacional real se saturaría mucho antes.

Fidelidad del ECG. La frecuencia natural es 117,91 Hz, Q = 0,7416 y el corte a −3 dB es 123,39 Hz. El cociente Vmax_out/1,010 V es 1,00176 con ruido supuesto (1,00057 sin ruido); el leve aumento se explica por la respuesta del filtro y el ruido residual. A 150 Hz la ganancia es −5,22 dB, por lo que no se conserva toda la banda diagnóstica adulta de 0,05–150 Hz (Kligfield et al., 2007). El diseño favorece el rechazo de ruido, con posible alteración de detalles rápidos del QRS.

### Análisis complementario

El TXT contiene dos columnas (tiempo en s y amplitud en V, según la escala nominal), con paso uniforme de 0,0005 s, equivalente a 2000 muestras/s. El máximo es 0,9996907 mV, el mínimo −0,2498973 mV y el recorrido pico a pico 1,249588 mV. El sexto pico R está en 5,1875 s. La frecuencia de Nyquist del archivo es 1000 Hz; esta discretización no permite reconstruir de forma general una interferencia de 1 kHz, por lo que su FFT debe obtenerse de una traza de simulación con muestreo más fino.

## Cuestionario y preguntas de ampliación

Respuestas fundamentadas en la bibliografía y en el diseño nominal:

**1.Investigar en qué casos los electrocardiógrafos incorporan un filtro rechaza-banda (notch) de 60 Hz y qué efecto puede tener sobre la morfología del ECG.**

Se utiliza un notch de 60 Hz cuando persiste interferencia de red tras mejorar el contacto de electrodos, el balance de impedancias y el rechazo de modo común. Debe ser estrecho para conservar componentes útiles cercanas a 60 Hz. Puede atenuar detalles del QRS y producir oscilaciones o distorsión temporal, según su respuesta de fase; por ello se debe controlar su uso en ECG diagnóstico (Kligfield et al., 2007).

**2.Si la señal V(out) se digitalizara, determinar la frecuencia de muestreo mínima que evitaría el aliasing de las componentes que el filtro del grupo no atenúa al menos 40 dB. Justificar con la curva de respuesta del laboratorio anterior.**

A partir de la función de transferencia del filtro se resolvió |H(j2πf40)| = 0,01: f40 = 1179,65 Hz. Por Nyquist, fs > 2f40 = 2359,30 Hz. Se recomienda al menos 2,5 kHz, preferiblemente con margen adicional. El criterio se refiere a componentes que no alcanzan 40 dB de atenuación y no implica ausencia absoluta de aliasing. La curva ideal se deriva de Lab4_G02.asc; queda pendiente verificarla con el Bode de LTspice.

**3.Investigar qué medidas de aislamiento y de limitación de corriente de fuga exigen los equipos de ECG para la seguridad del paciente y en qué norma se establecen.**

La IEC 60601-1 establece requisitos generales de seguridad eléctrica, incluyendo medios de protección del paciente, aislamiento y ensayos de corrientes de fuga. La IEC 60601-2-25:2011 establece requisitos particulares de electrocardiógrafos diagnósticos. Para partes aplicadas tipo CF, los límites habituales de corriente de fuga del paciente son 10 µA en condición normal y 50 µA en condición de falla única, para las mediciones correspondientes de la tabla normativa. Se requieren barreras de aislamiento adecuadas, control de corriente y protección frente a defibrilación cuando corresponda. Una simulación funcional no demuestra conformidad normativa (IEC, 2020; IEC, 2011).

## Conclusiones

1. El ECG de entrada presentó un pico R de 0,99969 mV, RR medio de 0,9375 s y 64 lpm.
2. La ganancia nominal de 1010 requiere Rg = 200 Ω y produce 1,00969 V de pico sin ruido. El rechazo común es ideal en el modelo.
3. El filtro Sallen-Key tiene corte calculado de 123,39 Hz y atenuación de 37,13 dB a 1 kHz; la salida modelada conserva 64 lpm.
4. En el escenario de ruido supuesto de 0,1 mV, ina y out alcanzan 1,1093 V y 1,0118 V. Estos valores requieren validación con el esquema completo y la amplitud real de ruido en LTspice.

## Referencias

- Franco, S. (2015). Design with operational amplifiers and analog integrated circuits (4.ª ed.). McGraw-Hill Education.
- Kitchin, C., y Counts, L. (2006). A designer's guide to instrumentation amplifiers (3.ª ed.). Analog Devices.
- Kligfield, P., Gettes, L. S., Bailey, J. J., Childers, R., Deal, B. J., Hancock, E. W., et al. (2007). Recommendations for the standardization and interpretation of the electrocardiogram: Part I. Circulation, 115(10), 1306–1324.
- Laiton, W. (2018). Amplificador de instrumentación. Wilaeba Electrónica. https://wilaebaelectronica.blogspot.com/2018/02/amplificador-de-instrumentacion.html
- Metting van Rijn, A. C., Peper, A., y Grimbergen, C. A. (1990). High-quality recording of bioelectric events. Part 1: Interference reduction, theory and practice. Medical and Biological Engineering and Computing, 28(5), 389–397.
- Pallás-Areny, R., y Webster, J. G. (1999). Analog signal processing. John Wiley & Sons.
- Webster, J. G. (Ed.). (2010). Medical instrumentation: Application and design (4.ª ed.). John Wiley & Sons. Capítulos 4 y 6.
- International Electrotechnical Commission. (2020). Medical electrical equipment – Part 1: General requirements for basic safety and essential performance (IEC 60601-1:2005+AMD1:2012+AMD2:2020). https://webstore.iec.ch/en/publication/67497
- International Electrotechnical Commission. (2011). Medical electrical equipment – Part 2-25: Particular requirements for the basic safety and essential performance of electrocardiographs (IEC 60601-2-25:2011). https://webstore.iec.ch/en/publication/2636

## Integrantes

- Aguilar Anamaria, Samuel Alessandro
- Fernández Cuevas, Jesús Alberto
- Laurente Caldas, Gabriel Alexander
- Mora Zeña, Axel Tadeo Uriel
- Pantoja Iturrizaga, Diego Felipe

**Docente:** Dra. María Elisia Armas Alvarado.
