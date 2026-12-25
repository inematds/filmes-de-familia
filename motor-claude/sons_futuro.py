"""Sons dos filmes futuro-*, feitos em código: fábrica sem gente, foguete, coração, batidinha na coberta e sopro na vela. Quem soma ao kit é o monta.py."""
import numpy as np
from som import SR, onda_lenta, ruido


def maquinas(d, s=9):
    """Um zumbido grave, o motorzinho de cada braço e uma batida de ar comprimido no compasso."""
    t = np.arange(int(d * SR)) / SR; x = (ruido(d, 60, 260, s, .4) * .25).astype(np.float64); x += (np.sin(2 * np.pi * 55 * t) * .10 + np.sin(2 * np.pi * 110.4 * t) * .05)[:, None]; r = np.random.default_rng(s)
    for f, per, p in ((210, 1.65, .25), (262, 1.25, .7), (174, 2.1, .5)):
        u = (t / per + r.uniform()) % 1; e = np.sin(np.pi * np.clip(u / .45, 0, 1)) ** 2; y = np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.clip(u / .45, 0, 1))) / SR) * e * .07; x[:, 0] += y * (1 - p); x[:, 1] += y * p
    n = int(.16 * SR)
    for i in np.arange(.35, max(.36, d - .2), .825): k = int(i * SR); g = r.normal(0, 1, n) * np.exp(-np.arange(n) / (n / 5)) * .10; x[k:k + n] += g[:len(x) - k, None]
    return x.astype(np.float32)


def foguete(d, s=10):
    """O ronco que chega e vai embora."""
    t = np.arange(int(d * SR)) / SR; e = np.clip((t - .2) / .9, 0, 1) ** 1.5 * np.exp(-np.clip(t - 2.2, 0, None) / 2.4); return ((ruido(d, 28, 180, s, .5) * 1.3 + ruido(d, 180, 1400, s + 1, .7) * .30 * onda_lenta(d, 9, s, .5)) * e[:, None]).astype(np.float32)


def baque(n, f0, q, bri=0.0, s=1): t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(f0 * (1 + .9 * np.exp(-t * 45))) / SR) * np.exp(-t * q) + np.random.default_rng(s).normal(0, bri, n) * np.exp(-t * 90)


def coracao(d, s=11):
    """Tum-tum, a cada 0,85 s."""
    x = np.zeros((int(d * SR), 2), np.float32); n = int(.35 * SR)
    for i in np.arange(0, d, .85):
        for a, g in ((0, 1), (.24, .65)): k = int((i + a) * SR); y = baque(n, 52, 14) * g; x[k:k + n] += y[:max(0, len(x) - k), None]
    return x


def tapinha(d, s=12): x = np.zeros((int(d * SR), 2), np.float32); n = min(len(x), int(.3 * SR)); x[:n] = (baque(n, 95, 24, .10, s) * .9)[:, None]; return x
def sopro(d, s=13): t = np.arange(int(d * SR)) / SR; return (ruido(d, 500, 4200, s, .4) * (np.clip(t / .10, 0, 1) * np.exp(-np.clip(t - .25, 0, None) * 7))[:, None]).astype(np.float32)


SONS = dict(maquinas=maquinas, foguete=foguete, coracao=coracao, tapinha=tapinha, sopro=sopro)
