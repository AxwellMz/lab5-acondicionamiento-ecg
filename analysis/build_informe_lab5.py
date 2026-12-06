import os
import json
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

WORKDIR = r"c:\Users\USER\informe labo 5"
FIGDIR = os.path.join(WORKDIR, "figuras")
BACKUP_DOCX = os.path.join(WORKDIR, "Informe_Laboratorio_5_plantilla_backup.docx")
OUT_DOCX = os.path.join(WORKDIR, "Informe_Laboratorio_5.docx")

with open(os.path.join(WORKDIR, "resultados_G02.json"), "r", encoding="utf-8") as f:
    res = json.load(f)

doc = Document(BACKUP_DOCX)
paras = list(doc.paragraphs)

COLOR_BODY = RGBColor(0x22, 0x22, 0x22)
COLOR_CAPT = RGBColor(0x44, 0x44, 0x44)


def write_body_p(idx, segments, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size_pt=10.5, space_after=4):
    """Escribe texto formateado [(texto, bold, italic), ...] en el parrafo idx."""
    p = paras[idx]
    p.style = doc.styles["Normal"]
    p.text = ""
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    if isinstance(segments, str):
        segments = [(segments, False, False)]
    for txt, b, it in segments:
        r = p.add_run(txt)
        r.font.name = "Calibri"
        r.font.size = Pt(size_pt)
        r.font.color.rgb = COLOR_BODY
        r.bold = b
        r.italic = it


def set_figure(p, img_path, width_in, caption):
    p.style = doc.styles["Normal"]
    p.text = ""
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    r_img = p.add_run()
    r_img.add_picture(img_path, width=Inches(width_in))
    r_cap = p.add_run("\n" + caption)
    r_cap.font.name = "Calibri"
    r_cap.font.size = Pt(9.5)
    r_cap.font.color.rgb = COLOR_CAPT
    r_cap.italic = True


def write_figure_p(idx, img_path, width_in, caption):
    set_figure(paras[idx], img_path, width_in, caption)


def write_cell(table, r, c, text, align=WD_ALIGN_PARAGRAPH.CENTER, bold=False):
    cell = table.rows[r].cells[c]
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    run = p.add_run(str(text))
    run.font.name = "Calibri"
    run.font.size = Pt(9.5)
    run.font.color.rgb = COLOR_BODY
    run.bold = bold


to_delete = []


def mark_delete(*indices):
    for i in indices:
        if isinstance(i, range):
            to_delete.extend(list(i))
        else:
            to_delete.append(i)


# ---------------------------------------------------------------------------
# CARÁTULA
# ---------------------------------------------------------------------------
write_body_p(1, [("Instrumentación Biomédica III — Sección L13", True, False)],
             align=WD_ALIGN_PARAGRAPH.CENTER, size_pt=12.0, space_after=2)

integrantes = [
    ("1", "Aguilar Anamaria, Samuel Alessandro", "23190362"),
    ("2", "Fernández Cuevas, Jesús Alberto", "23190372"),
    ("3", "Laurente Caldas, Gabriel Alexander", "23190376"),
    ("4", "Mora Zeña, Axel Tadeo Uriel", "23190381"),
    ("5", "Pantoja Iturrizaga, Diego Felipe", "23190127"),
]
t0 = doc.tables[0]
for i, (num, nom, cod) in enumerate(integrantes, start=1):
    write_cell(t0, i, 0, num, WD_ALIGN_PARAGRAPH.CENTER)
    write_cell(t0, i, 1, nom, WD_ALIGN_PARAGRAPH.LEFT)
    write_cell(t0, i, 2, cod, WD_ALIGN_PARAGRAPH.CENTER)

t1 = doc.tables[1]
write_cell(t1, 0, 1, "Grupo de Fernández (Fernández Cuevas, Jesús Alberto)", WD_ALIGN_PARAGRAPH.LEFT)
write_cell(t1, 1, 1, "G02 (Sección L13)", WD_ALIGN_PARAGRAPH.LEFT)
write_cell(t1, 2, 1, "9,1 kΩ", WD_ALIGN_PARAGRAPH.LEFT)
write_cell(t1, 3, 1, "64 lpm", WD_ALIGN_PARAGRAPH.LEFT)
write_cell(t1, 4, 1, "05/12/2026", WD_ALIGN_PARAGRAPH.LEFT)
# Fila 5 mantiene Docente: Dra. María Elisia Armas Alvarado

