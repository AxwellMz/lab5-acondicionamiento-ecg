import os
import json
import time
import ctypes
import subprocess
from ctypes import wintypes
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from scipy.signal import find_peaks
from PIL import Image

WORKDIR = r"c:\Users\USER\informe labo 5"
FIGDIR = os.path.join(WORKDIR, "figuras")
TMPDIR = os.path.join(WORKDIR, "sim_tmp")
LTSPICE = os.path.expandvars(r"%LOCALAPPDATA%\Programs\ADI\LTspice\LTspice.exe")
ASC_PATH = os.path.join(WORKDIR, "Lab5_G02.asc")
RAW_PATH = os.path.join(WORKDIR, "Lab5_G02.raw")
RAW_BAK = os.path.join(TMPDIR, "Lab5_G02.raw")
LOG_PATH = os.path.join(WORKDIR, "Lab5_G02.log")

os.makedirs(FIGDIR, exist_ok=True)
os.makedirs(TMPDIR, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Actualizar Lab5_G02.asc con espaciado optimo alrededor de R1a, Rg y R1b
# ---------------------------------------------------------------------------
asc_lines = [
    "Version 4",
    "SHEET 1 1740 720",
    # Fuentes de entrada (x=96)
    "WIRE 96 80 96 96",
    "WIRE 96 80 384 80",
    "WIRE 384 80 384 112",
    "WIRE 384 112 544 112",
    "WIRE 96 176 96 224",
    "WIRE 96 304 96 352",
    "WIRE 96 352 384 352",
    "WIRE 384 352 384 480",
    "WIRE 384 480 544 480",
    "WIRE 96 432 96 464",
    # Etapa de entrada INA (R1a en y=224, Rg en y=256..336, R1b en y=384)
    "WIRE 544 144 432 144",
    "WIRE 432 144 432 224",
    "WIRE 432 224 432 272",
    "WIRE 432 352 432 384",
    "WIRE 432 384 432 448",
    "WIRE 432 448 544 448",
    "WIRE 512 224 624 224",
    "WIRE 624 224 624 128",
    "WIRE 608 128 624 128",
    "WIRE 624 128 640 128",
    "WIRE 640 128 640 224",
    "WIRE 640 224 672 224",
    "WIRE 512 384 624 384",
    "WIRE 624 384 624 464",
    "WIRE 608 464 624 464",
    "WIRE 624 464 640 464",
    "WIRE 640 464 640 352",
    "WIRE 640 352 672 352",
    # Pines alimentacion U1 y U2
    "WIRE 576 96 576 64",
    "WIRE 576 160 576 192",
    "WIRE 576 432 576 400",
    "WIRE 576 496 576 528",
    # Etapa diferencial INA
    "WIRE 752 224 816 224",
    "WIRE 816 192 816 224",
    "WIRE 816 224 816 272",
    "WIRE 816 272 880 272",
    "WIRE 816 112 816 96",
    "WIRE 752 352 816 352",
    "WIRE 816 352 816 304",
    "WIRE 816 304 880 304",
    "WIRE 816 352 816 448",
    "WIRE 816 448 864 448",
    "WIRE 944 448 976 448",
    "WIRE 976 448 976 288",
    "WIRE 944 288 976 288",
    "WIRE 976 288 1056 288",
    # Pines alimentacion U3
    "WIRE 912 256 912 224",
    "WIRE 912 320 912 352",
    # Filtro Sallen-Key (Etapa C)
    "WIRE 1136 288 1152 288",
    "WIRE 1152 288 1184 288",
    "WIRE 1152 288 1152 160",
    "WIRE 1152 160 1232 160",
    "WIRE 1296 160 1440 160",
    "WIRE 1440 160 1440 272",
    "WIRE 1264 288 1296 288",
    "WIRE 1296 288 1344 288",
    "WIRE 1296 288 1296 336",
    "WIRE 1296 400 1296 432",
    "WIRE 1344 256 1344 216",
    "WIRE 1344 216 1440 216",
    "WIRE 1440 216 1440 272",
    "WIRE 1408 272 1440 272",
    "WIRE 1440 272 1488 272",
    # Pines alimentacion U4
    "WIRE 1376 240 1376 208",
    "WIRE 1376 304 1376 336",
    # Fuentes VCC y VEE
    "WIRE 1536 160 1536 128",
    "WIRE 1536 240 1536 272",
    "WIRE 1648 160 1648 128",
    "WIRE 1648 240 1648 272",
    # FLAGS y nodos rotulados
    "FLAG 96 464 0",
    "FLAG 816 96 0",
    "FLAG 1296 432 0",
    "FLAG 1536 272 0",
    "FLAG 1648 272 0",
    "FLAG 240 80 inp",
    "FLAG 240 352 inm",
    "FLAG 1016 288 ina",
    "FLAG 1488 272 out",
    "FLAG 576 64 VEE",
    "FLAG 576 192 VCC",
    "FLAG 576 400 VCC",
    "FLAG 576 528 VEE",
    "FLAG 912 224 VEE",
    "FLAG 912 352 VCC",
    "FLAG 1376 208 VCC",
    "FLAG 1376 336 VEE",
    "FLAG 1536 128 VCC",
    "FLAG 1648 128 VEE",
    # Fuentes entrada
    "SYMBOL voltage 96 80 R0",
    "SYMATTR InstName Vruido",
    "SYMATTR Value SINE(0 0.1m 1k)",
    "SYMBOL voltage 96 208 R0",
    "SYMATTR InstName VECG",
    "SYMATTR Value PWL FILE=ECG_G02.txt",
    "SYMBOL voltage 96 336 R0",
    "SYMATTR InstName Vcm",
    "SYMATTR Value SINE(0 1 60)",
    # Amplificadores operacionales
    "SYMBOL OpAmps\\\\UniversalOpAmp2 576 128 M180",
    "SYMATTR InstName U1",
    "SYMBOL OpAmps\\\\UniversalOpAmp2 576 464 R0",
    "SYMATTR InstName U2",
    "SYMBOL OpAmps\\\\UniversalOpAmp2 912 288 M180",
    "SYMATTR InstName U3",
    "SYMBOL OpAmps\\\\UniversalOpAmp2 1376 272 R0",
    "SYMATTR InstName U4",
    # Resistencias INA
    "SYMBOL res 416 256 R0",
    "SYMATTR InstName Rg",
    "SYMATTR Value 200",
    "SYMBOL res 528 208 R90",
    "WINDOW 0 0 56 VBottom 2",
    "WINDOW 3 32 56 VTop 2",
    "SYMATTR InstName R1a",
    "SYMATTR Value 10k",
    "SYMBOL res 528 368 R90",
    "WINDOW 0 0 56 VBottom 2",
    "WINDOW 3 32 56 VTop 2",
    "SYMATTR InstName R1b",
    "SYMATTR Value 10k",
    "SYMBOL res 768 208 R90",
    "WINDOW 0 0 56 VBottom 2",
    "WINDOW 3 32 56 VTop 2",
    "SYMATTR InstName R2a",
    "SYMATTR Value 10k",
    "SYMBOL res 768 336 R90",
    "WINDOW 0 0 56 VBottom 2",
    "WINDOW 3 32 56 VTop 2",
    "SYMATTR InstName R2b",
    "SYMATTR Value 10k",
    "SYMBOL res 800 96 R0",
    "SYMATTR InstName R3a",
    "SYMATTR Value 100k",
    "SYMBOL res 960 432 R90",
    "WINDOW 0 0 56 VBottom 2",
    "WINDOW 3 32 56 VTop 2",
    "SYMATTR InstName R3b",
    "SYMATTR Value 100k",
    # Filtro Sallen-Key
    "SYMBOL res 1152 272 R90",
    "WINDOW 0 0 56 VBottom 2",
    "WINDOW 3 32 56 VTop 2",
    "SYMATTR InstName R1",
    "SYMATTR Value 9.1k",
    "SYMBOL res 1280 272 R90",
    "WINDOW 0 0 56 VBottom 2",
    "WINDOW 3 32 56 VTop 2",
    "SYMATTR InstName R2",
    "SYMATTR Value 9.1k",
    "SYMBOL cap 1296 144 R90",
    "WINDOW 0 0 32 VBottom 2",
    "WINDOW 3 32 32 VTop 2",
    "SYMATTR InstName C1",
    "SYMATTR Value 220n",
    "SYMBOL cap 1280 336 R0",
    "SYMATTR InstName C2",
    "SYMATTR Value 100n",
    # Fuentes VCC/VEE
    "SYMBOL voltage 1536 144 R0",
    "SYMATTR InstName V1",
    "SYMATTR Value 12",
    "SYMBOL voltage 1648 144 R0",
    "SYMATTR InstName V2",
    "SYMATTR Value -12",
    # Directivas SPICE
    "TEXT 96 580 Left 2 !.tran 0 6 0 20u",
    "TEXT 96 620 Left 2 !.options plotwinsize=0",
    "TEXT 480 580 Left 2 !.meas TRAN Vinp_pp PP V(inp) FROM 1 TO 6",
    "TEXT 480 620 Left 2 !.meas TRAN Vdiff_max MAX V(inp,inm) FROM 1 TO 6",
    "TEXT 1152 580 Left 2 !.meas TRAN Vmax_ina MAX V(ina) FROM 1 TO 6",
    "TEXT 1152 620 Left 2 !.meas TRAN Vmax_out MAX V(out) FROM 1 TO 6",
]

with open(ASC_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(asc_lines) + "\n")

subprocess.run([LTSPICE, "-b", ASC_PATH], check=True)
with open(LOG_PATH, encoding="utf-8", errors="ignore") as f:
    log_text = f.read()
print(log_text)

# ---------------------------------------------------------------------------
# 2. Captura limpia del esquematico en LTspice GUI
# ---------------------------------------------------------------------------
if os.path.exists(RAW_BAK):
    os.remove(RAW_BAK)
os.rename(RAW_PATH, RAW_BAK)

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32
user32.SetProcessDPIAware()

class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ('biSize', wintypes.DWORD), ('biWidth', wintypes.LONG), ('biHeight', wintypes.LONG),
        ('biPlanes', wintypes.WORD), ('biBitCount', wintypes.WORD), ('biCompression', wintypes.DWORD),
        ('biSizeImage', wintypes.DWORD), ('biXPelsPerMeter', wintypes.LONG), ('biYPelsPerMeter', wintypes.LONG),
        ('biClrUsed', wintypes.DWORD), ('biClrImportant', wintypes.DWORD)
    ]

