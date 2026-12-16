"""Hikâye modu (2026-12-16, kanal canlandırma testi: 14 gün, günde 1 video).
Bir video = bir merak sorusu + 5-6 sahne + anlatıcı sesi (Kokoro, Apache-2.0, ücretsiz). İçerik: stories.py (elle yazıldı, gerçek bilgiler).
Motor (balls.py / orbit.py) çizim ve ses yardımcılarını verir; bu dosya iki kanalda aynıdır, görünüm/ses farkı stories.py STYLE'da.
    python run.py --story <id> --no-upload        # tek hikâye
    python run.py --story <id> --no-upload --fake-voice   # ses modeli olmadan hızlı görüntü denemesi
"""
import math, os, random, subprocess, sys, wave
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import stories
E = stories.ENGINE
HERE = Path(__file__).resolve().parent
W, H, FPS, SR, S = E.W, E.H, E.FPS, E.SR, E.S
ST = stories.STYLE
PAD, TAIL = 0.28, 0.9       # sahneler arası nefes, sonda yorum çağrısı
P = {}


def configure(plan):
    global P
    P = plan


def by_id(i): return next(s for s in stories.STORIES if s['id'] == i)


def next_story(hist):
    used = {v.get('situation') for v in hist['videos']}
    return next((s for s in stories.STORIES if f"story:{s['id']}" not in used), None)


# ---------------------------------------------------------------- anlatıcı
_pipe = None


def speak(text, fake=False):
    """→ 44.1 kHz mono float dizi, baş/son sessizliği kırpılmış."""
    global _pipe
    if fake: return np.zeros(int(SR * (0.35 + len(text) * 0.058)))
    if _pipe is None:
        from kokoro import KPipeline
        _pipe = KPipeline(lang_code='b' if ST['voice'][0] == 'b' else 'a')
    x = np.concatenate([np.asarray(a, dtype=np.float64) for _, _, a in _pipe(text, voice=ST['voice'], speed=ST.get('speed', 1.08))])
    x = np.interp(np.arange(0, len(x), 24000 / SR), np.arange(len(x)), x)
    nz = np.nonzero(np.abs(x) > 0.015)[0]
    if not len(nz): raise RuntimeError('anlatıcı sesi boş: ' + text)
    x = x[max(0, nz[0] - 300):nz[-1] + 1500]
    return x / np.abs(x).max() * 0.9


def make_plan(story, seed, fake=False):
    clips = [speak(b['say'], fake) for b in story['beats']]
    t0, beats = 0.0, []
    for b, x in zip(story['beats'], clips):
        d = len(x) / SR + PAD
        hop = SR // FPS; m = len(x) // hop
        lv = np.sqrt((x[:m * hop].reshape(m, hop) ** 2).mean(axis=1)) if m else np.zeros(1)
        beats.append(dict(b, t0=t0, dur=d, lv=(lv / (lv.max() + 1e-9)).round(2).tolist())); t0 += d
    beats[-1]['dur'] += TAIL
    return dict(id=story['id'], q=story['q'], beats=beats, seed=seed, total=t0 + TAIL), clips


