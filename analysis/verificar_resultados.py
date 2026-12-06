"""
Verificación independiente del Laboratorio N.º 5 (Grupo G02) — sin LTspice.

Lee el archivo binario de la simulación transitoria (simulacion/Lab5_G02.raw.xz),
recalcula todas las magnitudes del informe con el mismo algoritmo de
analysis/run_lab5_g02.py y las compara con data/resultados_G02.json.
Además evalúa los criterios de los puntos de control de la guía, los valores
teóricos del diseño y exporta las tablas del informe en data/*.csv.

Uso (cualquier sistema operativo):
    pip install -r analysis/requirements.txt
    python analysis/verificar_resultados.py              # verificación + tablas CSV
    python analysis/verificar_resultados.py --figuras    # además regenera las 8 figuras en docs/img/
"""
import csv
import warnings
import json
import lzma
import sys
from pathlib import Path

import numpy as np
from scipy.signal import find_peaks
from scipy.optimize import brentq

warnings.filterwarnings("ignore")
import logging
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
ROOT = Path(__file__).resolve().parents[1]
SIM, DATA, IMG = ROOT / "simulacion", ROOT / "data", ROOT / "docs" / "img"

# ---------------------------------------------------------------------------
# 1. Lectura del .raw binario de LTspice (comprimido en .xz)
# ---------------------------------------------------------------------------
def leer_raw(path):
    raw = lzma.open(path).read() if path.suffix == ".xz" else path.read_bytes()
    marker = "Binary:\n".encode("utf-16-le")
    pos = raw.find(marker)
    lines = raw[:pos].decode("utf-16-le").splitlines()
    nvars = int([l for l in lines if l.startswith("No. Variables:")][0].split(":")[1])
    npts = int([l for l in lines if l.startswith("No. Points:")][0].split(":")[1])
    i0 = lines.index("Variables:") + 1
    names = [lines[i0 + i].split()[1] for i in range(nvars)]
    dt = np.dtype([("time", "<f8")] + [(v, "<f4") for v in names[1:]])
    return np.frombuffer(raw[pos + len(marker):], dtype=dt, count=npts)

raw_path = SIM / "Lab5_G02.raw.xz"
if not raw_path.exists():
    raw_path = SIM / "Lab5_G02.raw"
arr = leer_raw(raw_path)
t = arr["time"]
vinp = arr["V(inp)"].astype(float)
vinm = arr["V(inm)"].astype(float)
vdiff = vinp - vinm
vina = arr["V(ina)"].astype(float)
vout = arr["V(out)"].astype(float)
print(f"[Datos  ] {raw_path.name}: {len(t)} puntos, {t[0]:.1f}–{t[-1]:.1f} s")

# ---------------------------------------------------------------------------
# 2. Mediciones en régimen permanente (1 a 6 s), igual que run_lab5_g02.py
# ---------------------------------------------------------------------------
m16 = t >= 1.0
t16 = t[m16]
vinp_pp = vinp[m16].max() - vinp[m16].min()
vdiff_max_mV = vdiff[m16].max() * 1e3
vmax_ina = vina[m16].max()
vmax_out = vout[m16].max()

pk, _ = find_peaks(vout[m16], height=0.6, distance=10000)
r_t = t16[pk[:5]]
r_v = vout[m16][pk[:5]]
rr = np.diff(r_t)
rr_mean = rr.mean()
fc_bpm = 60.0 / rr_mean

N = 262144
t_uni = np.linspace(1.0, 6.0, N, endpoint=False)
freqs = np.fft.rfftfreq(N, d=5.0 / N)

def fft_db(sig):
    mag = np.abs(np.fft.rfft(np.interp(t_uni, t, sig))) / N
    mag[1:-1] *= np.sqrt(2.0)
    return 20 * np.log10(np.maximum(mag, 1e-15))

db_ina, db_out = fft_db(vina), fft_db(vout)
m1k = (freqs >= 995) & (freqs <= 1005)
db1k_ina, db1k_out = db_ina[m1k].max(), db_out[m1k].max()
att = db1k_ina - db1k_out

# ---------------------------------------------------------------------------
# 3. Valores teóricos del diseño
# ---------------------------------------------------------------------------
R1i, Rg, R2i, R3i = 10e3, 200.0, 10e3, 100e3
A = 1 + 2 * R1i / Rg
beta = R3i / R2i
Gd = A * beta
R, C1, C2 = 9.1e3, 220e-9, 100e-9
a, b = R * R * C1 * C2, C2 * 2 * R
H = lambda f: 1 / (1 - a * (2 * np.pi * f) ** 2 + 1j * 2 * np.pi * f * b)
f0 = 1 / (2 * np.pi * np.sqrt(a))
Q = np.sqrt(a) / b
fc = brentq(lambda f: abs(H(f)) - 1 / np.sqrt(2), 1, 1e4)
H1k_dB = 20 * np.log10(abs(H(1000)))
f40 = brentq(lambda f: abs(H(f)) - 0.01, 1, 1e4)
tau_g = -np.gradient(np.unwrap(np.angle(H(np.array([9.99, 10.0, 10.01])))), 2 * np.pi * 0.01)[1]