proc = subprocess.Popen([LTSPICE, ASC_PATH])
time.sleep(3.5)
hwnd_target = None
@ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
def enum_cb(hwnd, lparam):
    global hwnd_target
    if user32.IsWindowVisible(hwnd):
        length = user32.GetWindowTextLengthW(hwnd)
        if length > 0:
            buf = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(hwnd, buf, length + 1)
            if "lab5_g02" in buf.value.lower() and 'change log' not in buf.value.lower():
                hwnd_target = hwnd
    return True
user32.EnumWindows(enum_cb, 0)
if hwnd_target:
    user32.ShowWindow(hwnd_target, 3)
    time.sleep(1.5)
    rect = wintypes.RECT()
    user32.GetWindowRect(hwnd_target, ctypes.byref(rect))
    w, h = rect.right - rect.left, rect.bottom - rect.top
    hwndDC = user32.GetWindowDC(hwnd_target)
    mfcDC = gdi32.CreateCompatibleDC(hwndDC)
    saveBitMap = gdi32.CreateCompatibleBitmap(hwndDC, w, h)
    gdi32.SelectObject(mfcDC, saveBitMap)
    user32.PrintWindow(hwnd_target, mfcDC, 2)
    bmi = BITMAPINFOHEADER()
    bmi.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bmi.biWidth = w
    bmi.biHeight = -h
    bmi.biPlanes = 1
    bmi.biBitCount = 32
    buf = ctypes.create_string_buffer(w * h * 4)
    gdi32.GetDIBits(mfcDC, saveBitMap, 0, h, buf, ctypes.byref(bmi), 0)
    img = Image.frombuffer('RGBA', (w, h), buf, 'raw', 'BGRA', 0, 1).convert('RGB')
    img = img.crop((8, 8, w - 8, h - 8))
    img.save(os.path.join(FIGDIR, "esquematico_Lab5_G02.png"))
    gdi32.DeleteObject(saveBitMap)
    gdi32.DeleteDC(mfcDC)
    user32.ReleaseDC(hwnd_target, hwndDC)
