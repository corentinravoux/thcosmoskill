#!/usr/bin/env python3
"""Draw the directory listing icon: plugin/.claude-plugin/icon.png.

    python3 tools/make_icon.py

A round icon in the ring style of cosmoskill: a symmetry-breaking potential
with a field rolling off its central maximum, over a Gaussian random field
with a scale-invariant spectrum, inside a navy border and a thin white ring,
transparent outside. No text, since it would be unreadable at 64 px.
Everything is computed here with a fixed seed: the same file each run.

An illustration, not data. Needs NumPy and Pillow; this script is a
maintainer tool and stays outside plugin/.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "plugin" / ".claude-plugin" / "icon.png"
SIZE = 1024
SCALE = 3  # draw large, then downsample for smooth edges
SEED = 1980

NAVY = (11, 29, 58)
WHITE = (240, 244, 250)
AMBER = (255, 190, 92)
# potential height, low to high: the blue-green range of the cosmoskill icon
SURFACE = np.array([(16, 34, 104), (22, 78, 130), (44, 132, 126), (96, 190, 146), (206, 240, 196)], float)

TILT = np.radians(36)  # camera elevation above the horizontal plane
R_MAX = 1.31           # outer radius of the drawn surface, minimum at 1
HEIGHT = 1.12          # height of the central maximum in units of that radius


def potential(r: np.ndarray) -> np.ndarray:
    return HEIGHT * (r**2 - 1) ** 2


def colour(t: np.ndarray) -> np.ndarray:
    x = np.clip(t, 0, 1) * (len(SURFACE) - 1)
    i = np.minimum(x.astype(int), len(SURFACE) - 2)
    f = (x - i)[..., None]
    return SURFACE[i] * (1 - f) + SURFACE[i + 1] * f


def background(size: int) -> Image.Image:
    """Gaussian random field with equal power per logarithmic scale."""
    n = 512
    k = np.hypot(*np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(n)))
    k[0, 0] = 1
    noise = np.fft.fft2(np.random.default_rng(SEED).standard_normal((n, n)))
    field = np.fft.ifft2(noise / k * np.exp(-((k * 9) ** 2)) * (k > 2.5 / n)).real
    t = np.clip(0.5 + field / field.std() / 5, 0, 1)[..., None]
    rgb = np.array((7, 16, 48)) * (1 - t) + np.array((28, 74, 112)) * t
    return Image.fromarray(rgb.astype("uint8")).resize((size, size), Image.Resampling.BICUBIC)


def project(x, y, z, size):
    """Orthographic view, camera on the -y side; returns pixels and depth."""
    unit = size * 0.283
    u = size / 2 + unit * x
    v = size * 0.60 - unit * (z * np.cos(TILT) + y * np.sin(TILT))
    return u, v, y


def draw_potential(image: Image.Image) -> None:
    size = image.size[0]
    pen = ImageDraw.Draw(image)
    n_r, n_phi = 260, 480
    r = np.linspace(0, R_MAX, n_r + 1)
    phi = np.linspace(0, 2 * np.pi, n_phi + 1)
    rr, pp = np.meshgrid(r, phi, indexing="ij")
    x, y, z = rr * np.cos(pp), rr * np.sin(pp), potential(rr)
    u, v, _ = project(x, y, z, size)

    rc, pc = (r[:-1] + r[1:]) / 2, (phi[:-1] + phi[1:]) / 2
    rm, pm = np.meshgrid(rc, pc, indexing="ij")
    slope = 4 * HEIGHT * rm * (rm**2 - 1)
    normal = np.stack([-slope * np.cos(pm), -slope * np.sin(pm), np.ones_like(rm)], -1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    light = np.array([-0.55, -0.45, 0.70])
    shade = 0.62 + 0.50 * np.clip(normal @ (light / np.linalg.norm(light)), 0, 1)
    rgb = np.clip(colour(potential(rm) / HEIGHT) * shade[..., None], 0, 255).astype(int)

    # painter's algorithm: far cells first
    for index in np.argsort(-(rm * np.sin(pm)).ravel(), kind="stable"):
        i, j = divmod(int(index), n_phi)
        cell = [(u[a, b], v[a, b]) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
        tone = tuple(rgb[i, j])
        pen.polygon(cell, fill=tone, outline=tone)
        # grid lines belong to the cells on both sides, so that no neighbour hides them
        edges = [(cell[1], cell[2])] * (i % 40 == 39) + [(cell[0], cell[3])] * (i % 40 == 0 and i > 0)
        edges += [(cell[0], cell[1])] * (j % 20 == 0) + [(cell[3], cell[2])] * (j % 20 == 19)
        for edge in edges if i >= 20 else []:
            pen.line(edge, fill=tuple(int(c + (w - c) * 0.38) for c, w in zip(tone, WHITE)), width=size // 512)


def draw_field(image: Image.Image) -> Image.Image:
    """The field value: a bright ball leaving the maximum, with its path."""
    size = image.size[0]
    angle = np.radians(-52)
    path = np.linspace(0.0, 0.50, 160)
    u, v, _ = project(path * np.cos(angle), path * np.sin(angle), potential(path), size)
    ball = size * 0.042
    v = v - ball * np.linspace(0.05, 0.75, len(v))
    glow = Image.new("RGBA", image.size, (0, 0, 0, 0))
    pen = ImageDraw.Draw(glow)
    pen.ellipse([u[-1] - 2.1 * ball, v[-1] - 2.1 * ball, u[-1] + 2.1 * ball, v[-1] + 2.1 * ball], fill=AMBER + (170,))
    image = Image.alpha_composite(image, glow.filter(ImageFilter.GaussianBlur(ball * 0.8)))
    pen = ImageDraw.Draw(image)
    for a, b, w in zip(u[:-1], v[:-1], np.linspace(0.05, 0.50, len(u) - 1)):
        pen.ellipse([a - ball * w, b - ball * w, a + ball * w, b + ball * w], fill=AMBER)
    for f, tone in ((1.0, AMBER), (0.72, (255, 214, 140)), (0.40, (255, 244, 220))):
        s = ball * f
        a, b = u[-1] - (1 - f) * ball * 0.35, v[-1] - (1 - f) * ball * 0.35
        pen.ellipse([a - s, b - s, a + s, b + s], fill=tone)
    return image


def disc(image: Image.Image, radius: float) -> Image.Image:
    """Return the image cut to a centred disc, transparent outside."""
    size = image.size[0]
    centre = size / 2
    mask = Image.new("L", image.size, 0)
    ImageDraw.Draw(mask).ellipse([centre - radius, centre - radius, centre + radius, centre + radius], fill=255)
    out = Image.new("RGBA", image.size, (0, 0, 0, 0))
    out.paste(image, (0, 0), mask)
    return out


def draw() -> Image.Image:
    big = SIZE * SCALE
    centre = big / 2
    border, field_radius, ring_radius, ring = big * 0.49, big * 0.42, big * 0.475, big * 0.014

    image = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    ImageDraw.Draw(image).ellipse([centre - border, centre - border, centre + border, centre + border], fill=NAVY + (255,))
    scene = background(big).convert("RGBA")
    draw_potential(scene)
    image = Image.alpha_composite(image, disc(draw_field(scene), field_radius))
    ImageDraw.Draw(image).ellipse([centre - ring_radius, centre - ring_radius, centre + ring_radius, centre + ring_radius],
                                  outline=WHITE, width=int(ring))
    return image.resize((SIZE, SIZE), Image.Resampling.LANCZOS)


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    draw().save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