print(f"[Teoría ] A = {A:.0f} | β = {beta:.0f} | Gd = {Gd:.0f} | Rg = 2·R1/(A−1) = {2*R1i/(A-1):.0f} Ω")
print(f"[Teoría ] Sallen-Key: f0 = {f0:.2f} Hz | Q = {Q:.4f} | fc = {fc:.2f} Hz | |H(1 kHz)| = {H1k_dB:.2f} dB")
print(f"[Teoría ] f(−40 dB) = {f40:.2f} Hz -> fs,min = {2*f40:.2f} Hz | retardo de grupo (10 Hz) = {tau_g*1e3:.2f} ms")

# ---------------------------------------------------------------------------
# 4. Puntos de control de la guía
# ---------------------------------------------------------------------------
def chk(nombre, val, lo, hi, fmt, unidad):
    ok = lo <= val <= hi
    rango = f"≥ {lo}" if hi == np.inf else f"{lo}–{hi}"
    print(f"[Control] {nombre:<34} = {val:{fmt}} {unidad:<4} -> {'CUMPLE' if ok else 'NO CUMPLE'} ({rango} {unidad})")
    return ok

ok = [
    chk("Etapa A · V(inp) pico a pico (≈ 2 V)", vinp_pp, 1.9, 2.1, ".4f", "V"),
    chk("Etapa A · pico R de V(inp)−V(inm)", vdiff_max_mV, 1.0, 1.2, ".4f", "mV"),
    chk("Etapa B · Vmax_ina", vmax_ina, 1.05, 1.15, ".4f", "V"),
    chk("Etapa C · Vmax_out", vmax_out, 0.90, 1.02, ".4f", "V"),
    chk("Etapa C · atenuación a 1 kHz", att, 30, np.inf, ".2f", "dB"),
]
print(f"[Control] {'Etapa C · FC medida':<34} = {fc_bpm:.2f} lpm  -> Δ = {abs(round(fc_bpm - 64, 2)):.2f} lpm frente a 64 lpm asignados")
print(f"[FFT    ] pico 1 kHz: V(ina) = {db1k_ina:.2f} dB | V(out) = {db1k_out:.2f} dB | atenuación = {att:.2f} dB "
      f"(Lab 4: 37.14 dB .tran / 37.13 dB .ac)")
print(f"[Picos R] " + ", ".join(f"{x:.4f}" for x in r_t) + " s")
print(f"[RR     ] " + ", ".join(f"{x:.4f}" for x in rr) + f" s -> RR prom = {rr_mean:.4f} s | FC = {fc_bpm:.2f} lpm")
print(f"[QRS    ] Vmax_out / (Gd·1 mV) = {vmax_out/(Gd*1e-3):.4f}")

# ---------------------------------------------------------------------------
# 5. Comparación con el registro del informe (resultados_G02.json)
# ---------------------------------------------------------------------------
ref = json.loads((DATA / "resultados_G02.json").read_text(encoding="utf-8"))
pares = [
    (vinp_pp, ref["etapa_A"]["Vinp_pp_V"]), (vdiff_max_mV, ref["etapa_A"]["Vdiff_picoR_mV"]),
    (vmax_ina, ref["etapa_B"]["Vmax_ina_V"]), (db1k_ina, ref["etapa_B"]["pico_1kHz_ina_dB"]),
    (vmax_out, ref["etapa_C"]["Vmax_out_V"]), (db1k_out, ref["etapa_C"]["pico_1kHz_out_dB"]),
    (att, ref["etapa_C"]["atenuacion_1kHz_dB"]), (rr_mean, ref["etapa_C"]["RR_promedio_s"]),
    (fc_bpm, ref["etapa_C"]["FC_medida_lpm"]),
]
dmax = max(abs(x - y) for x, y in pares)
print(f"[JSON   ] máxima diferencia frente a resultados_G02.json = {dmax:.2e} -> "
      f"{'IDÉNTICO' if dmax < 1e-9 else 'REVISAR'}")
print(f"[Resumen] {sum(ok)}/{len(ok)} puntos de control cumplidos")

# ---------------------------------------------------------------------------
# 6. Tablas del informe en CSV
# ---------------------------------------------------------------------------
def w(nombre, cab, filas):
    with open(DATA / nombre, "w", newline="", encoding="utf-8") as fp:
        cw = csv.writer(fp); cw.writerow(cab); cw.writerows(filas)