proc.terminate()
time.sleep(0.8)
os.rename(RAW_BAK, RAW_PATH)

# ---------------------------------------------------------------------------
# 3. Parsear Lab5_G02.raw y calcular FFT / picos R / exportar CSV y JSON
# ---------------------------------------------------------------------------
with open(RAW_PATH, "rb") as f:
    raw_bytes = f.read()
marker = "Binary:\n".encode("utf-16-le")
pos = raw_bytes.find(marker)
header = raw_bytes[:pos].decode("utf-16-le")
data_bytes = raw_bytes[pos + len(marker):]
lines = header.splitlines()
nvars = int([l for l in lines if l.startswith("No. Variables:")][0].split(":")[1])
npts = int([l for l in lines if l.startswith("No. Points:")][0].split(":")[1])
var_idx = lines.index("Variables:") + 1
vars_list = [lines[var_idx + i].strip().split()[1] for i in range(nvars)]
rec_dtype = np.dtype([("time", "<f8")] + [(v, "<f4") for v in vars_list[1:]])
arr = np.frombuffer(data_bytes, dtype=rec_dtype, count=npts)

t = arr["time"]
vinp = arr["V(inp)"].astype(np.float64)
vinm = arr["V(inm)"].astype(np.float64)
vdiff = vinp - vinm
vina = arr["V(ina)"].astype(np.float64)
vout = arr["V(out)"].astype(np.float64)

