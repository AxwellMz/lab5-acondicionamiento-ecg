"""Reproduce el modelo ideal del informe. No ejecuta LTspice.
Ejecutar desde cualquier directorio: python analysis/analisis_ecg.py
"""
from pathlib import Path
import csv
import numpy as np
from scipy import signal, optimize

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
R1 = R2 = 9100.0
C1, C2 = 220e-9, 100e-9
GD, A, F = 1010.0, 0.0001, 1000.0  # A: supuesto ilustrativo
DT = 20e-6

def write_csv(path, header, rows):
    with path.open('w', newline='', encoding='utf-8') as fp:
        w = csv.writer(fp); w.writerow(header); w.writerows(rows)

def main():
    t0, x0 = np.loadtxt(DATA / 'ECG_G02.txt').T
    t = np.arange(0, 6, DT)
    x = np.interp(t, t0, x0)
    a, b = R1*R2*C1*C2, C2*(R1+R2)
    sys = signal.TransferFunction([1], [a,b,1])
    H = lambda f: 1/(1 + 1j*2*np.pi*f*b - a*(2*np.pi*f)**2)
    f0 = 1/(2*np.pi*np.sqrt(a)); q = np.sqrt(a)/b
    fc = optimize.brentq(lambda f: abs(H(f))-1/np.sqrt(2), 1, 10000)
    f40 = optimize.brentq(lambda f: abs(H(f))-.01, 1, 10000)
    ina0 = GD*x
    ina = GD*(x + A*np.sin(2*np.pi*F*t))
    _, out0, _ = signal.lsim(sys, ina0, t)
    _, out, _ = signal.lsim(sys, ina, t)
    idx0 = signal.find_peaks(x0, height=.0005, distance=int(.5/np.median(np.diff(t0))))[0]
    idx = signal.find_peaks(out, height=.5, distance=int(.5/DT))[0]
    peaks = t[idx]; rr = np.diff(peaks[:5]); fc_ecg = 60/rr.mean()
    gain_db = 20*np.log10(abs(H(F)))
    db_in = 20*np.log10(GD*A); db_out = db_in+gain_db
    np.savetxt(DATA/'G02_ina_out_recalculado.csv', np.column_stack([t,x,ina0,out0,ina,out]), delimiter=',', fmt='%.8g', header='tiempo_s,ECG_V,ina_sin_ruido_V,out_sin_ruido_V,ina_ruido_0p1mV_V,out_ruido_0p1mV_V', comments='')
    write_csv(DATA/'intervalos_RR_recalculados.csv', ['pico','tiempo_s','RR_s'], [(i+1, f'{p:.5f}', '' if i==0 else f'{p-peaks[i-1]:.5f}') for i,p in enumerate(peaks)])
    results = [('muestras_entrada',len(t0),'muestras'),('picos_R_entrada',len(idx0),'picos'),('ECG_max',max(x0)*1000,'mV'),('ganancia_diferencial',GD,'V/V'),('Rg',200,'ohm'),('f0',f0,'Hz'),('Q',q,'1'),('fc',fc,'Hz'),('ganancia_1kHz',gain_db,'dB'),('atenuacion_1kHz',-gain_db,'dB'),('ina_max',max(ina),'V'),('out_max',max(out),'V'),('ina_max_sin_ruido',max(ina0),'V'),('out_max_sin_ruido',max(out0),'V'),('tono_ina',db_in,'dBV pico'),('tono_out',db_out,'dBV pico'),('RR_promedio',rr.mean(),'s'),('FC',fc_ecg,'lpm'),('cociente_out',max(out)/(GD*.001),'1'),('f40',f40,'Hz'),('fs_min_umbral',2*f40,'Hz')]
    write_csv(DATA/'resultados_recalculados.csv',['magnitud','valor','unidad'],results)
    for name,val,unit in results: print(f'{name:25} {val:.8g} {unit}')

if __name__ == '__main__': main()
