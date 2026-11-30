"""v0.25.0 – pozele CHECK-IN (prompturile #1-#7): banner, card zi 1-6, card ziua 7, ștampila CLAIMED,
pachet diamante, pachet tichete, butonul CLAIM activ / inactiv.
Cardurile au carouri „false” (desenate) în loc de transparență – se scot aici; bannerul are „#1” în colț – se șterge.
Rulat din src/: python3 ../tools/art17.py ../art"""
import sys, io, base64, json
import numpy as np, cv2
from PIL import Image
from scipy import ndimage
D = sys.argv[1]; A = json.load(open('art.json'))

def put(k, im, q=82):
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q); A[k] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

def trim(im):
    bb = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox(); return im.crop(bb)

def fit(im, w):
    return im.resize((w, round(im.size[1] * w / im.size[0])), Image.LANCZOS)

def checker_off(path, T=90, cut=0.14):
    a = np.array(Image.open(path).convert('RGB')).astype(np.float32); mn = a.min(2)
    lab, _ = ndimage.label(mn > T)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    al = (255 - mn) / 255.0; al = np.where(al < cut, 0, al); s = np.maximum(al, 1e-3)[..., None]
    col = np.clip((a - (1 - s) * 255) / s, 0, 255)
    rgb = np.where(bg[..., None], col, a); alpha = np.where(bg, al, 1.0)
    return trim(Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), 'RGBA'))

# banner (3:1) fără „#1”
b = cv2.imread(D + '/ci_banner.png'); m = np.zeros(b.shape[:2], np.uint8); m[8:135, 8:230] = 255
b = cv2.cvtColor(cv2.inpaint(b, m, 9, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB)
put('ci_bn', Image.fromarray(b).resize((810, 270), Image.LANCZOS), 80)
put('ci_card', fit(checker_off(D + '/ci_card.png'), 260))
put('ci_card7', fit(checker_off(D + '/ci_card7.png'), 320))
put('ci_ok', fit(trim(Image.open(D + '/ci_claimed.png').convert('RGBA')), 220))
put('ci_gem', fit(trim(Image.open(D + '/ci_gems.png').convert('RGBA')), 190))
put('ci_tk', fit(trim(Image.open(D + '/ci_tickets.png').convert('RGBA')), 220))
bt = Image.open(D + '/ci_btn.png').convert('RGBA'); w, h = bt.size
put('ci_b1', fit(trim(bt.crop((0, 0, w // 2, h))), 480))
put('ci_b0', fit(trim(bt.crop((w // 2, 0, w, h))), 480))
json.dump(A, open('art.json', 'w')); print('ok')