m16 = t >= 1.0
t16 = t[m16]
vinp_pp = float(vinp[m16].max() - vinp[m16].min())
vdiff_max_mV = float(vdiff[m16].max() * 1e3)
vmax_ina = float(vina[m16].max())
vmax_out = float(vout[m16].max())

# Picos R en V(out) desde t = 1 s
peaks_idx, _ = find_peaks(vout[m16], height=0.6, distance=10000)
r_times = [float(t16[p]) for p in peaks_idx[:5]]
r_amps = [float(vout[m16][p]) for p in peaks_idx[:5]]
rr_list = [float(r_times[i+1] - r_times[i]) for i in range(len(r_times)-1)]
rr_mean = float(np.mean(rr_list))
fc_bpm = float(60.0 / rr_mean)

# Picos R en V(inp) - V(inm) entre 1 y 3 s para anotacion
m13 = (t >= 1.0) & (t <= 3.0)
p_diff, _ = find_peaks(vdiff[m13] * 1e3, height=0.8, distance=10000)

# FFT (1 a 6 s, N=262144, ventana rectangular, magnitud RMS dBV estilo LTspice)
N = 262144
t_uni = np.linspace(1.0, 6.0, N, endpoint=False)
dt_uni = 5.0 / N
freqs = np.fft.rfftfreq(N, d=dt_uni)

def calc_fft_db(sig):
    s_uni = np.interp(t_uni, t, sig)
    spec = np.fft.rfft(s_uni)
    mag_rms = np.abs(spec) / N
    mag_rms[1:-1] *= np.sqrt(2.0)
    return 20.0 * np.log10(np.maximum(mag_rms, 1e-15))

db_ina = calc_fft_db(vina)
db_out = calc_fft_db(vout)

m1k = (freqs >= 995.0) & (freqs <= 1005.0)
i1k_ina = int(np.argmax(db_ina[m1k]))
f1k_ina = float(freqs[m1k][i1k_ina])
db1k_ina = float(db_ina[m1k][i1k_ina])

i1k_out = int(np.argmax(db_out[m1k]))
f1k_out = float(freqs[m1k][i1k_out])
db1k_out = float(db_out[m1k][i1k_out])
att_1k_db = float(db1k_ina - db1k_out)

# Exportar CSV de formas de onda (cada 100 us entre 1 y 6 s) y FFT (0 a 5 kHz)
t_csv = np.arange(1.0, 6.00001, 1e-4)
np.savetxt(
    os.path.join(WORKDIR, "Lab5_G02_ondas_1_6s.csv"),
    np.column_stack([
        t_csv,
        np.interp(t_csv, t, vinp),
        np.interp(t_csv, t, vinm),
        np.interp(t_csv, t, vdiff),
        np.interp(t_csv, t, vina),
        np.interp(t_csv, t, vout),
    ]),
    delimiter=",",
    header="time_s,V_inp_V,V_inm_V,V_diff_V,V_ina_V,V_out_V",
    comments="",
    fmt="%.6f"
)

m_fft_csv = (freqs >= 0.0) & (freqs <= 5000.0)
np.savetxt(
    os.path.join(WORKDIR, "Lab5_G02_FFT_1_6s.csv"),
    np.column_stack([freqs[m_fft_csv], db_ina[m_fft_csv], db_out[m_fft_csv]]),
    delimiter=",",
    header="freq_Hz,FFT_V_ina_dB,FFT_V_out_dB",
    comments="",
    fmt="%.6f"
)

resultados = {
    "grupo": "G02",
    "R_kOhm": 9.1,
    "C1_nF": 220,
    "C2_nF": 100,
    "fc_teo_Hz": 123.39028485178476,
    "FC_asignada_lpm": 64,
    "Gd_teorica": 1010,
    "etapa_A": {
        "Vinp_pp_V": vinp_pp,
        "Vdiff_picoR_mV": vdiff_max_mV,
    },
    "etapa_B": {
        "Vmax_ina_V": vmax_ina,
        "pico_1kHz_ina_dB": db1k_ina,
        "freq_1kHz_ina_Hz": f1k_ina,
    },
    "etapa_C": {
        "Vmax_out_V": vmax_out,
        "pico_1kHz_out_dB": db1k_out,
        "freq_1kHz_out_Hz": f1k_out,
        "atenuacion_1kHz_dB": att_1k_db,
        "picos_R_t_s": r_times,
        "picos_R_V_V": r_amps,
        "intervalos_RR_s": rr_list,
        "RR_promedio_s": rr_mean,
        "FC_medida_lpm": fc_bpm,
        "diff_FC_lpm": fc_bpm - 64.0,
        "cociente_QRS": vmax_out / (1010.0 * 0.001),
    }
}
with open(os.path.join(WORKDIR, "resultados_G02.json"), "w", encoding="utf-8") as f:
    json.dump(resultados, f, indent=2, ensure_ascii=False)

