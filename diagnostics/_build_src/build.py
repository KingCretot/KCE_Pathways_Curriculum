"""Build a KCE diagnostic page with read-aloud audio (Kokoro, voice af_heart, recorded once).
Usage: python3 build.py g23|g56 OUTDIR [--no-audio]"""
import sys, os, re, json, hashlib, importlib, subprocess
which, out = sys.argv[1], sys.argv[2]; NOAUDIO = '--no-audio' in sys.argv
M = importlib.import_module('items_' + which)
FILE = {'g23': 'grade2-3-reading-math-diagnostic.html', 'g56': 'grade5-6-academic-diagnostic.html'}[which]
ADIR = f'audio/{which}'
SPEED = {'g23': 0.88, 'g56': 0.95}[which]
os.makedirs(os.path.join(out, ADIR), exist_ok=True)

DEN = {2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 12: 'twelfth', 15: 'fifteenth', 18: 'eighteenth', 20: 'twentieth', 32: 'thirty-second'}
NUM = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve']
def frac(m): return frac2(int(m.group(1)), int(m.group(2)))
def frac2(n, d):
    w = DEN.get(d, f'{d}th'); w = 'halves' if (d == 2 and n != 1) else (w + 's' if n != 1 else w)
    return f'{NUM[n] if n < 13 else n} {w}'
def speak(t):
    t = re.sub(r'<br\s*/?>', '. ', t); t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]', '', t)
    t = re.sub(r'(\d+) (\d+)/(\d+)', lambda m: m.group(1) + ' and ' + frac2(int(m.group(2)), int(m.group(3))), t)
    t = re.sub(r'\b(\d+)/(\d+)\b', frac, t)
    t = (t.replace('×', ' times ').replace('÷', ' divided by ').replace('−', ' minus ').replace('+', ' plus ').replace('=', ' equals ')
          .replace('___', ' blank ').replace('¢', ' cents').replace('%', ' percent').replace('“', '').replace('”', '').replace('…', ', '))
    t = re.sub(r'\s+', ' ', t).strip()
    return t

clips = {}
def clip(text):
    text = speak(text) if not text.startswith('@') else text[1:]
    h = hashlib.sha1((which + '|' + text).encode()).hexdigest()[:12]
    clips[h] = text; return f'{ADIR}/{h}.mp3'

def _num(o):
    try: return float(re.sub(r'[^0-9.]', '', o) or 'x')
    except ValueError: return None
def balance(lst):
    """Move some answers off B to D (swap choices B and D) so no position dominates. Sorted number lists keep their order."""
    n = sum(1 for x in lst if 'a' in x); target = n // 4
    cnt = lambda k: sum(1 for x in lst if x.get('a') == k)
    for x in lst:
        if cnt(1) <= target + 1 or cnt(3) >= target: break
        if x.get('a') != 1 or x.get('keep'): continue
        v = [_num(o) for o in x['opts']]
        if all(y is not None for y in v) and v == sorted(v): continue
        x['opts'] = [x['opts'][0], x['opts'][3], x['opts'][2], x['opts'][1]]
        if x.get('osay'): x['osay'] = [x['osay'][0], x['osay'][3], x['osay'][2], x['osay'][1]]
        x['a'] = 3
    return lst
SRC = balance([dict(x) for x in M.ITEMS])
items = []
for i, it in enumerate(SRC):
    d = dict(it); d.setdefault('type', 'mc'); d.setdefault('readOpts', True)
    d['qa'] = clip('@' + speak(it.get('say') or it['q']))
    if d['type'] == 'mc':
        d['oa'] = [clip('@' + speak(s)) for s in (it.get('osay') or it['opts'])] if d['readOpts'] else []
    items.append(d)
passages = {}
for k, p in M.PASSAGES.items():
    passages[k] = dict(p); passages[k]['pa'] = clip('@' + speak(p['title'] + '. ' + p['text']))
welcome_a = clip('@' + M.WELCOME_SAY)
noopt = clip('@Read the answer choices yourself.')

DATA = {'title': M.TITLE, 'subject': M.SUBJECT, 'formspree': M.FORM, 'welcome': M.WELCOME, 'welcomeAudio': welcome_a, 'noOptAudio': noopt,
        'passageWord': 'story' if which == 'g23' else 'passage', 'passages': passages, 'items': items}

# ---- audio
if not NOAUDIO:
    todo = {h: t for h, t in clips.items() if not os.path.exists(os.path.join(out, ADIR, h + '.mp3'))}
    if todo:
        from kokoro_onnx import Kokoro
        import soundfile as sf, numpy as np
        K = Kokoro('/home/claude/voice/kokoro-v1.0.onnx', '/home/claude/voice/voices-v1.0.bin')
        for n, (h, t) in enumerate(todo.items()):
            a, sr = K.create(t, voice='af_heart', speed=SPEED, lang='en-us')
            lead = 0.3 if len(t.split()) <= 3 else 0.08
            a = np.concatenate([np.zeros(int(sr * lead)), a, np.zeros(int(sr * 0.12))])
            wav = f'/tmp/_k_{h}.wav'; sf.write(wav, a, sr)
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wav, '-ac', '1', '-codec:a', 'libmp3lame', '-b:a', '56k', os.path.join(out, ADIR, h + '.mp3')], check=True)
            os.remove(wav)
            if n % 25 == 0: print('audio', n, '/', len(todo), flush=True)
    # remove clips no longer used
    for f in os.listdir(os.path.join(out, ADIR)):
        if f.endswith('.mp3') and f[:-4] not in clips: os.remove(os.path.join(out, ADIR, f))
json.dump(clips, open(os.path.join(out, ADIR, 'scripts.json'), 'w'), ensure_ascii=False, indent=1)

tpl = open(os.path.join(os.path.dirname(__file__), 'engine.html')).read()
html = tpl.replace('%%TITLE%%', M.TITLE).replace('%%DATA%%', json.dumps(DATA, ensure_ascii=False).replace('</', '<\\/'))
open(os.path.join(out, FILE), 'w').write(html)
print('built', FILE, len(items), 'items', len(clips), 'clips')