# ---------------------------------------------------------------- çizim
@lru_cache(64)
def emoji(ch, size):
    f = ImageFont.truetype(str(HERE / 'fonts' / 'NotoColorEmoji.ttf'), 109)
    im = Image.new('RGBA', (200, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((100, 80), ch, font=f, embedded_color=True, anchor='mm')
    bb = im.getbbox()
    if not bb: raise ValueError(f'emoji çizilemedi: {ch!r}')
    im = im.crop(bb); s = size / max(im.size)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)


def act_pose(act, t, dur, n=1):
    """→ dx, dy, ölçek, dönme (sahne içi hareket)."""
    u = E.clamp(t / max(0.1, dur))
    if act == 'jump': return 0, -150 * abs(math.sin(t * 4.2)), 1, 0
    if act == 'shake': return 14 * math.sin(t * 42), 0, 1, 0
    if act == 'fall': return 60 * math.sin(t * 3), E.lerp(-620, 60, u ** 0.8), 1, 25 * math.sin(t * 5)
    if act == 'rise': return 0, E.lerp(120, -260, E.sm(u)), 1, 0
    if act == 'grow': return 0, 0, E.lerp(0.45, 1.12, E.back(E.clamp(u * 1.3))), 0
    if act == 'shrink': return 0, 0, E.lerp(1.0, 0.4, E.sm(u * 1.2)), 0
    if act == 'run': return (190 if n == 1 else 60) * math.sin(t * 3.2), -60 * abs(math.sin(t * 9)), 1, 12 * math.cos(t * 3.2)
    if act == 'leave': return E.lerp(0, 1000, E.sm(E.seg(u, 0.45, 1.0))), 0, 1, 0
    if act == 'tilt': return 0, 0, 1, E.lerp(0, 98, E.sm(u * 1.6))
    if act == 'spin': return 0, 0, 1, (t * 70) % 360
    return 0, -14 * abs(math.sin(t * 3)), 1, 0


SPOTS = {1: [(540, 1060, 470)], 2: [(285, 1090, 370), (795, 1090, 370)], 3: [(215, 1110, 290), (540, 1010, 290), (865, 1110, 290)]}


def draw_ball(img, code, x, y, d, mood, T, squash, look, rot):
    if abs(rot) < 1:
        E.ball(img, code, x, y, d, mood, T, squash, look=look); return
    side = d * 2.4
    lay = Image.new('RGBA', (E.L(side), E.L(side)), (0, 0, 0, 0))
    E.ball(lay, code, side / 2, side / 2, d, mood, T, squash, look=look)
    lay = lay.rotate(-rot, Image.BILINEAR)
    paste(img, lay, x, y)


def paste(img, spr, cx, cy):
    img.paste(spr, (int(E.L(cx) - spr.width / 2), int(E.L(cy) - spr.height / 2)), spr)


def chunks(text, n=4):
    """Altyazı: en fazla n kelimelik parçalar; noktalama parçayı bitirir."""
    out, cur = [], []
    for w in text.split():
        cur.append(w)
        if len(cur) >= n or (w[-1] in '.,?!:;' and len(cur) > 1): out.append(' '.join(cur)); cur = []
    if cur:
        if out and len(cur) == 1 and out[-1][-1] not in '.?!,': out[-1] += ' ' + cur[0]
        else: out.append(' '.join(cur))
    return out


def question(img, txt, T):
    """Üstte sabit duran merak sorusu."""
    sz = 88
    while sz > 56 and len(E.wrap(txt, E.font(E.L(sz)), E.L(960))) > 2: sz -= 4
    f = E.font(E.L(sz)); n = len(E.wrap(txt, f, E.L(960)))
    mw = next(m for m in range(400, 961, 20) if len(E.wrap(txt, f, E.L(m))) <= n)      # satırlar dengeli (tek kelime altta kalmasın)
    lines = E.wrap(txt, f, E.L(mw)); h = len(lines) * (sz + 14) + 60
    img.alpha_composite(Image.new('RGBA', (E.L(W), E.L(90 + h)), ST['band']), (0, 0))
    k = 1.0 if T > 0.3 else 0.75 + 0.25 * E.back(T / 0.3)
    for i, ln in enumerate(lines):
        E.put_text(img, ln, W / 2, 110 + sz / 2 + i * (sz + 14), sz, ST['accent'] if i == len(lines) - 1 else (255, 255, 255), scale=k)


def render_frame(i):
    T = i / FPS; bs = P['beats']
    k = max(j for j, b in enumerate(bs) if b['t0'] <= T + 1e-6); b = bs[k]; lt = T - b['t0']
    prev = bs[k - 1] if k else None
    img = E.scene_bg(b['bg']).copy(); E.effects(img, b['bg'], T)
    who = b.get('who', []); spots = SPOTS.get(len(who), [])
    lv = b['lv'][min(len(b['lv']) - 1, int(lt * FPS))]
    was = {w[0] for w in prev['who']} if prev else set()
    if b.get('prop') and b.get('back'): prop(img, b, lt)
    for j, w in enumerate(who):
        code, mood = w[0], w[1]; act = w[3] if len(w) > 3 else ''
        x, y, d = spots[j]; dx, dy, sc, rot = act_pose(act, lt, b['dur'], len(who))
        ent = 1.0 if code in was or act in ('fall', 'grow') else E.back(E.clamp(lt / 0.4))   # yeni gelen zıplayarak girer
        if k == 0: ent = max(ent, 0.7)                                             # ilk kare boş olmasın
        sq = 0.05 * lv * (1 if len(who) == 1 else 0.6)
        draw_ball(img, code, x + dx, y + dy, max(20, d * sc * ent), mood, T, sq,
                  (0.0, 0.0) if len(who) == 1 else (0.5 if x < 540 else -0.5 if x > 540 else 0.0, 0.0), rot)
    if b.get('prop') and not b.get('back'): prop(img, b, lt)
    for j, w in enumerate(who):
        if len(w) > 2 and w[2]:
            bk = E.seg(lt, 0.35, 0.6)
            bx = 540 if len(who) == 1 else (410 if spots[j][0] < 540 else 670 if spots[j][0] > 540 else 540)
            E.bubble(img, w[2], bx, spots[j][1] - spots[j][2] * 0.62, -1 if bx > 540 else 1, bk)
    question(img, P['q'], T)
    if b.get('big'):
        bk = E.back(E.seg(lt, 0.15, 0.45))
        if bk > 0.01:
            n = len(b['big']); E.put_text(img, b['big'], W / 2, 470, 190 if n <= 6 else 150 if n <= 10 else 108, ST['big'], scale=bk, rot=-3)
    cs = chunks(b['say']); tot = sum(len(c) + 3 for c in cs); sp = b['dur'] - PAD - (TAIL if k == len(bs) - 1 else 0); a = 0.0
    for c in cs:
        z = a + sp * (len(c) + 3) / tot
        if a <= lt < z or (c is cs[-1] and lt >= z):
            sz = 92
            while sz > 50 and E.font(E.L(sz)).getlength(c.upper()) > E.L(960): sz -= 4
            E.put_text(img, c.upper(), W / 2, 1480, sz, (255, 255, 255), scale=0.85 + 0.15 * E.back(E.clamp((lt - a) / 0.15)))
            break
        a = z
    if k == len(bs) - 1:
        E.put_text(img, b.get('cta', 'COMMENT BELOW!'), W / 2, 1640, 78, ST['accent'], scale=E.back(E.seg(lt, 0.3, 0.6)) * (1 + 0.03 * math.sin(lt * 7)), rot=-2)
    return img.convert('RGB').reduce(S)


def prop(img, b, lt):
    n = len(b.get('who', [])); e = b['prop']; es = e if isinstance(e, (list, tuple)) else [e]
    for j, ch in enumerate(es):
        kk = E.back(E.seg(lt, 0.2 + j * 0.15, 0.5 + j * 0.15))
        if kk <= 0.02: continue
        if n == 0: x, y, s = 540 + (j - (len(es) - 1) / 2) * 340, 1040, 430 if len(es) == 1 else 300
        elif n == 1: x, y, s = (880 if j == 0 else 200), 1260, 230
        else: x, y, s = 540 + (j - (len(es) - 1) / 2) * 230, 1290, 200
        y += 14 * math.sin(lt * 4 + j)
        paste(img, emoji(ch, max(8, E.L(s * kk))), x, y)


@lru_cache(1)
def _first(seed): return render_frame(0)


def _frame(i):
    f = render_frame(i); T = i / FPS
    if T > P['total'] - 0.3: f = Image.blend(f, _first(P['seed']), E.seg(T, P['total'] - 0.3, P['total']))   # döngü
    return f.tobytes()


# ---------------------------------------------------------------- ses + video
def build_audio(path, clips):
    tot = P['total']; n = int(SR * tot); mus = np.resize(E.music(tot, P['seed']), n)
    mix, vo = np.zeros(n), np.zeros(n)

    def place(arr, t0, x, g=1.0):
        i0 = int(t0 * SR); m = max(0, min(len(x), n - i0)); arr[i0:i0 + m] += g * x[:m]
    for j, (b, x) in enumerate(zip(P['beats'], clips)):
        place(vo, b['t0'], x)
        place(mix, b['t0'], E.sfx('whoosh_s' if j else 'pop'), 0.7)
        if b.get('big'): place(mix, b['t0'] + 0.15, E.sfx('ding'), 0.5)
        if b.get('prop'): place(mix, b['t0'] + 0.22, E.sfx('pop'), 0.6)
        if b.get('sfx'): place(mix, b['t0'] + 0.35, E.sfx(b['sfx']), 0.6)
        if any(len(w) > 3 and w[3] in ('jump', 'fall') for w in b.get('who', [])): place(mix, b['t0'] + 0.4, E.sfx('boing'), 0.5)
    env = np.convolve(np.abs(vo), np.ones(int(SR * 0.25)) / int(SR * 0.25), mode='same')
    duck = 1 - 0.65 * np.clip(env / (env.max() + 1e-9) * 4, 0, 1)
    mix = (mus * 0.8 + mix * 0.8) * duck + vo
    mix *= np.clip((tot - np.arange(n) / SR) / 0.25, 0, 1); mix = mix / np.abs(mix).max() * 0.93
    pcm = (np.repeat(mix[:, None], 2, axis=1) * 32767).astype(np.int16)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def render(story, seed, out_dir, fake=False):
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    plan, clips = make_plan(story, seed, fake); configure(plan)
    wav, mp4 = out / 'audio.wav', out / 'video.mp4'; build_audio(wav, clips)
    nf = int(plan['total'] * FPS); print(f"hikâye {story['id']}: {plan['total']:.1f} sn", flush=True)
    p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-i', str(wav), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(mp4)], stdin=subprocess.PIPE)
    with Pool(os.cpu_count(), initializer=configure, initargs=(plan,)) as pool:
        for buf in pool.imap(_frame, range(nf), chunksize=6): p.stdin.write(buf)
    p.stdin.close()
    if p.wait(): raise RuntimeError('ffmpeg hata')
    wav.unlink(); return str(mp4)


def countries(story):
    out = []
    for b in story['beats']:
        for w in b.get('who', []):
            if w[0] not in out: out.append(w[0])
    return out


if __name__ == '__main__':      # hızlı kontrol sayfası: her hikâyenin her sahnesinden 1 kare
    out = Path(sys.argv[1]); ids = sys.argv[2].split(',') if len(sys.argv) > 2 else [s['id'] for s in stories.STORIES]; rows = []
    for i in ids:
        s = by_id(i); plan, _ = make_plan(s, 7, fake=True); configure(plan)
        rows.append([render_frame(int((b['t0'] + b['dur'] * 0.62) * FPS)).resize((216, 384)) for b in plan['beats']])
        print(i, f"{plan['total']:.1f}s", flush=True)
    sheet = Image.new('RGB', (216 * max(map(len, rows)), 384 * len(rows)))
    for y, r in enumerate(rows):
        for x, im in enumerate(r): sheet.paste(im, (x * 216, y * 384))
    sheet.save(out)
