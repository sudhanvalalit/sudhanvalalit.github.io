"""Draw the topic images. Usage: python make_images.py [name ...]   (needs numpy, scipy, matplotlib, scikit-learn)"""
import sys
from math import factorial
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Wedge

BG, INK, MUTED, GRID = "#191919", "#efefef", "#a8a8a8", "#3a3a3a"
BLUE, ORANGE, AQUA = "#338ced", "#e76624", "#00a888"
BLUES = LinearSegmentedColormap.from_list("blues", [BG, "#0e3d7e", "#1b64be", "#338ced", "#84b9f3", "#cce3fd"])
HEAT = LinearSegmentedColormap.from_list("heat", ["#3a1a0c", "#8f3a12", "#e76624", "#f6b48f", "#fff1e8"])
plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK,
    "axes.labelcolor": INK, "axes.edgecolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
    "font.size": 16, "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2.5,
    "legend.frameon": False, "mathtext.fontset": "dejavusans"})
RNG = np.random.default_rng(1)


def canvas():
    """Blank 16 x 10 drawing area."""
    fig = plt.figure(figsize=(8, 5))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 16), ylim=(0, 10))
    ax.axis("off")
    return fig, ax


def stars(ax, n=140):
    ax.scatter(RNG.uniform(0, 16, n), RNG.uniform(0, 10, n), s=RNG.uniform(0.3, 5, n), c="white",
               alpha=0.5, lw=0, zorder=0)


def glow(ax, x, y, r, color, n=30, strength=0.05):
    for f in np.linspace(1, 0, n, endpoint=False):
        ax.add_patch(Circle((x, y), r * f, color=color, alpha=strength, lw=0, zorder=1))


def arrow(ax, a, b, color=MUTED, **kw):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=18, color=color, lw=2, **kw))


def dense_matter_eos():
    """Neutron-star cutaway."""
    fig, ax = canvas()
    stars(ax)
    x, y = 5.2, 5
    glow(ax, x, y, 5.0, BLUE, strength=0.018)
    layers = [(4.3, "#0f4a96", "Outer crust", "nuclei + electrons"),
              (3.85, "#2370cd", "Inner crust", "nuclei + free neutrons"),
              (3.3, "#6aabf1", "Outer core", "uniform n, p, e, \u03bc"),
              (1.7, "#e76624", "Inner core", "hyperons? quarks?")]
    for r, c, *_ in layers:
        ax.add_patch(Circle((x, y), r, fc=c, ec=BG, lw=2, zorder=2))
    for (r, c, name, what), r_in, ty in zip(layers, (3.85, 3.3, 1.7, 0), (8.6, 6.4, 4.2, 2.0)):
        rm = (r + r_in) / 2 if r_in else 0.8
        ang = np.arctan2(ty - y, 5.5) if r_in else np.arctan2(-1, 1)
        p = (x + rm * np.cos(ang), y + rm * np.sin(ang))
        ax.plot([p[0], 10.2], [p[1], ty], color=INK, lw=1.3, zorder=3)
        ax.plot(*p, "o", color=INK, ms=6, zorder=4)
        ax.text(10.4, ty + 0.1, name, fontsize=18, weight="bold", va="bottom")
        ax.text(10.4, ty - 0.1, what, fontsize=14, color="#c8c8c8", va="top")
    ax.text(0.3, 0.3, "Not to scale", fontsize=12, color=MUTED)
    return fig


