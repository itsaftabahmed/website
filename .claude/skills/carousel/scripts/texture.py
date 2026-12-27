"""Makes the moving paper backgrounds: flat colour + creases that stay, grain and fibers that change in 5 frames
(one tall image per colour, stepped by style.css). No gradients. Needs numpy and Pillow."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'textures'); W, H = 1080, 1350
def blur(a, r):
    return np.asarray(Image.fromarray(a.astype('float32')).resize((max(2, W // r), max(2, H // r)), Image.BOX).resize((W, H), Image.BICUBIC))
def unit(a): return (a - a.mean()) / a.std()
def make(name, rgb, seed, crease, grain, fiber):
    g = np.random.default_rng(seed); y, x = np.mgrid[0:H, 0:W].astype('float32')
    wx, wy = (unit(blur(g.normal(size=(H, W)), 90)) * 16 for _ in range(2)); X, Y = x + wx, y + wy
    h = np.zeros((H, W), 'float32')
    for _ in range(15):                                       # folds: each adds a flat tilt on both sides of a line
        a = g.uniform(0, np.pi); px, py = g.uniform(0, W), g.uniform(0, H)
        h += np.abs((X - px) * np.cos(a) + (Y - py) * np.sin(a)) * g.choice([-1, 1]) * g.uniform(.4, 1)
    gy, gx = np.gradient(h); d = gx * .7 + gy * .7
    edge = d - blur(d, 14)                                    # keep only the crease lines, so no broad light-to-dark areas
    fold = np.clip(unit(edge), -3, 3) * crease; frames = []
    for _ in range(5):
        t = fold + unit(blur(g.normal(size=(H, W)), 4)) * grain * .5 + g.normal(size=(H, W)) * grain
        im = Image.new('L', (W, H), 128); dr = ImageDraw.Draw(im)
        for _ in range(700):                                  # paper fibers
            a, l = g.uniform(0, 6.28), g.uniform(8, 34); px, py = g.uniform(0, W), g.uniform(0, H); b = a + g.uniform(-.7, .7)
            m = (px + l * np.cos(a), py + l * np.sin(a)); dr.line([(px, py), m, (m[0] + l * np.cos(b), m[1] + l * np.sin(b))], fill=int(128 + g.choice([-1, 1]) * g.uniform(25, 110)), width=int(g.choice([1, 1, 2])))
        for _ in range(420):                                  # specks
            px, py, r = g.uniform(0, W), g.uniform(0, H), g.uniform(.5, 2.2); dr.ellipse((px-r, py-r, px+r, py+r), fill=int(g.choice([30, 235])))
        t += (np.asarray(im.filter(ImageFilter.GaussianBlur(.5)), 'float32') - 128) / 128 * fiber
        frames.append(np.clip(np.array(rgb, 'float32')[None, None] + t[..., None] * np.array([1, .55, .55] if rgb[0] > 100 else [1, 1, 1], 'float32'), 0, 255))
    Image.fromarray(np.concatenate(frames).astype('uint8')).save(os.path.join(OUT, name + '.webp'), quality=82)
make('black', (20, 20, 21), 1, 5, 3.6, 38)
make('red', (218, 20, 32), 11, 9, 5.5, 58)
