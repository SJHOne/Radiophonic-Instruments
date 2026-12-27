"""Makes the MP3s in sounds/ from what the instruments themselves have played. First build and run tone.cpp, palace.cpp, shade.cpp, reed.cpp, knock.cpp and clouds.cpp, giving build/tone.f32, build/palace.f32, build/shade.f32, build/reed.f32, build/knock.f32 and build/clouds.f32."""
import numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import resample_poly
here = Path(__file__).parent.parent; up = here.parent; R = 48000
def wav(p, a=0, b=None):
    x, r = sf.read(up / p, always_2d=True); x = x[int(a * r):None if b is None else int(b * r)]
    return x if r == R else resample_poly(x, R // 300, r // 300, axis=0)
raw = lambda p, n: np.fromfile(here / 'build' / p, '<f4').reshape(-1, n).astype(float)
def finish(name, x, fade=.6):
    loud = np.abs(x).max(1); x = x[max(0, np.argmax(loud > 2e-3) - 480):len(x) - np.argmax(loud[::-1] > 1.5e-3)]
    a, b = int(.004 * R), int(min(fade * R, len(x) / 2)); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b))[:, None] ** 2
    n = R // 10; e = np.array([(x[i:i + n] ** 2).mean() for i in range(0, len(x) - n, n)]); e = e[e > e.max() / 100]      # loudness of the parts that sound
    x = x * min(10 ** (-17 / 20) / np.sqrt(e.mean()), .85 / np.abs(x).max())
    sf.write(here / 'sounds' / f'{name}.mp3', x, R, format='MP3', subtype='MPEG_LAYER_III', compression_level=.35)
    y, _ = sf.read(here / 'sounds' / f'{name}.mp3', always_2d=True); f = (here / 'sounds' / f'{name}.mp3').stat().st_size
    print(f'{name:13}{len(y) / R:5.1f} s  peak {np.abs(y).max():.2f}  rms {20 * np.log10(np.sqrt((y ** 2).mean())):.0f} dB  {f // 1024} KB  {y.shape[1]} ch')
gap = np.zeros((int(.25 * R), 1))
finish('studio', wav('RadiophonicStudio/demo/starter pieces/2 eight-track piece.wav', 1.9))
for tune, end in (('jingle', .6), ('tide', 3)): finish('studio-' + tune, wav(f'RadiophonicStudio/build/web_tunes/{tune}.wav'), end)      # the Studio's web_tunes program makes these
finish('studio-doctor', wav('Full Theme/Second piece/The Doctor Is Out.wav'), 3)
finish('oramics', wav('Oramics Machine/demo/2 four lines, as if built up on tape.wav'))
finish('sting', np.concatenate([wav('Sting Machine/build/checks/E9 noise and buzz.wav', 0, 5), gap, wav('Sting Machine/build/checks/E8 low buzz.wav')]))
finish('piano', wav('TARDIS Piano/build/checks/groans.wav'))
finish('plucked', wav('Plucked Sound/build/checks/10.wav'))
finish('1022', raw('tone.f32', 1), .05)
finish('palace', raw('palace.f32', 2), 1.5)
finish('lampshade', raw('shade.f32', 2), 2.5)
finish('knock', raw('knock.f32', 2), 1)
finish('clouds', raw('clouds.f32', 2), 1)
finish('reed', raw('reed.f32', 2), 2.5)
spangles = lambda name, a, b: wav(f'The Spangulator/build/checks/after/Plugin {name}.wav', a, b)
finish('spangulator', np.concatenate([spangles('1 One cluster, as measured', 0, 2.6), spangles('4 Up, down, there and back, scattered', 0, 9.6), spangles('5 Four ladders in tune', 0, 10.5)]), 1)
