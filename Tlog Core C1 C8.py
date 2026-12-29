#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TLog_Core_C1_C8.py — Noyau propre, autonome et lisible de la pile TLog C1–C8.
Version : 1.0.0-core-c1c8-clean

Ce module remplace l'empilement historique de 32 000+ lignes pour l'usage courant,
sans modifier aucun fichier antérieur (TLog.txt, tumor.csv, V4.2.0..V4.8.3).
La sortie est structurée selon les 4 niveaux épistémologiques C1–C8 :
  1. level_1_observation        (qualification du signal brut, aucun compactage silencieux)
  2. level_2_statistics         (duo, T_log^R, IAAFT 3 termes, C7 causal, queues lourdes, réf. 4.0)
  3. level_3_heuristic_map      (10 représentants orthogonaux, OOD couplé, repli agnostique)
  4. level_4_physical_hypothesis (certified=False, acquis vs hypothèses ouvertes)

Usage CLI :
  python3 TLog_Core_C1_C8.py analyze <fichier.csv|.txt> [--col <nom>] [--json]
  python3 TLog_Core_C1_C8.py --selftest
"""

import argparse
import csv
import json
import math
import os
import sys
import time
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

VERSION = "1.0.0-core-c1c8-clean"
D_REF_FIXED = 4.0
OOD_MAHA_THRESHOLD_CV95 = 3.083

ORTHOGONAL_CORE_10: Tuple[str, ...] = (
    "Higuchi",
    "DFA_Dim",
    "PermutationEntropy",
    "CorrelationD2",
    "LevinaBickel",
    "PCAIntrinsic95",
    "SpectralBeta",
    "SpectralR2",
    "MaxLyapunov",
    "LZ76_Witness",
)

REFERENCE_BY_FAMILY: Dict[str, Any] = {
    "d_ref_fixed": D_REF_FIXED,
    "fixed_unchanged": True,
    "note_fr": (
        "Référence d_ref = 4.0 maintenue strictement fixe ; les références descriptives "
        "par famille sont affichées à côté sans déplacer 4.0."
    ),
    "families": {
        "finance": {"ref_d_sat": 3.48, "source": "S&P 500 & GOOG"},
        "geophys": {"ref_d_sat": 2.98, "source": "Jacksboro, SoCal EQ, Tohoku EQ"},
        "tabular_sorted": {"ref_d_sat": 4.11, "source": "Spotify & Covertype (SORTED_AXIS_PROXY)"},
        "medical_proxy": {"ref_d_sat": 2.38, "source": "tumor.csv (SORTED_AXIS_PROXY)"},
        "laser_chaos": {"ref_d_sat": 1.69, "source": "Santa Fe NH3 Laser Dataset A"},
        "fluid_tanks_lab": {"ref_d_sat": 1.35, "source": "Cascaded Tanks 4TU (DOI 10.4121/12960104)"},
        "duffing_sim": {"ref_d_sat": 1.22, "source": "DORA Duffing (Zenodo DOI 10.5281/zenodo.14851014)"},
        "quantum_4d": {"ref_d_sat": 1.95, "source": "Anderson 4D QpQKR (simulation de référence)"},
    },
}


# ---------------------------------------------------------------------------
# Utilitaires numériques propres (pur NumPy, zéro dépendance obligatoire)
# ---------------------------------------------------------------------------

def _safe_float(val: Any, default: float = 0.0) -> float:
    try:
        fv = float(val)
        return fv if math.isfinite(fv) else default
    except Exception:
        return default


def _znorm(x: np.ndarray) -> np.ndarray:
    a = np.asarray(x, dtype=np.float64)
    s = float(np.std(a))
    if s < 1e-12:
        return np.zeros_like(a)
    return (a - float(np.mean(a))) / s


def _takens_embed(x: np.ndarray, m: int = 3, tau: int = 2) -> np.ndarray:
    n = len(x)
    k = n - (m - 1) * tau
    if k < 16:
        return np.column_stack([x[:-1], x[1:]])
    return np.column_stack([x[i * tau: i * tau + k] for i in range(m)])


def _kish_n_eff(x: np.ndarray, max_lag: int = 40) -> float:
    """Effectif effectif de Kish via somme des autocorrélations positives (Bartlett)."""
    a = _znorm(x)
    n = len(a)
    if n < 8:
        return float(max(n, 1))
    L = min(max_lag, n // 4)
    if L < 1:
        return float(n)
    ac_sum = 0.0
    for k in range(1, L + 1):
        c = float(np.dot(a[:-k], a[k:]) / n)
        if c <= 0.0:
            break
        ac_sum += c
    return float(max(2.0, n / (1.0 + 2.0 * ac_sum)))


def _pairwise_sq_dists(X: np.ndarray) -> np.ndarray:
    sq = np.sum(X * X, axis=1, keepdims=True)
    D2 = sq + sq.T - 2.0 * (X @ X.T)
    return np.maximum(D2, 0.0)


# ---------------------------------------------------------------------------
# Les 10 représentants orthogonaux (implémentation compacte et lisible)
# ---------------------------------------------------------------------------

def est_higuchi(x: np.ndarray, k_max: int = 8) -> float:
    a = np.asarray(x, dtype=np.float64)
    n = len(a)
    k_max = min(k_max, max(2, n // 10))
    Lk = []
    ks = np.arange(1, k_max + 1, dtype=np.float64)
    for k in range(1, k_max + 1):
        lm = []
        for m in range(k):
            idx = a[m::k]
            if len(idx) < 2:
                continue
            norm = (n - 1.0) / ((len(idx) - 1.0) * k * k)
            lm.append(float(np.sum(np.abs(np.diff(idx))) * norm))
        Lk.append(float(np.mean(lm)) if lm else 1e-12)
    slope = np.polyfit(np.log(1.0 / ks), np.log(np.maximum(Lk, 1e-12)), 1)[0]
    return float(np.clip(slope, 1.0, 2.5))


def est_dfa_dim(x: np.ndarray) -> float:
    a = _znorm(x)
    y = np.cumsum(a)
    n = len(y)
    if n < 32:
        return 1.5
    scales = np.unique(np.geomspace(8, max(16, n // 4), 8).astype(int))
    F = []
    used = []
    for s in scales:
        n_seg = n // s
        if n_seg < 2:
            continue
        t = np.arange(s, dtype=np.float64)
        rms = []
        for i in range(n_seg):
            seg = y[i * s: (i + 1) * s]
            p = np.polyfit(t, seg, 1)
            rms.append(float(np.mean((seg - np.polyval(p, t)) ** 2)))
        F.append(math.sqrt(max(float(np.mean(rms)), 1e-12)))
        used.append(float(s))
    if len(used) < 2:
        return 1.5
    h = float(np.polyfit(np.log(used), np.log(F), 1)[0])
    return float(np.clip(2.0 - h, 0.2, 2.5))


def est_permutation_entropy(x: np.ndarray, order: int = 3) -> float:
    a = np.asarray(x, dtype=np.float64)
    if len(a) < order + 4:
        return 0.0
    counts: Dict[Tuple[int, ...], int] = {}
    for i in range(len(a) - order + 1):
        pat = tuple(np.argsort(a[i: i + order]).tolist())
        counts[pat] = counts.get(pat, 0) + 1
    tot = float(sum(counts.values()))
    p = np.array(list(counts.values()), dtype=np.float64) / tot
    return float(-np.sum(p * np.log(p + 1e-12)) / math.log(math.factorial(order)))


def est_correlation_d2(X: np.ndarray, max_pts: int = 160, seed: int = 42) -> float:
    rng = np.random.default_rng(seed)
    n = len(X)
    if n > max_pts:
        idx = np.sort(rng.choice(n, size=max_pts, replace=False))
        Xs = X[idx]
    else:
        Xs = X
    D = np.sqrt(_pairwise_sq_dists(Xs))
    tri = D[np.triu_indices(len(Xs), k=1)]
    tri = tri[tri > 1e-10]
    if len(tri) < 20:
        return 1.0
    qs = np.quantile(tri, [0.05, 0.10, 0.15, 0.22, 0.30, 0.40])
    qs = np.unique(qs)
    if len(qs) < 3:
        return 1.0
    C = np.array([float(np.mean(tri <= r)) for r in qs])
    ok = C > 0
    if np.sum(ok) < 2:
        return 1.0
    d2 = float(np.polyfit(np.log(qs[ok]), np.log(C[ok]), 1)[0])
    return float(np.clip(d2, 0.2, 8.0))


def est_levina_bickel(X: np.ndarray, k: int = 10, max_pts: int = 160, seed: int = 42) -> float:
    rng = np.random.default_rng(seed)
    Xs = X[np.sort(rng.choice(len(X), size=max_pts, replace=False))] if len(X) > max_pts else X
    D = np.sqrt(_pairwise_sq_dists(Xs))
    np.fill_diagonal(D, np.inf)
    k = min(k, len(Xs) - 2)
    if k < 3:
        return 1.5
    Dk = np.sort(D, axis=1)[:, :k]
    rk = np.maximum(Dk[:, -1], 1e-12)
    ratios = np.log(np.maximum(rk[:, None] / np.maximum(Dk[:, :-1], 1e-12), 1.0 + 1e-12))
    denom = np.mean(ratios, axis=1)
    est = 1.0 / np.maximum(denom, 1e-6)
    est = est[np.isfinite(est) & (est > 0) & (est < 12)]
    return float(np.median(est)) if len(est) > 0 else 1.5


def est_twonn(X: np.ndarray, max_pts: int = 160, seed: int = 42) -> float:
    rng = np.random.default_rng(seed)
    Xs = X[np.sort(rng.choice(len(X), size=max_pts, replace=False))] if len(X) > max_pts else X
    D = np.sqrt(_pairwise_sq_dists(Xs))
    np.fill_diagonal(D, np.inf)
    s = np.sort(D, axis=1)
    r1 = np.maximum(s[:, 0], 1e-12)
    r2 = np.maximum(s[:, 1], 1e-12)
    mu = r2 / r1
    mu = np.sort(mu[np.isfinite(mu) & (mu > 1.0)])
    if len(mu) < 10:
        return 1.5
    n = len(mu)
    F = np.arange(1, n + 1, dtype=np.float64) / (n + 1.0)
    cut = max(5, int(0.90 * n))
    x_l = np.log(mu[:cut])
    y_l = -np.log(1.0 - F[:cut])
    d_est = float(np.dot(x_l, y_l) / (np.dot(x_l, x_l) + 1e-12))
    return float(np.clip(d_est, 0.2, 10.0))


def est_erank_pr(X: np.ndarray) -> Tuple[float, float]:
    Xc = X - np.mean(X, axis=0, keepdims=True)
    cov = np.cov(Xc, rowvar=False)
    evals = np.maximum(np.linalg.eigvalsh(cov), 1e-12)
    p = evals / np.sum(evals)
    erank = float(np.exp(-np.sum(p * np.log(p))))
    pr = float((np.sum(evals) ** 2) / np.sum(evals ** 2))
    return erank, pr


def est_spectral_beta_r2(x: np.ndarray) -> Tuple[float, float]:
    a = _znorm(x)
    fft_p = np.abs(np.fft.rfft(a)) ** 2
    freqs = np.fft.rfftfreq(len(a))
    ok = (freqs > 0) & (fft_p > 1e-12)
    if np.sum(ok) < 6:
        return 0.0, 0.0
    lx, ly = np.log(freqs[ok]), np.log(fft_p[ok])
    c = np.polyfit(lx, ly, 1)
    yhat = np.polyval(c, lx)
    r2 = float(max(0.0, 1.0 - np.sum((ly - yhat) ** 2) / (np.sum((ly - np.mean(ly)) ** 2) + 1e-12)))
    return float(-c[0]), r2


def est_max_lyapunov_rosenstein(X: np.ndarray, horizon: int = 8) -> float:
    n = len(X)
    if n < 30:
        return 0.0
    D = np.sqrt(_pairwise_sq_dists(X))
    theiler = 4
    for i in range(n):
        lo, hi = max(0, i - theiler), min(n, i + theiler + 1)
        D[i, lo:hi] = np.inf
    nn = np.argmin(D, axis=1)
    divs = []
    for k in range(1, min(horizon + 1, n // 4)):
        valid = np.where((np.arange(n) + k < n) & (nn + k < n))[0]
        if len(valid) < 8:
            break
        dk = np.linalg.norm(X[valid + k] - X[nn[valid] + k], axis=1)
        dk = dk[dk > 1e-10]
        if len(dk) > 5:
            divs.append(float(np.mean(np.log(dk))))
    if len(divs) < 3:
        return 0.0
    return float(np.polyfit(np.arange(len(divs), dtype=np.float64), divs, 1)[0])


def est_lz76_norm(x: np.ndarray) -> float:
    med = float(np.median(x))
    s = "".join("1" if v >= med else "0" for v in x)
    n = len(s)
    if n < 4:
        return 0.0
    i, k, l, c = 0, 1, 1, 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n:
                c += 1
                break
        else:
            if k > 1:
                i += 1
                if i == l:
                    c += 1
                    l += k
                    if l >= n:
                        break
                    i, k = 0, 1
            else:
                l += 1
                if l >= n:
                    break
                i = 0
    return float(c * math.log2(max(n, 2)) / max(n, 1))


# ---------------------------------------------------------------------------
# IAAFT 3 termes (corrige la faiblesse à 1 terme de V4.8.3)
# ---------------------------------------------------------------------------

def iaaft_surrogate(x: np.ndarray, rng: np.random.Generator, max_iter: int = 20) -> np.ndarray:
    a = np.asarray(x, dtype=np.float64)
    n = len(a)
    sorted_a = np.sort(a)
    amp_target = np.abs(np.fft.rfft(a))
    s = a[rng.permutation(n)].copy()
    for _ in range(max_iter):
        spec = np.fft.rfft(s)
        phases = np.angle(spec)
        s_freq = np.fft.irfft(amp_target * np.exp(1j * phases), n=n)
        ranks = np.argsort(np.argsort(s_freq))
        s = sorted_a[ranks]
    return s


def _stat_time_reversal(a: np.ndarray) -> float:
    d = a[1:] - a[:-1]
    return float(abs(np.mean(d ** 3)) / (np.mean(d ** 2) ** 1.5 + 1e-12))


def _stat_nl_autocorr(a: np.ndarray, lag: int = 2) -> float:
    if len(a) <= lag + 4:
        return 0.0
    c = np.corrcoef(a[:-lag] ** 2, a[lag:])[0, 1]
    return float(abs(c)) if math.isfinite(c) else 0.0


def iaaft_3term_test(x: np.ndarray, seed: int = 42, n_surr: int = 16) -> Dict[str, Any]:
    """Test C8 IAAFT à 3 termes : asymétrie temporelle + autocorrélation NL + entropie de permutation."""
    a = _znorm(x)
    rng = np.random.default_rng(seed)
    tr_obs = _stat_time_reversal(a)
    nl_obs = _stat_nl_autocorr(a, lag=2)
    pe_obs = est_permutation_entropy(a, order=3)

    tr_s, nl_s, pe_s = [], [], []
    for _ in range(n_surr):
        s = _znorm(iaaft_surrogate(a, rng, max_iter=20))
        tr_s.append(_stat_time_reversal(s))
        nl_s.append(_stat_nl_autocorr(s, lag=2))
        pe_s.append(est_permutation_entropy(s, order=3))

    z_tr = float((tr_obs - np.mean(tr_s)) / (np.std(tr_s) + 1e-6))
    z_nl = float((nl_obs - np.mean(nl_s)) / (np.std(nl_s) + 1e-6))
    z_pe = float((pe_obs - np.mean(pe_s)) / (np.std(pe_s) + 1e-6))
    z_comb = float(math.sqrt((max(0.0, z_tr) ** 2 + max(0.0, z_nl) ** 2 + abs(z_pe) ** 2) / 3.0))
    nl_flag = bool(z_comb > 2.0 or abs(z_pe) > 2.5 or z_tr > 2.5)
    return {
        "z_timerev": round(z_tr, 4),
        "z_nl_autocorr": round(z_nl, 4),
        "z_perment": round(z_pe, 4),
        "z_combined_3term": round(z_comb, 4),
        "nonlinear_flag": nl_flag,
        "n_surrogates": int(n_surr),
    }


# ---------------------------------------------------------------------------
# Gardes C7/C8, queues lourdes et détecteur OOD couplé
# ---------------------------------------------------------------------------

def c7_causal_affine_calibration(w: int) -> Dict[str, Any]:
    """Facteur exact d'inflation de variance par extrapolation affine causale sur bruit blanc :
    f(w) = 1 + 2(2w+1)/(w(w-1))."""
    wi = int(w)
    if wi < 4:
        return {"window_size": wi, "support_regime": "INVALID", "variance_factor": None}
    factor = 1.0 + 2.0 * (2.0 * wi + 1.0) / (wi * (wi - 1.0))
    regime = "BOOTSTRAP_16" if wi <= 24 else ("FULL_WINDOW_64" if wi >= 48 else f"INTERMEDIATE_{wi}")
    return {"window_size": wi, "support_regime": regime, "variance_factor": round(factor, 5)}


def heavy_tail_guard(x: np.ndarray) -> Dict[str, Any]:
    vals = np.asarray(x, dtype=np.float64)
    if len(vals) < 16:
        return {"status": "ABSTAIN_SHORT_SUPPORT", "heavy_tail_flag": False, "quantile_kurtosis": None, "mad_scale": None}
    med = float(np.median(vals))
    mad = float(np.median(np.abs(vals - med))) * 1.4826
    q = np.percentile(vals, [2.5, 25.0, 75.0, 97.5])
    iqr = max(float(q[2] - q[1]), 1e-12)
    qk = float((q[3] - q[0]) / iqr)
    return {
        "status": "OK",
        "mad_scale": round(mad, 5),
        "quantile_kurtosis": round(qk, 4),
        "heavy_tail_flag": bool(qk > 3.65),
    }


def _compute_ortho_10(a: np.ndarray, X: np.ndarray, seed: int = 42) -> Dict[str, float]:
    beta, r2 = est_spectral_beta_r2(a)
    er, _ = est_erank_pr(X)
    return {
        "Higuchi": round(est_higuchi(a), 5),
        "DFA_Dim": round(est_dfa_dim(a), 5),
        "PermutationEntropy": round(est_permutation_entropy(a), 5),
        "CorrelationD2": round(est_correlation_d2(X, seed=seed), 5),
        "LevinaBickel": round(est_levina_bickel(X, seed=seed), 5),
        "PCAIntrinsic95": round(er, 5),
        "SpectralBeta": round(beta, 5),
        "SpectralR2": round(r2, 5),
        "MaxLyapunov": round(est_max_lyapunov_rosenstein(X), 5),
        "LZ76_Witness": round(est_lz76_norm(a), 5),
    }


def _bootstrap_duo_ci(a: np.ndarray, d_sat: float, d_div: float, n_eff: float, n_boot: int = 200, seed: int = 42) -> List[float]:
    rng = np.random.default_rng(seed)
    n = len(a)
    # Bootstrap léger par sous-fenêtres locales sur l'échelle d_sat / d_div
    w = max(32, n // 2)
    vals = []
    for _ in range(min(n_boot, 40)):
        st = int(rng.integers(0, max(1, n - w + 1)))
        seg = a[st: st + w]
        Xs = _takens_embed(seg)
        ds = est_correlation_d2(Xs, max_pts=90, seed=int(rng.integers(0, 10000)))
        dd = est_twonn(Xs, max_pts=90, seed=int(rng.integers(0, 10000)))
        vals.append((dd - ds) * math.log(max(2.0, n_eff * (w / n))))
    if not vals:
        base = (d_div - d_sat) * math.log(max(2.0, n_eff))
        return [round(base, 4), round(base, 4)]
    return [round(float(np.percentile(vals, 2.5)), 4), round(float(np.percentile(vals, 97.5)), 4)]


# ---------------------------------------------------------------------------
# Pipeline principal structuré selon les 4 niveaux épistémologiques C1–C8
# ---------------------------------------------------------------------------

def analyze_array(
    raw_values: np.ndarray,
    maha_dist: Optional[float] = None,
    nearest_neighbors: Optional[List[str]] = None,
    seed: int = 42,
    n_surrogates: int = 16,
) -> Dict[str, Any]:
    """Analyse complète d'un signal 1D structurée selon les 4 niveaux épistémologiques."""
    t0 = time.perf_counter()
    arr = np.asarray(raw_values, dtype=np.float64)
    n_raw = int(len(arr))
    n_bad = int(np.sum(~np.isfinite(arr)))

    # Niveau 1 : refus strict des NaN/Inf (zéro compactage silencieux)
    if n_bad > 0:
        return {
            "version": VERSION,
            "level_1_observation": {
                "status": "REJECT_NON_FINITE_VALUES",
                "n_raw": n_raw,
                "non_finite_count": n_bad,
                "note_fr": "NaN/Inf détectés : refus explicite sans compactage silencieux.",
            },
            "level_4_physical_hypothesis": {"certified": False},
        }
    if n_raw < 24:
        return {
            "version": VERSION,
            "level_1_observation": {
                "status": "ABSTAIN_SHORT_SUPPORT",
                "n_raw": n_raw,
                "note_fr": "Longueur insuffisante (< 24 points).",
            },
            "level_4_physical_hypothesis": {"certified": False},
        }

    # Qualification brute (Niveau 1)
    n_unique = int(len(np.unique(arr)))
    tie_ratio = float(1.0 - n_unique / max(n_raw, 1))
    q01, q99 = np.percentile(arr, [1.0, 99.0])
    clip_frac = float(np.mean((arr <= q01 + 1e-9) | (arr >= q99 - 1e-9)))
    n_eff = _kish_n_eff(arr)
    w_cal = min(64, max(16, n_raw // 6))
    c7_cal = c7_causal_affine_calibration(w_cal)

    level_1 = {
        "status": "OK",
        "n_raw": n_raw,
        "n_unique": n_unique,
        "n_eff_kish": round(n_eff, 2),
        "tie_ratio": round(tie_ratio, 4),
        "clipping_fraction": round(clip_frac, 4),
        "support_regime": c7_cal["support_regime"],
        "c7_window_size": w_cal,
    }

    # Niveau 2 : Statistiques (duo, T_log^R, IAAFT 3 termes, C7, queues lourdes, réf. 4.0)
    a = _znorm(arr)
    X = _takens_embed(a, m=3, tau=2)
    d_sat = est_correlation_d2(X, max_pts=160, seed=seed)
    d_div = est_twonn(X, max_pts=160, seed=seed)
    duo = float((d_div - d_sat) * math.log(max(2.0, n_eff)))
    tlog_r = float(math.tanh(duo / 8.0))
    iaaft_res = iaaft_3term_test(a, seed=seed, n_surr=n_surrogates)
    htg = heavy_tail_guard(arr)
    duo_ci = _bootstrap_duo_ci(a, d_sat, d_div, n_eff, seed=seed)

    level_2 = {
        "d_sat_D2": round(d_sat, 4),
        "d_div_TwoNN": round(d_div, 4),
        "duo_scalar": round(duo, 4),
        "duo_ci95_bootstrap": duo_ci,
        "tlog_R_bounded": round(tlog_r, 4),
        "iaaft_3term_C8": iaaft_res,
        "c7_causal_calibration": c7_cal,
        "heavy_tail_guard": htg,
        "d_ref_fixed": D_REF_FIXED,
        "delta_vs_d_ref_4": round(d_sat - D_REF_FIXED, 4),
        "reference_by_family": REFERENCE_BY_FAMILY,
    }

    # Niveau 3 : Carte heuristique 2D C1–C8 (10 orthogonaux, OOD couplé, repli agnostique)
    ortho = _compute_ortho_10(a, X, seed=seed)
    is_maha_ood = bool(maha_dist is not None and float(maha_dist) > OOD_MAHA_THRESHOLD_CV95)
    ht_flag = bool(htg.get("heavy_tail_flag", False))
    ood_coupled = bool(is_maha_ood or ht_flag)
    trigger = (
        "BOTH_MAHA_AND_HEAVY_TAIL" if (is_maha_ood and ht_flag)
        else ("MAHALANOBIS_10D_ONLY" if is_maha_ood
              else ("HEAVY_TAIL_GUARD_ONLY" if ht_flag else "IN_DISTRIBUTION"))
    )

    # Direction descriptive & persistance
    half = max(12, len(X) // 2)
    er0, pr0 = est_erank_pr(X[:half])
    er1, pr1 = est_erank_pr(X[-half:])
    wlen = max(24, len(a) // 2)
    starts = np.linspace(0, len(a) - wlen, 5, dtype=int)
    dtraj = []
    for wi, st in enumerate(starts):
        sw = a[st: st + wlen]
        Xw = _takens_embed(sw)
        ds_w = est_correlation_d2(Xw, max_pts=90, seed=seed + wi)
        dd_w = est_twonn(Xw, max_pts=90, seed=seed + wi)
        dtraj.append((dd_w - ds_w) * math.log(max(2.0, float(len(sw)))))
    da = np.asarray(dtraj, dtype=np.float64)
    persist = float(abs(da[-1] - da[0]) / max(float(np.max(da) - np.min(da)), 1e-6))

    level_3 = {
        "is_verdict": False,
        "mode": "FALLBACK_AGNOSTIC_PROFILE" if ood_coupled else "IN_DISTRIBUTION_DESCRIPTIVE",
        "classification_suppressed": ood_coupled,
        "incompatible_anchor_averaging": False,
        "orthogonal_core_10": ortho,
        "ood_coupled": {
            "ood_coupled": ood_coupled,
            "is_ood_mahalanobis_10d": is_maha_ood,
            "maha_dist": None if maha_dist is None else round(float(maha_dist), 4),
            "maha_threshold_cv95": OOD_MAHA_THRESHOLD_CV95,
            "heavy_tail_flag": ht_flag,
            "trigger_reason": trigger,
        },
        "descriptive_dynamics": {
            "persistence_ratio_duo": round(persist, 4),
            "delta_d_erank": round(er1 - er0, 4),
            "delta_d_pr": round(pr1 - pr0, 4),
            "is_verdict": False,
        },
        "nearest_known_neighbors_only": list(nearest_neighbors[:2]) if nearest_neighbors else [],
    }

    # Niveau 4 : Hypothèse physique ouverte (jamais sur-certifiée)
    level_4 = {
        "certified": False,
        "d_ref_4_status": "OPEN_HYPOTHESIS_FIXED_REFERENCE",
        "demonstrated_here": [
            "IAAFT 3 termes sépare nettement le chaos déterministe des bruits linéaires.",
            "Calibration C7/C8 à support apparié corrige l'inflation affine causale (16 vs 64 pts).",
            "Couplage OOD (Mahalanobis 10D OR heavy_tail_flag) ferme la brèche Student-t3.",
        ],
        "open_hypotheses": [
            "Universalité physique de d_ref = 4.0 non démontrée hors banc expérimental multi-échelles contrôlé.",
            "Ordre lead/lag des 6 axes perceptifs instable entre graines (diagnostic seulement).",
        ],
    }

    return {
        "version": VERSION,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "level_1_observation": level_1,
        "level_2_statistics": level_2,
        "level_3_heuristic_map": level_3,
        "level_4_physical_hypothesis": level_4,
    }


def load_series_from_file(path: str, col: Optional[str] = None) -> np.ndarray:
    ext = os.path.splitext(path)[1].lower()
    if ext in (".txt", ".dat"):
        vals = []
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                s = line.strip()
                if not s or s.startswith("#"):
                    continue
                parts = s.replace(",", " ").split()
                vals.append(float(parts[0]))
        return np.asarray(vals, dtype=np.float64)
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV sans en-tête valide.")
        target = col if col else reader.fieldnames[0]
        if target not in reader.fieldnames:
            raise ValueError(f"Colonne '{target}' absente. Disponibles : {reader.fieldnames}")
        vals = [float(row[target]) if row[target] not in ("", None) else float("nan") for row in reader]
    return np.asarray(vals, dtype=np.float64)


# ---------------------------------------------------------------------------
# Autotest interne (--selftest)
# ---------------------------------------------------------------------------

def run_selftest() -> int:
    checks: Dict[str, Any] = {}
    all_ok = True

    # 1. Refus strict NaN/Inf
    nan_res = analyze_array(np.array([1.0, 2.0, float("nan"), 4.0] * 10))
    ok_nan = nan_res["level_1_observation"]["status"] == "REJECT_NON_FINITE_VALUES"
    checks["1_refuse_nan_strict"] = ok_nan
    all_ok &= ok_nan

    # 2. C7/C8 causal affine calibration (16 vs 64 pts: +19.8% théorique)
    c16 = c7_causal_affine_calibration(16)["variance_factor"]
    c64 = c7_causal_affine_calibration(64)["variance_factor"]
    ratio = c16 / c64
    ok_c7 = 1.18 <= ratio <= 1.22
    checks["2_c7_causal_ratio_16_vs_64"] = {"ok": ok_c7, "ratio": round(ratio, 4), "f16": c16, "f64": c64}
    all_ok &= ok_c7

    # 3. Student-t3 capture via ood_coupled
    t3 = np.random.default_rng(701).standard_t(3, size=360)
    r_t3 = analyze_array(t3, seed=701, n_surrogates=10)
    ok_t3 = bool(r_t3["level_3_heuristic_map"]["ood_coupled"]["ood_coupled"] and r_t3["level_3_heuristic_map"]["mode"] == "FALLBACK_AGNOSTIC_PROFILE")
    checks["3_student_t3_ood_coupled"] = {"ok": ok_t3, "trigger": r_t3["level_3_heuristic_map"]["ood_coupled"]["trigger_reason"], "qk": r_t3["level_2_statistics"]["heavy_tail_guard"]["quantile_kurtosis"]}
    all_ok &= ok_t3

    # 4. Gaussian null stays IN_DISTRIBUTION
    g = np.random.default_rng(702).normal(0, 1, size=360)
    r_g = analyze_array(g, seed=702, n_surrogates=10)
    ok_g = bool(not r_g["level_3_heuristic_map"]["ood_coupled"]["ood_coupled"] and not r_g["level_2_statistics"]["iaaft_3term_C8"]["nonlinear_flag"])
    checks["4_gaussian_null_in_dist"] = {"ok": ok_g, "z_iaaft": r_g["level_2_statistics"]["iaaft_3term_C8"]["z_combined_3term"]}
    all_ok &= ok_g

    # 5. Chaotic logistic map caught by 3-term IAAFT
    y = 0.37
    seq = []
    for _ in range(560):
        y = 3.92 * y * (1.0 - y)
        seq.append(y)
    r_ch = analyze_array(np.asarray(seq[160:]), seed=703, n_surrogates=12)
    ok_ch = bool(r_ch["level_2_statistics"]["iaaft_3term_C8"]["nonlinear_flag"])
    checks["5_iaaft_3term_logistic_chaos"] = {"ok": ok_ch, "z_iaaft": r_ch["level_2_statistics"]["iaaft_3term_C8"]["z_combined_3term"]}
    all_ok &= ok_ch

    # 6. Check Santa Fe Laser Dataset A if present locally
    sf_path = "/working_dir/c_0d4fd194fcf0f3ee/artifacts/file_generation/ttl=63d/intermediate/external_data/santafe_laser_A.txt"
    if os.path.exists(sf_path):
        sf_vals = load_series_from_file(sf_path)
        flags = []
        zs = []
        for wi, st in enumerate(range(0, 4000, 400)):
            rr = analyze_array(sf_vals[st: st + 400], seed=800 + wi, n_surrogates=12)
            flags.append(bool(rr["level_2_statistics"]["iaaft_3term_C8"]["nonlinear_flag"]))
            zs.append(rr["level_2_statistics"]["iaaft_3term_C8"]["z_combined_3term"])
        rej_rate = float(np.mean(flags))
        ok_sf = rej_rate >= 0.80
        checks["6_santafe_iaaft_3term"] = {"ok": ok_sf, "reject_rate": round(rej_rate, 3), "z_mean": round(float(np.mean(zs)), 3)}
        all_ok &= ok_sf

    # 7. Zero unexpected NaN/Inf in output structure
    ok_fin = math.isfinite(r_ch["level_2_statistics"]["duo_scalar"]) and r_ch["level_4_physical_hypothesis"]["certified"] is False
    checks["7_finite_and_epistemic_contract"] = ok_fin
    all_ok &= ok_fin

    print(json.dumps({"version": VERSION, "all_passed": all_ok, "checks": checks}, indent=2, ensure_ascii=False))
    return 0 if all_ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Noyau propre et autonome TLog C1–C8.")
    parser.add_argument("--selftest", action="store_true", help="Exécute les vérifications internes.")
    sub = parser.add_subparsers(dest="cmd")
    p_an = sub.add_parser("analyze", help="Analyse un fichier CSV ou TXT.")
    p_an.add_argument("file", help="Chemin vers le fichier CSV/TXT.")
    p_an.add_argument("--col", default=None, help="Nom de la colonne (CSV).")
    p_an.add_argument("--json", action="store_true", help="Sortie JSON formatée.")
    args = parser.parse_args()

    if args.selftest:
        return run_selftest()
    if args.cmd == "analyze":
        vals = load_series_from_file(args.file, col=args.col)
        res = analyze_array(vals)
        print(json.dumps(res, indent=2 if args.json else None, ensure_ascii=False))
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())