# ---------------------------------------------------------------------------
# 1. RESUMEN
# ---------------------------------------------------------------------------
write_body_p(8, (
    "En la presente experiencia se simuló en LTspice 26.1.1 (directivas .tran 0 6 0 20u y .options plotwinsize=0) una cadena "
    "completa de acondicionamiento para recuperar una señal de electrocardiograma (ECG) sintética de 1 mV (ECG_G02.txt, "
    "frecuencia cardiaca asignada de 64 lpm) contaminada con una interferencia de red en modo común de 60 Hz y 1 V de amplitud "
    "(Vcm) y ruido diferencial de alta frecuencia de 1 kHz y 0,2 mV pico a pico (Vruido). La cadena se implementó con cuatro "
    "amplificadores operacionales UniversalOpAmp2 alimentados con ±12 V, integrando un amplificador de instrumentación de tres "
    "operacionales con ganancia diferencial teórica Gd = 1010 (Rg = 200 Ω, R1a = R1b = R2a = R2b = 10 kΩ, R3a = R3b = 100 kΩ) "
    "conectado al filtro activo pasa-bajos Sallen-Key de segundo orden del grupo G02 (R1 = R2 = 9,1 kΩ, C1 = 220 nF, C2 = 100 nF, "
    "fc = 123,39 Hz). Todas las mediciones se realizaron en régimen permanente a partir de t = 1 s: en la Etapa A se verificó que "
    "V(inp) respecto de tierra está dominada por la senoidal de 60 Hz (2,001 V pico a pico) mientras el ECG aparece únicamente en "
    "la diferencia V(inp) − V(inm) con picos R de 1,098 mV; en la Etapa B el amplificador rechazó la componente de 60 Hz y "
    "entregó Vmax_ina = 1,109 V con un pico espectral en 1 kHz de −22,94 dB; finalmente, en la Etapa C el filtro pasa-bajos "
    "atenuó el ruido de 1 kHz en 37,15 dB (hasta −60,08 dB, en plena concordancia con los −37,14 dB medidos a 1000 Hz en el "
    "Laboratorio 4), produciendo una señal limpia con Vmax_out = 1,012 V y cinco picos R consecutivos separados por un intervalo "
    "RR promedio de 0,9375 s, correspondiente a una frecuencia cardiaca medida de 64,00 lpm (0,00 lpm de diferencia frente a la asignada)."
))
mark_delete(range(9, 13))

# ---------------------------------------------------------------------------
# 3. MARCO TEÓRICO Y CONTEXTO DE APLICACIÓN
# ---------------------------------------------------------------------------
write_body_p(20, (
    "El electrocardiograma (ECG) registra en la superficie corporal los biopotenciales generados por la despolarización y "
    "repolarización cíclica del miocardio. Cada latido produce una secuencia característica compuesta por la onda P "
    "(despolarización auricular), el complejo QRS (despolarización ventricular, con duración típica menor de 120 ms y amplitud "
    "del orden de 1 mV en el pico R) y la onda T (repolarización ventricular) (Webster, 2010). Debido a la rapidez de sus "
    "transiciones, el complejo QRS concentra la mayor energía espectral de alta frecuencia del ECG, mientras que las ondas P y T "
    "ocupan frecuencias bajas; por ello, las guías clínicas estándar establecen un ancho de banda diagnóstico superior de al menos "
    "150 Hz para evitar el redondeo y la pérdida de amplitud del complejo QRS (Kligfield et al., 2007). La frecuencia cardiaca (FC, "
    "en lpm) se determina a partir del periodo entre picos R consecutivos (intervalo RR, en segundos) mediante FC = 60 / RR."
))
write_body_p(21, (
    "Durante la adquisición bioeléctrica, el cuerpo del paciente se acopla capacitivamente a los conductores de la red eléctrica "
    "de 60 Hz y a tierra, induciendo una tensión de modo común que aparece con igual amplitud y fase en todos los electrodos y "
    "que puede alcanzar voltajes del orden del voltio, superando en más de tres órdenes de magnitud a la señal cardiaca de 1 mV "
    "(Metting van Rijn et al., 1990; Webster, 2010). Por ello, la medición unipolar respecto de tierra queda oculta bajo la "
    "oscilación de 60 Hz y la información fisiológica reside exclusivamente en la tensión diferencial Vd = Vinp − Vinm. Adicionalmente, "
    "los lazos de cables y equipos cercanos inducen ruido diferencial de alta frecuencia (modelado aquí a 1 kHz y 0,2 mVpp) que, "
    "al encontrarse en modo diferencial, se amplifica junto con el ECG y debe suprimirse mediante filtrado en frecuencia."
))
write_body_p(22, (
    "El amplificador de instrumentación clásico de tres amplificadores operacionales resuelve la extracción de biopotenciales "
    "combinando dos etapas (Franco, 2015; Kitchin y Counts, 2006; Laiton, 2018). La etapa de entrada, formada por dos amplificadores "
    "no inversores acoplados mediante una resistencia compartida Rg, ofrece impedancia de entrada muy elevada hacia los electrodos, "
    "amplifica la diferencia por A = 1 + 2·R1/Rg y transmite la componente de modo común con ganancia unitaria. La segunda etapa "
    "es un amplificador diferencial con ganancia β = R3/R2 que resta ambas salidas, cancelando la tensión de modo común cuando los "
    "pares resistivos cumplen exactamente R2a = R2b y R3a = R3b, obteniéndose una ganancia diferencial total Gd = (1 + 2·R1/Rg)·(R3/R2). "
    "A continuación, el filtro activo pasa-bajos Sallen-Key de segundo orden (Karki, 2002) atenúa con −40 dB/década el ruido "
    "diferencial de 1 kHz preservando la banda útil del ECG. Finalmente, la transformada rápida de Fourier (FFT) aplicada en régimen "
    "permanente permite cuantificar en decibelios la eliminación de cada interferencia en el dominio frecuencial (Pallás-Areny y Webster, 1999)."
))
mark_delete(range(23, 26))

