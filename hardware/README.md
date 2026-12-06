# Circuito y archivos LTspice

El archivo original [`Lab4_G02.asc`](ltspice/Lab4_G02.asc) contiene exclusivamente el filtro Sallen-Key del laboratorio 4, con R1 = R2 = 9,1 kΩ, C1 = 220 nF (realimentación desde la salida al nodo intermedio), C2 = 100 nF (entrada no inversora a tierra), UniversalOpAmp2 y alimentación ±12 V. Su fuente es `SINE(0 0.5 10) AC 1` y el análisis activo es `.ac dec 100 1 10k`.

Para completar el laboratorio 5 en LTspice se requiere el esquemático integrado: fuente PWL a partir de `ECG_G02.txt`, fuentes de modo común y ruido diferencial, amplificador de instrumentación de tres operacionales y filtro. La ganancia nominal se obtiene con dos resistencias de realimentación de 10 kΩ, Rg = 200 Ω y pares de 10 kΩ/100 kΩ en el restador. El modelo de los operacionales de la etapa de instrumentación y la amplitud de ruido real no se han confirmado.

La figura del circuito en el informe es una ilustración generada, no un netlist validado. No debe emplearse como guía de cableado. El montaje es exclusivamente de simulación, no apto para conexión a pacientes.
