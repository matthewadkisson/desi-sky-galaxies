# SPDX-License-Identifier: LicenseRef-MITNC-1.1
# Rights-Reserved: TDM reserved under EU 2019/790 Art. 4(3), subject to LICENSE
"""Check one galaxy of the list against DESI's public single-exposure spectra.

    python check_galaxy.py 216.15761 34.16358              the galaxy nearest to this position (degrees)
    python check_galaxy.py 216.15761 34.16358 --shift 40   the same lines looked for 40 Angstrom off: should find nothing

Measures every expected line at the listed redshift and writes galaxy_<ra>_<dec>.png. Downloads about 30 MB per exposure.
"""
import argparse
import csv
import io
import os
import time
import urllib.error
import urllib.request
import zlib

import numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter

BASE = "https://desidata.s3.us-west-2.amazonaws.com/dr1/spectro/redux/iron/exposures/"
LINES = {"[O II] 3728": 3728.8, "Hγ 4342": 4341.7, "Hβ 4863": 4862.7, "[O III] 4960": 4960.3, "[O III] 5008": 5008.24, "Hα 6565": 6564.6}  # vacuum
HERE = os.path.dirname(os.path.abspath(__file__))


def download(url, start, stop, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"Range": f"bytes={start}-{stop - 1}"}), timeout=90) as r:
                data = r.read()
                if r.length:
                    raise IOError("incomplete download")
                return data
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            error = e
        except Exception as e:
            error = e
        time.sleep(2 ** k)
    raise error