# ---------------------------------------------------------------------------
# 4. DESARROLLO DE LA SIMULACIÓN
# ---------------------------------------------------------------------------
write_body_p(27, (
    "Se implementó la cadena completa de acondicionamiento para el grupo G02 (R1 = R2 = 9,1 kΩ, FC asignada = 64 lpm) en LTspice "
    "26.1.1, integrando progresivamente las Etapas A, B y C descritas en la guía y evaluando cada nodo de medición (inp, inm, ina y out)."
))

# 4.1 Diagrama de bloques
write_body_p(29, (
    "La Figura 1 muestra el flujo unidireccional de la señal desde las fuentes equivalentes de los electrodos (nodos inp e inm), "
    "pasando por el amplificador de instrumentación con Gd = 1010 (nodo ina), hasta el filtro activo pasa-bajos Sallen-Key "
    "(fc = 123,39 Hz) y el bloque de análisis temporal y espectral (nodo out)."
))
write_figure_p(30, os.path.join(FIGDIR, "diagrama_bloques_G02.png"), 6.4,
               "Figura 1. Diagrama de bloques de la cadena de acondicionamiento de ECG y nodos de medición (Grupo G02).")

# 4.2 Esquemático en LTspice
write_body_p(32, (
    "El circuito completo se armó y guardó como Lab5_G02.asc en la misma carpeta que ECG_G02.txt. Todos los amplificadores "
    "operacionales corresponden al modelo UniversalOpAmp2 alimentados con ±12 V (VCC = +12 V y VEE = −12 V), utilizando la "
    "directiva .tran 0 6 0 20u (50 muestras por periodo del ruido de 1 kHz) y .options plotwinsize=0 para evitar compresión de datos."
))
write_figure_p(33, os.path.join(FIGDIR, "esquematico_Lab5_G02.png"), 6.4,
               "Figura 2. Esquemático completo simulado en LTspice 26.1.1 (Lab5_G02.asc) con nodos rotulados y directivas.")

# 4.3 Etapa A — Señal en los electrodos
write_body_p(36, (
    "Se armó la rama serie de tres fuentes de voltaje con el terminal positivo orientado hacia el nodo inp y conectada a tierra "
    "en el extremo inferior: (1) Vcm = SINE(0 1 60) entre tierra y el nodo inm, que modela la interferencia de red de 60 Hz y "
    "1 V de amplitud en modo común; (2) VECG = PWL FILE=ECG_G02.txt conectada sobre inm, que reproduce los 6 s del latido "
    "sintético con pico R de 1 mV; y (3) Vruido = SINE(0 0.1m 1k) en el extremo superior hasta inp, que añade la senoidal de "
    "1 kHz y 0,2 mV pico a pico. De este modo, Vcm eleva por igual a inp e inm, mientras que la diferencia V(inp) − V(inm) "
    "contiene exclusivamente el ECG más el ruido de alta frecuencia."
))
write_body_p(37, (
    "La simulación transitoria se ejecutó de 0 a 6 s con paso máximo de 20 µs y se evaluaron las señales entre 1 s y 3 s, "
    "midiendo mediante directivas .meas sobre el intervalo de 1 a 6 s el valor pico a pico de V(inp) y el pico R máximo de "
    "V(inp) − V(inm), cuyos resultados se resumen en la Tabla 1."
))
mark_delete(38, 39)

t2 = doc.tables[2]
write_cell(t2, 1, 1, "2,001 V", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t2, 2, 1, "1,098 mV", WD_ALIGN_PARAGRAPH.CENTER)

write_body_p(42, (
    "La Figura 3 presenta las formas de onda de V(inp) y de la diferencia V(inp) − V(inm) entre 1 s y 3 s. Se cumplieron "
    "íntegramente los rangos del punto de control: V(inp) es una senoidal de 60 Hz de 2,001 V pico a pico (≈ 2 Vpp) en la que "
    "el ECG es imperceptible, mientras que V(inp) − V(inm) revela la morfología completa del ECG con el ruido de 1 kHz "
    "superpuesto y picos R de 1,098 mV (dentro del rango esperado de 1,0 a 1,2 mV)."
))
write_figure_p(43, os.path.join(FIGDIR, "etapaA_senales_G02.png"), 6.2,
               "Figura 3. Etapa A: señal en un electrodo V(inp) respecto de tierra y señal diferencial V(inp) − V(inm) entre 1 s y 3 s.")
mark_delete(44, 45)

