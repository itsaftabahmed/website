"""Makes textures/grain.webp: fine TV / film grain as a see-through tile. style.css lays it over the whole slide and jumps it around.
Strength is set in style.css (.slide::after opacity). Needs numpy and Pillow."""
import os, numpy as np
from PIL import Image
N = 640; g = np.random.default_rng(4); n = g.normal(size=(N, N))
n = (n + .55 * (np.roll(n, 1, 0) + np.roll(n, 1, 1)) + .3 * np.roll(n, (1, 1), (0, 1))); n /= n.std()   # specks about 1.5 px, so they survive Instagram
a = np.clip(np.abs(n) * 60, 0, 255); v = np.where(n > 0, 255, 0)
Image.fromarray(np.dstack([v, v, v, a]).astype('uint8'), 'RGBA').save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'textures', 'grain.webp'), lossless=True)