def neutron_star_cooling():
    """Heat diffusion in a crust (z: 0 surface, 1 core) heated by accretion, then relaxing to a fixed-T core."""
    n = 101
    z = np.linspace(0, 1, n)
    dz = z[1]
    dt = 0.4 * dz**2
    T = 1 + 1.5 * np.sin(np.pi * (z + 1) / 2)          # hot crust, T = 1 at the core boundary
    ts, surf, snaps, want = [], [], [], [0.0, 0.12, 0.4, 1.6]
    for i in range(int(1.7 / dt)):
        t = i * dt
        if len(snaps) < 4 and t >= want[len(snaps)] - 1e-12:
            snaps.append((t, T.copy()))
        ts.append(t); surf.append(T[0])
        lap = np.empty(n)
        lap[1:-1] = T[2:] - 2 * T[1:-1] + T[:-2]
        lap[0] = 2 * (T[1] - T[0])                     # insulated surface
        lap[-1] = 0                                    # core stays at T = 1
        T = T + dt / dz**2 * lap
    # sin profile is the slowest eigenmode: compare with the exact decay
    assert np.allclose(np.array(surf) - 1, 1.5 * np.exp(-np.pi**2 / 4 * np.array(ts)), atol=2e-3)

    fig = plt.figure(figsize=(8, 5))
    top = fig.add_axes([0, 0.47, 1, 0.53])
    top.set(xlim=(0, 16), ylim=(0, 5.3)); top.axis("off"); top.set_aspect("equal", "box")
    norm = plt.Normalize(0.9, 2.5)
    for k, (t, prof) in enumerate(snaps):
        cx, cy = 2.3 + 3.8 * k, 2.35
        for zz, TT in zip(z[::2], prof[::2]):
            top.add_patch(Circle((cx, cy), 1.65 - 0.75 * zz, color=HEAT(norm(TT)), lw=0))
        top.add_patch(Circle((cx, cy), 0.9, fc="#8f3a12", ec=BG, lw=1.5))
        top.text(cx, cy, "core", ha="center", va="center", fontsize=13)
        top.text(cx, 4.45, "ABCD"[k], ha="center", weight="bold", fontsize=17)
    ax = fig.add_axes([0.1, 0.15, 0.86, 0.31])
    ax.plot(ts, surf, color=ORANGE)
    for (t, prof), name in zip(snaps, "ABCD"):
        ax.plot(t, prof[0], "o", color=INK, ms=9, mec=BG, mew=2, zorder=3, clip_on=False)
        ax.annotate(name, (t, prof[0]), (9, 7), textcoords="offset points", weight="bold")
    ax.axhline(1, color=MUTED, lw=1.2, ls="--")
    ax.text(0.03, 1.06, "core temperature", fontsize=13, color=MUTED)
    ax.set(xlim=(0, 1.7), ylim=(0.8, 2.8), xticks=[], yticks=[], xlabel="Time since accretion stopped",
           ylabel="Crust temp.")
    return fig


def neutrino_processes():
    """Collapsing core radiating antineutrinos."""
    fig, ax = canvas()
    stars(ax)
    x, y = 8, 5.6
    glow(ax, x, y, 4.2, ORANGE, strength=0.035)
    th = np.linspace(0, 2 * np.pi, 400)
    for r0, a in ((3.1, 0.9), (3.25, 0.4)):
        r = r0 + 0.12 * np.sin(7 * th) + 0.08 * np.sin(13 * th + 1)
        ax.plot(x + r * np.cos(th), y + r * np.sin(th), color="#f6b48f", lw=2, alpha=a, zorder=2)
    ax.add_patch(Circle((x, y), 1.15, fc="#fff1e8", ec=ORANGE, lw=3, zorder=3))
    ax.text(x, y, "core", color="#191919", ha="center", va="center", weight="bold", zorder=4)
    for a in np.deg2rad([0, 28, 62, 118, 152, 180, 208, 332]):
        s = np.linspace(1.5, 5.0, 200)
        w = 0.13 * np.sin(s * 9)
        ax.plot(x + s * np.cos(a) - w * np.sin(a), y + s * np.sin(a) + w * np.cos(a), color="#84b9f3", lw=2, zorder=3)
        ax.text(x + 5.5 * np.cos(a), y + 5.5 * np.sin(a), r"$\bar{\nu}_e$", fontsize=20, ha="center", va="center",
                zorder=4, clip_on=True)
    ax.text(8, 1.72, "shock", ha="center", fontsize=14, color="#f6b48f")
    ax.text(8, 0.95, r"$\beta$ decay:   $(Z,\,N)\;\rightarrow\;(Z{+}1,\,N{-}1) + e^- + \bar{\nu}_e$", ha="center",
            va="center", fontsize=19)
    return fig


