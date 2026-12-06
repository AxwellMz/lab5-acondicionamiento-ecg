# Galería de figuras — Laboratorio N.º 5 (G02)

Las 9 figuras del informe. Las figuras 1 y 3–9 las genera [`analysis/run_lab5_g02.py`](../analysis/run_lab5_g02.py) a partir de `Lab5_G02.raw` (se pueden regenerar con `python analysis/verificar_resultados.py --figuras`). La figura 2 se dibuja desde el `.asc` con [`analysis/render_esquematico.py`](../analysis/render_esquematico.py).

[← Volver al README](../README.md)

---

### Figura 1 — Diagrama de bloques
![Diagrama de bloques](img/diagrama_bloques_G02.png)
Flujo de la señal desde las fuentes de los electrodos (inp, inm), pasando por el INA con Gd = 1010 (ina) y el Sallen-Key con fc = 123.39 Hz (out), hasta el análisis temporal y espectral.

### Figura 2 — Esquemático en LTspice
![Esquemático](../simulacion/esquematico_Lab5_G02.png)
`Lab5_G02.asc` con nodos rotulados y directivas `.tran 0 6 0 20u`, `.options plotwinsize=0` y las cuatro `.meas`.

### Figura 3 — Etapa A: señales en los electrodos
![Etapa A](img/etapaA/etapaA_senales_G02.png)
V(inp) respecto de tierra (2.001 Vpp, 60 Hz dominante) y V(inp) − V(inm) entre 1 s y 3 s, con picos R de 1.098 mV.

### Figura 4 — Etapa B: V(ina) en el tiempo
![Etapa B tiempo](img/etapaB/etapaB_tiempo_ina_G02.png)
Salida del INA entre 1 s y 3 s: los 60 Hz desaparecen y el ECG aparece amplificado (Vmax_ina = 1.109 V) con el ruido de 1 kHz superpuesto (detalle del QRS).

### Figura 5 — Etapa B: FFT de V(ina)
![Etapa B FFT](img/etapaB/etapaB_fft_ina_G02.png)
Espectro de V(ina) entre 1 s y 6 s: pico aislado en 1 kHz de −22.94 dB.

### Figura 6 — Etapa C: V(ina) y V(out) superpuestas
![Etapa C tiempo](img/etapaC/etapaC_ina_vs_out_G02.png)
El filtro elimina visualmente el ruido de 1 kHz y conserva la morfología del ECG (Vmax_out = 1.012 V).

### Figura 7 — Etapa C: FFT de V(out) frente a V(ina)
![Etapa C FFT](img/etapaC/etapaC_fft_out_G02.png)
El pico de 1 kHz cae de −22.94 dB a −60.08 dB: 37.15 dB de atenuación (criterio ≥ 30 dB).

### Figura 8 — Etapa C: picos R e intervalos RR
![Picos R](img/etapaC/etapaC_picosR_RR_G02.png)
Cinco picos R consecutivos desde t = 1 s; RR promedio = 0.9375 s y FC = 64.00 lpm.

### Figura 9 — Registro de mediciones
![Registro .meas](img/resultados/ltspice_meas_log_G02.png)
Resumen de las mediciones `.meas TRAN`, niveles FFT a 1 kHz e intervalos RR.
