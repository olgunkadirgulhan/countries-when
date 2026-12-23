"""Countryballs as real 3D balls (Fennec Studio engine). Every ball keeps its own recorded accent; a globe presents the show."""
import random, re, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
PLACE = dict(snow='kar', sun='plaj', rain='sehir', night='gece', stadium='stadyum', city='meydan', kitchen='mutfak', living='salon', party='salonp', park='park', office='studyo', airport='metro', market='dukkan')


def face(im):
    s = min(im.size); w, h = im.size; k = max(s, int(h * 1.0)); return im.crop(((w - k) // 2, 0, (w - k) // 2 + k, h)).resize((720, 720), Image.LANCZOS)


def render(plan, out, balls, n=0):
    if not core.on(n) or plan.get('kurgu') == 'story': return None
    try:
        sit = balls.SITUATIONS[plan['situation']]; rnd = random.Random(plan['seed']); cs = plan['countries']; pl = PLACE.get(plan['scene'], 'park')
        ep = core.Ep(Path(out) / 'ep', 'en', 'dans'); key = {c: ep.ball(f'x{i + 1}', balls.NAMES[c].title(), face(balls.flag_img(c)), 'Puck') for i, c in enumerate(cs)}
        g = ep.ball('x9', 'Globe', Image.open(HERE / 'globe.png').convert('RGB'), 'Achird'); T = sit['title']; top = ep.pic(core.banner(T, '#ffd23d', '#17102e'))
        say = T.lower().replace('°c', ' degrees').replace(' i ', ' I '); say = say[0].upper() + say[1:]
        ep.say(pl, g, key[cs[0]], say + '!', [top], 1)
        for i, c in enumerate(cs):
            wav = ROOT / 'voices' / 'cw' / c / f"{plan['situation']}.wav"
            ep.say(pl, key[c], key[cs[i - 1]] if i else key[cs[1]], sit['lines'][c][0], [top], 1, balls.NAMES[c], wav if wav.exists() else None)
        w = plan.get('winner'); ask = f'My winner is {balls.NAMES[cs[w]].title()}. Do you agree?' if w is not None else rnd.choice(['Which one are you? Tell me!', 'What would your country say?', 'Who won this one? Tell me!'])
        ep.say(pl, g, key[cs[w if w is not None else -1]], ask.replace('Usa', 'the USA').replace('Uk.', 'the UK.'), [top], 1)
        return core.make(ep, Path(out) / 'video.mp4')
    except Exception as e:
        print(f'::warning::3D episode failed, old look: {type(e).__name__} {str(e)[:200]}', flush=True); return None
