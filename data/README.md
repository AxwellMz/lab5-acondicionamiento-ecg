# Datos — Lab5_G02

Todos los datos provienen de la simulación transitoria [`Lab5_G02.asc`](../simulacion/Lab5_G02.asc) (0–6 s, paso máximo 20 µs) y se miden en régimen permanente, de **1 s a 6 s**.

| Archivo | Columnas / contenido |
|---|---|
| [`Lab5_G02_ondas_1_6s.csv`](Lab5_G02_ondas_1_6s.csv) | `time_s, V_inp_V, V_inm_V, V_diff_V, V_ina_V, V_out_V` · 50 001 filas, cada 100 µs |
| [`Lab5_G02_FFT_1_6s.csv`](Lab5_G02_FFT_1_6s.csv) | `freq_Hz, FFT_V_ina_dB, FFT_V_out_dB` · 0–5 kHz, resolución 0.2 Hz (N = 262 144, ventana rectangular, magnitud RMS en dBV) |
| [`resultados_G02.json`](resultados_G02.json) | Parámetros del grupo y todas las mediciones de las Etapas A, B y C |
| [`tabla1_electrodos.csv`](tabla1_electrodos.csv) | Tabla 1: V(inp) pico a pico y pico R diferencial |
| [`tabla2_resistencias_ina.csv`](tabla2_resistencias_ina.csv) | Tabla 2: resistencias del amplificador de instrumentación |
| [`tabla3_ina.csv`](tabla3_ina.csv) | Tabla 3: Vmax_ina y pico de 1 kHz en V(ina) |
| [`tabla4_out.csv`](tabla4_out.csv) | Tabla 4: Vmax_out y pico de 1 kHz en V(out) |
| [`tabla5_picos_R.csv`](tabla5_picos_R.csv) | Tabla 5: instantes de los 5 picos R e intervalos RR |
| [`tabla6_resumen.csv`](tabla6_resumen.csv) | Tabla 6: RR promedio, FC, atenuación y cociente QRS |

Las tablas 1 a 6 se regeneran con `python analysis/verificar_resultados.py`.

> **Nota sobre los máximos.** Los valores de `resultados_G02.json` se calculan sobre el `.raw` completo (paso de 20 µs). Si se calculan sobre el CSV de ondas (remuestreado a 100 µs), los máximos pueden diferir en la cuarta cifra decimal.

## Resultados principales

| Etapa | Magnitud | Valor |
|---|---|:--:|
| A | V(inp) pico a pico | 2.0013 V |
| A | Pico R en V(inp) − V(inm) | 1.0985 mV |
| B | Vmax_ina | 1.1093 V |
| B | Pico 1 kHz en V(ina) | −22.94 dB |
| C | Vmax_out | 1.0116 V |
| C | Pico 1 kHz en V(out) | −60.08 dB |
| C | Atenuación a 1 kHz | 37.15 dB |
| C | RR promedio / FC | 0.9375 s / 64.00 lpm |
