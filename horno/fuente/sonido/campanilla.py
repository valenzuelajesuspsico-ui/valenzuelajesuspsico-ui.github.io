# Campanilla de los avisos: tres toques de una campana de mano real (VCSL, Versilian Studios, dominio público CC0).
import numpy as np, soundfile as sf, subprocess
from scipy import signal
x, r = sf.read('HB_3.wav'); x = x.mean(1) if x.ndim > 1 else x
i = np.argmax(np.abs(x) > .05 * np.abs(x).max()); x = x[max(0, i - 220):]
x = signal.sosfiltfilt(signal.butter(4, 600, 'hp', fs=r, output='sos'), x)      # sin ruido grave
k = 2 ** (3 / 12); n = int(len(x) / k); x = np.interp(np.arange(n) * k, np.arange(len(x)), x)   # tres semitonos arriba
x /= np.abs(x).max(); x = np.tanh(1.8 * x) / np.tanh(1.8)                         # más cuerpo sin pasarse
x *= np.minimum(1, (len(x) - np.arange(len(x))) / (r * .25))                     # apagado suave al final
T, sal = [0, 1.15, 2.3], np.zeros(int(r * 4.7))
for t, v in zip(T, (1, .92, 1)): j = int(t * r); m = min(len(x), len(sal) - j); sal[j:j + m] += v * x[:m]
sal *= np.minimum(1, (len(sal) - np.arange(len(sal))) / (r * .3)); sal *= .94 / np.abs(sal).max()
sf.write('/tmp/campanilla.wav', sal, r)
subprocess.run('ffmpeg -y -loglevel error -i /tmp/campanilla.wav -ac 1 -codec:a libmp3lame -b:a 80k campanilla.mp3', shell=True, check=True)
f = np.abs(np.fft.rfft(x[int(.02 * r):int(.6 * r)] * np.hanning(int(.6 * r) - int(.02 * r)))); fr = np.fft.rfftfreq(int(.6 * r) - int(.02 * r), 1 / r); p = []
for _ in range(5): q = np.argmax(f); p.append((round(fr[q]), round(20 * np.log10(f[q] / max(f.max(), 1e-9)), 1))); f[max(0, q - 80):q + 80] *= 1e-6
w = int(.05 * r); e = np.array([np.sqrt((sal[a:a + w] ** 2).mean()) for a in range(0, len(sal) - w, w)])
print('parciales', [a for a, _ in p], 'dur', round(len(sal) / r, 2)); print('nivel dB cada 0.25 s', np.round(20 * np.log10(e[::5] + 1e-6)).astype(int).tolist())