def xray_bursts():
    """Accreting binary and a schematic burst light curve."""
    fig, ax = canvas()
    stars(ax)
    glow(ax, 1.6, 7.0, 3.4, ORANGE, strength=0.03)
    ax.add_patch(Circle((1.2, 7.0), 2.1, fc="#e76624", ec="#f6b48f", lw=2, zorder=2))
    ax.text(1.55, 7.0, "donor\nstar", ha="center", va="center", weight="bold", zorder=3, fontsize=15)
    s = np.linspace(0, 1, 100)
    for w in np.linspace(-0.16, 0.16, 9):
        ax.plot(3.2 + 4.6 * s, 7 + w * (1 + s) + 0.9 * np.sin(np.pi * s) * (1 - s), color="#f6b48f", lw=1.5, alpha=0.6,
                zorder=2)
    for f in np.linspace(1, 0.22, 26):
        ax.add_patch(Ellipse((10.6, 6.9), 7.6 * f, 1.9 * f, angle=-8, color=HEAT(1.05 - 0.75 * f), lw=0, zorder=3))
    glow(ax, 10.6, 6.9, 1.9, "#84b9f3", strength=0.07)
    ax.add_patch(Circle((10.6, 6.9), 0.5, fc="white", ec="#84b9f3", lw=3, zorder=5))
    ax.annotate("neutron star:\nthermonuclear flash", (10.75, 7.35), (13.0, 9.1), ha="center", va="center", fontsize=14,
                arrowprops=dict(arrowstyle="-", color=INK, lw=1.3), zorder=6)
    ax.text(10.6, 5.2, "accretion disk", ha="center", fontsize=14, color="#f6b48f")
    lc = fig.add_axes([0.08, 0.13, 0.88, 0.28])
    t = np.linspace(0, 10, 1200)
    f = np.full_like(t, 0.12)
    for t0 in (0.8, 4.0, 7.2):
        d = t - t0
        f += np.where(d > 0, (1 - np.exp(-np.clip(d, 0, None) / 0.05)) * np.exp(-np.clip(d, 0, None) / 0.45), 0)
    lc.fill_between(t, f, color=BLUE, alpha=0.25, lw=0)
    lc.plot(t, f, color=BLUE)
    lc.set(xticks=[], yticks=[], xlim=(0, 10), ylim=(0, 1.15), xlabel="Time (schematic)", ylabel="X-ray flux")
    return fig


