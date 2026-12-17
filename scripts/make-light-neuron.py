"""Makes home/media/neuron-light.webp: the microscope image as dark ink on white, for light mode.

The hue comes from the original. Only brightness is remapped, so faint branches stay visible on white.
"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

src = np.asarray(Image.open("home/media/neuron.webp").convert("RGB")).astype(float)
m = src.max(2)
# Lightly denoise dim areas only; keep bright structure sharp.
soft = gaussian_filter(m, 1.3)
w = np.clip((m - 14) / 40, 0, 1)
s = soft * (1 - w) + m * w
a = np.clip((s - 11) / 105, 0, 1) ** 0.5
a *= np.clip((gaussian_filter(m, 2.2) - 8) / 9, 0, 1)
col = np.stack([gaussian_filter(src[..., c], 2) for c in range(3)], 2)
col /= col.max(2, keepdims=True) + 1e-6
ink = col * np.array([150, 60, 190]) * 0.75 + np.array([28, 8, 52])
out = 255 * (1 - a[..., None]) + np.clip(ink, 0, 255) * a[..., None]
Image.fromarray(out.round().astype("uint8")).save("home/media/neuron-light.webp", quality=84, method=6)
