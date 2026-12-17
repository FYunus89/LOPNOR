#!/usr/bin/env python3
"""
Plot the outputs of LOPNOR_signal.

    python plot_lopnor.py <output_dir>/<name>            # all available figures
    python plot_lopnor.py results/p_probe --save png     # save instead of showing
    python plot_lopnor.py results/p_probe --check        # only read and print a summary

Reads (if present):
    <name>_spectrogram.dat      time[s] freq[Hz] level[dB]  (blocks of Nfreq rows per time)
    <name>_sqm.dat              scalar levels/loudness + statistics table of the metrics
    <name>_pa.dat               psychoacoustic annoyance (Zwicker/Widmann, More 2010, Di 2016)
    <name>_sqm_timeseries.dat   time N LN S R FS K
    <name>_pa_timeseries.dat    time PA_Widmann PA_More PA_Di ...
    SPL_<name>.dat              freq SPL (narrow-band spectrum)
Requires numpy; matplotlib for plotting (pip install numpy matplotlib).
"""
import argparse
import os
import re
import sys

import numpy as np


def _base(path):
    d, n = os.path.split(path)
    for suf in ("_spectrogram.dat", "_sqm.dat", "_pa.dat", "_sqm_timeseries.dat", "_pa_timeseries.dat"):
        if n.endswith(suf):
            n = n[: -len(suf)]
    return d, n


def read_spectrogram(fname):
    """returns t (Nt), f (Nf), L (Nt x Nf), header dict"""
    hdr = {}
    with open(fname) as fh:
        for line in fh:
            if not line.startswith("#"):
                break
            for k, v in re.findall(r"(\w+)\s*=\s*([^\s,]+)", line):
                hdr[k] = v
    d = np.loadtxt(fname)
    nt, nf = int(hdr["Ntime"]), int(hdr["Nfreq"])
    d = d.reshape(nt, nf, 3)
    return d[:, 0, 0], d[0, :, 1], d[:, :, 2], hdr


def read_table(fname, ncat):
    """'# key = value' header entries and rows of <ncat> text columns followed by numbers"""
    scal, rows, cols = {}, {}, None
    with open(fname) as fh:
        for line in fh:
            if line.startswith("#"):
                m = re.match(r"#\s*([\w\[\]/]+)\s*=\s*(\S+)", line)
                if m:
                    scal[m.group(1)] = m.group(2)
                if line.startswith("# metric") or line.startswith("# model"):
                    cols = line[1:].split()[ncat:]
                continue
            t = line.split()
            if len(t) > ncat:
                vals = [float(x) for x in t[ncat:]]
                rows[t[0]] = dict(zip(cols, vals)) if cols else vals
                if ncat > 1:
                    rows[t[0]]["_info"] = t[1:ncat]
    return scal, rows