# 4.4 Etapa B — Amplificador de instrumentación
write_body_p(48, (
    "Se implementó el amplificador de instrumentación con tres UniversalOpAmp2 alimentados a ±12 V. En la etapa de entrada, el "
    "nodo inp se conectó a la entrada no inversora del operacional superior (U1) y el nodo inm a la entrada no inversora del "
    "operacional inferior (U2), compartiendo entre sus entradas inversoras la resistencia Rg = 200 Ω y con resistencias de "
    "realimentación R1a = R1b = 10 kΩ. En la etapa diferencial (U3), la salida de U1 se llevó a la entrada no inversora mediante "
    "R2a = 10 kΩ con R3a = 100 kΩ a tierra, y la salida de U2 a la entrada inversora mediante R2b = 10 kΩ con R3b = 100 kΩ "
    "cerrando la realimentación hasta el nodo de salida ina, logrando así una polaridad positiva no invertida y Gd = 1010."
))
mark_delete(49, 50, 51)

t3 = doc.tables[3]
write_cell(t3, 1, 1, "R1 (dos resistencias de realimentación en U1/U2)", WD_ALIGN_PARAGRAPH.LEFT)
write_cell(t3, 1, 2, "10 kΩ", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t3, 2, 1, "Rg (resistencia compartida entre entradas inversoras)", WD_ALIGN_PARAGRAPH.LEFT)
write_cell(t3, 2, 2, "200 Ω", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t3, 3, 1, "R2 (resistencias de entrada del sumador-restador)", WD_ALIGN_PARAGRAPH.LEFT)
write_cell(t3, 3, 2, "10 kΩ", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t3, 4, 1, "R3 (resistencias de realimentación / referencia a tierra)", WD_ALIGN_PARAGRAPH.LEFT)
write_cell(t3, 4, 2, "100 kΩ", WD_ALIGN_PARAGRAPH.CENTER)

write_body_p(53, (
    "En la referencia de Wilaeba Electrónica (Laiton, 2018), las ecuaciones de diseño son vo = A·β·(v2 − v1) + vref, con "
    "ganancia de entrada A = 1 + 2·R1/Rg y ganancia diferencial β = R3/R2 (invirtiendo físicamente la posición de +IN [v2] abajo "
    "y −IN [v1] arriba frente a la Figura 2 de la guía, y anulando vref = 0 V al conectar R3a a tierra). Despejando Rg para "
    "A = 101 con R1 = 10 kΩ resulta: Rg = 2·R1 / (A − 1) = 2 · (10 kΩ) / (101 − 1) = 20 kΩ / 100 = 200 Ω, valor idéntico al "
    "utilizado en el esquemático; con R2 = 10 kΩ y R3 = 100 kΩ se obtiene β = 10 y Gd = A·β = 101 · 10 = 1010."
))
mark_delete(54, 55)

t4 = doc.tables[4]
write_cell(t4, 1, 1, "1,109 V", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t4, 2, 1, "−22,94 dB", WD_ALIGN_PARAGRAPH.CENTER)

write_body_p(58, (
    "Las Figuras 4 y 5 muestran la respuesta temporal V(ina) (1 a 3 s) y su espectro FFT (1 a 6 s). Se cumplen todos los "
    "criterios del punto de control: desaparece completamente la oscilación de 60 Hz, el ECG aparece amplificado con el ruido "
    "de 1 kHz montado sobre la traza, Vmax_ina = 1,109 V (dentro de 1,05–1,15 V) y la FFT exhibe un pico aislado en 1 kHz de −22,94 dB."
))
write_figure_p(59, os.path.join(FIGDIR, "etapaB_tiempo_ina_G02.png"), 6.2,
               "Figura 4. Etapa B: señal amplificada V(ina) entre 1 s y 3 s con detalle del complejo QRS y ruido de 1 kHz superpuesto.")
write_figure_p(60, os.path.join(FIGDIR, "etapaB_fft_ina_G02.png"), 6.2,
               "Figura 5. Etapa B: espectro FFT de V(ina) en el intervalo de 1 s a 6 s con el pico aislado de 1 kHz en −22,94 dB.")
mark_delete(61)

# 4.5 Etapa C — Filtro y lectura del ECG
write_body_p(64, (
    "A la salida ina se conectó el filtro pasa-bajos Sallen-Key de ganancia unitaria simulado en el Laboratorio 4 para el grupo G02: "
    "dos resistencias en serie R1 = R2 = 9,1 kΩ, condensador de realimentación positiva C1 = 220 nF hacia la salida out, "
    "condensador C2 = 100 nF a tierra en la entrada no inversora de U4 (UniversalOpAmp2 como seguidor alimentado con ±12 V). "
    "Tras simular de 0 a 6 s, se midió Vmax_out = 1,012 V mediante .meas, se obtuvo el espectro FFT de V(out) entre 1 s y 6 s "
    "y se determinaron los instantes exactos de cinco picos R consecutivos a partir de t = 1 s."
))
mark_delete(65, 66, 67)

t5 = doc.tables[5]
write_cell(t5, 1, 1, "1,012 V", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t5, 2, 1, "−60,08 dB", WD_ALIGN_PARAGRAPH.CENTER)

