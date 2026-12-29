#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TLog_Core_C1_C8_v1_2.py — Noyau propre C1–C8 avec double garde TwoNN.
Version : 1.2.0-core-c1c8-dual-twonn-guards

Construit à partir de TLog_Core_C1_C8.py (1.0.0-core-c1c8-clean, inchangé) :
  1. Paire orthogonale à 2 voyants (`orthogonal_two_channel_alert`) :
     canal géométrique TLog vs canal amplitude/ralentissement C4, sans moyennage.
  2. Garde d'échelle / plancher de bruit pour TwoNN (`noise_floor_gate`) :
     détection `NOISE_FLOOR_DOMINATED` + exposition `D_hat_raw` et `D_hat_gated`.

Usage CLI :
  python3 TLog_Core_C1_C8_v1_1.py analyze <fichier.csv|.txt> [--col <nom>] [--json]
  python3 TLog_Core_C1_C8_v1_1.py --selftest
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

VERSION = "1.3.0-core-c1c8-calibrated-noise-gate"
PARENT_VERSION = "1.2.0-core-c1c8-dual-twonn-guards"
D_REF_FIXED = 4.0
OOD_MAHA_THRESHOLD_CV95 = 3.083
NOISE_FLOOR_SNR_THRESHOLD = 6.0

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
# Correctif 2 : Garde d'échelle / plancher de bruit pour TwoNN
# ---------------------------------------------------------------------------

