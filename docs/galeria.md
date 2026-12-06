# Galería de figuras — Laboratorio N.º 5 (G02)

Las 9 figuras del informe, con su leyenda original. La Figura 2 es la captura del esquemático en LTspice; las demás las genera [`analysis/run_lab5_g02.py`](../analysis/run_lab5_g02.py) a partir de `Lab5_G02.raw` (se pueden regenerar con `python analysis/verificar_resultados.py --figuras`).

[← Volver al README](../README.md)

---

### Figura 1 — Diagrama de bloques
![Diagrama de bloques](img/diagrama_bloques_G02.png)
Diagrama de bloques de la cadena de acondicionamiento de ECG y nodos de medición (Grupo G02).

### Figura 2 — Esquemático en LTspice
![Esquemático](../simulacion/esquematico_Lab5_G02.png)
Esquemático completo simulado en LTspice 26.1.1 (Lab5_G02.asc) con nodos rotulados y directivas.

### Figura 3 — Etapa A: señales en los electrodos
![Etapa A](img/etapaA/etapaA_senales_G02.png)
Etapa A: señal en un electrodo V(inp) respecto de tierra y señal diferencial V(inp) − V(inm) entre 1 s y 3 s.

### Figura 4 — Etapa B: V(ina) en el tiempo
![Etapa B tiempo](img/etapaB/etapaB_tiempo_ina_G02.png)
Etapa B: señal amplificada V(ina) entre 1 s y 3 s con detalle del complejo QRS y ruido de 1 kHz superpuesto.

### Figura 5 — Etapa B: FFT de V(ina)
![Etapa B FFT](img/etapaB/etapaB_fft_ina_G02.png)
Etapa B: espectro FFT de V(ina) en el intervalo de 1 s a 6 s con el pico aislado de 1 kHz en −22.94 dB.

### Figura 6 — Etapa C: V(ina) y V(out) superpuestas
![Etapa C tiempo](img/etapaC/etapaC_ina_vs_out_G02.png)
Etapa C: comparación temporal de V(ina) y V(out) superpuestas entre 1 s y 3 s con detalle del QRS limpio.

### Figura 7 — Etapa C: FFT de V(out) frente a V(ina)
![Etapa C FFT](img/etapaC/etapaC_fft_out_G02.png)
Etapa C: espectro FFT de V(out) frente a V(ina) en [1 s, 6 s], mostrando 37.15 dB de atenuación a 1 kHz.

### Figura 8 — Etapa C: picos R e intervalos RR
![Picos R](img/etapaC/etapaC_picosR_RR_G02.png)
Etapa C: detección de los cinco picos R consecutivos en V(out) e intervalos RR entre 1 s y 6 s.

### Figura 9 — Registro de mediciones
![Registro .meas](img/resultados/ltspice_meas_log_G02.png)
Registro consolidado de mediciones automáticas (.meas TRAN), niveles FFT a 1 kHz e intervalos RR en LTspice 26.1.1.