t6 = doc.tables[6]
picos = res["etapa_C"]["picos_R_t_s"]
rrs = res["etapa_C"]["intervalos_RR_s"]
for idx_r in range(5):
    write_cell(t6, idx_r + 1, 1, f"{picos[idx_r]:.4f}".replace(".", ","), WD_ALIGN_PARAGRAPH.CENTER)
    if idx_r > 0:
        write_cell(t6, idx_r + 1, 2, f"{rrs[idx_r - 1]:.4f}".replace(".", ","), WD_ALIGN_PARAGRAPH.CENTER)

write_body_p(71, (
    "Las Figuras 6, 7 y 8 evidencian el desempeño del filtro y la extracción de la frecuencia cardiaca, y la Figura 9 resume "
    "el registro consolidado de mediciones .meas de LTspice. Se verifican todos los rangos del punto de control: en V(out) "
    "desaparece visualmente el ruido de 1 kHz, el pico espectral de 1 kHz cae hasta −60,08 dB (37,15 dB por debajo de ina, "
    "superando ampliamente los 30 dB exigidos), Vmax_out = 1,012 V se ubica dentro de [0,90; 1,02] V y la frecuencia cardiaca "
    "medida es 64,00 lpm (diferencia de 0,00 lpm frente a los 64 lpm asignados)."
))
write_figure_p(72, os.path.join(FIGDIR, "etapaC_ina_vs_out_G02.png"), 6.2,
               "Figura 6. Etapa C: comparación temporal de V(ina) y V(out) superpuestas entre 1 s y 3 s con detalle del QRS limpio.")
write_figure_p(73, os.path.join(FIGDIR, "etapaC_fft_out_G02.png"), 6.2,
               "Figura 7. Etapa C: espectro FFT de V(out) frente a V(ina) en [1 s, 6 s], mostrando 37,15 dB de atenuación a 1 kHz.")
write_figure_p(74, os.path.join(FIGDIR, "etapaC_picosR_RR_G02.png"), 6.2,
               "Figura 8. Etapa C: detección de los cinco picos R consecutivos en V(out) e intervalos RR entre 1 s y 6 s.")

# Insertar Figura 9 (registro .meas) justo antes de paras[75] ('5. Resultados y discusión')
p_fig9 = paras[75].insert_paragraph_before()
set_figure(p_fig9, os.path.join(FIGDIR, "ltspice_meas_log_G02.png"), 6.2,
           "Figura 9. Registro consolidado de mediciones automáticas (.meas TRAN), niveles FFT a 1 kHz e intervalos RR en LTspice 26.1.1.")

# ---------------------------------------------------------------------------
# 5. RESULTADOS Y DISCUSIÓN
# ---------------------------------------------------------------------------
t7 = doc.tables[7]
write_cell(t7, 1, 1, "0,9375 s", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t7, 2, 1, "64,00 lpm", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t7, 2, 2, "Asignada: 64 lpm (Δ = 0,00 lpm)", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t7, 3, 1, "37,15 dB", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t7, 3, 2, "Lab 4 a 1000 Hz: −37,14 dB (.tran) / −37,13 dB (.ac)", WD_ALIGN_PARAGRAPH.CENTER)
write_cell(t7, 4, 1, "1,0016 (100,16 %)", WD_ALIGN_PARAGRAPH.CENTER)