def _estimate_ambient_noise_sigma(X: np.ndarray, noise_sigma: Optional[float] = None) -> float:
    """Estime l'écart-type du bruit ambiant isotrope via les plus petites valeurs propres PCA (tout m >= 2)."""
    if noise_sigma is not None:
        return max(0.0, float(noise_sigma))
    if X.ndim != 2 or X.shape[1] < 2 or X.shape[0] < 20:
        return 0.0
    Xc = X - np.mean(X, axis=0, keepdims=True)
    cov = np.cov(Xc, rowvar=False)
    evals = np.maximum(np.linalg.eigvalsh(cov), 0.0)
    k_tail = max(1, X.shape[1] // 3)
    tail_med = float(np.median(evals[:k_tail]))
    return math.sqrt(tail_med) if tail_med > 1e-12 else 0.0


def _assess_isotropic_noise_floor(X: np.ndarray) -> Dict[str, Any]:
    """Teste objectivement si la queue spectrale PCA est compatible avec un bruit isotrope dominant."""
    if X.ndim != 2 or X.shape[1] < 2 or X.shape[0] < 20:
        return {"is_isotropic": False, "tail_ratio": None, "tail_flatness": None, "next_step_ratio": None, "k_tail": 0}
    Xc = X - np.mean(X, axis=0, keepdims=True)
    cov = np.cov(Xc, rowvar=False)
    evals = np.maximum(np.linalg.eigvalsh(cov), 0.0)
    d = int(X.shape[1])
    k_tail = max(1, d // 3)
    tail = evals[:k_tail]
    tail_med = float(np.median(tail))
    top = float(evals[-1])
    tail_ratio = tail_med / (top + 1e-12)
    if k_tail < 2 or tail_med <= 1e-12:
        return {"is_isotropic": False, "tail_ratio": round(tail_ratio, 6), "tail_flatness": None, "next_step_ratio": None, "k_tail": k_tail}
    flatness = float(tail[0] / (tail[-1] + 1e-12))
    next_ev = float(evals[min(k_tail, d - 1)])
    next_step_ratio = float(next_ev / (tail[-1] + 1e-12))
    # Bruit isotrope dominant : plancher petit vs signal, queue plate multi-axes, sans décroissance en cascade
    is_iso = bool(tail_ratio <= 0.005 and flatness >= 0.30 and next_step_ratio <= 2.5)
    return {
        "is_isotropic": is_iso,
        "tail_ratio": round(tail_ratio, 6),
        "tail_flatness": round(flatness, 4),
        "next_step_ratio": round(next_step_ratio, 4),
        "k_tail": k_tail,
    }


def _twonn_from_distances(D: np.ndarray) -> float:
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




def _compute_spacing_stats(D: np.ndarray, X: np.ndarray) -> Dict[str, float]:
    """Statistiques de régularité d'espacement pour détecter les courbes 1D lisses exactes."""
    s = np.sort(D, axis=1)
    r1 = np.maximum(s[:, 0], 1e-12)
    r2 = np.maximum(s[:, 1], 1e-12)
    mu = np.sort(r2 / r1)
    mu_v = mu[np.isfinite(mu) & (mu > 1.0)]
    if len(mu_v) < 10:
        return {"median_mu": 1.0, "frac_mu_lt_105": 1.0, "frac_mu_lt_110": 1.0, "r2_pareto_fit": 0.0, "cv_step": 0.0}
    n = len(mu_v)
    F = np.arange(1, n + 1, dtype=np.float64) / (n + 1.0)
    cut = max(5, int(0.90 * n))
    xl = np.log(mu_v[:cut])
    yl = -np.log(1.0 - F[:cut])
    d_fit = float(np.dot(xl, yl) / (np.dot(xl, xl) + 1e-12))
    yhat = d_fit * xl
    r2 = 1.0 - float(np.sum((yl - yhat) ** 2) / (np.sum((yl - np.mean(yl)) ** 2) + 1e-12))
    cv_step = 0.0
    if X.ndim == 2 and len(X) >= 4:
        steps = np.linalg.norm(np.diff(X, axis=0), axis=1)
        cv_step = float(np.std(steps) / (np.mean(steps) + 1e-12))
    return {
        "median_mu": round(float(np.median(mu_v)), 4),
        "frac_mu_lt_105": round(float(np.mean(mu_v < 1.05)), 4),
        "frac_mu_lt_110": round(float(np.mean(mu_v < 1.10)), 4),
        "r2_pareto_fit": round(r2, 4),
        "cv_step": round(cv_step, 4),
    }


def _twonn_scale_decimated(D: np.ndarray, noise_floor_dist: float, snr_target: float, seed: int = 42) -> Tuple[float, int, float]:
    """TwoNN décimé à échelle propre : sous-échantillonne uniformément le nuage
    pour préserver la loi de Poisson homogène de r2/r1 tout en relevant median(r1)
    au-dessus du plancher de bruit."""
    n = D.shape[0]
    rng = np.random.default_rng(seed + 137)
    r_target = snr_target * noise_floor_dist
    best_d = 1.5
    best_m = n
    best_r1 = float(np.median(np.sort(D, axis=1)[:, 0]))
    for frac in (0.50, 0.35, 0.25, 0.16, 0.10, 0.06):
        m = int(round(n * frac))
        if m < 28:
            break
        # Moyenne sur 3 tirages indépendants pour réduire la variance de sous-échantillonnage
        ds, r1s = [], []
        for rep in range(3):
            idx = np.sort(rng.choice(n, size=m, replace=False))
            Dsub = D[np.ix_(idx, idx)].copy()
            np.fill_diagonal(Dsub, np.inf)
            r1_m = float(np.median(np.sort(Dsub, axis=1)[:, 0]))
            ds.append(_twonn_from_distances(Dsub))
            r1s.append(r1_m)
        mean_r1 = float(np.mean(r1s))
        best_d = float(np.mean(ds))
        best_m = m
        best_r1 = mean_r1
        if mean_r1 >= r_target:
            return float(np.clip(best_d, 0.2, 10.0)), best_m, best_r1
    return float(np.clip(best_d, 0.2, 10.0)), best_m, best_r1


def est_twonn_gated(
    X: np.ndarray,
    max_pts: int = 160,
    seed: int = 42,
    noise_sigma: Optional[float] = None,
    snr_threshold: float = NOISE_FLOOR_SNR_THRESHOLD,
) -> Dict[str, Any]:
    """TwoNN avec garde d'échelle / plancher de bruit.

    Expose toujours D_hat_raw et D_hat_gated sans jamais masquer le diagnostic.
    """
    rng = np.random.default_rng(seed)
    Xs = X[np.sort(rng.choice(len(X), size=max_pts, replace=False))] if len(X) > max_pts else X
    D = np.sqrt(_pairwise_sq_dists(Xs))
    np.fill_diagonal(D, np.inf)

    d_raw = _twonn_from_distances(D)
    s_nn = np.sort(D, axis=1)
    r1_med = float(np.median(s_nn[:, 0]))
    ambient_dim = int(Xs.shape[1]) if Xs.ndim == 2 else 1

    known_sigma = noise_sigma is not None
    sigma_est = _estimate_ambient_noise_sigma(Xs, noise_sigma=noise_sigma)
    iso_diag = _assess_isotropic_noise_floor(Xs)
    noise_floor_dist = math.sqrt(2.0 * ambient_dim) * sigma_est
    if noise_floor_dist < 1e-12:
        snr_nn = float("inf")
        dominated = False
    else:
        snr_nn = float(r1_med / noise_floor_dist)
        dominated = bool(snr_nn < snr_threshold)

    spacing_stats = _compute_spacing_stats(D, Xs)
    regular_1d_suspect = bool(
        (spacing_stats["median_mu"] < 1.12 and spacing_stats["frac_mu_lt_110"] > 0.45)
        or (spacing_stats["r2_pareto_fit"] < 0.90 and d_raw > 4.5)
    )

    can_decimate = bool(dominated and (known_sigma or iso_diag["is_isotropic"]))

    if can_decimate:
        r_min = snr_threshold * noise_floor_dist
        d_gated, n_eff_gated, r1_dec = _twonn_scale_decimated(
            D, noise_floor_dist=noise_floor_dist, snr_target=snr_threshold, seed=seed
        )
        noise_gate_mode = "DECIMATED_KNOWN_SIGMA" if known_sigma else "DECIMATED_ISOTROPIC_NOISE"
        if n_eff_gated < 28 or r1_dec < 0.65 * r_min:
            status = "NOISE_FLOOR_DOMINATED_ABSTAIN"
            d_gated = d_raw
            action = "ABSTAIN_AND_FLAG"
            reg_status = "NOISE_FLOOR_DOMINATED"
        else:
            status = "NOISE_FLOOR_DOMINATED"
            action = "SCALE_DECIMATED_TWONN"
            reg_status = "NOISE_FLOOR_DOMINATED"
    elif regular_1d_suspect:
        r_min = 0.0
        d_gated = None
        n_eff_gated = int(len(Xs))
        status = "NOISE_FLOOR_SUSPECT_DIAGNOSTIC_ONLY" if dominated else "CLEAN_SCALE"
        noise_gate_mode = "DIAGNOSTIC_ONLY" if dominated else "CLEAN_SCALE"
        action = "ABSTAIN_REGULAR_1D_CURVE"
        reg_status = "REGULAR_1D_SPACING_SUSPECT"
    elif dominated:
        # Bruit suspect mais non confirmé isotrope et sigma non fourni : zéro décimation destructive
        r_min = 0.0
        d_gated = d_raw
        n_eff_gated = int(len(Xs))
        status = "NOISE_FLOOR_SUSPECT_DIAGNOSTIC_ONLY"
        noise_gate_mode = "DIAGNOSTIC_ONLY"
        action = "FLAG_DIAGNOSTIC_ONLY"
        reg_status = "CLEAN_SPACING"
    else:
        r_min = 0.0
        d_gated = d_raw
        n_eff_gated = int(len(Xs))
        status = "CLEAN_SCALE"
        noise_gate_mode = "CLEAN_SCALE"
        action = "NONE"
        reg_status = "CLEAN_SPACING"

    return {
        "twonn_raw": round(d_raw, 4),
        "twonn_gated": None if d_gated is None else round(d_gated, 4),
        "D_hat_raw": round(d_raw, 4),
        "D_hat_gated": None if d_gated is None else round(d_gated, 4),
        "noise_floor_status": status,
        "noise_gate_mode": noise_gate_mode,
        "isotropic_noise_diag": iso_diag,
        "regular_spacing_status": reg_status,
        "spacing_stats": spacing_stats,
        "correction_action": action,
        "sigma_est": round(sigma_est, 6),
        "noise_floor_dist": round(noise_floor_dist, 6),
        "r1_median": round(r1_med, 6),
        "snr_nn": None if not math.isfinite(snr_nn) else round(snr_nn, 3),
        "snr_threshold": float(snr_threshold),
        "r_min_applied": round(r_min, 6),
        "effective_n_gated": int(n_eff_gated),
    }


def est_twonn(X: np.ndarray, max_pts: int = 160, seed: int = 42) -> float:
    return float(est_twonn_gated(X, max_pts=max_pts, seed=seed)["D_hat_raw"])


# ---------------------------------------------------------------------------
# Correctif 1 : Paire orthogonale à 2 voyants (zéro moyennage entre canaux)
# ---------------------------------------------------------------------------

def orthogonal_two_channel_alert(
    geo_value: float,
    geo_baseline: np.ndarray,
    amp_value: float,
    amp_baseline: np.ndarray,
    geo_z_threshold: float = 2.0,
    amp_z_threshold: float = 2.0,
    geo_label: str = "duo",
    amp_label: str = "var",
) -> Dict[str, Any]:
    """Paire orthogonale (canal géométrique TLog | canal amplitude/C4).

    Chaque canal est calibré exclusivement sur son propre pré-régime.
    Aucune moyenne ni combinaison linéaire entre les deux canaux.
    """
    gb = np.asarray(geo_baseline, dtype=np.float64)
    ab = np.asarray(amp_baseline, dtype=np.float64)
    g_mu, g_sd = float(np.mean(gb)), max(float(np.std(gb)), 1e-9)
    a_mu, a_sd = float(np.mean(ab)), max(float(np.std(ab)), 1e-9)

    geo_z = float((float(geo_value) - g_mu) / g_sd)
    amp_z = float((float(amp_value) - a_mu) / a_sd)
    geo_flag = bool(abs(geo_z) > geo_z_threshold)
    amp_flag = bool(abs(amp_z) > amp_z_threshold)

    if geo_flag and amp_flag:
        pair_state = "BOTH_CHANNELS"
    elif geo_flag:
        pair_state = "GEO_ONLY"
    elif amp_flag:
        pair_state = "AMP_ONLY"
    else:
        pair_state = "QUIET"

    return {
        "is_verdict": False,
        "channel_averaging": False,
        "geo_channel": {
            "primary_indicator": geo_label,
            "indicators_family": ["duo", "tlog_R", "d_erank", "iaaft_3"],
            "value": round(float(geo_value), 4),
            "baseline_mean": round(g_mu, 4),
            "baseline_std": round(g_sd, 4),
            "z_score": round(geo_z, 4),
            "z_threshold": round(float(geo_z_threshold), 4),
            "geo_flag": geo_flag,
        },
        "amp_channel_C4": {
            "primary_indicator": amp_label,
            "indicators_family": ["var", "rms", "ar1"],
            "value": round(float(amp_value), 4),
            "baseline_mean": round(a_mu, 4),
            "baseline_std": round(a_sd, 4),
            "z_score": round(amp_z, 4),
            "z_threshold": round(float(amp_z_threshold), 4),
            "amp_flag": amp_flag,
        },
        "geo_flag": geo_flag,
        "amp_flag": amp_flag,
        "pair_state": pair_state,
    }


# ---------------------------------------------------------------------------
# Les autres représentants orthogonaux (inchangés vs 1.0.0)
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
    F, used = [], []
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
    Xs = X[np.sort(rng.choice(n, size=max_pts, replace=False))] if n > max_pts else X
    D = np.sqrt(_pairwise_sq_dists(Xs))
    tri = D[np.triu_indices(len(Xs), k=1)]
    tri = tri[tri > 1e-10]
    if len(tri) < 20:
        return 1.0
    qs = np.unique(np.quantile(tri, [0.05, 0.10, 0.15, 0.22, 0.30, 0.40]))
    if len(qs) < 3:
        return 1.0
    C = np.array([float(np.mean(tri <= r)) for r in qs])
    ok = C > 0
    if np.sum(ok) < 2:
        return 1.0
    return float(np.clip(np.polyfit(np.log(qs[ok]), np.log(C[ok]), 1)[0], 0.2, 8.0))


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
        D[i, max(0, i - theiler): min(n, i + theiler + 1)] = np.inf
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
# IAAFT 3 termes
# ---------------------------------------------------------------------------

def iaaft_surrogate(x: np.ndarray, rng: np.random.Generator, max_iter: int = 20) -> np.ndarray:
    a = np.asarray(x, dtype=np.float64)
    n = len(a)
    sorted_a = np.sort(a)
    amp_target = np.abs(np.fft.rfft(a))
    s = a[rng.permutation(n)].copy()
    for _ in range(max_iter):
        phases = np.angle(np.fft.rfft(s))
        s_freq = np.fft.irfft(amp_target * np.exp(1j * phases), n=n)
        s = sorted_a[np.argsort(np.argsort(s_freq))]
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
# Gardes C7/C8 & queues lourdes
# ---------------------------------------------------------------------------

def c7_causal_affine_calibration(w: int) -> Dict[str, Any]:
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


def _bootstrap_duo_ci(a: np.ndarray, d_sat: float, d_div: float, n_eff: float, n_boot: int = 40, seed: int = 42) -> List[float]:
    rng = np.random.default_rng(seed)
    n = len(a)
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
    noise_sigma: Optional[float] = None,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    arr = np.asarray(raw_values, dtype=np.float64)
    n_raw = int(len(arr))
    n_bad = int(np.sum(~np.isfinite(arr)))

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

    # Niveau 1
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

    # Niveau 2 : intègre noise_floor_gate sur TwoNN
    a = _znorm(arr)
    X = _takens_embed(a, m=3, tau=2)
    d_sat = est_correlation_d2(X, max_pts=160, seed=seed)
    nfg = est_twonn_gated(X, max_pts=160, seed=seed, noise_sigma=noise_sigma)
    iaaft_res = iaaft_3term_test(a, seed=seed, n_surr=n_surrogates)
    htg = heavy_tail_guard(arr)
    if nfg["twonn_gated"] is None:
        d_div = None
        duo = None
        tlog_r = None
        duo_ci = None
        duo_status = "ABSTAINED_REGULAR_1D_SPACING"
    else:
        d_div = float(nfg["twonn_gated"])
        duo = float((d_div - d_sat) * math.log(max(2.0, n_eff)))
        tlog_r = float(math.tanh(duo / 8.0))
        duo_ci = _bootstrap_duo_ci(a, d_sat, d_div, n_eff, seed=seed)
        duo_status = "OK"

    level_2 = {
        "d_sat_D2": round(d_sat, 4),
        "d_div_TwoNN": None if d_div is None else round(d_div, 4),
        "duo_status": duo_status,
        "noise_floor_gate": nfg,
        "regular_spacing_1d_gate": {
            "regular_spacing_status": nfg["regular_spacing_status"],
            "spacing_stats": nfg["spacing_stats"],
            "twonn_raw": nfg["twonn_raw"],
            "twonn_gated": nfg["twonn_gated"],
        },
        "duo_scalar": None if duo is None else round(duo, 4),
        "duo_ci95_bootstrap": duo_ci,
        "tlog_R_bounded": None if tlog_r is None else round(tlog_r, 4),
        "iaaft_3term_C8": iaaft_res,
        "c7_causal_calibration": c7_cal,
        "heavy_tail_guard": htg,
        "d_ref_fixed": D_REF_FIXED,
        "delta_vs_d_ref_4": round(d_sat - D_REF_FIXED, 4),
        "reference_by_family": REFERENCE_BY_FAMILY,
    }

    # Niveau 3 : ajoute orthogonal_two_channel_alert (sans moyennage)
    ortho = _compute_ortho_10(a, X, seed=seed)
    is_maha_ood = bool(maha_dist is not None and float(maha_dist) > OOD_MAHA_THRESHOLD_CV95)
    ht_flag = bool(htg.get("heavy_tail_flag", False))
    ood_coupled = bool(is_maha_ood or ht_flag)
    trigger = (
        "BOTH_MAHA_AND_HEAVY_TAIL" if (is_maha_ood and ht_flag)
        else ("MAHALANOBIS_10D_ONLY" if is_maha_ood
              else ("HEAVY_TAIL_GUARD_ONLY" if ht_flag else "IN_DISTRIBUTION"))
    )

    half = max(12, len(X) // 2)
    er0, pr0 = est_erank_pr(X[:half])
    er1, pr1 = est_erank_pr(X[-half:])
    wlen = max(24, len(a) // 2)
    starts = np.linspace(0, len(a) - wlen, 5, dtype=int)
    dtraj, vtraj = [], []
    for wi, st in enumerate(starts):
        sw_raw = arr[st: st + wlen]
        sw = a[st: st + wlen]
        Xw = _takens_embed(sw)
        ds_w = est_correlation_d2(Xw, max_pts=90, seed=seed + wi)
        dd_w = est_twonn(Xw, max_pts=90, seed=seed + wi)
        dtraj.append((dd_w - ds_w) * math.log(max(2.0, float(len(sw)))))
        vtraj.append(float(np.var(sw_raw)))
    da = np.asarray(dtraj, dtype=np.float64)
    va = np.asarray(vtraj, dtype=np.float64)
    persist = float(abs(da[-1] - da[0]) / max(float(np.max(da) - np.min(da)), 1e-6))

    two_ch = orthogonal_two_channel_alert(
        geo_value=float(da[-1]),
        geo_baseline=da[:3],
        amp_value=float(va[-1]),
        amp_baseline=va[:3],
        geo_z_threshold=2.0,
        amp_z_threshold=2.0,
    )

    level_3 = {
        "is_verdict": False,
        "mode": "FALLBACK_AGNOSTIC_PROFILE" if ood_coupled else "IN_DISTRIBUTION_DESCRIPTIVE",
        "classification_suppressed": ood_coupled,
        "incompatible_anchor_averaging": False,
        "orthogonal_two_channel_alert": two_ch,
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

    level_4 = {
        "certified": False,
        "d_ref_4_status": "OPEN_HYPOTHESIS_FIXED_REFERENCE",
        "demonstrated_here": [
            "IAAFT 3 termes sépare nettement le chaos déterministe des bruits linéaires.",
            "Calibration C7/C8 à support apparié corrige l'inflation affine causale (16 vs 64 pts).",
            "Couplage OOD (Mahalanobis 10D OR heavy_tail_flag) ferme la brèche Student-t3.",
            "Paire orthogonale 2 voyants (geo | amp/C4) sans moyennage exposée en mode diagnostic.",
            "Garde plancher de bruit TwoNN détecte les régimes NOISE_FLOOR_DOMINATED.",
        ],
        "open_hypotheses": [
            "Universalité physique de d_ref = 4.0 non démontrée hors banc expérimental multi-échelles contrôlé.",
            "Ordre lead/lag des 6 axes perceptifs instable entre graines (diagnostic seulement).",
        ],
    }

    return {
        "version": VERSION,
        "parent_version": PARENT_VERSION,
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
                vals.append(float(s.replace(",", " ").split()[0]))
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
# Autotest interne (--selftest : 7 checks de 1.0.0 + 2 nouveaux checks = 9/9)
# ---------------------------------------------------------------------------

def run_selftest() -> int:
    checks: Dict[str, Any] = {}
    all_ok = True

    # 1..7 : checks hérités de 1.0.0
    nan_res = analyze_array(np.array([1.0, 2.0, float("nan"), 4.0] * 10))
    ok_nan = nan_res["level_1_observation"]["status"] == "REJECT_NON_FINITE_VALUES"
    checks["1_refuse_nan_strict"] = ok_nan
    all_ok &= ok_nan

    c16 = c7_causal_affine_calibration(16)["variance_factor"]
    c64 = c7_causal_affine_calibration(64)["variance_factor"]
    ratio = c16 / c64
    ok_c7 = 1.18 <= ratio <= 1.22
    checks["2_c7_causal_ratio_16_vs_64"] = {"ok": ok_c7, "ratio": round(ratio, 4), "f16": c16, "f64": c64}
    all_ok &= ok_c7

    t3 = np.random.default_rng(701).standard_t(3, size=360)
    r_t3 = analyze_array(t3, seed=701, n_surrogates=10)
    ok_t3 = bool(r_t3["level_3_heuristic_map"]["ood_coupled"]["ood_coupled"] and r_t3["level_3_heuristic_map"]["mode"] == "FALLBACK_AGNOSTIC_PROFILE")
    checks["3_student_t3_ood_coupled"] = {"ok": ok_t3, "trigger": r_t3["level_3_heuristic_map"]["ood_coupled"]["trigger_reason"], "qk": r_t3["level_2_statistics"]["heavy_tail_guard"]["quantile_kurtosis"]}
    all_ok &= ok_t3

    g = np.random.default_rng(702).normal(0, 1, size=360)
    r_g = analyze_array(g, seed=702, n_surrogates=10)
    ok_g = bool(not r_g["level_3_heuristic_map"]["ood_coupled"]["ood_coupled"] and not r_g["level_2_statistics"]["iaaft_3term_C8"]["nonlinear_flag"])
    checks["4_gaussian_null_in_dist"] = {"ok": ok_g, "z_iaaft": r_g["level_2_statistics"]["iaaft_3term_C8"]["z_combined_3term"]}
    all_ok &= ok_g

    y = 0.37
    seq = []
    for _ in range(560):
        y = 3.92 * y * (1.0 - y)
        seq.append(y)
    r_ch = analyze_array(np.asarray(seq[160:]), seed=703, n_surrogates=12)
    ok_ch = bool(r_ch["level_2_statistics"]["iaaft_3term_C8"]["nonlinear_flag"])
    checks["5_iaaft_3term_logistic_chaos"] = {"ok": ok_ch, "z_iaaft": r_ch["level_2_statistics"]["iaaft_3term_C8"]["z_combined_3term"]}
    all_ok &= ok_ch

    sf_path = "/working_dir/c_0d4fd194fcf0f3ee/artifacts/file_generation/ttl=63d/intermediate/external_data/santafe_laser_A.txt"
    if os.path.exists(sf_path):
        sf_vals = load_series_from_file(sf_path)
        flags, zs = [], []
        for wi, st in enumerate(range(0, 4000, 400)):
            rr = analyze_array(sf_vals[st: st + 400], seed=800 + wi, n_surrogates=12)
            flags.append(bool(rr["level_2_statistics"]["iaaft_3term_C8"]["nonlinear_flag"]))
            zs.append(rr["level_2_statistics"]["iaaft_3term_C8"]["z_combined_3term"])
        rej_rate = float(np.mean(flags))
        ok_sf = rej_rate >= 0.80
        checks["6_santafe_iaaft_3term"] = {"ok": ok_sf, "reject_rate": round(rej_rate, 3), "z_mean": round(float(np.mean(zs)), 3)}
        all_ok &= ok_sf

    ok_fin = math.isfinite(r_ch["level_2_statistics"]["duo_scalar"]) and r_ch["level_4_physical_hypothesis"]["certified"] is False
    checks["7_finite_and_epistemic_contract"] = ok_fin
    all_ok &= ok_fin

    # 8. Correctif 1 : Paire orthogonale 2 voyants (zéro moyennage, 4 états valides)
    p_quiet = orthogonal_two_channel_alert(1.0, np.array([0.8, 1.0, 1.2]), 2.0, np.array([1.8, 2.0, 2.2]))
    p_geo = orthogonal_two_channel_alert(5.0, np.array([0.8, 1.0, 1.2]), 2.0, np.array([1.8, 2.0, 2.2]))
    p_amp = orthogonal_two_channel_alert(1.0, np.array([0.8, 1.0, 1.2]), 5.0, np.array([1.8, 2.0, 2.2]))
    p_both = orthogonal_two_channel_alert(5.0, np.array([0.8, 1.0, 1.2]), 5.0, np.array([1.8, 2.0, 2.2]))
    ok_2ch = (
        p_quiet["pair_state"] == "QUIET"
        and p_geo["pair_state"] == "GEO_ONLY"
        and p_amp["pair_state"] == "AMP_ONLY"
        and p_both["pair_state"] == "BOTH_CHANNELS"
        and p_both["channel_averaging"] is False
        and p_both["is_verdict"] is False
    )
    checks["8_orthogonal_two_channel_pair"] = {"ok": ok_2ch, "states": [p_quiet["pair_state"], p_geo["pair_state"], p_amp["pair_state"], p_both["pair_state"]]}
    all_ok &= ok_2ch

    # 9. Correctif 2 : Garde plancher de bruit TwoNN (déclenche sur D=2 bruité, muet sur D=2 propre)
    rng_nf = np.random.default_rng(909)
    Q2, _ = np.linalg.qr(rng_nf.normal(size=(10, 2)))
    U2 = rng_nf.uniform(-1.0, 1.0, size=(1280, 2))
    X_clean = (U2 @ Q2.T)
    X_noisy = (U2 @ Q2.T) + 0.08 * np.sin(1.8 * (U2 @ Q2.T)) + 0.005 * rng_nf.normal(size=(1280, 10))
    ng_clean = est_twonn_gated(X_clean, max_pts=1280, seed=909)
    ng_noisy = est_twonn_gated(X_noisy, max_pts=1280, seed=909)
    ok_nf = (ng_clean["noise_floor_status"] == "CLEAN_SCALE") and ng_noisy["noise_floor_status"].startswith("NOISE_FLOOR_DOMINATED")
    checks["9_twonn_noise_floor_gate"] = {
        "ok": ok_nf,
        "clean_status": ng_clean["noise_floor_status"],
        "noisy_status": ng_noisy["noise_floor_status"],
        "noisy_snr_nn": ng_noisy["snr_nn"],
        "noisy_d_raw": ng_noisy["D_hat_raw"],
        "noisy_d_gated": ng_noisy["D_hat_gated"],
    }
    all_ok &= ok_nf

    # 10. Garde 2 : détection courbe 1D lisse quasi-uniforme (abstention propre, zéro fake 10.0)
    t_lin = np.linspace(0.4, 1.8, 81)
    y_smooth = np.tanh(3.0 * (t_lin - 1.0))
    r_sm = analyze_array(y_smooth, seed=1001, n_surrogates=8)
    ok_sm = (
        r_sm["level_2_statistics"]["regular_spacing_1d_gate"]["regular_spacing_status"] == "REGULAR_1D_SPACING_SUSPECT"
        and r_sm["level_2_statistics"]["d_div_TwoNN"] is None
        and r_sm["level_2_statistics"]["duo_scalar"] is None
    )
    checks["10_regular_spacing_1d_curve_abstain"] = {
        "ok": ok_sm,
        "status": r_sm["level_2_statistics"]["regular_spacing_1d_gate"]["regular_spacing_status"],
        "twonn_raw": r_sm["level_2_statistics"]["regular_spacing_1d_gate"]["twonn_raw"],
        "twonn_gated": r_sm["level_2_statistics"]["regular_spacing_1d_gate"]["twonn_gated"],
    }
    all_ok &= ok_sm

    # 11. Garde 2 : zéro faux déclenchement sur variété 3D propre sans bruit
    rng_3d = np.random.default_rng(1002)
    Q3, _ = np.linalg.qr(rng_3d.normal(size=(10, 3)))
    X3 = rng_3d.uniform(-1.0, 1.0, size=(640, 3)) @ Q3.T
    ng3 = est_twonn_gated(X3, max_pts=640, seed=1002)
    ok_3d = (ng3["regular_spacing_status"] == "CLEAN_SPACING" and ng3["twonn_gated"] is not None and 2.4 <= ng3["twonn_gated"] <= 3.6)
    checks["11_clean_3d_manifold_no_false_trigger"] = {
        "ok": ok_3d,
        "status": ng3["regular_spacing_status"],
        "twonn_gated": ng3["twonn_gated"],
        "r2_pareto": ng3["spacing_stats"]["r2_pareto_fit"],
    }
    all_ok &= ok_3d

    # 12. Garde 1 v1.3 : évalué proprement à m=3 (plus de coupure figée m >= 4)
    rng_m3 = np.random.default_rng(1301)
    t_m3 = np.linspace(0.0, 20.0, 400)
    sig_m3 = np.sin(t_m3) + 0.35 * rng_m3.normal(size=400)
    X_m3 = _takens_embed(_znorm(sig_m3), m=3, tau=2)
    ng_m3 = est_twonn_gated(X_m3, max_pts=200, seed=1301)
    ok_m3 = (
        ng_m3["sigma_est"] > 0.0
        and ng_m3["noise_gate_mode"] == "DIAGNOSTIC_ONLY"
        and ng_m3["noise_floor_status"] == "NOISE_FLOOR_SUSPECT_DIAGNOSTIC_ONLY"
        and ng_m3["correction_action"] == "FLAG_DIAGNOSTIC_ONLY"
        and ng_m3["twonn_gated"] == ng_m3["twonn_raw"]
    )
    checks["12_v13_m3_evaluated_diagnostic_only"] = {
        "ok": ok_m3,
        "sigma_est": ng_m3["sigma_est"],
        "mode": ng_m3["noise_gate_mode"],
        "status": ng_m3["noise_floor_status"],
    }
    all_ok &= ok_m3

    # 13. Garde 1 v1.3 : noise_sigma explicite déclenche DECIMATED_KNOWN_SIGMA
    ng_ks = est_twonn_gated(X_noisy, max_pts=1280, seed=909, noise_sigma=0.005)
    ok_ks = (ng_ks["noise_gate_mode"] == "DECIMATED_KNOWN_SIGMA" and ng_ks["correction_action"] == "SCALE_DECIMATED_TWONN")
    checks["13_v13_known_sigma_decimates"] = {
        "ok": ok_ks,
        "mode": ng_ks["noise_gate_mode"],
        "d_raw": ng_ks["D_hat_raw"],
        "d_gated": ng_ks["D_hat_gated"],
    }
    all_ok &= ok_ks

    # 14. Garde 1 v1.3 : mode aveugle sur bruit isotrope réel (D=2 dans R^10) déclenche DECIMATED_ISOTROPIC_NOISE
    ok_iso = (ng_noisy["noise_gate_mode"] == "DECIMATED_ISOTROPIC_NOISE" and ng_noisy["correction_action"] == "SCALE_DECIMATED_TWONN")
    checks["14_v13_blind_isotropic_noise_decimates"] = {
        "ok": ok_iso,
        "mode": ng_noisy["noise_gate_mode"],
        "iso_diag": ng_noisy["isotropic_noise_diag"],
        "d_raw": ng_noisy["D_hat_raw"],
        "d_gated": ng_noisy["D_hat_gated"],
    }
    all_ok &= ok_iso

    print(json.dumps({"version": VERSION, "all_passed": all_ok, "n_passed": sum(1 for v in checks.values() if (v is True or (isinstance(v, dict) and v.get("ok")))), "n_total": len(checks), "checks": checks}, indent=2, ensure_ascii=False))
    return 0 if all_ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Noyau propre TLog C1–C8 v1.1.")
    parser.add_argument("--selftest", action="store_true", help="Exécute les vérifications internes (9/9).")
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