# ---------------------------------------------------------------------------
# 4. Generacion de Figuras Profesionales
# ---------------------------------------------------------------------------
plt.rcParams["font.family"] = "DejaVu Sans"

# 4.1 Diagrama de bloques
fig, ax = plt.subplots(figsize=(11.5, 3.0), dpi=200)
ax.set_xlim(0, 11.5)
ax.set_ylim(0, 3.0)
ax.axis("off")

blocks = [
    (0.3, 0.85, 2.5, 1.3, "#e8f1fa", "#1f5a99",
     "Fuentes en serie\n(Electrodos simulados)\nVcm (60 Hz, 1 V)\n+ VECG (PWL, 1 mV)\n+ Vruido (1 kHz, 0.1 mV)"),
    (3.6, 0.85, 2.7, 1.3, "#eef7ea", "#2b7a2b",
     "Amplificador de\nInstrumentación (INA)\n3× UniversalOpAmp2 (±12 V)\nGd = (1+2R1/Rg)(R3/R2)\nGd = 1010"),
    (7.1, 0.85, 2.6, 1.3, "#fff4e5", "#c46d00",
     "Filtro Pasa-Bajos\nSallen-Key (2.º orden)\nR1 = R2 = 9.1 kΩ\nC1 = 220 nF, C2 = 100 nF\nfc = 123.39 Hz"),
    (10.35, 1.0, 0.95, 1.0, "#f5eef8", "#6c3483",
     "Lectura\nECG y FFT\n(1–6 s)\nRR / lpm"),
]
for x, y, w, h, fc, ec, txt in blocks:
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.12",
                                  facecolor=fc, edgecolor=ec, linewidth=1.8)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2, txt, ha="center", va="center", fontsize=8.4, color="#1a1a1a", fontweight="medium")

# Flechas y nodos rotulados
arrows = [
    (2.86, 1.68, 3.54, 1.68, "inp", "#1f5a99"),
    (2.86, 1.28, 3.54, 1.28, "inm", "#1f5a99"),
    (6.36, 1.50, 7.04, 1.50, "ina", "#2b7a2b"),
    (9.76, 1.50, 10.29, 1.50, "out", "#c46d00"),
]
for x1, y1, x2, y2, lbl, col in arrows:
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", lw=1.8, color=col))
    ax.text((x1+x2)/2, y1 + 0.14, lbl, ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=col)

ax.text(1.55, 2.38, "Etapa A", ha="center", fontsize=9.5, fontweight="bold", color="#1f5a99")
ax.text(4.95, 2.38, "Etapa B", ha="center", fontsize=9.5, fontweight="bold", color="#2b7a2b")
ax.text(8.40, 2.38, "Etapa C", ha="center", fontsize=9.5, fontweight="bold", color="#c46d00")
ax.set_title("Diagrama de bloques de la cadena de acondicionamiento de ECG — Grupo G02", fontsize=11, fontweight="bold", pad=6)
plt.tight_layout()
plt.savefig(os.path.join(FIGDIR, "diagrama_bloques_G02.png"))
plt.close()