write_body_p(77, [
    ("1. Frecuencia cardiaca: ", True, False),
    ("Los cuatro intervalos RR sucesivos en V(out) fueron 0,9371 s, 0,9379 s, 0,9371 s y 0,9379 s, arrojando un promedio exacto "
     "de RR_prom = 0,9375 s y una frecuencia cardiaca de FC = 60 / 0,9375 = 64,00 lpm, coincidente sin error (0,00 lpm) con "
     "la frecuencia asignada de 64 lpm. La ligera alternancia de ±0,37 ms entre intervalos consecutivos se explica porque "
     "el periodo del latido (0,9375 s) contiene 937,5 ciclos de la portadora residual de 1 kHz (fase opuesta en latidos pares e "
     "impares), lo cual desplaza imperceptiblemente la cresta resultante sin afectar la media global. Además, el filtro introduce "
     "un retardo de grupo cercano a 2 ms respecto a los picos originales de ECG_G02.txt (p. ej., 1,4375 s → 1,4396 s) que es "
     "constante para todos los latidos y se cancela al restar instantes consecutivos.", False, False)
])
write_body_p(78, [
    ("2. Atenuación del ruido de 1 kHz: ", True, False),
    ("La diferencia espectral entre ina (−22,94 dB) y out (−60,08 dB) a 1000 Hz es de 37,15 dB. En el Laboratorio 4, la ganancia "
     "medida para el mismo filtro G02 (R = 9,1 kΩ) a 1000 Hz fue de −37,14 dB en análisis transitorio (.tran) y −37,13 dB en "
     "análisis AC (.ac), es decir, una atenuación de 37,14 dB y 37,13 dB en valor absoluto. La mínima discrepancia de 0,01–0,02 dB "
     "se debe al acoplamiento del residuo espectral del ECG en torno a 1 kHz, al muestreo de interpolación uniforme en la ventana "
     "FFT de 1 a 6 s y a la precisión finita del paso temporal de simulación (20 µs).", False, False)
])
write_body_p(79, [
    ("3. Rechazo de la interferencia de red: ", True, False),
    ("Aunque V(inp) presenta una senoidal de 60 Hz de 2,001 Vpp, esta componente desaparece por completo en V(ina). En la etapa "
     "de entrada del amplificador de instrumentación, al existir un mismo potencial Vcm en inp e inm, la corriente a través de Rg "
     "es nula y ambas salidas (U1 y U2) reproducen Vcm con ganancia unitaria. La cancelación efectiva ocurre en la segunda etapa "
     "(amplificador diferencial U3) siempre que se cumpla la condición de equilibrio de puente R3a/R2a = R3b/R2b (aquí, pares "
     "idénticos R2a = R2b = 10 kΩ y R3a = R3b = 100 kΩ). Si la interferencia de 1 V de amplitud se amplificara por Gd = 1010, la "
     "salida teórica alcanzaría ±1010 V, provocando una saturación severa inmediata contra los rieles de alimentación (±12 V) que "
     "recortaría e inutilizaría por completo la señal de ECG.", False, False)
])
write_body_p(80, [
    ("4. Efecto del filtro sobre el complejo QRS: ", True, False),
    ("El cociente Vmax_out / (Gd · 1 mV) = 1,0116 V / 1,010 V = 1,0016 muestra que la amplitud del pico R a la salida conserva "
     "prácticamente el 100 % de la amplitud ideal sin filtro. Esto obedece a que, si bien la frecuencia de corte del grupo G02 "
     "(fc = 123,39 Hz) es inferior al límite diagnóstico recomendado de 150 Hz (Kligfield et al., 2007), la mayoría de la energía "
     "del QRS sintético (duración ~60 ms) se ubica por debajo de 40–60 Hz, donde el factor de calidad Q = 0,7416 (> 0,7071 de "
     "Butterworth) aporta una levísima sobre-elevación (+0,03 dB a 40 Hz) que compensa la caída moderada cercana al corte, "
     "quedando además un remanente mínimo de 1 kHz (~1,4 mVpp) sumado al vértice. No obstante, al estar fc = 123,39 Hz por "
     "debajo de 150 Hz, el filtro no cumple estrictamente el criterio AHA/ACC/HRS para ECG diagnóstico y suaviza ligeramente "
     "la pendiente del pico R. Ello ilustra el compromiso clásico de diseño: bajar fc incrementa el rechazo del ruido de alta "
     "frecuencia pero redondea los complejos QRS rápidos, mientras que elevar fc preserva la fidelidad morfológica a costa de "
     "dejar pasar mayor ruido de banda ancha.", False, False)
])
mark_delete(range(81, 86))

write_body_p(87, (
    "En implementaciones reales, el rechazo de modo común (CMRR) de un amplificador de instrumentación discreto depende "
    "críticamente de la tolerancia de las resistencias de la etapa diferencial: un desapareamiento relativo ΔR/R limita la "
    "relación de rechazo aproximadamente a CMRR ≈ Gd / (4·ΔR/R) cuando las cuatro resistencias presentan el peor caso de error "
    "acumulado (Pallás-Areny y Webster, 1999; Kitchin y Counts, 2006). Por ejemplo, con resistencias comerciales del 1 % "
    "(ΔR/R = 0,01) y Gd = 1010, el CMRR puede degradarse hasta ~25 250 (≈ 88 dB), razón por la cual los equipos biomédicos "
    "utilizan circuitos integrados monolíticos recortados por láser (INA128, AD620) o resistencias de precisión del 0,01 % junto "
    "con un amplificador de pierna derecha (DRL) para abatir la tensión de modo común antes de la etapa de entrada."
))
mark_delete(range(88, 91))

# ---------------------------------------------------------------------------
# 6. CUESTIONARIO Y PREGUNTAS DE AMPLIACIÓN
# ---------------------------------------------------------------------------
mark_delete(92)
write_body_p(94, [
    ("Respuesta: ", True, False),
    ("Los electrocardiógrafos incorporan un filtro rechaza-banda (notch) centrado en 60 Hz (o 50 Hz según la red local) cuando "
     "la interferencia de línea eléctrica logra convertirse en tensión diferencial que el amplificador de instrumentación no puede "
     "cancelar. Esto ocurre principalmente ante desequilibrios importantes en la impedancia de contacto electrodo-piel (electrodos "
     "secos o mal adheridos, que transforman la corriente de modo común en caída diferencial mediante el efecto divisor de tensión "
     "de Metting van Rijn et al., 1990), acoplamiento magnético directo sobre el bucle de los cables del paciente o en entornos "
     "clínicos con elevada polución electromagnética (quirófanos, UCI). En cuanto a su impacto morfológico, dado que el complejo "
     "QRS contiene componentes espectrales significativas entre 20 Hz y 100 Hz, un filtro notch con ancho de banda excesivo o "
     "respuesta de fase no lineal atenúa las deflexiones rápidas del QRS y genera distorsiones de fase u oscilaciones transitorias "
     "(ringing) inmediatamente después del complejo QRS, que pueden alterar la medición del punto J, desviar el segmento ST o "
     "simular falsas muescas y potenciales tardíos (Kligfield et al., 2007; Webster, 2010); por ello, en registro diagnóstico se "
     "prefiere limitar su uso o emplear canceladores adaptativos de fase lineal.", False, False)
])
mark_delete(95)