def density_functional_theory():
    """Woods-Saxon densities: a deformed nucleus and its neutron and proton profiles."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(8, 5), gridspec_kw={"width_ratios": [1, 1.05]})
    r0, diff = 1.2 * 170 ** (1 / 3), 0.55
    g = np.linspace(-10, 10, 400)
    X, Z = np.meshgrid(g, g)
    R = np.hypot(X, Z)
    cos2 = np.divide(Z**2, R**2, out=np.zeros_like(R), where=R > 0)
    surf = r0 * (1 + 0.3 * np.sqrt(5 / (16 * np.pi)) * (3 * cos2 - 1))
    rho = 0.16 / (1 + np.exp((R - surf) / diff))
    a.imshow(rho, extent=[-10, 10, -10, 10], origin="lower", cmap=BLUES)
    a.contour(X, Z, rho, levels=[0.016, 0.08, 0.144], colors=INK, linewidths=1, alpha=0.7)
    a.set(xticks=[], yticks=[]); a.set_title("Deformed nucleus", fontsize=17)
    a.spines[:].set_visible(False)
    r = np.linspace(0, 10, 300)
    for c, rho0, rad, name, y in ((BLUE, 0.093, r0 + 0.15, "neutrons", 0.097), (ORANGE, 0.067, r0 - 0.1, "protons", 0.071)):
        b.plot(r, rho0 / (1 + np.exp((r - rad) / diff)), color=c)
        b.text(0.3, y, name)
    b.set(xlabel="Radius (fm)", xlim=(0, 10), ylim=(0, 0.11), yticks=[0, 0.05, 0.1])
    b.set_title(r"Density (fm$^{-3}$)", fontsize=17)
    fig.text(0.02, 0.025, "Illustrative Woods-Saxon shapes", fontsize=12, color=MUTED)
    fig.subplots_adjust(left=0.02, right=0.97, bottom=0.19, top=0.88, wspace=0.2)
    return fig


def binding(Z, N, aA=23.7, aC=0.711, aV=15.75, aS=17.8, aP=11.18):
    A = Z + N
    pair = np.where((Z % 2 == 0) & (N % 2 == 0), 1, np.where((Z % 2 == 1) & (N % 2 == 1), -1, 0))
    return aV * A - aS * A ** (2 / 3) - aC * Z * (Z - 1) / A ** (1 / 3) - aA * (N - Z) ** 2 / A + aP * pair / np.sqrt(A)


def bayesian_methods():
    """Probability that a nucleus is bound, from liquid-drop masses with sampled coefficients."""
    assert abs(binding(np.array(82), np.array(126)) / 208 - 7.87) < 0.15   # 208Pb, experiment 7.87 MeV/A
    Z, N = np.meshgrid(np.arange(8, 101), np.arange(8, 201), indexing="ij")
    draws, p = 300, 0
    for _ in range(draws):
        k = dict(aA=RNG.normal(23.7, 0.9), aC=RNG.normal(0.711, 0.012))
        B = binding(Z, N, **k)
        ok = np.ones(Z.shape, bool)
        for dz, dn in ((1, 0), (2, 0), (0, 1), (0, 2)):
            ok &= B > binding(Z - dz, N - dn, **k)
        p = p + ok / draws
    fig, ax = plt.subplots(figsize=(8, 5))
    m = ax.pcolormesh(N, Z, np.ma.masked_less(p, 0.01), cmap=BLUES, vmin=0, vmax=1, shading="nearest", rasterized=True)
    for q in (28, 50, 82, 126):
        ax.axvline(q, color=MUTED, lw=0.8, ls=":")
        if q < 100:
            ax.axhline(q, color=MUTED, lw=0.8, ls=":")
    ax.plot(51, 50, "o", color=ORANGE, ms=10, mec=BG, mew=2)
    ax.annotate(r"$^{101}$Sn", (51, 50), (24, 68), fontsize=19, arrowprops=dict(arrowstyle="-", color=INK, lw=1.3))
    ax.set(xlabel="Neutrons", ylabel="Protons", xlim=(8, 200), ylim=(8, 100), xticks=[28, 50, 82, 126], yticks=[28, 50, 82])
    cb = fig.colorbar(m, ax=ax, ticks=[0, 0.5, 1], pad=0.03)
    cb.set_label("Probability of being bound", fontsize=14); cb.outline.set_visible(False)
    fig.text(0.02, 0.025, "Illustration: liquid-drop model", fontsize=12, color=MUTED)
    fig.subplots_adjust(left=0.11, right=0.95, bottom=0.2, top=0.96)
    return fig


def tov(rho_c, K):
    """Mass (Msun) and radius (km) for P = K rho^2, in units G = c = Msun = 1."""
    from scipy.integrate import solve_ivp

    def rhs(r, y):
        P, m = max(y[0], 0), y[1]
        e = np.sqrt(P / K) + P
        return [-(e + P) * (m + 4 * np.pi * r**3 * P) / (r * (r - 2 * m)), 4 * np.pi * r**2 * e]
    edge = lambda r, y: y[0] - 1e-10 * K * rho_c**2
    edge.terminal = True
    s = solve_ivp(rhs, (1e-6, 60), [K * rho_c**2, 0], events=edge, rtol=1e-7, atol=1e-14)
    return s.y[1, -1], s.t[-1] * 1.4766


def emulators():
    """SVD emulator of mass-radius curves, tested on stiffnesses it was not trained on."""
    M, R = tov(1.28e-3, 100)
    assert abs(M - 1.40) < 0.01 and abs(R - 14.15) < 0.1, (M, R)   # standard Gamma = 2 test star
    rho = np.geomspace(5e-4, 6e-3, 22)
    curve = lambda K: np.array([tov(x, K) for x in rho]).T.ravel()
    train, test = np.array([70, 90, 110, 130, 150.0]), (80, 120)
    Y = np.array([curve(K) for K in train])
    mean = Y.mean(0)
    U, S, V = np.linalg.svd(Y - mean, full_matrices=False)
    fit = np.polyfit(train / 100, U[:, :3] * S[:3], 3)
    fig, ax = plt.subplots(figsize=(8, 5))
    for i, y in enumerate(Y):
        ax.plot(y[22:], y[:22], color=MUTED, lw=1.8, label="training runs" if i == 0 else None)
    for i, K in enumerate(test):
        true = curve(K)
        pred = mean + sum(fit[j] * (K / 100) ** (3 - j) for j in range(4)) @ V[:3]
        err = np.abs(pred / true - 1).max()
        print(f"  emulator K={K}: max relative error {err:.1e}")
        assert err < 5e-3
        ax.plot(true[22:], true[:22], color=BLUE, label="full solution" if i == 0 else None)
        ax.plot(pred[22:], pred[:22], "o", color=ORANGE, ms=8, mec=BG, mew=1.5, label="emulator" if i == 0 else None)
    ax.grid(color=GRID, lw=0.7); ax.set_axisbelow(True)
    ax.set(xlabel="Neutron star radius (km)", ylabel=r"Mass ($M_\odot$)")
    ax.legend(loc="lower left", fontsize=15)
    fig.text(0.02, 0.025, "TOV equations, polytropic equation of state", fontsize=12, color=MUTED)
    fig.subplots_adjust(left=0.12, right=0.97, bottom=0.21, top=0.96)
    return fig


def toolkits():
    """Data sources flowing into one Python toolkit."""
    fig, ax = canvas()

    def box(x, y, w, h, ec, lw=2):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.3", fc="#242424", ec=ec, lw=lw))
    for y, c, t in ((7.0, BLUE, "Nuclear\nexperiments"), (3.95, ORANGE, "Theory\npredictions"), (0.9, AQUA, "Astrophysical\nobservations")):
        box(0.5, y, 5.9, 2.1, c)
        ax.text(4.35, y + 1.05, t, ha="center", va="center", fontsize=15)
        arrow(ax, (6.5, y + 1.05), (8.6, 5 + (y - 3.95) * 0.35))
    for i in range(5):                                      # nuclide chart
        for j in range(5):
            if abs(i - j) < 2:
                ax.add_patch(plt.Rectangle((0.95 + 0.28 * i, 7.35 + 0.28 * j), 0.24, 0.24, color=BLUE))
    u = np.linspace(0, 1, 50)                               # model curves
    for k in (0.7, 1.0, 1.3):
        ax.plot(0.95 + 1.5 * u, 4.35 + 1.2 * u ** (2 * k), color=ORANGE, lw=2)
    ax.add_patch(Circle((1.7, 1.95), 0.32, color=AQUA))     # pulsar
    for s in (1, -1):
        ax.add_patch(Wedge((1.7, 1.95), 1.0, 60 if s > 0 else 240, 80 if s > 0 else 260, color=AQUA, alpha=0.7))
    box(8.7, 3.0, 6.8, 4.0, INK, 2.5)
    ax.text(12.1, 5.95, "nucleardatapy", ha="center", va="center", fontsize=20, weight="bold")
    ax.text(12.1, 4.4, "one Python interface:\nload, compare, plot", ha="center", va="center", fontsize=15, color="#c8c8c8")
    return fig


def bayesian_model_mixing():
    """Mix small- and large-g expansions of F(g) = int exp(-x^2/2 - g^2 x^4) dx.

    Example from Semposki, Furnstahl & Phillips, Phys. Rev. C 106, 044002 (2022), arXiv:2206.04116."""
    from scipy.integrate import quad
    from scipy.special import factorial2, gamma
    g = np.linspace(0.02, 1, 250)
    F = np.array([quad(lambda x: np.exp(-x * x / 2 - (q * x * x) ** 2), -np.inf, np.inf)[0] for q in g])
    lo = lambda k: np.sqrt(2 * np.pi) * (-g**2) ** k / factorial(k) * (factorial2(4 * k - 1) if k else 1)
    hi = lambda k: (-0.5) ** k / factorial(k) * 0.5 * gamma((2 * k + 1) / 4) * g ** (-(2 * k + 1) / 2)
    small, large = sum(lo(k) for k in range(3)), sum(hi(k) for k in range(4))
    v1, v2 = lo(3) ** 2, hi(4) ** 2                          # variance from the first omitted term
    mix, sd = (small / v1 + large / v2) / (1 / v1 + 1 / v2), (1 / v1 + 1 / v2) ** -0.5
    print(f"  mixing: max |mix - exact| {np.abs(mix - F).max():.3f}, exact inside 2 sd: {np.mean(np.abs(mix - F) < 2 * sd):.0%}")
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.fill_between(g, mix - 2 * sd, mix + 2 * sd, color=AQUA, alpha=0.3, lw=0)
    ax.plot(g, small, color=BLUE, ls="--", label="Model A: valid at small $g$")
    ax.plot(g, large, color=ORANGE, ls="--", label="Model B: valid at large $g$")
    ax.plot(g, mix, color=AQUA, lw=3.5, label=r"Mixed model, 2$\sigma$ band")
    ax.plot(g[::14], F[::14], "o", color=INK, ms=6, mec=BG, mew=1.2, label="Exact")
    ax.set(xlim=(0, 1), ylim=(1.0, 3.6), xlabel="Coupling $g$", ylabel="$F(g)$", yticks=[1, 2, 3])
    ax.legend(fontsize=15, loc="upper right")
    fig.subplots_adjust(left=0.1, right=0.97, bottom=0.16, top=0.96)
    return fig


def natural_language_processing():
    """Voice command, words, ranked recipes."""
    fig, ax = canvas()
    x = np.linspace(1.0, 15.0, 85)
    h = 0.12 + 1.0 * np.abs(np.sin(x * 2.1) * np.sin(x * 0.63 + 0.4)) * (0.6 + 0.4 * RNG.random(85))
    ax.vlines(x, 8.4 - h, 8.4 + h, color=BLUE, lw=4, capstyle="round")
    arrow(ax, (8, 7.0), (8, 6.2))
    words = [("find", 0), ("a", 0), ("pancake", 1), ("recipe", 1)]
    left = 1.6
    for w, key in words:
        wd = 1.3 + 0.36 * len(w)
        ax.add_patch(FancyBboxPatch((left, 4.75), wd, 1.2, boxstyle="round,pad=0,rounding_size=0.3",
                                    fc="#4a2412" if key else "#242424", ec=ORANGE if key else MUTED, lw=2))
        ax.text(left + wd / 2, 5.32, w, ha="center", va="center", fontsize=19)
        left += wd + 0.5
    arrow(ax, (8, 4.5), (8, 3.7))
    for i, w in enumerate((9.5, 7.6, 5.9)):
        y = 2.8 - 1.0 * i
        ax.text(1.6, y, f"{i + 1}", va="center", weight="bold", fontsize=17)
        ax.add_patch(FancyBboxPatch((2.5, y - 0.3), w, 0.6, boxstyle="round,pad=0,rounding_size=0.15", color=AQUA, lw=0))
    ax.text(14.5, 1.8, "best\nmatches", ha="center", va="center", fontsize=15, color="#c8c8c8")
    return fig


def machine_learning():
    """Logistic-regression decision regions on the Iris data."""
    from matplotlib.colors import ListedColormap
    from sklearn.datasets import load_iris
    from sklearn.linear_model import LogisticRegression
    d = load_iris()
    X, y = d.data[:, 2:], d.target
    clf = LogisticRegression(C=10, max_iter=1000).fit(X, y)
    fig, ax = plt.subplots(figsize=(8, 5))
    gx, gy = np.meshgrid(np.linspace(0.6, 7.3, 500), np.linspace(-0.05, 2.75, 400))
    ax.contourf(gx, gy, clf.predict(np.c_[gx.ravel(), gy.ravel()]).reshape(gx.shape), levels=[-0.5, 0.5, 1.5, 2.5],
                colors=[BLUE, ORANGE, AQUA], alpha=0.2)
    pos = [(1.0, 0.95), (3.0, 1.75), (5.2, 2.57)]
    for k, (c, mk) in enumerate(zip((BLUE, ORANGE, AQUA), "os^")):
        ax.scatter(*X[y == k].T, s=75, c=c, marker=mk, edgecolors=BG, linewidths=1.3)
        ax.text(*pos[k], d.target_names[k].capitalize(), fontsize=18, style="italic", va="center")
    ax.set(xlabel="Petal length (cm)", ylabel="Petal width (cm)", xlim=(0.6, 7.3), ylim=(-0.05, 2.75))
    fig.subplots_adjust(left=0.11, right=0.97, bottom=0.16, top=0.96)
    return fig


def physics():
    """Quantum harmonic oscillator: levels and wave functions (hbar = m = omega = 1)."""
    from numpy.polynomial.hermite import hermval
    x = np.linspace(-4.6, 4.6, 600)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, x**2 / 2, color=MUTED)
    for n, c in enumerate((BLUE, ORANGE, AQUA, "#84b9f3")):
        psi = hermval(x, [0] * n + [1]) * np.exp(-x**2 / 2) / np.sqrt(2.0**n * factorial(n) * np.sqrt(np.pi))
        assert abs(np.sum(psi**2) * (x[1] - x[0]) - 1) < 1e-3
        ax.axhline(n + 0.5, color=GRID, lw=1.2, zorder=0)
        ax.fill_between(x, n + 0.5, n + 0.5 + 0.6 * psi, color=c, alpha=0.3, lw=0)
        ax.plot(x, n + 0.5 + 0.6 * psi, color=c)
        ax.text(4.5, n + 0.56, f"$n = {n}$", color=INK, ha="right", va="bottom")
    ax.set(xlim=(-4.6, 4.6), ylim=(0, 4.4), xlabel="Position", ylabel=r"Energy ($\hbar\omega$)", yticks=[0.5, 1.5, 2.5, 3.5])
    fig.subplots_adjust(left=0.12, right=0.97, bottom=0.16, top=0.96)
    return fig


def mathematics():
    """Partial Fourier sums of a square wave."""
    x = np.linspace(-np.pi, np.pi, 1500)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, np.sign(x), color=MUTED, ls="--", lw=2, label="Square wave")
    for terms, c in ((1, BLUE), (3, AQUA), (15, ORANGE)):
        ax.plot(x, sum(4 / np.pi * np.sin((2 * k + 1) * x) / (2 * k + 1) for k in range(terms)), color=c,
                label=f"{terms} term{'s' if terms > 1 else ''}")
    ax.set(xlim=(-np.pi, np.pi), ylim=(-1.5, 1.5), xlabel="$x$", ylabel="Fourier series",
           xticks=[-np.pi, 0, np.pi], xticklabels=[r"$-\pi$", "0", r"$\pi$"], yticks=[-1, 0, 1])
    ax.legend(fontsize=15, loc="upper left")
    fig.subplots_adjust(left=0.12, right=0.96, bottom=0.16, top=0.96)
    return fig


def python():
    """Monte Carlo estimate of pi."""
    p = np.random.default_rng(1).random((2000, 2))
    inside = (p**2).sum(1) < 1
    fig, ax = canvas()
    for sel, c in ((inside, BLUE), (~inside, ORANGE)):
        ax.scatter(0.8 + 8.4 * p[sel, 0], 0.8 + 8.4 * p[sel, 1], s=9, color=c, lw=0)
    a = np.linspace(0, np.pi / 2, 200)
    ax.plot(0.8 + 8.4 * np.cos(a), 0.8 + 8.4 * np.sin(a), color=INK)
    ax.text(12.6, 7.3, "Monte Carlo", ha="center", fontsize=21, weight="bold")
    ax.text(12.6, 5.6, f"{inside.sum()} of {len(p)}\npoints inside", ha="center", va="center", fontsize=16, color="#c8c8c8")
    ax.text(12.6, 3.4, rf"$\pi \approx {4 * inside.mean():.3f}$", ha="center", va="center", fontsize=26)
    return fig


def cpp():
    """Searching a binary search tree."""
    fig, ax = canvas()
    pos = {50: (8, 7.6), 25: (4.4, 5.2), 75: (11.6, 5.2), 12: (2.4, 2.8), 37: (6.4, 2.8), 62: (9.6, 2.8), 87: (13.6, 2.8)}
    path = [50, 75, 62]
    for a, b in ((50, 25), (50, 75), (25, 12), (25, 37), (75, 62), (75, 87)):
        hit = a in path and b in path
        ax.plot(*zip(pos[a], pos[b]), color=ORANGE if hit else MUTED, lw=4 if hit else 2, zorder=1)
    for k, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), 0.85, fc="#4a2412" if k in path else "#242424", ec=ORANGE if k in path else BLUE, lw=2.5, zorder=2))
        ax.text(x, y - 0.03, k, ha="center", va="center", fontsize=20, zorder=3)
    ax.text(8, 0.9, "find(62): 3 steps instead of 7", ha="center", va="center", fontsize=18, color="#c8c8c8")
    return fig


def mentorship():
    """Path of a research project."""
    fig, ax = canvas()
    steps = ("Question", "Model", "Code", "Paper")
    for i, (t, c) in enumerate(zip(steps, (BLUE, AQUA, "#84b9f3", ORANGE))):
        x, y = 0.6 + 3.7 * i, 1.4 + 1.8 * i
        ax.add_patch(FancyBboxPatch((x, y), 3.6, 1.6, boxstyle="round,pad=0,rounding_size=0.3", fc="#242424", ec=c, lw=2.5))
        ax.text(x + 1.8, y + 0.78, t, ha="center", va="center", fontsize=20, weight="bold")
        if i < 3:
            arrow(ax, (x + 1.8, y + 1.75), (x + 3.55, y + 2.6), connectionstyle="arc3,rad=-0.35")
    return fig


def science_writing():
    """Fermi estimate from the blog post: piano tuners in Chicago."""
    people, home, share, tunings = 3_000_000, 2.5, 20, 1000
    rows = ((f"{people:,} people", BLUE), (f"{people / home:,.0f} households", BLUE),
            (f"{people / home / share:,.0f} pianos", AQUA), (f"about {people / home / share / tunings:.0f} piano tuners", ORANGE))
    notes = ("2.5 people per household", "1 in 20 has a piano", "1,000 tunings per tuner a year")
    fig, ax = canvas()
    for i, (t, c) in enumerate(rows):
        y = 8.1 - 2.45 * i
        ax.add_patch(FancyBboxPatch((3.4, y), 9.2, 1.35, boxstyle="round,pad=0,rounding_size=0.3", fc="#242424", ec=c, lw=2.5))
        ax.text(8, y + 0.65, t, ha="center", va="center", fontsize=20, weight="bold")
        if i < 3:
            arrow(ax, (4.6, y - 0.08), (4.6, y - 1.02))
            ax.text(5.2, y - 0.55, notes[i], va="center", fontsize=14, color="#c8c8c8")
    return fig


IMAGES = [dense_matter_eos, neutron_star_cooling, neutrino_processes, xray_bursts, density_functional_theory,
          bayesian_methods, emulators, toolkits, bayesian_model_mixing, natural_language_processing, machine_learning,
          physics, mathematics, python, cpp, mentorship, science_writing]

if __name__ == "__main__":
    for f in IMAGES:
        name = f.__name__.replace("_", "-")
        if len(sys.argv) == 1 or name in sys.argv[1:]:
            f().savefig(Path(__file__).with_name(name + ".png"), dpi=160)
            print(name)