def read_spectra(url, step=4_000_000):
    """(wavelength, flux, ivar) of one cframe file. Only its start is fetched; the rest is the resolution matrix."""
    unzip, data, pos, found, at = zlib.decompressobj(31), b"", 0, {}, 0
    while "WAVELENGTH" not in found:
        chunk = download(url, pos, pos + step)
        if chunk is None:
            return None
        data += unzip.decompress(chunk)
        pos += len(chunk)
        while "WAVELENGTH" not in found:
            end = at
            while end + 2880 <= len(data) and not any(data[end + i:end + i + 8] == b"END     " for i in range(0, 2880, 80)):
                end += 2880
            if end + 2880 > len(data):
                break
            head = fits.Header.fromstring(data[at:end + 2880].decode("ascii"))
            size = abs(head["BITPIX"]) // 8 * int(np.prod([head[f"NAXIS{k}"] for k in range(1, head["NAXIS"] + 1)])) if head["NAXIS"] else 0
            stop = end + 2880 + -(-size // 2880) * 2880
            if stop > len(data):
                break
            block = data[at:stop] if at == 0 else fits.PrimaryHDU().header.tostring().encode() + data[at:stop]
            with fits.open(io.BytesIO(block)) as h:
                found[head.get("EXTNAME", "FLUX")] = np.array(h[-1].data)
            at = stop
    return found["WAVELENGTH"].astype("f8"), found["FLUX"].astype("f8"), np.where(found["MASK"] == 0, found["IVAR"], 0).astype("f8")


def measure(w, f, v, at, sigma):
    """Flux and error of a line of fixed place and width, above a straight local continuum."""
    u = np.abs(w - at) < 25
    x, y, q = w[u] - at, f[u], v[u]
    if len(x) < 40 or (q > 0).mean() < .7:
        return None
    side = (np.abs(x) > 4 * sigma + 2) & (q > 0)
    c = np.polyfit(x[side], y[side], 1, w=np.sqrt(q[side]))
    k = np.exp(-.5 * (x / sigma) ** 2) / (sigma * np.sqrt(2 * np.pi))
    r = y - np.polyval(c, x)
    noise = max(1.0, 1.4826 * np.median(np.abs(r[side] * np.sqrt(q[side]))))
    d = (q * k * k).sum()
    return (q * k * r).sum() / d, noise * d ** -.5


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("ra", type=float)
    p.add_argument("dec", type=float)
    p.add_argument("--shift", type=float, default=0.0, help="look this many Angstrom off the expected wavelengths")
    p.add_argument("--exposures", type=int, default=6, help="use at most this many exposures")
    a = p.parse_args()
    rows = [r for t in ("galaxies", "probable") for r in csv.DictReader(open(f"{HERE}/data/{t}.csv"))]
    sep = [np.hypot((float(r["ra_deg"]) - a.ra) * np.cos(np.radians(a.dec)), float(r["dec_deg"]) - a.dec) * 3600 for r in rows]
    g = rows[int(np.argmin(sep))]
    if min(sep) > 30:
        p.error(f"no listed galaxy within 30 arcsec; the nearest is at {g['ra_deg']} {g['dec_deg']}")
    z, ks = float(g["redshift"]), float(g["flux_correction"])
    ex = [tuple(map(int, x.split("/"))) for x in g["exposure_list"].split()][:a.exposures]
    print(f"galaxy at {g['ra_deg']} {g['dec_deg']}, redshift {z:.5f}, {len(ex)} of {g['exposures']} exposures")

    spec = []
    for cam in "brz":
        num = den = 0
        for night, exp, fiber in ex:
            got = read_spectra(f"{BASE}{night}/{exp:08d}/cframe-{cam}{fiber // 500}-{exp:08d}.fits.gz")
            if got is None:
                continue
            w, f, v = got[0], got[1][fiber % 500] * ks, got[2][fiber % 500] / ks ** 2
            num, den = num + np.where(v > 0, f, 0) * v, den + v
        spec.append((w, num / np.maximum(den, 1e-30), den))

    print("\nline           expected at    flux     S/N")
    total = 0
    for name, rest in LINES.items():
        at = rest * (1 + z) + a.shift
        best = None
        for w, f, v in spec:
            if w[30] < at < w[-30]:
                m = measure(w, f, v, at, 1.6)
                if m and (best is None or m[1] < best[1]):
                    best = m
        if best:
            total += max(best[0] / best[1], 0) ** 2 if best[0] > 3 * best[1] else 0
            print(f"{name:13s} {at:9.1f} A {best[0]:8.2f} {best[0] / best[1]:7.1f}" + ("   <- detected" if best[0] > 3 * best[1] else ""))
    print("\nFlux in 1e-17 erg/s/cm2, corrected for the fiber position (see data/README.md).")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    show = [(n, r) for n, r in LINES.items() if any(w[30] < r * (1 + z) < w[-30] for w, _, _ in spec)]
    fig, ax = plt.subplots(1, len(show), figsize=(2.6 * len(show), 2.8), squeeze=False)
    for x, (name, rest) in zip(ax[0], show):
        at = rest * (1 + z)
        for (w, f, v), c in zip(spec, ("#3b6fb6", "#3a8f5c", "#b4483c")):
            u = (np.abs(w - at) < 45) & (v > 0)
            if u.sum() > 20:
                x.step(w[u], f[u] - np.median(f[u]), where="mid", lw=.9, color=c)
                x.fill_between(w[u], -v[u] ** -.5, v[u] ** -.5, color="#dddddd", zorder=0, lw=0)
        x.axvline(at, color="#999999", lw=.6, ls=":")
        x.set_title(name, fontsize=9, loc="left")
        x.set_xlim(at - 45, at + 45)
        x.tick_params(labelsize=7)
    ax[0][0].set_ylabel("flux (10$^{-17}$ erg s$^{-1}$ cm$^{-2}$ Å$^{-1}$)", fontsize=7)
    fig.supxlabel("observed wavelength (Å); gray band: noise", fontsize=8)
    fig.suptitle(f"RA {g['ra_deg']}  Dec {g['dec_deg']}  redshift {z:.4f}", fontsize=10, x=.01, ha="left")
    fig.tight_layout()
    out = f"galaxy_{float(g['ra_deg']):.4f}_{float(g['dec_deg']):+.4f}.png"
    fig.savefig(out, dpi=150)
    print("wrote", out)


if __name__ == "__main__":
    main()