write_body_p(97, [
    ("Respuesta: ", True, False),
    ("De la curva de respuesta en frecuencia experimental obtenida en el Laboratorio 4 (Lab4_G02_AC.csv, confirmada en la "
     "simulación AC y transitoria de LTspice para R1 = R2 = 9,1 kΩ, C1 = 220 nF, C2 = 100 nF), la ganancia del filtro cruza el "
     "umbral de −40 dB en f(−40 dB) = 1179,64 Hz (interpolación logarítmica entre 1174,90 Hz a −39,93 dB y 1202,26 Hz a −40,33 dB; "
     "valor teórico analítico 1179,65 Hz). Para evitar el aliasing de todas las componentes cuya atenuación es inferior a 40 dB "
     "(es decir, frecuencias f ≤ 1179,64 Hz) sobre cualquier punto del espectro digital por debajo de la frecuencia de Nyquist "
     "(fs/2 ≥ f(−40 dB)), la frecuencia de muestreo mínima estricta es fs_min = 2 · 1179,64 Hz = 2359,28 Hz (≈ 2,36 kHz, valor "
     "práctico estándar 2,5 kHz o superior). Adicionalmente, si el criterio relajado únicamente exige que ninguna componente "
     "atenuada menos de 40 dB se pliegue dentro de la banda de paso del filtro [0, fc = 123,39 Hz], se requeriría fs − f(−40 dB) ≥ fc, "
     "esto es, fs ≥ 1179,64 + 123,39 = 1303,03 Hz; sin embargo, para garantizar ausencia total de aliasing en todo el espectro "
     "discreto según el teorema de Nyquist-Shannon se adopta fs_min = 2359,28 Hz (Pallás-Areny y Webster, 1999).", False, False)
])
mark_delete(98)

write_body_p(100, [
    ("Respuesta: ", True, False),
    ("Las exigencias de seguridad eléctrica para electrocardiógrafos se establecen en la norma general IEC 60601-1 (Equipos "
     "electromédicos — Parte 1: Requisitos generales para la seguridad básica y funcionamiento esencial) y en la norma particular "
     "IEC 60601-2-25 (Requisitos particulares para la seguridad básica y funcionamiento esencial de electrocardiógrafos). Dado que "
     "los electrodos establecen contacto directo con el paciente en aplicaciones potencialmente cercanas al corazón, los equipos "
     "de ECG deben clasificarse como partes aplicables Tipo CF (Cardiac Floating), frecuentemente a prueba de desfibrilación. "
     "Entre las medidas obligatorias destacan: (a) aislamiento galvánico reforzado entre la etapa flotante conectada al paciente "
     "y los circuitos referidos a tierra/red mediante transformadores aisladores DC-DC y optoacopladores o aisladores capacitivos/inductivos "
     "(soportando tensiones de ensayo dieléctrico de hasta 4000 Vrms en aislamiento doble/reforzado), (b) limitación de corriente "
     "en serie mediante resistencias de protección y descargadores de gas/diodos TVS ante pulsos de desfibrilación, y (c) "
     "supresión de la tensión de modo común mediante circuito de pierna derecha (DRL) con límite estricto de corriente auxiliar. "
     "En cuanto a los límites máximos permisibles de corriente de fuga para partes aplicables Tipo CF según IEC 60601-1 / "
     "IEC 60601-2-25: la corriente de fuga en el paciente y la corriente auxiliar de paciente (tanto AC como DC) no deben "
     "superar los 10 µA en condición normal (NC) ni los 50 µA en condición de primer defecto (SFC), y ante la aplicación accidental "
     "de tensión de red en las partes aplicables (mains on applied part) la corriente debe mantenerse igualmente ≤ 50 µA (Webster, 2010).", False, False)
])
mark_delete(101)

# ---------------------------------------------------------------------------
# 7. CONCLUSIONES
# ---------------------------------------------------------------------------
mark_delete(103)
write_body_p(104, (
    "1. En la Etapa A se demostró que la señal medida respecto de tierra en un solo electrodo V(inp) queda dominada por la "
    "interferencia de red de 60 Hz (2,001 V pico a pico), ocultando completamente el ECG de 1 mV, mientras que la diferencia "
    "V(inp) − V(inm) recupera el latido cardiaco junto con el ruido de 1 kHz alcanzando picos R de 1,098 mV."
))
write_body_p(105, (
    "2. En la Etapa B se comprobó que el amplificador de instrumentación de tres operacionales con ganancia diferencial teórica "
    "Gd = 1010 (diseño contrastado con Wilaeba Electrónica obteniendo Rg = 200 Ω) rechaza eficazmente la tensión de modo común "
    "de 60 Hz en su etapa diferencial equilibrada y amplifica el ECG junto con el ruido diferencial de 1 kHz hasta Vmax_ina = 1,109 V, "
    "exhibiendo un pico aislado de −22,94 dB a 1 kHz en su espectro FFT."
))
write_body_p(106, (
    "3. En la Etapa C el filtro pasa-bajos Sallen-Key del grupo G02 (R1 = R2 = 9,1 kΩ, fc = 123,39 Hz) suprimió el ruido de 1 kHz "
    "con una atenuación de 37,15 dB (llevando el pico de 1 kHz de −22,94 dB a −60,08 dB), en excelente acuerdo con los −37,14 dB "
    "medidos a 1000 Hz en el Laboratorio 4, y permitió extraer una señal limpia con Vmax_out = 1,012 V (cociente QRS = 1,0016)."
))
write_body_p(107, (
    "4. A partir de cinco picos R consecutivos en V(out) desde t = 1 s se determinó un intervalo RR promedio de 0,9375 s, "
    "obteniéndose una frecuencia cardiaca de 64,00 lpm que coincide exactamente (diferencia 0,00 lpm) con la asignada al grupo G02."
))

