# Simulación en LTspice — Lab5_G02

Cadena completa de acondicionamiento de ECG del grupo G02, simulada en **LTspice 26.1.1** (corrida del 5 de diciembre de 2026, 3.456 s de cómputo, 672 063 iteraciones).

<p align="center"><img src="esquematico_Lab5_G02.png" width="100%"></p>

<p align="center"><sub><b>Figura 2.</b> Esquemático completo simulado en LTspice 26.1.1 (Lab5_G02.asc) con nodos rotulados y directivas.</sub></p>

## Archivos

| Archivo | Contenido |
|---|---|
| [`esquematico_Lab5_G02.png`](esquematico_Lab5_G02.png) | Captura del esquemático en LTspice (Figura 2 del informe) |
| [`Lab5_G02.asc`](Lab5_G02.asc) | Esquemático (fuentes, INA de 3 op-amps, Sallen-Key, alimentación y directivas) |
| [`ECG_G02.txt`](ECG_G02.txt) | Fuente PWL: 12 000 muestras (tiempo s, tensión V), paso 0.5 ms, 0–6 s, 64 lpm, pico R ≈ 1 mV. **Debe estar en la misma carpeta que el `.asc`.** |
| [`Lab5_G02.net`](Lab5_G02.net) | Netlist generada por LTspice |
| [`Lab5_G02.log`](Lab5_G02.log) | Registro de la corrida con las 4 mediciones `.meas` |
| [`Lab5_G02.raw.xz`](Lab5_G02.raw.xz) | Resultados binarios del `.tran` (52 variables, 336 026 puntos). Comprimido de 71 MB a 18 MB; se abre con 7-Zip o directamente con `verificar_resultados.py` |
| [`Lab5_G02.op.raw`](Lab5_G02.op.raw) | Punto de operación inicial |
| [`Lab5_G02.db`](Lab5_G02.db) | Base de datos SQLite de mediciones que genera LTspice |
| [`referencia_lab4/Lab4_G02.asc`](referencia_lab4/Lab4_G02.asc) | Filtro Sallen-Key original del [Laboratorio 4](https://github.com/AxwellMz/lab4-filtro-sallen-key-pasa-bajos) |

## Nodos

| Nodo | Señal |
|---|---|
| `inp` | Electrodo positivo: Vcm + ECG + ruido de 1 kHz |
| `inm` | Electrodo negativo: Vcm |
| `ina` | Salida del amplificador de instrumentación (U3) |
| `out` | Salida del filtro Sallen-Key (U4) |
| `VCC` / `VEE` | +12 V / −12 V |

## Netlist (resumen)

```spice
Vruido inp N004 SINE(0 0.1m 1k)
VECG   N004 inm PWL FILE=ECG_G02.txt
Vcm    inm  0   SINE(0 1 60)
* Amplificador de instrumentación: U1 (inp), U2 (inm), U3 (restador)
Rg  N002 N009 200
R1a N001 N002 10k      R1b N008 N009 10k
R2a N005 N001 10k      R2b N007 N008 10k
R3a 0    N005 100k     R3b ina  N007 100k
* Filtro Sallen-Key: U4 como seguidor
R1 N003 ina 9.1k       R2 N006 N003 9.1k
C1 out  N003 220n      C2 N006 0    100n
V1 VCC 0 12            V2 VEE 0 -12
.tran 0 6 0 20u
.options plotwinsize=0
```

`.tran 0 6 0 20u` da 50 muestras por periodo del ruido de 1 kHz, y `plotwinsize=0` evita que LTspice comprima los datos.

## Mediciones `.meas` (de `Lab5_G02.log`)

```
vinp_pp:   PP(V(inp))=2.00131309032       FROM 1 TO 6
vdiff_max: MAX(V(inp,inm))=0.00109845399857 FROM 1 TO 6
vmax_ina:  MAX(V(ina))=1.10926747322      FROM 1 TO 6
vmax_out:  MAX(V(out))=1.01162278652      FROM 1 TO 6
```