def read_columns(fname):
    names = None
    with open(fname) as fh:
        for line in fh:
            if line.startswith("# time"):
                names = line[1:].split()
    d = np.atleast_2d(np.loadtxt(fname))
    return names, d


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("case", help="<output_dir>/<name> (or any of its *.dat files)")
    ap.add_argument("--save", metavar="EXT", help="save figures as <name>_<fig>.EXT instead of showing them")
    ap.add_argument("--check", action="store_true", help="only read the files and print a summary")
    ap.add_argument("--fmax", type=float, default=None, help="upper frequency limit of the spectra")
    ap.add_argument("--dbrange", type=float, default=60.0, help="colour range of the spectrogram, dB")
    a = ap.parse_args()

    d, n = _base(a.case)
    p = lambda suf: os.path.join(d, n + suf)
    have = {k: os.path.exists(p(k)) for k in
            ("_spectrogram.dat", "_sqm.dat", "_pa.dat", "_sqm_timeseries.dat", "_pa_timeseries.dat")}
    spl_file = os.path.join(d, "SPL_" + n + ".dat")
    if not any(have.values()):
        sys.exit("no LOPNOR_signal output found for '%s'" % a.case)

    data = {}
    if have["_spectrogram.dat"]:
        data["sg"] = read_spectrogram(p("_spectrogram.dat"))
    if have["_sqm.dat"]:
        data["sqm"] = read_table(p("_sqm.dat"), 3)
    if have["_pa.dat"]:
        data["pa"] = read_table(p("_pa.dat"), 1)
    if have["_sqm_timeseries.dat"]:
        data["ts"] = read_columns(p("_sqm_timeseries.dat"))
    if have["_pa_timeseries.dat"]:
        data["pats"] = read_columns(p("_pa_timeseries.dat"))
    if os.path.exists(spl_file):
        data["spl"] = np.loadtxt(spl_file)

    # ------------------------------------------------------------------ summary
    if "sg" in data:
        t, f, L, _ = data["sg"]
        print("spectrogram: %d times x %d freqs, %.3g..%.3g s, max %.1f dB" % (len(t), len(f), t[0], t[-1], L.max()))
    if "sqm" in data:
        scal, rows = data["sqm"]
        for k in ("LZeq_dB", "LAeq_dBA", "N_stationary_sone", "LN_stationary_phon"):
            if k in scal:
                print("%-20s %s" % (k, scal[k]))
        for m, r in rows.items():
            print("%-20s %-6s X5 = %-10.4g mean = %.4g" % (m, r["_info"][0], r.get("X5", np.nan), r.get("mean", np.nan)))
    if "pa" in data:
        for m, r in data["pa"][1].items():
            print("PA %-24s scalar = %-10.4g mean(inst.) = %.4g" % (m, r.get("PA_scalar", np.nan), r.get("mean", np.nan)))
    if a.check:
        return

    import matplotlib
    if a.save:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    figs = []
    if "sg" in data:
        t, f, L, hdr = data["sg"]
        fig, ax = plt.subplots(figsize=(9, 5))
        vmax = L.max()
        im = ax.pcolormesh(t, f, L.T, shading="auto", cmap="magma", vmin=vmax - a.dbrange, vmax=vmax)
        ax.set_xlabel("time [s]")
        ax.set_ylabel("frequency [Hz]")
        if a.fmax:
            ax.set_ylim(0, a.fmax)
        q = hdr.get("quantity", "SPL")
        fig.colorbar(im, ax=ax, label=("PSD [dB/Hz]" if q.lower().startswith("psd") else "SPL [dB]"))
        ax.set_title("Spectrogram: %s (N=%s, df=%s Hz)" % (n, hdr.get("N", "?"), hdr.get("df", "?")))
        figs.append(("spectrogram", fig))
    if "spl" in data:
        s = data["spl"]
        fig, ax = plt.subplots(figsize=(9, 4))
        ax.semilogx(s[1:, 0], s[1:, 1], lw=0.8)
        ax.set_xlabel("frequency [Hz]")
        ax.set_ylabel("SPL [dB]")
        ax.grid(True, which="both", alpha=0.3)
        if a.fmax:
            ax.set_xlim(right=a.fmax)
        ax.set_title("Narrow-band SPL: " + n)
        figs.append(("spl", fig))
    if "ts" in data:
        names, D = data["ts"]
        labels = {"N[sone]": "loudness N [sone]", "S[acum]": "sharpness S [acum]", "R[asper]": "roughness R [asper]",
                  "FS[vacil]": "fluct. strength FS [vacil]", "K[tu]": "tonality K [t.u.]"}
        keys = [k for k in labels if k in names]
        fig, axs = plt.subplots(len(keys), 1, figsize=(9, 1.9 * len(keys)), sharex=True)
        axs = np.atleast_1d(axs)
        rows = data.get("sqm", ({}, {}))[1]
        rowmap = {"N[sone]": "Loudness", "S[acum]": "Sharpness", "R[asper]": "Roughness",
                  "FS[vacil]": "FluctuationStrength", "K[tu]": "Tonality"}
        for ax, k in zip(axs, keys):
            ax.plot(D[:, 0], D[:, names.index(k)], lw=1)
            r = rows.get(rowmap[k])
            if r is not None and np.isfinite(r.get("X5", np.nan)):
                ax.axhline(r["X5"], color="C3", ls="--", lw=0.8, label="5%% exceeded: %.3g" % r["X5"])
                ax.legend(loc="upper right", fontsize=8)
            ax.set_ylabel(labels[k], fontsize=8)
            ax.grid(alpha=0.3)
        axs[-1].set_xlabel("time [s]")
        axs[0].set_title("Sound quality metrics: " + n)
        figs.append(("sqm", fig))
    if "pats" in data:
        names, D = data["pats"]
        fig, ax = plt.subplots(figsize=(9, 4))
        for k, lab in (("PA_Zwicker1999_Widmann1992", "Zwicker/Widmann"), ("PA_More2010", "More 2010"), ("PA_Di2016", "Di et al. 2016")):
            if k in names:
                ax.plot(D[:, 0], D[:, names.index(k)], lw=1, label=lab)
        ax.set_xlabel("time [s]")
        ax.set_ylabel("psychoacoustic annoyance PA [-]")
        ax.grid(alpha=0.3)
        ax.legend()
        ax.set_title("Instantaneous psychoacoustic annoyance: " + n)
        figs.append(("pa", fig))
    elif "pa" in data:
        rows = data["pa"][1]
        fig, ax = plt.subplots(figsize=(6, 4))
        ks = list(rows)
        ax.bar(range(len(ks)), [rows[k].get("PA_scalar", np.nan) for k in ks])
        ax.set_xticks(range(len(ks)), [k.replace("_", "\n") for k in ks], fontsize=8)
        ax.set_ylabel("PA (from percentiles)")
        ax.set_title("Psychoacoustic annoyance: " + n)
        figs.append(("pa", fig))

    for tag, fig in figs:
        fig.tight_layout()
        if a.save:
            out = os.path.join(d, "%s_%s.%s" % (n, tag, a.save))
            fig.savefig(out, dpi=150)
            print("saved", out)
    if not a.save:
        plt.show()


if __name__ == "__main__":
    main()