w("tabla1_electrodos.csv", ["magnitud", "valor", "unidad", "criterio_guia"], [
    ["V(inp) pico a pico", f"{vinp_pp:.4f}", "V", "≈ 2 V"],
    ["Pico R en V(inp) − V(inm)", f"{vdiff_max_mV:.4f}", "mV", "1.0 – 1.2 mV"]])
w("tabla2_contraste_wilaeba.csv", ["resistencia_figura2_guia", "resistencia_equivalente_wilaeba", "valor"], [
    ["R1", "R1 (dos resistencias de realimentación en U1/U2)", "10 kΩ"],
    ["Rg", "Rg (resistencia compartida entre entradas inversoras)", "200 Ω"],
    ["R2", "R2 (resistencias de entrada del sumador-restador)", "10 kΩ"],
    ["R3", "R3 (resistencias de realimentación / referencia a tierra)", "100 kΩ"]])
w("tabla3_ina.csv", ["magnitud", "valor", "unidad", "criterio_guia"], [
    ["Vmax_ina", f"{vmax_ina:.4f}", "V", "1.05 – 1.15 V"],
    ["Pico de 1 kHz en la FFT de V(ina)", f"{db1k_ina:.2f}", "dBV (RMS)", "pico aislado en 1 kHz"]])
w("tabla4_out.csv", ["magnitud", "valor", "unidad", "criterio_guia"], [
    ["Vmax_out", f"{vmax_out:.4f}", "V", "0.90 – 1.02 V"],
    ["Pico de 1 kHz en la FFT de V(out)", f"{db1k_out:.2f}", "dBV (RMS)", "≥ 30 dB bajo V(ina)"]])
w("tabla5_picos_R.csv", ["pico", "instante_s", "V_out_V", "RR_s"],
  [[i + 1, f"{r_t[i]:.6f}", f"{r_v[i]:.6f}", "" if i == 0 else f"{rr[i-1]:.6f}"] for i in range(5)])
w("tabla6_resumen.csv", ["magnitud", "valor", "referencia"], [
    ["RR promedio (s)", f"{rr_mean:.4f}", "—"],
    ["Frecuencia cardiaca medida (lpm)", f"{fc_bpm:.2f}", "Asignada: 64 lpm (Δ = 0.00 lpm)"],
    ["Atenuación del ruido de 1 kHz entre ina y out (dB)", f"{att:.2f}", "Lab 4 a 1000 Hz: −37.14 dB (.tran) / −37.13 dB (.ac)"],
    ["Cociente Vmax_out / (Gd · 1 mV)", f"{vmax_out/(Gd*1e-3):.4f}", "—"]])
print("[Salida ] Tablas CSV escritas en data/")

# ---------------------------------------------------------------------------
# 7. (Opcional) Regenerar las figuras del informe
# ---------------------------------------------------------------------------
if "--figuras" in sys.argv:
    import matplotlib
    matplotlib.use("Agg")
    src = (ROOT / "analysis" / "run_lab5_g02.py").read_text(encoding="utf-8")
    plot_code = src[src.index("# 4. Generacion de Figuras"):]
    plot_code = plot_code[plot_code.index("\n") + 1:plot_code.rindex('print("RESULTADOS:')]
    tmp = ROOT / "docs" / "img" / "_regeneradas"
    tmp.mkdir(parents=True, exist_ok=True)
    m13 = (t >= 1.0) & (t <= 3.0)
    p_diff, _ = find_peaks(vdiff[m13] * 1e3, height=0.8, distance=10000)
    ns = dict(np=np, plt=__import__("matplotlib.pyplot", fromlist=["pyplot"]),
              patches=__import__("matplotlib.patches", fromlist=["patches"]), find_peaks=find_peaks,
              os=__import__("os"), json=json, FIGDIR=str(tmp), t=t, vinp=vinp, vinm=vinm, vdiff=vdiff,
              vina=vina, vout=vout, m16=m16, t16=t16, m13=m13, p_diff=p_diff, vinp_pp=vinp_pp,
              vdiff_max_mV=vdiff_max_mV, vmax_ina=vmax_ina, vmax_out=vmax_out, r_times=list(r_t),
              r_amps=list(r_v), rr_list=list(rr), rr_mean=rr_mean, fc_bpm=fc_bpm, freqs=freqs,
              db_ina=db_ina, db_out=db_out, f1k_ina=1000.0, db1k_ina=db1k_ina, f1k_out=1000.0,
              db1k_out=db1k_out, att_1k_db=att, resultados=ref)
    exec(compile(plot_code, "run_lab5_g02.py (sección 4)", "exec"), ns)
    print(f"[Figuras] 8 figuras regeneradas en {tmp.relative_to(ROOT)}/")