# ---------------------------------------------------------------------------
# 8. SOFTWARE Y ARCHIVOS DE SIMULACIÓN
# ---------------------------------------------------------------------------
write_body_p(109, (
    "En las Tablas S1 y S2 se detallan las herramientas de software, modelos de simulación y archivos generados para garantizar "
    "la reproducibilidad completa de la experiencia."
))
t8 = doc.tables[8]
s1_rows = [
    ("LTspice (Analog Devices)", "26.1.1", "Captura esquemática (Lab5_G02.asc), simulación transitoria (.tran) y mediciones .meas"),
    ("UniversalOpAmp2 (level2)", "Librería nativa LTspice", "Modelo de los 4 op-amps alimentados con ±12 V (3 para INA y 1 para Sallen-Key)"),
    ("Python (NumPy, SciPy, Matplotlib, python-docx)", "3.12.6", "Lectura del archivo binario .raw, cálculo FFT, detección de picos R, exportación CSV y figuras"),
]
for idx, (sw, ver, uso) in enumerate(s1_rows, start=1):
    write_cell(t8, idx, 0, sw, WD_ALIGN_PARAGRAPH.LEFT)
    write_cell(t8, idx, 1, ver, WD_ALIGN_PARAGRAPH.CENTER)
    write_cell(t8, idx, 2, uso, WD_ALIGN_PARAGRAPH.LEFT)

t9 = doc.tables[9]
s2_rows = [
    ("Lab5_G02.asc", "Esquemático completo de la cadena ECG en LTspice (Grupo G02)", "[Pendiente: insertar enlace al repositorio de GitHub]"),
    ("ECG_G02.txt", "Señal sintética PWL de ECG de 6 s a 64 lpm (pico R de 1 mV)", "[Pendiente: insertar enlace al repositorio de GitHub]"),
    ("Lab5_G02_ondas_1_6s.csv / Lab5_G02_FFT_1_6s.csv", "Datos exportados de formas de onda (1–6 s) y espectros FFT de ina y out", "[Pendiente: insertar enlace al repositorio de GitHub]"),
    ("run_lab5_g02.py / resultados_G02.json", "Script de automatización, análisis FFT/RR y registro JSON de mediciones", "[Pendiente: insertar enlace al repositorio de GitHub]"),
]
for idx, (arc, desc, link) in enumerate(s2_rows, start=1):
    write_cell(t9, idx, 0, arc, WD_ALIGN_PARAGRAPH.LEFT)
    write_cell(t9, idx, 1, desc, WD_ALIGN_PARAGRAPH.LEFT)
    write_cell(t9, idx, 2, link, WD_ALIGN_PARAGRAPH.CENTER)

# ---------------------------------------------------------------------------
# 9. REFERENCIAS BIBLIOGRÁFICAS
# ---------------------------------------------------------------------------
mark_delete(113)
p121 = paras[121]
p121.style = doc.styles["Normal"]
p121.text = ""
p121.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p121.paragraph_format.space_after = Pt(4)
for txt, it in [
    ("International Electrotechnical Commission. (2012). ", False),
    ("Medical electrical equipment — Part 1: General requirements for basic safety and essential performance (IEC 60601-1:2005+AMD1:2012)", True),
    (". IEC.\n", False),
    ("International Electrotechnical Commission. (2011). ", False),
    ("Medical electrical equipment — Part 2-25: Particular requirements for the basic safety and essential performance of electrocardiographs (IEC 60601-2-25:2011)", True),
    (". IEC.\n", False),
    ("Karki, J. (2002). ", False),
    ("Analysis of the Sallen-Key architecture (Application Report SLOA024B)", True),
    (". Texas Instruments.", False),
]:
    r = p121.add_run(txt)
    r.font.name = "Calibri"
    r.font.size = Pt(10.0)
    r.font.color.rgb = COLOR_BODY
    r.italic = it

# Eliminar párrafos de plantilla marcados (en orden inverso)
for idx in sorted(set(to_delete), reverse=True):
    p_el = paras[idx]._element
    p_el.getparent().remove(p_el)

doc.save(OUT_DOCX)
print("Successfully generated:", OUT_DOCX)