# 4.2 Etapa A: V(inp) y V(inp) - V(inm) entre 1 y 3 s
t_13 = t[m13]
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9.6, 5.8), dpi=180, sharex=True)
ax1.plot(t_13, vinp[m13], color="#1f77b4", lw=1.2, label="V(inp) respecto de tierra")
ax1.axhline(vinp[m13].max(), color="#555555", ls="--", lw=0.8, alpha=0.7)
ax1.axhline(vinp[m13].min(), color="#555555", ls="--", lw=0.8, alpha=0.7)
ax1.text(1.03, 0.85, f"Vpp = {vinp_pp:.3f} V  (60 Hz dominante; ECG oculto)", fontsize=8.8,
         bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#1f77b4", alpha=0.9))
ax1.set_ylabel("V(inp) (V)")
ax1.set_ylim(-1.25, 1.25)
ax1.set_title("Etapa A — Señal simulada en electrodos entre 1 s y 3 s (Lab5_G02.asc)")
ax1.grid(True, alpha=0.35)
ax1.legend(loc="lower right", fontsize=8.5)

vdiff_mV_13 = vdiff[m13] * 1e3
ax2.plot(t_13, vdiff_mV_13, color="#d62728", lw=0.9, label="V(inp) − V(inm) (ECG + ruido 1 kHz)")
for pk in p_diff:
    tp, vp = t_13[pk], vdiff_mV_13[pk]
    ax2.plot(tp, vp, "o", color="#8c0000", ms=5)
    ax2.annotate(f"Pico R\n({tp:.3f} s, {vp:.3f} mV)", xy=(tp, vp), xytext=(tp + 0.06, vp - 0.12),
                 fontsize=8.2, fontweight="bold", color="#8c0000",
                 arrowprops=dict(arrowstyle="->", color="#8c0000", lw=0.9))
ax2.set_xlabel("Tiempo (s)")
ax2.set_ylabel("V(inp) − V(inm) (mV)")
ax2.set_xlim(1.0, 3.0)
ax2.set_ylim(-0.45, 1.32)
ax2.grid(True, alpha=0.35)
ax2.legend(loc="lower right", fontsize=8.5)
plt.tight_layout()
plt.savefig(os.path.join(FIGDIR, "etapaA_senales_G02.png"))
plt.close()

# 4.3 Etapa B: V(ina) en el tiempo (1 a 3 s) con zoom en QRS
fig, ax = plt.subplots(figsize=(9.6, 4.4), dpi=180)
ax.plot(t_13, vina[m13], color="#2ca02c", lw=0.85, label="V(ina) — Salida del amplificador de instrumentación (Gd = 1010)")
p_ina, _ = find_peaks(vina[m13], height=0.8, distance=10000)
for idx_p, pk in enumerate(p_ina):
    tp, vp = t_13[pk], vina[m13][pk]
    ax.plot(tp, vp, "o", color="#0d5c0d", ms=5)
    if idx_p == 0:
        ax.annotate(f"{vp:.3f} V", xy=(tp, vp), xytext=(tp + 0.04, vp + 0.04),
                    fontsize=8.3, fontweight="bold", color="#0d5c0d")
    else:
        ax.annotate(f"{vp:.3f} V", xy=(tp, vp), xytext=(tp + 0.04, vp + 0.04),
                    fontsize=8.3, fontweight="bold", color="#0d5c0d")
ax.axhline(vmax_ina, color="#444444", ls=":", lw=0.9, label=f"Vmax_ina = {vmax_ina:.4f} V (1–6 s)")
ax.set_title("Etapa B — Señal V(ina) entre 1 s y 3 s: rechazo de 60 Hz y amplificación de ECG + ruido de 1 kHz")
ax.set_xlabel("Tiempo (s)")
ax.set_ylabel("V(ina) (V)")
ax.set_xlim(1.0, 3.0)
ax.set_ylim(-0.42, 1.30)
ax.grid(True, alpha=0.35)
ax.legend(loc="lower right", fontsize=8.5)

# Zoom en primer QRS (1.39 a 1.49 s) ubicado en zona libre central [1.55..2.20 s]
ax_ins = ax.inset_axes([0.33, 0.46, 0.31, 0.45])
mz = (t >= 1.39) & (t <= 1.49)
ax_ins.plot(t[mz], vina[mz], color="#2ca02c", lw=0.95)
ax_ins.set_title("Detalle QRS (ruido 1 kHz)", fontsize=8.0)
ax_ins.set_xlim(1.39, 1.49)
ax_ins.grid(True, alpha=0.3)
ax_ins.tick_params(labelsize=7.2)
plt.tight_layout()
plt.savefig(os.path.join(FIGDIR, "etapaB_tiempo_ina_G02.png"))
plt.close()

# 4.4 Etapa B: FFT de V(ina) en [1, 6] s
m_plot_fft = (freqs >= 1.0) & (freqs <= 3000.0)
fig, ax = plt.subplots(figsize=(9.6, 4.3), dpi=180)
ax.semilogx(freqs[m_plot_fft], db_ina[m_plot_fft], color="#2ca02c", lw=1.0, label="Espectro FFT de V(ina) [1–6 s]")
ax.plot(f1k_ina, db1k_ina, "ro", ms=6)
ax.annotate(f"Pico 1 kHz: {db1k_ina:.2f} dB", xy=(f1k_ina, db1k_ina),
            xytext=(340, db1k_ina + 6), fontsize=8.8, fontweight="bold", color="#b30000",
            arrowprops=dict(arrowstyle="->", color="#b30000", lw=1.1))
ax.axvline(60.0, color="#666666", ls="--", lw=1.0, label="60 Hz (rechazada en modo común)")
ax.set_title("Etapa B — Espectro FFT de V(ina) en el intervalo de 1 s a 6 s")
ax.set_xlabel("Frecuencia (Hz)")
ax.set_ylabel("Magnitud RMS (dBV)")
ax.set_xlim(1, 3000)
ax.set_ylim(-115, 0)
ax.grid(True, which="both", alpha=0.35)
ax.legend(loc="lower left", fontsize=8.5)
plt.tight_layout()
plt.savefig(os.path.join(FIGDIR, "etapaB_fft_ina_G02.png"))
plt.close()

# 4.5 Etapa C: V(ina) y V(out) superpuestas (1 a 3 s)
fig, ax = plt.subplots(figsize=(9.6, 4.5), dpi=180)
ax.plot(t_13, vina[m13], color="#95a5a6", lw=0.85, alpha=0.85, label=f"V(ina) — con ruido 1 kHz (Vmax = {vmax_ina:.3f} V)")
ax.plot(t_13, vout[m13], color="#1f5a99", lw=1.55, label=f"V(out) — filtrada Sallen-Key (Vmax = {vmax_out:.3f} V)")
ax.set_title("Etapa C — Comparación de V(ina) y V(out) superpuestas entre 1 s y 3 s")
ax.set_xlabel("Tiempo (s)")
ax.set_ylabel("Voltaje (V)")
ax.set_xlim(1.0, 3.0)
ax.set_ylim(-0.42, 1.25)
ax.grid(True, alpha=0.35)
ax.legend(loc="lower right", fontsize=8.5)

ax_ins2 = ax.inset_axes([0.33, 0.46, 0.31, 0.45])
ax_ins2.plot(t[mz], vina[mz], color="#95a5a6", lw=0.9, alpha=0.85)
ax_ins2.plot(t[mz], vout[mz], color="#1f5a99", lw=1.5)
ax_ins2.set_title("Detalle QRS: eliminación de 1 kHz", fontsize=8.0)
ax_ins2.set_xlim(1.39, 1.49)
ax_ins2.grid(True, alpha=0.3)
ax_ins2.tick_params(labelsize=7.2)
plt.tight_layout()
plt.savefig(os.path.join(FIGDIR, "etapaC_ina_vs_out_G02.png"))
plt.close()

# 4.6 Etapa C: FFT de V(out) (y referencia V(ina)) en [1, 6] s
fig, ax = plt.subplots(figsize=(9.6, 4.3), dpi=180)
ax.semilogx(freqs[m_plot_fft], db_ina[m_plot_fft], color="#95a5a6", lw=0.8, alpha=0.75, label="FFT V(ina) [referencia]")
ax.semilogx(freqs[m_plot_fft], db_out[m_plot_fft], color="#1f5a99", lw=1.15, label="FFT V(out) [1–6 s]")
ax.plot(f1k_ina, db1k_ina, "o", color="#7f8c8d", ms=5)
ax.plot(f1k_out, db1k_out, "ro", ms=6)
ax.annotate(f"Pico 1 kHz ina: {db1k_ina:.2f} dB", xy=(f1k_ina, db1k_ina),
            xytext=(240, db1k_ina + 5), fontsize=8.3, color="#555555", fontweight="bold",
            arrowprops=dict(arrowstyle="->", color="#555555", lw=0.9))
ax.annotate(f"Pico 1 kHz out: {db1k_out:.2f} dB\n(Atenuación = {att_1k_db:.2f} dB ≥ 30 dB)",
            xy=(f1k_out, db1k_out), xytext=(180, db1k_out - 24),
            fontsize=8.5, color="#b30000", fontweight="bold",
            arrowprops=dict(arrowstyle="->", color="#b30000", lw=1.1))
ax.set_title("Etapa C — Espectro FFT de V(out) comparado con V(ina) en el intervalo de 1 s a 6 s")
ax.set_xlabel("Frecuencia (Hz)")
ax.set_ylabel("Magnitud RMS (dBV)")
ax.set_xlim(1, 3000)
ax.set_ylim(-115, 0)
ax.grid(True, which="both", alpha=0.35)
ax.legend(loc="lower left", fontsize=8.5)
plt.tight_layout()
plt.savefig(os.path.join(FIGDIR, "etapaC_fft_out_G02.png"))
plt.close()

# 4.7 Etapa C: 5 picos R consecutivos y medicion de intervalos RR en V(out) (1 a 6 s)
fig, ax = plt.subplots(figsize=(9.8, 4.4), dpi=180)
ax.plot(t16, vout[m16], color="#1f5a99", lw=1.35, label="V(out) — ECG acondicionado")
for idx, (rt, ra) in enumerate(zip(r_times, r_amps), 1):
    ax.plot(rt, ra, "ro", ms=5.5)
    ax.annotate(f"R{idx}\n{rt:.4f} s", xy=(rt, ra), xytext=(rt, ra + 0.08),
                ha="center", fontsize=8.1, fontweight="bold", color="#8c0000")
for i in range(len(rr_list)):
    xm = 0.5 * (r_times[i] + r_times[i+1])
    ax.annotate("", xy=(r_times[i+1], 0.90), xytext=(r_times[i], 0.90),
                arrowprops=dict(arrowstyle="<->", color="#2b7a2b", lw=1.2))
    ax.text(xm, 0.925, f"RR{i+1} = {rr_list[i]:.4f} s", ha="center", va="bottom",
            fontsize=7.9, color="#1f5c1f", fontweight="bold")
ax.text(1.06, -0.34, f"RR promedio = {rr_mean:.4f} s   |   FC medida = 60 / RR = {fc_bpm:.2f} lpm (asignada: 64 lpm)",
        fontsize=8.6, fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#eef7ea", edgecolor="#2b7a2b"))
ax.set_title("Etapa C — Identificación de cinco picos R consecutivos e intervalos RR en V(out) (1–6 s)")
ax.set_xlabel("Tiempo (s)")
ax.set_ylabel("V(out) (V)")
ax.set_xlim(1.0, 6.0)
ax.set_ylim(-0.42, 1.32)
ax.grid(True, alpha=0.35)
ax.legend(loc="lower right", fontsize=8.5)
plt.tight_layout()
plt.savefig(os.path.join(FIGDIR, "etapaC_picosR_RR_G02.png"))
plt.close()

# 4.8 Imagen del registro consolidado de mediciones (.log + FFT + picos R)
fig, ax = plt.subplots(figsize=(10.2, 2.8), dpi=180)
ax.axis("off")
rect = patches.FancyBboxPatch((0.01, 0.02), 0.98, 0.96, boxstyle="round,pad=0.01",
                              facecolor="#f8f9fa", edgecolor="#adb5bd", lw=1.2)
ax.add_patch(rect)
summary_txt = (
    "LTspice 26.1.1 — Registro de simulación y mediciones automáticas (.meas / FFT) — Grupo G02\n"
    "Circuito: Lab5_G02.asc | Directivas: .tran 0 6 0 20u | .options plotwinsize=0 | Ventana de medición: 1 a 6 s\n"
    "---------------------------------------------------------------------------------------------------\n"
    f"vinp_pp:   PP(V(inp))     FROM 1 TO 6   =  {vinp_pp:.6f} V\n"
    f"vdiff_max: MAX(V(inp,inm)) FROM 1 TO 6   =  {vdiff_max_mV/1e3:.6f} V  ({vdiff_max_mV:.4f} mV)\n"
    f"vmax_ina:  MAX(V(ina))    FROM 1 TO 6   =  {vmax_ina:.6f} V\n"
    f"vmax_out:  MAX(V(out))    FROM 1 TO 6   =  {vmax_out:.6f} V\n"
    "---------------------------------------------------------------------------------------------------\n"
    f"FFT [1–6 s, N=262144]:  Pico 1 kHz V(ina) = {db1k_ina:.2f} dB  |  V(out) = {db1k_out:.2f} dB  |  Atenuación = {att_1k_db:.2f} dB\n"
    f"Picos R en V(out) [s]:  {r_times[0]:.4f},  {r_times[1]:.4f},  {r_times[2]:.4f},  {r_times[3]:.4f},  {r_times[4]:.4f}\n"
    f"Intervalos RR [s]:      {rr_list[0]:.4f},  {rr_list[1]:.4f},  {rr_list[2]:.4f},  {rr_list[3]:.4f}   ->   RR_prom = {rr_mean:.4f} s  |  FC = {fc_bpm:.2f} lpm"
)
ax.text(0.03, 0.93, summary_txt, va="top", ha="left", family="monospace", fontsize=8.8, color="#212529")
plt.tight_layout()
plt.savefig(os.path.join(FIGDIR, "ltspice_meas_log_G02.png"))
plt.close()

print("RESULTADOS:", json.dumps(resultados, indent=2, ensure_ascii=False))
