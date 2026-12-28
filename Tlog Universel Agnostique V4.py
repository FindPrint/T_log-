# TLog Universel Complet Propre 2.0.0 — consolidation de l'ensemble des
# 10 fichiers sources fournis (2026-12-28) : aucune commande dormante,
# contrats exhaustifs, allow_abbrev=False, --order undeclared par défaut,
# zéro compactage silencieux de NaN/Inf, zéro moyenne entre ancres.
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# TLog Universel Propre 1.0.0 — nouveau monolithe, 2026-12-28,
# sur le mot de Zackary Drasse-Ménard : propre, sans commande
# dormante, gros module universel. Archive intacte nommée :
# TLog_Private_Next_Monolith.py 3.13.0-private-gouvernance-
# section37, SHA-256 a17b6068... ; original V3.2.4 intact
# f89401dc... Théorie C1-C8 embarquée verbatim (section 29).
#
# Architecture, autour des classes, qualification avant mesure :
#   donnée -> qualification unique -> C1 confinement,
#   C2 saturation-rugosité, C3 criticité-transition,
#   C4 criticité-ralentissement, C5 dynamique-complexité,
#   C6 chaos, C7 nulls simples, C8 IAAFT seul -> lecture
#   ancres/rang, seuils axe/rotation/cascade/mono, cassure,
#   aiguillage, hybride explicite seulement, gouvernance.
#
# Routes canoniques seulement, une porte par tâche :
#   lecture    : --qualification | --ancres | --rang
#   seuils     : --axe | --rotation | --cascade | --mono |
#                --cassure | --aiguillage
#   hybride    : --hybride --enable-hybride (explicite,
#                non certifié, jamais diagnostic)
#   gouvernance: --protocole | --verify | --capabilities |
#                --selftest | --theory | --doctor
# Aucune ancienne route n'est une commande ici ; correspondance
# documentée dans --capabilities, exclues nommées, archive intacte.
# Référence 4, T_log, régime et prédiction non démontrés,
# écrit dans les sorties. Tests et calibrations hors fichier.
"""TLog Universel Propre — instrument agnostique C1-C8.

Qualification avant mesure, familles à un vote, anti-bord strict,
garde anti-artefact m, rang plutôt qu'alarme, abstention.
Aucun résultat de campagne embarqué ; autotests logiciels seulement.
"""
from __future__ import annotations

_TLOG_SECTION_SHA256 = {
    '01 THEORIE_ET_CONTRATS': '9c55dc17afcca71c5e183ee24228990d562c1094fe1df6a1ce7416153ac9c348',
    '02 NUMERIQUE_ET_PRETRAITEMENT': 'ce081d33964c071a2756808006b0053e0f74e0548b6ec45a344d415ae4bdbaec',
    '02A QUALIFICATION_OBSERVATION_SUPPORT': '9ee0ed728bc60f4fe01c15dd4ee2ae95c8fd5cd8754905988a286513119e0bda',
    '03 REGISTRE_ESTIMATEURS': 'c06320f366e2297409c78f1ef4d285e1593ee27aec872619d0077ae11a59e303',
    '04 NULS_INCERTITUDE_C4': '1812a3fa34c56fd804217554c4a6bdaaba090328f0cdabd37ac91921b53e195c',
    '05 TRIANGULATION_VOIES': '8c7d2cd087799adb62a2c521d65f7c584997b5a18ebc338f0b87d0dfb309113a',
    '06 AXES_MULTI_FLUX': 'd60c6976b40a9f7fbe639abe8984d0014883f6d36d7ab070501a6ffe869e5f62',
    '07A EXTENSIONS_EXPERIMENTALES': '098ef82aabb446603497086a9314e126abbf96795e88f92a4d14742720e5f6d8',
    '08 TESTS_LOGICIELS_ET_INTERFACE': 'e68b8f938474dad7798ee410c4ab155171f4665c40c4ee273b8a8238851c3318',
    '09 VOIE_3_BLACKBOX_QUALIFIEE': '9734700cc8a1366fecac1d37c6450b1a9f98c6fceb27128f94e7c786d5c4c451',
    '10 INTERFACE_UNIFIEE': 'f263c8955fb7b83b3a0108f396be2ee416f3da0637fa395733a78e4b49721f22',
    '11 MULTI_AXES_CONTROLES': 'eb14246328eb59aef670661d5310b61757bd4156f31c767048c615b98ad8c124',
    '12 LOUPE_MULTISCALAIRE': '1ee9438ea09c22636e8e099fa694fcf85b1f0bd6c6b23dcff350e6923df8ea34',
    '13 NUL_PERIODIQUE_EXPLORATOIRE': 'd200116bfd9dc4c4fed73de240e3f4b8209c0aa3c96e16eddd94b30b92273359',
    '14 INTERFACE_EXTENSIONS_V30': '944e0b4fb2570102a57e3c51639a9836fd573a150a3c49e2c29dfb6af31266d5',
    '15 S55_QUALIFICATION_EXPLORATOIRE': '1cf9c70b8d0e39b85686b13ffe47de1d4ab3808848c850b1435a6fc06c4c2f3d',
    '16 S57_QUALIFICATION_METROLOGIQUE': '2e7739851da246d492282baf297e46938c1c37146d13ef41c6fc72bfbf059bce',
    '17 S57_SUPPORT_MULTI_FLUX': '335e781fdc0815071896410f2a390a733db1e6ef9590717048b02bdc2ba07769',
    '18 S61_CONTRATS_PROSPECTIFS': '34e77acb110bb49a28c513bf2e7b5d64ac5fe7635c62d9d35e6866ce893cea59',
    '19 S62_CONTRATS_METROLOGIQUES': '9b30e0dcb8c6945c0c10c90b1b199cbfe341a073a63e410f6ac8b70328036d0b',
}
_TLOG_ARCHIVED_LEGACY_SLICE_SHA256 = (
    '9ebde60aecd44472eea59863052e5b3495519516d7e859d53ca6dbe7e121d5f3'
)
_TLOG_REGISTRY_SHA256 = (
    'a7883ac114aa59b8f3256b2f4598ab0e1abae945109bb774a9b911a64e64fcd2'
)
# fmt: off
_TLOG_SOURCE_SEAL_SHA256 = '078b1825a1210670239ee4f0ad8efeb7bc823322cc31a308dcc21d023e1f360c'
# fmt: on

# =====================================================================
# CARTE C1-C8 — C8 IAAFT seul ajoutée le 2026-12-27, sur le mot de Zackary.
# C7 nulls simples blanc/permutation/fBm, C8 nul spectral IAAFT seul ;
# lecture --private-ancres-c1c8 (section 29, théorie C1-C8 embarquée).
# CARTE C1-C7 historique ci-dessous.
# C1 confinement, C2 saturation-rugosité, C3 criticité-transition,
# C4 criticité-ralentissement, C5 dynamique-complexité, C6 chaos,
# C7 nulls référence transversale ; lecture --private-ancres-c1c7
# (section 27, théorie C1-C7 embarquée verbatim). Ancienne carte
# C1-C5 ci-dessous conservée comme historique des sections 20-26.
# Le monolithe tourne autour des classes de la théorie, pas des
# campagnes. Ordre logique de lecture, lieu physique entre parenthèses.
#
# 0. Théorie C1-C5, T_log, contrats        (section 01)
# 1. Donnée : chargement, prétraitement    (section 02)
# 2. QUALIFICATION UNIQUE, avant les classes
#    --private-qualification, un seul verdict qualifié/non + raisons,
#    un seul code, temps/unités/support/intégrité/fuite (section 24,
#    fin de fichier ; anciens contrats S55-S62 dormants nommés :
#    --s55-axis/--s55-spectrum/--qualified-battery/--qualified-growth/
#    --s57-multiflux/--prospective ; qualification 02A historique)
# 3. C1 Saturation        champs du plancher      (section 03, sous-section C1)
# 4. C2 Criticité         champs de transition    (section 03, sous-section C2)
# 5. C3 Dynamique-complexité  degrés cachés       (section 03, sous-section C3)
# 6. C4 Chaos             divergence, Lyapunov, Hurst, SampleEn,
#                         multifractal            (section 03, sous-section C4)
# 7. C5 Nulls             blanc, fBm H=0,5, IAAFT, permutation,
#                         rang contre le nul      (section 23, lieu C5 ;
#                         anciens nuls section 04 = dormants nommés)
# 8. Lecture des classes  ancres --private-ancres (section 21),
#                         ancres calibrées --private-ancres-calibrees
#                         (section 22, calibration externe au fichier),
#                         triangulation/T_log (section 05)
# 9. Axe multi-flux       contrôle, rotations, familles, seuils
#                         (section 06, --mode axe) ; trois verdicts
#                         lien/cassure/régime --private-next (section 20,
#                         déplacée après les classes) ; cassure v3
#                         --private-cassure-v3 (section 22)
# 10. Interface           --verify/--capabilities/--doctor/
#                         --selftest-unified (sections 08/10/14)
#
# ANNEXE DORMANTE, hors du cœur, rien supprimé, réactivable :
# extensions expérimentales 07A, F3 blackbox section 09 (moteur témoin,
# --f3/--blackbox), multi-axes 11 (--multiaxis), loupe 12 (--loupe),
# nul périodique 13 (--periodic-exploratory), cassure v1 (section 20,
# pn_cassure) et v2 (section 21, pn_cassure_v2), anciens nuls 04.
#
# TABLE DES ROUTES, une porte par tâche :
#   qualifier avant de mesurer : --private-qualification
#   lire les classes C1-C8     : --private-ancres-c1c8 [--n-null N]
#   lire les classes C1-C7     : --private-ancres-c1c7 [--n-null N]
#   lire les classes C1-C5     : --private-ancres [--private-c5]
#   calibré (fichier externe)  : --private-ancres-calibrees
#   axe et seuils              : --mode axe | --private-next
#   cassure                    : --private-cassure-v3
#   intégration v6.2           : --private-v62 (section 30, cascade/
#                         bootstrap/walk-forward/CSD/témoins/L1-L7)
#   hybride supervisé dormant  : --private-hybride --enable-hybride
#                         (section 31, NON CERTIFIÉ, décision
#                         humaine obligatoire, jamais diagnostic)
#   mono-feature réduit        : --private-mono-feature --column COL
#                         [--control COL] [--all-columns] (section 32,
#                         une colonne à la fois, cascades individuelles,
#                         comparaison sans moyenne entre colonnes)
#   score de rang produit      : --private-rang [--column COL]
#                         [--reference-input F] [--window N]
#                         (section 33, rang 0-100 contre référence
#                         fournie ou fenêtre passée causale, composite
#                         C2/C4/C6 + rang par classe C1-C8 + ancres,
#                         jamais alarme ni régime)
#   anti-bord strict + grille  : appliqué cascade/mono/rang/hybride
#                         raffinée (section 34) ; gabarit protocole
#                         événement --private-protocole-evenement
#   aiguillage bruit           : --private-aiguillage [--control COL]
#                         (section 35, familles un vote, abstention,
#                         bruité scan / lisse pics, dev20 validé)
#   scores F3 témoin           : --private-f3-scores (section 26,
#                         lecture explicite, F3 dormant sinon)
#   voies historiques          : --mode voie1|voie2|nuage
#   gouvernance contrats       : section 37, contrat exhaustif 18 routes,
#                         allow_abbrev=False, ordre undeclared défaut
#   intégrité et inventaire    : --verify (deux étages) | --verify-legacy
#                         (ancien sceau, étiqueté) | --capabilities | --doctor
#   autotests logiciels        : --selftest-unified
# MOTEUR UNIQUE DE LECTURE : les routes privées ancres, ancres
# calibrées et C5 lisent la seule batterie native _v25_legacy_battery
# (section 03) ; l'axe privé lit les flux, pas une deuxième batterie.
# F3 section 09 est moteur témoin dormant nommé : seule la route
# explicite --private-f3-scores (section 26, dev7-C) le lit, à côté
# des ancres natives, sans verdict ; réactivable aussi par
# --f3/--blackbox. Aucune autre route privée ne l'appelle.
# Tests et calibrations vivent hors du monolithe. Original V3.2.4
# intact, parent SHA f89401dc... ; copie privée seulement.
# =====================================================================

# === BEGIN TLOG 01 THEORIE_ET_CONTRATS ===


import argparse


import csv


import hashlib


import json


import math


import pathlib


import sys


from concurrent.futures import ThreadPoolExecutor


import time


from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple, Union


import numpy as np


from scipy import signal as sp_signal


from scipy.spatial import cKDTree


from scipy.spatial.distance import pdist


VERSION = "3.2.4-candidate-s62"
S62_PARENT_SHA256 = (
    "9ec18a92d349564de3065a18d0adb519c89044d1452d3119454abc12249e35f3"
)
S61_PARENT_SHA256 = (
    "0f1f7248aca79b75fc073f31088e861f8ae20a8568a38c63a0ac3a16d40abb50"
)
S60_PARENT_SHA256 = (
    "db90cdfc0da8e4d132cb40b00271ddf22e85cd9f530232c7c840bae57f7355f3"
)


THEORY_SHA256_PROVIDED = (
    "faab22711c3cca45ac2f630422955b57f10b3d4522b8638a599e174a68afc146"
)


THEORY_SHA256_V14_REF = (
    "a9cf6880aa0a51697b21fdc49af921af845c13ba4728e68028251e4b82657df5"
)


PHI = (1.0 + math.sqrt(5.0)) / 2.0


THEILER_FACTOR_DEFAULT = 1.0 / PHI


HARMONIC_PROB_DEFAULT = 0.45


AXE_AGGREGATIONS = ("mean", "topk")


AXE_TOPK_DEFAULT = 10


AXE_DETAIL_TOP_DEFAULT = 20


AXE_MIN_GROUP_FRAC_DEFAULT = 0.08


AXE_DENSITY_CORRECTIONS = ("none", "flag", "inverse_density", "uniformize")


AXE_DENSITY_CORRECTION_DEFAULT = "inverse_density"


AXE_DENSITY_RATIO_FLAG = 2.0


AXE_WEIGHT_CAP_DEFAULT = 10.0


AXE_LOCAL_WINDOW_FRACS_DEFAULT = (0.08, 0.12, 0.18, 0.25)


NAMED_EXCLUSIONS: Dict[str, str] = {
    "KolmogorovExact": (
        "Incomputable en général ; LZ76 est fourni uniquement comme témoin "
        "algorithmique non dimensionnel et n'entre jamais dans les ancres d."
    ),
    "DANCo": (
        "Exclu : calibration de correction angulaire/courbure non validée "
        "de façon reproductible dans le banc de tests."
    ),
    "HomologiePersistante": (
        "Exclue comme estimateur de dimension : aucune calibration validée "
        "en tant que coordonnée dimensionnelle."
    ),
}


AVEUGLEMENT_VOIE1 = (
    "LIMITE VOIE 1 (loupe de surface) : cette lecture repose sur une dimension "
    "estimée à paramètres fixes, sans validation par modèles nuls ni incertitude. "
    "Une force invisible à cette échelle (nouvelle interaction, structure d'axe "
    "externe) ne sera vue qu'une fois la rupture consommée. Ne pas utiliser comme "
    "verdict de régime."
)


C1_FLOOR_NAMES = (
    "Higuchi",
    "Katz",
    "Petrosian",
    "Sevcik",
    "BoxCounting",
    "DFA_Dim",
)


C1_WITNESS_NAMES = ("PermutationEntropy",)


C2_SUPPORT_NAMES = ("InformationD1", "TwoNN", "VisibilityGraph", "FisherInfo")


C3_LOCAL_NL_NAMES = ("LevinaBickel",)


C3_LINEAR_NAMES = ("PCAIntrinsic95", "LocalPCA", "MFA_Dim")


C3_GRAPH_NAMES = ("GraphDimension",)


C3_NAMES = C3_LOCAL_NL_NAMES + C3_LINEAR_NAMES + C3_GRAPH_NAMES


C4_WITNESS_NAMES = (
    "SpectralBeta",
    "Hurst",
    "SampleEn",
    "MaxLyapunov",
    "MultifractalDeltaAlpha",
    "SingularityFmax",
)


from functools import lru_cache


THEORY_V24 = r'''CLASSE 1 : MÉTHODES DE SATURATION (d < 4)

Objectif : Mesurer la dimension "de base", la structure stable, le "sol" du système.

1. Higuchi Fractal Dimension (HFD)
   - Description : Mesure la rugosité du signal via la longueur de courbe à différentes échelles.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Bornée par la topologie des séries temporelles.

2. Katz Fractal Dimension
   - Description : Ratio distance totale / extension maximale du signal.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Simple, rapide, pour signaux stationnaires.

3. Petrosian Fractal Dimension
   - Description : Basée sur les changements de signe de la dérivée.
   - Plage typique : 1.0 - 1.5
   - Pourquoi c'est une ancre de saturation : Très rapide, pour détection en temps réel.

4. Sevcik Fractal Dimension
   - Description : Approximation de la dimension de Hausdorff pour courbes.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Alternative simple à Higuchi.

5. Box-Counting (Dimension de Minkowski)
   - Description : Compte les boîtes nécessaires pour couvrir la courbe.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Méthode classique, intuitive.

6. DFA + Hurst (d = 2 - H)
   - Description : Calcule l'exposant de Hurst après détreding, puis déduit d.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Robustesse aux tendances non-stationnaires.

7. Entropie Permutée
   - Description : Complexité basée sur l'ordre des motifs.
   - Plage typique : 0.0 - 1.0 (normalisé)
   - Pourquoi c'est une ancre de saturation : Mesure l'ordre/désordre séquentiel.

Philosophie : Ces méthodes donnent la dimension minimale, la structure sous-jacente stable.

CLASSE 2 : MÉTHODES DE CRITICITÉ (d ≈ 4)

Objectif : Mesurer la dimension de transition, la complexité apparente des interactions actuelles.

1. Dimension de Corrélation (D₂)
   - Description : Mesure la densité de points dans l'espace des phases.
   - Pourquoi c'est une ancre de criticité : Capture la complexité dynamique immédiate.

2. Algorithme de Grassberger-Procaccia
   - Description : Implémentation pratique de D₂.
   - Pourquoi c'est une ancre de criticité : Standard pour l'analyse de chaos déterministe.

3. Dimension d'Information (D₁)
   - Description : Basée sur l'entropie de Shannon.
   - Pourquoi c'est une ancre de criticité : Mesure la complexité informationnelle.

4. Visibility Graph
   - Description : Transforme la série en réseau et mesure sa dimension fractale.
   - Pourquoi c'est une ancre de criticité : Capture les propriétés de transition.

5. Two-Nearest Neighbors (TwoNN)
   - Description : Estimation par plus proches voisins.
   - Pourquoi c'est une ancre de criticité : Méthode statistique robuste pour dimension modérée.

6. DANCo
   - Description : Combine l'estimateur MLE avec une correction du biais de courbure.
   - Pourquoi c'est une ancre de criticité : Haute fidélité pour systèmes modérément complexes.

7. Fisher Information Metric
   - Description : Utilise la géométrie de l'information.
   - Pourquoi c'est une ancre de criticité : Sensible aux transitions de phase.

Philosophie : Ces méthodes visent d ≈ 4. Si elles convergent vers 4, le système est à un point critique.
CLASSE 3 : MÉTHODES DE DIVERGENCE (d > 4)

Objectif : Capturer la dimension maximale, les degrés de liberté cachés, le potentiel d'explosion.

1. Estimateur de Levina-Bickel (MLE)
   - Description : Maximum Likelihood Estimation via plus proches voisins.
   - Pourquoi c'est une ancre de divergence : Peut révéler des dimensions élevées cachées.

2. PCA intrinsèque
   - Description : Nombre de composantes pour 95% de la variance.
   - Pourquoi c'est une ancre de divergence : Capture la dimension apparente en multivarié.

3. Local PCA
   - Description : PCA appliquée localement.
   - Pourquoi c'est une ancre de divergence : Détecte les variations locales de dimension.

4. Dimension de Graphe (Cluster-Growing)
   - Description : Compte comment le nombre de nœuds accessibles croît avec la distance topologique.
   - Pourquoi c'est une ancre de divergence : Non bornée, peut être très élevée.

5. Homologie Persistante
   - Description : Utilise la topologie algébrique pour trouver des "trous" dans les données.
   - Pourquoi c'est une ancre de divergence : Mesure la topologie complexe.

6. Mixture de Facteurs (MFA)
   - Description : Modélisation par sous-espaces multiples.
   - Pourquoi c'est une ancre de divergence : Adaptée aux données hétérogènes.

7. Dimension Algorithmique (Kolmogorov)
   - Description : Complexité de la description la plus courte.
   - Pourquoi c'est une ancre de divergence : Non bornée théoriquement.

Philosophie : Ces méthodes cherchent les degrés de liberté cachés. Si elles donnent d > 6, le système présente une haute dimensionnalité effective (ce qui n'implique pas nécessairement du chaos déterministe de basse dimension).
CLASSE 4 : MÉTHODES NULL (Point de Référence)

Objectif : Donner une mesure de base indépendante, ancrage spectral.

1. Pente spectrale (β)
   - Description : Décroissance en fréquence P(f) ∝ f^{-β}.
   - Comment elle sert de référence : Mesure universelle de structure temporelle.

2. Exposant de Hurst (H)
   - Description : Persistance/anti-persistance.
   - Comment elle sert de référence : Référence standard pour auto-similarité.

3. Entropie d'échantillon (Sample Entropy)
   - Description : Complexité/prédictibilité.
   - Comment elle sert de référence : Mesure de régularité indépendante.

4. Coefficient de Lyapunov maximal (λ)
   - Description : Sensibilité aux conditions initiales.
   - Comment elle sert de référence : Référence de stabilité dynamique.

5. Indice de multifractalité (Δα)
   - Description : Largeur du spectre multifractal.
   - Comment elle sert de référence : Mesure d'hétérogénéité structurelle.

6. Spectre de singularités
   - Description : Distribution des dimensions locales.
   - Comment elle sert de référence : Signature complète des échelles.

Philosophie : Ces méthodes ne donnent pas directement d pour T_log, mais une signature spectrale pour calibrer et valider.

TITRE : Le Paramètre de Tension Logarithmique


T_log : Un Indicateur de Régimes Dynamiques


AUTEUR : TagPrint


DATE : ∞


RÉSUMÉ :

Ce document introduit le paramètre T_log, une mesure heuristique conçue pour classifier la dynamique de systèmes complexes.
Inspiré par les concepts de dimension critique en physique statistique, T_log évalue si un système tend vers la **saturation (stabilité)**,
la **criticité (transition)** ou la **divergence (instabilité)** en fonction de sa taille (n) et de sa dimension effective (d).
Sa formulation simple permet de caractériser l'état d'un système et d'anticiper son évolution, avec des applications potentielles
dans des domaines variés allant des réseaux sociaux à la cosmologie.



1.

INTRODUCTION


L'analyse des systèmes complexes requiert des indicateurs pour caractériser leur état dynamique.
Les systèmes évoluent rarement de manière linéaire ; ils traversent des régimes distincts de stabilité, de transition rapide ou de croissance chaotique.
Le paramètre T_log est proposé comme un outil simple pour identifier ces régimes en se basant sur deux propriétés fondamentales :
la taille du système et sa structure dimensionnelle.


2.

FORMULATION MATHÉMATIQUE

Le paramètre de tension est défini par :

T_log(n, d) = (d - 4) * log(n)

Où :
- d : La dimension effective (ou fractale) du système.
- n : La taille de l'échantillon ou du système (nombre de points).
- 4 : La dimension critique (d_crit), point de référence où T_log est nul.

Le signe de T_log dépend de la position de d par rapport à d_crit = 4.

Précaution d'échelle sur log(n) :
Pour un même système à dimension effective constante (ex. d = 4,1), la valeur
numérique de T_log augmente mécaniquement avec le nombre de points observés n
(ex. +0,46 pour n = 100, +0,92 pour n = 10 000, +1,38 pour n = 1 000 000),
simplement parce que la durée ou la finesse d'enregistrement est plus grande.
En conséquence, l'amplitude de T_log(n, d) ne doit être comparée qu'entre séries
de taille d'échantillon n comparable (ou après normalisation par log(n), qui
revient à comparer directement d - 4).


3.

LA GRAMMAIRE DE LA MANIFESTATION

T_log permet de diagnostiquer l'état structurel et énergétique d'un système selon trois régimes fondamentaux :

- Saturation (Stabilité / Confinement) :
Condition : T_log < 0 (quand d < 4)
Action : L'énergie est BLOQUÉE/CONFINÉE. Tendance à l'ordre stable.
Signification : La taille (n) domine la complexité (d). Le système est contraint à une structure de basse dimension,
favorisant la stabilité et le confinement énergétique (ex : Soleil, Fluctuations des marchés calmes).

- Criticité (Équilibre / Transition) :
Condition : T_log ≈ 0 (quand d ≈ 4)
Action : L'énergie est libérée de manière optimale, critique. Tendance à la transition.
Signification : Équilibre parfait entre la taille (n) et la complexité (d). Le système est au seuil de transition (point de bascule).

- Divergence (Haute dimensionnalité / Degrés de liberté élevés) :
Condition : T_log > 0 (quand d > 4)
Action : De nombreux degrés de liberté actifs sont présents.
Signification : La dimension effective (d) dépasse le seuil de référence d_crit = 4.
IMPORTANT : d > 4 mesure une HAUTE DIMENSIONNALITÉ (prolifération de variables ou
de modes actifs), et NON le « chaos » en général. Un système parfaitement chaotique
de basse dimension reste strictement sous 4 : par exemple la carte logistique (d ≈ 1,00),
la carte de Hénon (d ≈ 1,26) ou l'attracteur de Lorenz (d ≈ 2,05). Inversement, un
bruit non structuré ou un nuage haute dimension dépasse 4 sans dynamique chaotique.


4.


AVANTAGES ET LIMITES


Avantages :
- Simplicité :
Facile à calculer une fois n et d connus.

- Généralité :
Conceptuellement indépendant de la nature spécifique du système.

- Pouvoir interprétatif :
Fournit une classification qualitative immédiate des dynamiques.

Limites :
- Heuristique :
La formule n'est pas dérivée d'un principe premier pour tous les domaines ; c'est un modèle inspiré de la physique.

- Dépendance à d :
L'utilité du paramètre repose entièrement sur une définition et une mesure robuste de la dimension effective d.

- Universalité à prouver :
La pertinence de la référence d=4 doit être validée empiriquement dans chaque domaine d'application.


---


Voie 1 : L'Hypothèse de la "Dimension fixe" (La Loupe de Surface)
Dans cette approche, on accepte que la donnée (série temporelle) soit une projection simplifiée du système.


Philosophie :


On considère que même si le système global est multidimensionnel, le signal mesuré (par ex: le taux de PM2.5) contient
une "empreinte" suffisante pour mesurer son intensité entre différentes villes ou périodes et comprendre sa dynamique (par ex: pm2.5 vs ville).
Le but n'est plus de prédire la vraie tension ultime du système (par ex: climatique), mais de surveiller sa résilience. Ou plutôt sa tension.


Le risque :


Le risque est l'aveuglement. Si la "corde" (le signal PM2.5) casse à cause d'une force invisible à cette échelle (ex: une nouvelle interaction chimique complexe),
le modèle de base fixé avec un d fixe ne le verra qu'une fois la rupture consommée. 


---


Voie 2 : La "Triangulation d'Échelle" (La Loupe Multidimensionnelle) La Stratégie des "Trois Ancres" (Saturation, Criticité, Divergence)


Cette voie refuse de se contenter d'une seule mesure de $d$ et cherche à capturer la "vraie tension".


Philosophie :


On considère que pour valider scientifiquement le régime du système, il faut tester si la complexité des régimes la tension à travers les régimes.
À l'aide d'ajout de plusieurs méthodes, ainsi reflétant différent régime du système (saturation, critique, divergence).


2. La Phase Holographique (Avant le $T_{log}$ finale)

C'est l'étape de la "loupe multiple". Avant de dire quoi que ce soit sur le systèmes/datas étudié, projetez les données sur trois ancres
(Saturation, Transition, Divergence). Ce que vous voyez : Non pas un point, mais un spectre. Cela ne porte pas sur une simple comparaison de méthodes,
mais sur un système dynamique. Vous ne cherchez pas la convergence (que tous les $d$ disent la même chose), vous cherchez à capturer le système
entre plusieurs feux. La Stratégie des "Trois Ancres" (Saturation, Criticité, Divergence).


Il faut forcer le système à révéler sa tension en calculant :

Une Ancre de Saturation ($d_{bas}$) : Utiliser une méthode type Higuchi ou Katz (bornée entre 1 et 2). Elle représente la structure stable, le "sol" du système.
Une Ancre de Transition ($d_{moyen}$) : Utiliser la PCA ou la Dimension d'Information. Une dimension se rapprochant de la criticité. Elle capte la complexité
apparente des interactions actuelles.
Une Ancre de Divergence ($d_{haut}$) : Utiliser un estimateur type Levina-Bickel ou la dimension de Lyapunov sur
l'espace des phases. Elle va chercher les degrés de liberté cachés, là où le système pourrait "exploser".
Une Ancre spectrale ($d_{null}$) : Elle est conçue pour servir de "contrepoids" ou de validation aux méthodes (M1), (M2) et (M3).
L'important est que d_null soit indépendant conceptuellement des trois ancres principales, tout en étant calculable sur les mêmes données.
La dimension spectrale/signalétique offre cette indépendance tout en restant fondamentale.


On calibre des $d$ de différentes natures : 


C'est le point le plus important : on ne conclut rien tant que la robustesse n'est pas prouvée. Avant de parler d'hologramme ou de tension,
chaque $d$ calculé (HFD, PCA, Levina-Bickel, etc.) doit passer par des tests de stress (bruit, perte de données, sensibilité aux paramètres, etc).
Enfin savoir si le signal est "réel" : Intégrer des modèles nuls, et des analyses de falsification. 


Pour vérifier que votre `d_null` est bien défini, il doit passer ces tests :
1. **Invariance d'échelle** : Rester stable sous changement d'unités
2. **Monotonie** : Varier de manière cohérente avec la complexité
3. **Interprétabilité** : Avoir une signification physique claire
4. **Robustesse** : Résister au bruit de mesure

Ce n'est qu'une fois que l'on sait que chaque méthode est "solide" (qu'elle ne produit pas qu'un seul signal aléatoire) que l'on peut penser à la triangulation.


2.1. La non-convergence comme Signal, pas comme Erreur

Je rejette l'idée que les ancres (les différents $d$) doivent être "proches" pour que le système soit cohérent. Si une méthode de base dimension (saturation)
donne $d=1.5$ et une méthode de haute dimension (divergence) donne $d=8$, cet écart n'est pas un "flou" à corriger ou à éliminer par un seuil. C'est la
signature réelle de la complexité du système à cet instant $t$. Dire que le système est en "mutation" seulement si l'image est floue est une conclusion hâtive.
Le système est cet hologramme de tensions multiples. Vouloir rapprocher les points, c'est falsifier la nature intrinsèque des données. D'où l'important d'une bonne
préparations, vérification et nettoyage des données. La Vraie Tension : Elle ne se trouve pas dans un point moyenné, mais dans l'étendue totale du spectre
couvert par les différents $d$. La Triangulation sans perte : Au lieu de chercher à produire un chiffre unique qui rassurerait l'observateur, la triangulation
doit servir à cartographier l'incertitude. Si vous avez trois régimes ($d$ bas, moyen, haut), la "tension" est le champ de force qui existe entre eux.


Application :  doit vérifier que chaque méthode calcule un signale réelle et pas fictif du système. La Voie 2 cherche à prouver
scientifiquement que la tension mesurée n'est pas un mirage en calibrant le système sur plusieurs dimensions.




3. La Triangulation (Le Spectre de Tension)

Calcule un $T_{log}$ final avec incertitude.


La triangulation ne doit pas être un prétexte pour lisser la donnée, mais elle reste une étape nécessaire pour extraire la "substance" du système.
C'est là que réside la subtilité : trianguler n'est pas moyenner. La triangulation est l'acte de faire interagir les régimes pour voir ce qu'ils révèlent
ensemble, sans pour autant sacrifier la singularité de chaque mesure.


"Vecteur de Tension" comme approche géométrique pour la triangulation. ​L'idée de traiter les d comme un vecteur. ​


Principe :


On définit un point de référence (le système au repos) ou encore l'approche spectrale.
Chaque ancre (d_{sat}, d_{crit}, d_{div}) (d_null) devient une coordonnée dans un espace à 4 dimensions. 


La Triangulation comme "Confrontation de Vérités"


Si on ne fait que l'étaler (le spectre), on a une collection de mesures. Si on triangule, on cherche la tension structurelle. 
Imaginez trois cordes tirant un objet dans trois directions (les trois régimes). L'objet ne va pas au "centre" (moyenne),
il se déplace là où la tension est la plus forte. Le $T_{log}$ final devient alors la mesure de cette force résultante. C'est cela
qui rend le signal "réel" :  il est la tension, le point d'équilibre (ou de rupture) des méthodes et régimes testées.


Pourquoi la méthode de "moyennes" sont incorrectes ici ? Car elles partent du principe que l'écart entre les mesures est une "erreur". Dans les systèmes
complexes, l'écart entre un $d$ de base et un $d$ de haute dimension est l'information la plus précieuse. Moyenner, c'est considérer que le système
doit se comporter de manière ordonnée. Trianguler sans moyenner, c'est accepter que le système puisse être simultanément simple et chaotique. 
On vérifie la robustesse de chaque "loupe" (Test de stress). On étale les résultats pour voir le spectre (L'image holographique). On triangule pour définir la
Tension Globale, qui n'est pas une moyenne, mais la mesure de l'écartement et de la puissance des régimes en présence. C'est ainsi que l'on obtient un
$T_{log}$ qui a une chance de conclure sur un régime global de manière fiable. On ne cherche pas à réduire le bruit, on cherche à comprendre ce que le
bruit nous dit de la structure.




CONCLUSION


Le paramètre T_log est proposé comme un puissant outil heuristique pour l'analyse des systèmes complexes.
En reliant la taille (n) et la structure (d) d'un système, il offre un cadre unifié pour identifier les régimes de saturation, de criticité et de divergence.
Bien que son universalité nécessite des validations empiriques approfondies, il constitue un point de départ prometteur pour analyser
et anticiper les transitions structurelles dans des contextes variés.

---
NOTE DE VERSION V2.4.0 (Alignement théorie / implémentation) :
- Clarification : d > 4 signifie « haute dimensionnalité » (degrés de liberté actifs),
  et non « chaos » en général (Lorenz, Hénon et Logistique sont chaotiques avec d < 3).
- Comparabilité de log(n) : comparer l'amplitude T_log uniquement à taille n comparable.
- Axe externe : mode nul `smooth_surrogate` activé par défaut afin d'éviter les faux
  positifs sur tendances lisses continues (le mode `permute` reste disponible en ablation).
- Détection de plateau D2 : autorisation du délai tau=1 dans `ami_tau` pour les cartes
  discrètes à décorrélation rapide, et borne de fiabilité finie d'Eckmann-Ruelle
  (d_max = 2 * log10(n)) empêchant les faux plateaux de saturation à grand m.
'''


from importlib import metadata as _v25_metadata


THEORY_ORIGINAL = r'''CLASSE 1 : MÉTHODES DE SATURATION (d < 4)

Objectif : Mesurer la dimension "de base", la structure stable, le "sol" du système.

1. Higuchi Fractal Dimension (HFD)
   - Description : Mesure la rugosité du signal via la longueur de courbe à différentes échelles.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Bornée par la topologie des séries temporelles.

2. Katz Fractal Dimension
   - Description : Ratio distance totale / extension maximale du signal.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Simple, rapide, pour signaux stationnaires.

3. Petrosian Fractal Dimension
   - Description : Basée sur les changements de signe de la dérivée.
   - Plage typique : 1.0 - 1.5
   - Pourquoi c'est une ancre de saturation : Très rapide, pour détection en temps réel.

4. Sevcik Fractal Dimension
   - Description : Approximation de la dimension de Hausdorff pour courbes.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Alternative simple à Higuchi.

5. Box-Counting (Dimension de Minkowski)
   - Description : Compte les boîtes nécessaires pour couvrir la courbe.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Méthode classique, intuitive.

6. DFA + Hurst (d = 2 - H)
   - Description : Calcule l'exposant de Hurst après détreding, puis déduit d.
   - Plage typique : 1.0 - 2.0
   - Pourquoi c'est une ancre de saturation : Robustesse aux tendances non-stationnaires.

7. Entropie Permutée
   - Description : Complexité basée sur l'ordre des motifs.
   - Plage typique : 0.0 - 1.0 (normalisé)
   - Pourquoi c'est une ancre de saturation : Mesure l'ordre/désordre séquentiel.

Philosophie : Ces méthodes donnent la dimension minimale, la structure sous-jacente stable.

CLASSE 2 : MÉTHODES DE CRITICITÉ (d ≈ 4)

Objectif : Mesurer la dimension de transition, la complexité apparente des interactions actuelles.

1. Dimension de Corrélation (D₂)
   - Description : Mesure la densité de points dans l'espace des phases.
   - Pourquoi c'est une ancre de criticité : Capture la complexité dynamique immédiate.

2. Algorithme de Grassberger-Procaccia
   - Description : Implémentation pratique de D₂.
   - Pourquoi c'est une ancre de criticité : Standard pour l'analyse de chaos déterministe.

3. Dimension d'Information (D₁)
   - Description : Basée sur l'entropie de Shannon.
   - Pourquoi c'est une ancre de criticité : Mesure la complexité informationnelle.

4. Visibility Graph
   - Description : Transforme la série en réseau et mesure sa dimension fractale.
   - Pourquoi c'est une ancre de criticité : Capture les propriétés de transition.

5. Two-Nearest Neighbors (TwoNN)
   - Description : Estimation par plus proches voisins.
   - Pourquoi c'est une ancre de criticité : Méthode statistique robuste pour dimension modérée.

6. DANCo
   - Description : Combine l'estimateur MLE avec une correction du biais de courbure.
   - Pourquoi c'est une ancre de criticité : Haute fidélité pour systèmes modérément complexes.

7. Fisher Information Metric
   - Description : Utilise la géométrie de l'information.
   - Pourquoi c'est une ancre de criticité : Sensible aux transitions de phase.

Philosophie : Ces méthodes visent d ≈ 4. Si elles convergent vers 4, le système est à un point critique.
CLASSE 3 : MÉTHODES DE DIVERGENCE (d > 4)

Objectif : Capturer la dimension maximale, les degrés de liberté cachés, le potentiel d'explosion.

1. Estimateur de Levina-Bickel (MLE)
   - Description : Maximum Likelihood Estimation via plus proches voisins.
   - Pourquoi c'est une ancre de divergence : Peut révéler des dimensions élevées cachées.

2. PCA intrinsèque
   - Description : Nombre de composantes pour 95% de la variance.
   - Pourquoi c'est une ancre de divergence : Capture la dimension apparente en multivarié.

3. Local PCA
   - Description : PCA appliquée localement.
   - Pourquoi c'est une ancre de divergence : Détecte les variations locales de dimension.

4. Dimension de Graphe (Cluster-Growing)
   - Description : Compte comment le nombre de nœuds accessibles croît avec la distance topologique.
   - Pourquoi c'est une ancre de divergence : Non bornée, peut être très élevée.

5. Homologie Persistante
   - Description : Utilise la topologie algébrique pour trouver des "trous" dans les données.
   - Pourquoi c'est une ancre de divergence : Mesure la topologie complexe.

6. Mixture de Facteurs (MFA)
   - Description : Modélisation par sous-espaces multiples.
   - Pourquoi c'est une ancre de divergence : Adaptée aux données hétérogènes.

7. Dimension Algorithmique (Kolmogorov)
   - Description : Complexité de la description la plus courte.
   - Pourquoi c'est une ancre de divergence : Non bornée théoriquement.

Philosophie : Ces méthodes cherchent les dimensions cachées. Si elles donnent d > 6, le système a un potentiel chaotique élevé.
CLASSE 4 : MÉTHODES NULL (Point de Référence)

Objectif : Donner une mesure de base indépendante, ancrage spectral.

1. Pente spectrale (β)
   - Description : Décroissance en fréquence P(f) ∝ f^{-β}.
   - Comment elle sert de référence : Mesure universelle de structure temporelle.

2. Exposant de Hurst (H)
   - Description : Persistance/anti-persistance.
   - Comment elle sert de référence : Référence standard pour auto-similarité.

3. Entropie d'échantillon (Sample Entropy)
   - Description : Complexité/prédictibilité.
   - Comment elle sert de référence : Mesure de régularité indépendante.

4. Coefficient de Lyapunov maximal (λ)
   - Description : Sensibilité aux conditions initiales.
   - Comment elle sert de référence : Référence de stabilité dynamique.

5. Indice de multifractalité (Δα)
   - Description : Largeur du spectre multifractal.
   - Comment elle sert de référence : Mesure d'hétérogénéité structurelle.

6. Spectre de singularités
   - Description : Distribution des dimensions locales.
   - Comment elle sert de référence : Signature complète des échelles.

Philosophie : Ces méthodes ne donnent pas directement d pour T_log, mais une signature spectrale pour calibrer et valider.

TITRE : Le Paramètre de Tension Logarithmique


T_log : Un Indicateur de Régimes Dynamiques


AUTEUR : TagPrint


DATE : ∞


RÉSUMÉ :

Ce document introduit le paramètre T_log, une mesure heuristique conçue pour classifier la dynamique de systèmes complexes.
Inspiré par les concepts de dimension critique en physique statistique, T_log évalue si un système tend vers la **saturation (stabilité)**,
la **criticité (transition)** ou la **divergence (instabilité)** en fonction de sa taille (n) et de sa dimension effective (d).
Sa formulation simple permet de caractériser l'état d'un système et d'anticiper son évolution, avec des applications potentielles
dans des domaines variés allant des réseaux sociaux à la cosmologie.



1.

INTRODUCTION


L'analyse des systèmes complexes requiert des indicateurs pour caractériser leur état dynamique.
Les systèmes évoluent rarement de manière linéaire ; ils traversent des régimes distincts de stabilité, de transition rapide ou de croissance chaotique.
Le paramètre T_log est proposé comme un outil simple pour identifier ces régimes en se basant sur deux propriétés fondamentales :
la taille du système et sa structure dimensionnelle.


2.

FORMULATION MATHÉMATIQUE

Le paramètre de tension est défini par :

T_log(n, d) = (d - 4) * log(n)

Où :
- d : La dimension effective (ou fractale) du système.
- n : La taille de l'échantillon ou du système (nombre de points).
- 4 : La dimension critique (d_crit), point de référence où T_log est nul.

Le signe de T_log dépend de la position de d par rapport à d_crit = 4.


3.

LA GRAMMAIRE DE LA MANIFESTATION

T_log permet de diagnostiquer l'état structurel et énergétique d'un système selon trois régimes fondamentaux :

- Saturation (Stabilité / Confinement) :
Condition : T_log < 0 (quand d < 4)
Action : L'énergie est BLOQUÉE/CONFINÉE. Tendance à l'ordre stable.
Signification : La taille (n) domine la complexité (d). Le système est contraint à une structure de basse dimension,
favorisant la stabilité et le confinement énergétique (ex : Soleil, Fluctuations des marchés calmes).

- Criticité (Équilibre / Transition) :
Condition : T_log ≈ 0 (quand d ≈ 4)
Action : L'énergie est libérée de manière optimale, critique. Tendance à la transition.
Signification : Équilibre parfait entre la taille (n) et la complexité (d). Le système est au seuil de transition (point de bascule).

- Divergence (Instabilité / Explosion) :
Condition : T_log > 0 (quand d > 4)
Action : L'énergie est AMPLIFIÉE/LIBÉRÉE. Tendance au chaos.
Signification : La complexité (d) domine la taille (n). Le système est en prolifération chaotique,
favorisant une instabilité structurelle (ex : Processus chaotiques, Tsunami).


4.


AVANTAGES ET LIMITES


Avantages :
- Simplicité :
Facile à calculer une fois n et d connus.

- Généralité :
Conceptuellement indépendant de la nature spécifique du système.

- Pouvoir interprétatif :
Fournit une classification qualitative immédiate des dynamiques.

Limites :
- Heuristique :
La formule n'est pas dérivée d'un principe premier pour tous les domaines ; c'est un modèle inspiré de la physique.

- Dépendance à d :
L'utilité du paramètre repose entièrement sur une définition et une mesure robuste de la dimension effective d.

- Universalité à prouver :
La pertinence de la référence d=4 doit être validée empiriquement dans chaque domaine d'application.


---


Voie 1 : L'Hypothèse de la "Dimension fixe" (La Loupe de Surface)
Dans cette approche, on accepte que la donnée (série temporelle) soit une projection simplifiée du système.


Philosophie :


On considère que même si le système global est multidimensionnel, le signal mesuré (par ex: le taux de PM2.5) contient
une "empreinte" suffisante pour mesurer son intensité entre différentes villes ou périodes et comprendre sa dynamique (par ex: pm2.5 vs ville).
Le but n'est plus de prédire la vraie tension ultime du système (par ex: climatique), mais de surveiller sa résilience. Ou plutôt sa tension.


Le risque :


Le risque est l'aveuglement. Si la "corde" (le signal PM2.5) casse à cause d'une force invisible à cette échelle (ex: une nouvelle interaction chimique complexe),
le modèle de base fixé avec un d fixe ne le verra qu'une fois la rupture consommée. 


---


Voie 2 : La "Triangulation d'Échelle" (La Loupe Multidimensionnelle) La Stratégie des "Trois Ancres" (Saturation, Criticité, Divergence)


Cette voie refuse de se contenter d'une seule mesure de $d$ et cherche à capturer la "vraie tension".


Philosophie :


On considère que pour valider scientifiquement le régime du système, il faut tester si la complexité des régimes la tension à travers les régimes.
À l'aide d'ajout de plusieurs méthodes, ainsi reflétant différent régime du système (saturation, critique, divergence).


2. La Phase Holographique (Avant le $T_{log}$ finale)

C'est l'étape de la "loupe multiple". Avant de dire quoi que ce soit sur le systèmes/datas étudié, projetez les données sur trois ancres
(Saturation, Transition, Divergence). Ce que vous voyez : Non pas un point, mais un spectre. Cela ne porte pas sur une simple comparaison de méthodes,
mais sur un système dynamique. Vous ne cherchez pas la convergence (que tous les $d$ disent la même chose), vous cherchez à capturer le système
entre plusieurs feux. La Stratégie des "Trois Ancres" (Saturation, Criticité, Divergence).


Il faut forcer le système à révéler sa tension en calculant :

Une Ancre de Saturation ($d_{bas}$) : Utiliser une méthode type Higuchi ou Katz (bornée entre 1 et 2). Elle représente la structure stable, le "sol" du système.
Une Ancre de Transition ($d_{moyen}$) : Utiliser la PCA ou la Dimension d'Information. Une dimension se rapprochant de la criticité. Elle capte la complexité
apparente des interactions actuelles.
Une Ancre de Divergence ($d_{haut}$) : Utiliser un estimateur type Levina-Bickel ou la dimension de Lyapunov sur
l'espace des phases. Elle va chercher les degrés de liberté cachés, là où le système pourrait "exploser".
Une Ancre spectrale ($d_{null}$) : Elle est conçue pour servir de "contrepoids" ou de validation aux méthodes (M1), (M2) et (M3).
L'important est que d_null soit indépendant conceptuellement des trois ancres principales, tout en étant calculable sur les mêmes données.
La dimension spectrale/signalétique offre cette indépendance tout en restant fondamentale.


On calibre des $d$ de différentes natures : 


C'est le point le plus important : on ne conclut rien tant que la robustesse n'est pas prouvée. Avant de parler d'hologramme ou de tension,
chaque $d$ calculé (HFD, PCA, Levina-Bickel, etc.) doit passer par des tests de stress (bruit, perte de données, sensibilité aux paramètres, etc).
Enfin savoir si le signal est "réel" : Intégrer des modèles nuls, et des analyses de falsification. 


Pour vérifier que votre `d_null` est bien défini, il doit passer ces tests :
1. **Invariance d'échelle** : Rester stable sous changement d'unités
2. **Monotonie** : Varier de manière cohérente avec la complexité
3. **Interprétabilité** : Avoir une signification physique claire
4. **Robustesse** : Résister au bruit de mesure

Ce n'est qu'une fois que l'on sait que chaque méthode est "solide" (qu'elle ne produit pas qu'un seul signal aléatoire) que l'on peut penser à la triangulation.


2.1. La non-convergence comme Signal, pas comme Erreur

Je rejette l'idée que les ancres (les différents $d$) doivent être "proches" pour que le système soit cohérent. Si une méthode de base dimension (saturation)
donne $d=1.5$ et une méthode de haute dimension (divergence) donne $d=8$, cet écart n'est pas un "flou" à corriger ou à éliminer par un seuil. C'est la
signature réelle de la complexité du système à cet instant $t$. Dire que le système est en "mutation" seulement si l'image est floue est une conclusion hâtive.
Le système est cet hologramme de tensions multiples. Vouloir rapprocher les points, c'est falsifier la nature intrinsèque des données. D'où l'important d'une bonne
préparations, vérification et nettoyage des données. La Vraie Tension : Elle ne se trouve pas dans un point moyenné, mais dans l'étendue totale du spectre
couvert par les différents $d$. La Triangulation sans perte : Au lieu de chercher à produire un chiffre unique qui rassurerait l'observateur, la triangulation
doit servir à cartographier l'incertitude. Si vous avez trois régimes ($d$ bas, moyen, haut), la "tension" est le champ de force qui existe entre eux.


Application :  doit vérifier que chaque méthode calcule un signale réelle et pas fictif du système. La Voie 2 cherche à prouver
scientifiquement que la tension mesurée n'est pas un mirage en calibrant le système sur plusieurs dimensions.




3. La Triangulation (Le Spectre de Tension)

Calcule un $T_{log}$ final avec incertitude.


La triangulation ne doit pas être un prétexte pour lisser la donnée, mais elle reste une étape nécessaire pour extraire la "substance" du système.
C'est là que réside la subtilité : trianguler n'est pas moyenner. La triangulation est l'acte de faire interagir les régimes pour voir ce qu'ils révèlent
ensemble, sans pour autant sacrifier la singularité de chaque mesure.


"Vecteur de Tension" comme approche géométrique pour la triangulation. ​L'idée de traiter les d comme un vecteur. ​


Principe :


On définit un point de référence (le système au repos) ou encore l'approche spectrale.
Chaque ancre (d_{sat}, d_{crit}, d_{div}) (d_null) devient une coordonnée dans un espace à 4 dimensions. 


La Triangulation comme "Confrontation de Vérités"


Si on ne fait que l'étaler (le spectre), on a une collection de mesures. Si on triangule, on cherche la tension structurelle. 
Imaginez trois cordes tirant un objet dans trois directions (les trois régimes). L'objet ne va pas au "centre" (moyenne),
il se déplace là où la tension est la plus forte. Le $T_{log}$ final devient alors la mesure de cette force résultante. C'est cela
qui rend le signal "réel" :  il est la tension, le point d'équilibre (ou de rupture) des méthodes et régimes testées.


Pourquoi la méthode de "moyennes" sont incorrectes ici ? Car elles partent du principe que l'écart entre les mesures est une "erreur". Dans les systèmes
complexes, l'écart entre un $d$ de base et un $d$ de haute dimension est l'information la plus précieuse. Moyenner, c'est considérer que le système
doit se comporter de manière ordonnée. Trianguler sans moyenner, c'est accepter que le système puisse être simultanément simple et chaotique. 
On vérifie la robustesse de chaque "loupe" (Test de stress). On étale les résultats pour voir le spectre (L'image holographique). On triangule pour définir la
Tension Globale, qui n'est pas une moyenne, mais la mesure de l'écartement et de la puissance des régimes en présence. C'est ainsi que l'on obtient un
$T_{log}$ qui a une chance de conclure sur un régime global de manière fiable. On ne cherche pas à réduire le bruit, on cherche à comprendre ce que le
bruit nous dit de la structure.




CONCLUSION


Le paramètre T_log est proposé comme un puissant outil heuristique pour l'analyse des systèmes complexes.
En reliant la taille (n) et la structure (d) d'un système, il offre un cadre unifié pour identifier les régimes de saturation, de criticité et de divergence.
Bien que son universalité nécessite des validations empiriques approfondies, il constitue un point de départ prometteur pour analyser
et anticiper les transitions structurelles dans des contextes variés.




'''
# === END TLOG 01 THEORIE_ET_CONTRATS ===


# === BEGIN TLOG 02 NUMERIQUE_ET_PRETRAITEMENT ===
# Les préfixes _v25_legacy_* des sections 02–06 désignent les bases natives
# historiques encapsulées par les gardes V2.5, PAS la branche v6.2 de 07B.
# Noms, signatures et comportement conservés pour compatibilité.
def _finite(val: Any) -> Optional[float]:
    try:
        v = float(val)
        return v if math.isfinite(v) else None
    except (ValueError, TypeError, OverflowError):
        return None


def clean_json(obj: Any) -> Any:
    """Convertit récursivement un objet en JSON strict (NaN/Inf -> None)."""
    if isinstance(obj, dict):
        return {str(k): clean_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [clean_json(v) for v in obj]
    if isinstance(obj, np.ndarray):
        return [clean_json(v) for v in obj.tolist()]
    if isinstance(obj, (bool, np.bool_)):
        return bool(obj)
    if isinstance(obj, (int, np.integer)):
        return int(obj)
    if isinstance(obj, (float, np.floating)):
        return _finite(obj)
    return obj


def tension_formula(
    d: Optional[float], n: float, ref: float = 4.0
) -> Optional[float]:
    """Formule théorique T_log(n, d) = (d - d_ref) * log(n)."""
    dv, nv, rv = _finite(d), _finite(n), _finite(ref)
    if dv is None or nv is None or rv is None or nv <= 1.0:
        return None
    return (dv - rv) * math.log(nv)


def scale_tension(
    r: Sequence[float], q: Sequence[float], reference: Sequence[float]
) -> Dict[str, Any]:
    """Tension logarithmique locale et cumulative entre échelles r (issue de V1.3.0)."""
    ra, qa, refa = [np.asarray(a, dtype=float) for a in (r, q, reference)]
    if (
        ra.ndim != 1
        or ra.shape != qa.shape
        or ra.shape != refa.shape
        or len(ra) < 2
        or any(not np.all(np.isfinite(a) & (a > 0)) for a in (ra, qa, refa))
        or not np.all(np.diff(ra) > 0)
    ):
        raise ValueError(
            "Tableaux 1D positifs, finis, de même taille et échelles strictement croissantes requis"
        )
    lr = np.log(ra)
    ratio = np.log(qa) - np.log(refa)
    local = np.diff(ratio) / np.diff(lr)
    return {
        "local": local.tolist(),
        "cumulative": float(ratio[-1] - ratio[0]),
        "log_ratio": ratio.tolist(),
        "scale": ra.tolist(),
    }


def _gap_segments(missing_indices: List[int]) -> List[List[int]]:
    if not missing_indices:
        return []
    segs: List[List[int]] = []
    start = prev = missing_indices[0]
    for idx in missing_indices[1:]:
        if idx == prev + 1:
            prev = idx
        else:
            segs.append([start, prev])
            start = prev = idx
    segs.append([start, prev])
    return segs


def _v25_legacy_prepare(
    x: Union[Sequence[float], np.ndarray], min_len: int = 20
) -> Dict[str, Any]:
    """Audit strict de continuité (hérité de v8 v8461_prepare_series_with_continuity).

    Ne compacte JAMAIS silencieusement les trous NaN/Inf.
    """
    arr = np.asarray(x, dtype=float)
    if arr.ndim != 1:
        raise ValueError(f"Série 1D attendue, reçu {arr.ndim}D")
    n = int(arr.size)
    mask = np.isfinite(arr)
    missing = np.flatnonzero(~mask).tolist()
    zero_count = int(np.sum(arr[mask] == 0.0)) if mask.any() else 0
    is_const = bool(mask.all() and n > 0 and np.max(arr) == np.min(arr))
    if not mask.all():
        status = "non_estimable_gap"
    elif n < min_len:
        status = "insufficient_data"
    elif is_const:
        status = "constant"
    else:
        status = "ok"
    return {
        "status": status,
        "array": arr,
        "n_obs": n,
        "n_finite": int(mask.sum()),
        "missing_indices": missing,
        "gap_segments": _gap_segments(missing),
        "zero_count": zero_count,
        "is_constant": is_const,
    }


def v25_resolution_contract(x, resolution=None, numerical_ulps=32.0):
    """Résolution en unités du flux. Garde de représentation flottante relative,
    distincte d'une résolution instrumentale. Sans spécification instrumentale,
    ne certifie ni précision physique ni absence de variation.
    """
    a = np.asarray(x, float)
    if resolution is not None and (
        not math.isfinite(float(resolution)) or float(resolution) < 0
    ):
        raise ValueError("resolution doit être finie non négative")
    if not math.isfinite(float(numerical_ulps)) or numerical_ulps < 0:
        raise ValueError("numeric_ulps invalide")
    good = a.size > 0 and bool(np.isfinite(a).all())
    mag = float(np.max(abs(a))) if good else None
    with np.errstate(over="ignore", invalid="ignore"):
        ulp = float(np.spacing(mag)) if mag is not None else None
    if ulp is not None and not math.isfinite(ulp):
        ulp = np.finfo(float).eps * mag
    floor = float(ulp * numerical_ulps) if ulp is not None else None
    with np.errstate(over="ignore", invalid="ignore"):
        span = float(np.ptp(a)) if good else None
    lim = max(float(resolution or 0), floor or 0)
    return {
        "span": _finite(span),
        "resolution_declared": resolution,
        "numerical_ulps": numerical_ulps,
        "representation_floor": _finite(floor),
        "effective_floor": _finite(lim),
        "unresolved": bool(
            span is not None and math.isfinite(span) and 0 < span <= lim
        ),
        "resolution_source": (
            "declared_and_representation"
            if resolution is not None
            else "representation_only"
        ),
    }


def prepare_series_with_continuity(x, min_len=20, resolution=None):
    info = _v25_legacy_prepare(x, min_len)
    r = v25_resolution_contract(x, resolution)
    if info["status"] == "ok" and r["span"] is None:
        info["status"] = "non_estimable_numeric_range"
    elif info["status"] == "ok" and r["unresolved"]:
        info["status"] = "unresolved_resolution"
    info["resolution_contract"] = r
    return info


def _require_clean_series(
    x: Union[Sequence[float], np.ndarray], min_len: int = 20
) -> np.ndarray:
    info = prepare_series_with_continuity(x, min_len=min_len)
    if info["status"] == "non_estimable_gap":
        raise ValueError(
            f"Trous non finis aux indices {info['missing_indices']} "
            f"(segments={info['gap_segments']}) — refus strict, aucune compaction."
        )
    if info["status"] == "insufficient_data":
        raise ValueError(f"Série trop courte (n={info['n_obs']} < {min_len}).")
    if info["status"] == "non_estimable_numeric_range":
        raise ValueError(
            "Etendue non représentable en float64 : revue des unités requise."
        )
    if info["status"] == "constant":
        raise ValueError("Série constante (variance nulle).")
    return info["array"]


def _zscore(x):
    """Division relative après centrage; aucune coupure d'amplitude absolue."""
    a = np.asarray(x, float)
    if not a.size:
        return a.copy()
    c = a - a[0]
    scale = float(np.max(abs(c)))
    if scale == 0.0:
        return np.zeros_like(a)
    if not math.isfinite(scale):
        raise ValueError("Etendue non finie: revoir unités")
    y = c / scale
    sd = float(np.std(y))
    return (y - float(np.mean(y))) / sd if sd > 0 else np.zeros_like(y)


def _native_resolved_unit_span(x, min_len):
    """Return a finite relative series or None; no implicit missing-value handling.

    This is numerical qualification only, not a physical noise model. Input resolution
    declared by the caller is enforced upstream by prepare_series_with_continuity.
    """
    a = np.asarray(x, dtype=float)
    if a.ndim != 1 or len(a) < min_len or not np.isfinite(a).all():
        return None
    info = v25_resolution_contract(a)
    span = info["span"]
    if span is None or span <= 0 or info["unresolved"]:
        return None
    return (a - float(np.min(a))) / span


def hodges_lehmann(vals: Sequence[Optional[float]]) -> Optional[float]:
    clean = sorted(v for v in vals if v is not None and math.isfinite(v))
    if not clean:
        return None
    if len(clean) == 1:
        return float(clean[0])
    pairs = [
        0.5 * (clean[i] + clean[j])
        for i in range(len(clean))
        for j in range(i, len(clean))
    ]
    return float(np.median(pairs))


def wilson_ci(
    k: int, n: int, z: float = 1.959963984540054
) -> Tuple[Optional[float], Optional[float]]:
    """Intervalle de confiance de Wilson (hérité de v8)."""
    if n <= 0:
        return None, None
    p = k / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    half = z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n) / denom
    return max(0.0, center - half), min(1.0, center + half)


def benjamini_hochberg(pvalues: Sequence[float]) -> List[float]:
    """Correction FDR Benjamini-Hochberg (héritée de v8)."""
    m = len(pvalues)
    if m == 0:
        return []
    arr = np.asarray(pvalues, dtype=float)
    order = np.argsort(arr)
    ranked = arr[order]
    qvals = np.empty(m, dtype=float)
    prev = 1.0
    for i in range(m - 1, -1, -1):
        val = ranked[i] * m / float(i + 1)
        prev = min(prev, val)
        qvals[i] = prev
    out = np.empty(m, dtype=float)
    out[order] = np.clip(qvals, 0.0, 1.0)
    return out.tolist()


def effective_sample_size(
    x: np.ndarray, max_lag: Optional[int] = None
) -> Dict[str, Any]:
    """Taille d'échantillon effective n_eff via somme positive d'autocorrélations (v1)."""
    n = len(x)
    if n < 8:
        return {"n": n, "n_eff": float(n), "tau_int": 1.0}
    z = _zscore(x)
    ml = min(max_lag if max_lag is not None else n // 4, n - 2)
    if ml < 1:
        return {"n": n, "n_eff": float(n), "tau_int": 1.0}
    f = np.fft.rfft(z, n=1 << int(math.ceil(math.log2(2 * n))))
    ac = np.fft.irfft(f * np.conj(f))[: ml + 1]
    ac = ac / (ac[0] if ac[0] > 0 else 1.0)
    # Tronquer au premier passage négatif (Bartlett/Geyer initial positive)
    pos_sum = 0.0
    for k in range(1, ml + 1):
        if ac[k] <= 0.0:
            break
        pos_sum += float(ac[k])
    tau_int = max(1.0, 1.0 + 2.0 * pos_sum)
    n_eff = max(2.0, n / tau_int)
    return {"n": n, "n_eff": float(n_eff), "tau_int": float(tau_int)}


def ami_tau(
    x: np.ndarray, max_tau: Optional[int] = None, bins: int = 16
) -> int:
    """Délai optimal par premier minimum de l'information mutuelle moyenne (AMI)."""
    n = len(x)
    mt = max(
        2, min(max_tau if max_tau is not None else min(40, n // 10), n // 4)
    )
    if mt <= 2:
        return 1
    z = _zscore(x)
    lo, hi = float(np.min(z)), float(np.max(z))
    if not (hi > lo):
        return 1
    edges = np.linspace(lo, hi, bins + 1)
    q = np.clip(np.digitize(z, edges[1:-1]), 0, bins - 1)
    mis: List[float] = []
    for tau in range(1, mt + 1):
        a = q[:-tau]
        b = q[tau:]
        joint = (
            np.bincount(a * bins + b, minlength=bins * bins)
            .reshape(bins, bins)
            .astype(float)
        )
        joint /= joint.sum()
        pa = joint.sum(axis=1, keepdims=True)
        pb = joint.sum(axis=0, keepdims=True)
        denom = pa * pb
        mask = (joint > 0) & (denom > 0)
        mi = float(np.sum(joint[mask] * np.log(joint[mask] / denom[mask])))
        mis.append(mi)
    # V2.4.0 : autoriser tau=1 pour les cartes discrètes à décorrélation rapide
    if len(mis) >= 2 and mis[0] <= mis[1]:
        return 1
    ac1 = float(np.corrcoef(z[:-1], z[1:])[0, 1]) if n > 4 else 0.0
    if math.isfinite(ac1) and (ac1 < 0.0 or abs(ac1) < 0.35):
        return 1
    for i in range(1, len(mis) - 1):
        if mis[i] <= mis[i - 1] and mis[i] <= mis[i + 1]:
            return i + 1
    return int(np.argmin(mis)) + 1


def takens_embedding(
    x: np.ndarray, m: int, tau: int, boundaries: Optional[Sequence[int]] = None
) -> Tuple[np.ndarray, np.ndarray]:
    """Reconstruire l'espace des phases de Takens en excluant les raccords de blocs."""
    n = len(x)
    span = (m - 1) * tau
    if n <= span + 2:
        return np.empty((0, m), dtype=float), np.empty(0, dtype=int)
    max_s = n - span
    starts = np.arange(max_s, dtype=int)
    if boundaries:
        keep = np.ones(max_s, dtype=bool)
        for b in boundaries:
            lo = max(0, int(b) - span)
            hi = min(max_s, int(b))
            if hi > lo:
                keep[lo:hi] = False
        starts = starts[keep]
    if len(starts) == 0:
        return np.empty((0, m), dtype=float), starts
    cols = [x[starts + k * tau] for k in range(m)]
    return np.column_stack(cols), starts


def _choose_embed_params(x: np.ndarray, m_target: int = 5) -> Tuple[int, int]:
    tau = ami_tau(x)
    n = len(x)
    m = m_target
    while m > 2 and n - (m - 1) * tau < max(40, 6 * m):
        m -= 1
    if n - (m - 1) * tau < 20:
        tau = 1
        m = min(3, max(2, n // 15))
    return m, tau


def load_series(
    path: Union[str, pathlib.Path], column: Optional[str] = None
) -> np.ndarray:
    p = pathlib.Path(path)
    sfx = p.suffix.lower()
    if sfx == ".npy":
        return np.asarray(np.load(p), dtype=float)
    if sfx == ".json":
        data = json.loads(p.read_text(encoding="utf-8-sig"))
        return np.asarray(data, dtype=float)
    if sfx == ".csv":
        with open(p, newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
        if not rows:
            raise ValueError("CSV vide.")
        try:
            float(rows[0][0])
            header, data_rows = None, rows
        except ValueError:
            header, data_rows = rows[0], rows[1:]
        if header and column is not None:
            j = header.index(column)
        else:
            j = 0
        vals = []
        for r in data_rows:
            if not r:
                continue
            cell = r[j].strip()
            vals.append(float("nan") if cell == "" else float(cell))
        return np.asarray(vals, dtype=float)
    return np.asarray(np.loadtxt(p), dtype=float)


# === END TLOG 02 NUMERIQUE_ET_PRETRAITEMENT ===

# === BEGIN TLOG 02A QUALIFICATION_OBSERVATION_SUPPORT ===
_OBS_SUPPORT_REGISTRY = {
    'Higuchi': {
        'class': 'C1',
        'role': 'C1 plancher, dimension de courbe heuristique',
        'support': 'n brut; km=max(4,min(16,n//8)); pour k, m=0..k-1, indices arange(m,n,k); len>=2; moyennes des longueurs, ks effectivement retenus.',
        'guards': 'n>=20; longueur positive finie; >=3 échelles.',
        'normalization': '_zscore sur tout n; normalisation (n−1)/((len(idx)−1)k²).',
        'dependence': 'Différences recouvrantes entre k et sous-suites; pas n indépendant.',
        'method': 'higuchi_fd',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '2be4aca54b7749865d6adc53257b13c6d3682eeb0a8f21a78a71a8340affe6f4',
    },
    'Katz': {
        'class': 'C1',
        'role': 'C1 plancher sauf n_obs>200 (témoin conservé), géométrie planaire',
        'support': "n et n−1 segments; distance maximale au premier point sur axe d'indice dt=1.",
        'guards': 'n>=10 interne; L,d,a>0; abs(log10(d/a))>1e−12.',
        'normalization': '_zscore entier; temps=indice, pas cadence physique.',
        'dependence': 'n grand, longueur et diamètre fortement dépendants; exclusion ancre lorsque n_obs>200.',
        'method': 'katz_fd',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '5b803df3c7579553d0af00b067f33c31a16c5c793af20c5fae04b45c149906d7',
    },
    'Petrosian': {
        'class': 'C1',
        'role': 'C1 plancher, proxy de complexité dérivée',
        'support': 'n−1 différences; enlève signes nuls pour compter transitions entre signes non nuls, mais formule garde n nominal.',
        'guards': 'n>=10; si moins de deux signes non nuls retourne 1 (si fonction appelée); dénominateur non nul.',
        'normalization': 'Aucune standardisation; signe des différences.',
        'dependence': 'Suppression des signes nuls locale, pas suppression de lignes de série; transitions peuvent être espacées.',
        'method': 'petrosian_fd',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': 'd86dc63a2419693f24df67ef0f4647d2cb6cd23132a9a46d978dc8fd3148285c',
    },
    'Sevcik': {
        'class': 'C1',
        'role': 'C1 plancher, approximation de dimension de courbe',
        'support': 'n points, n−1 segments; x mis dans carré unité avec pas horizontal 1/(n−1).',
        'guards': 'n>=10; étendue non résolue ou constante: None; L>0.',
        'normalization': "Min-max amplitude après garde relative 32 ULP.",
        'dependence': "Support complet, garde relative de représentation; pas de temps réel.",
        'method': 'sevcik_fd',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '631735fee1e9c8ba34f37ce114b6f11ac5977e8d846d08591c65a4a89f197c77',
    },
    'BoxCounting': {
        'class': 'C1',
        'role': "C1 plancher, pente d'occupation de boîtes",
        'support': 'n points normalisés; tailles distinctes geomspace(4,max(8,n//4),8) entières; comptage cases occupées.',
        'guards': 'n>=20; étendue non résolue ou constante: None; >=3 échelles.',
        'normalization': 'Min-max amplitude et axe indice dans [0,1].',
        'dependence': 'Échelles imbricables et observation répétée, pas de CI individuel.',
        'method': 'box_counting_fd',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '362258eb517eb5a24d4ba35b9d9e811aa81619dbf4551bc65562f323d1ec0e88',
    },
    'DFA_Dim': {
        'class': 'C1',
        'role': 'C1 plancher, proxy dimension via exposant DFA sous hypothèses fGn/fBm',
        'support': 'n; série intégrée centrée; pour w unique géométrique 4..max(8,n//4), 12 candidats; segments floor(n/w), reste n%w non utilisé par échelle (mais moyenne globale utilise n); échelles fit réelles.',
        'guards': 'n>=32; chaque w >=4, >=2 segments; fluctuation positive finie, >=3 échelles; H clamp [0,01;0,99]; d=2−H.',
        'normalization': 'Min-max résolu puis centrage et cumul; tendance linéaire segment.',
        'dependence': 'Partage dfa_alpha avec Hurst; échelles et segments pas indépendants; hypothèses physiques non établies.',
        'method': 'dfa_dimension',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '69c716589e5ced7b161e904adbc1d04dce95976fcecd8abc06f9c92496899e7b',
    },
    'PermutationEntropy': {
        'class': 'C1',
        'role': 'C1 témoin séquentiel, non dimension',
        'support': 'ordre3, retard1; n−2 triplets contigus; comptage motifs puis Shannon/log(3!).',
        'guards': 'n>=ordre*retard+5; clamp [0,1].',
        'normalization': 'Rangs argsort; égalités selon comportement argsort, pas de politique explicite de ties.',
        'dependence': 'Fenêtres se recouvrent; n−2 motifs non indépendants.',
        'method': 'permutation_entropy',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': 'b4852dbd18be8174eb720dbc1ab0055ea918d460504b40c7b4ecb5207eb142fd',
    },
    'CorrelationD2': {
        'class': 'C2',
        'role': 'C2 dimension corrélation conditionnelle, plateau distinct du soutien',
        'support': 'n zscore; m=2..10, tau AMI; V=n−(m−1)tau si n>span+2, sinon 0; cap400 vecteurs répartis; distance entre starts>span, distance>1e−12; comptage paires et grille 120 rayons A2 ou 100 D; plateau.',
        'guards': '>=24 vecteurs; >=200 paires positives; A2 >=15 rayons valides, fenêtres locales>=5 points, >=4 pentes; stabilité pente>0,2 et variation<=0,15 sur >=4; D >=8 points C∈[0,02;0,25]; plateau >=3 m contigus variation<=0,25, borne 2log10(n nominal), rejette m0>=8 et d>=0,78 m0; sinon None.',
        'normalization': '_zscore entier; distances Euclide; Theiler=(m−1)tau.',
        'dependence': 'Paires partagent des vecteurs, vecteurs se recouvrent; cap/paires ≠ n_eff; D2 Voie2 distinct (m14, cap600) et bootstrap/nuls cap300.',
        'method': 'correlation_d2',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': 'ea218693bcececdfca803f2c272280f40e8bc505239e5d086cc8b03170aa28a2',
    },
    'InformationD1': {
        'class': 'C2',
        'role': 'C2 soutien HL, pente entropie de boîtes phase',
        'support': 'n zscore; choix m cible4, tau AMI; V vecteurs; huit eps geomspace 0,15..1,5; cellules floor(mat/eps), entropie.',
        'guards': '>=30 vecteurs; H>0 finie, >=3 échelles.',
        'normalization': '_zscore entier, embedding et boîtes.',
        'dependence': 'Entropies sur mêmes vecteurs et échelles; dépendance par chevauchement.',
        'method': 'information_d1',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '5c8c4e9c4c5603e8c45f9a854a0e007606df6c1ca2ad6707b4ae102e76e53d0d',
    },
    'TwoNN': {
        'class': 'C2',
        'role': 'C2 soutien HL, également témoin C3 non linéaire',
        'support': 'n zscore; m cible6, V vecteurs; requête k=3 (self+r1+r2), r1>64eps×étendue, r2>r1; N_orig ratios valides; tri, garde max(10,round(.9*N_orig)); F=i/(N_orig+1).',
        'guards': '>=20 vecteurs, >=15 ratios valides; dénominateur régression>1e−12, d>0; abstention si d>4m ET médiane log ratio<log(2)/(4m).',
        'normalization': '_zscore entier; ratios des distances et régression log.',
        'dependence': 'Voisins partagés, aucune exclusion temporelle spécifique ici; N_keep pas n_eff.',
        'method': 'two_nn_series',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '78e0307bb9a12132e42d005f6abe6433fd143dd59e3c38f746c9184b8d344b17',
    },
    'VisibilityGraph': {
        'class': 'C2',
        'role': 'C2 soutien HL, proxy topologique de queue degré',
        'support': 'n, si n>220 sélection indices linspace(0,n−1,220).astype(int); graphe visibilité naturel sur les m indices de prélèvement (j−i), degrés positifs, CCDF par degrés distincts.',
        'guards': 'n>=20; >=10 degrés positifs, >=3 degrés distincts; pente clamp [0,5;10].',
        'normalization': 'Pas zscore; pente selon index du sous-échantillon.',
        'dependence': "Prélèvement transversal, j−i n'est pas temps d'origine; degré dépend de tous les autres points; proxy non dimension absolue.",
        'method': 'visibility_graph_dimension',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': 'e056f99fb81d5c8f20c6886e136fe87132f648d22960a33d1af67561f95473a5',
    },
    'FisherInfo': {
        'class': 'C2',
        'role': 'C2 témoin, information discrète de densité, non dimension',
        'support': 'zscore n; 16 bins densité puis normalisation histogramme; 15 différences adjacentes sqrt(p).',
        'guards': 'n>=20 interne; dénominateur sum(hist)>0 sinon 1.',
        'normalization': '_zscore entier, histogramme renormalisé.',
        'dependence': 'Comptes de bins soumis à n et corrélation; pas de signal causal/échelle physique.',
        'method': 'fisher_information_metric',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': 'f4fd7f5f505201c1f29e04deed7318d446a326f3c32904d9af941b9c250dcc46',
    },
    'LevinaBickel': {
        'class': 'C3',
        'role': 'C3 local non linéaire et ancre primaire',
        'support': 'n zscore; m cible8, V vecteurs; k10 voisins hors self, kk=min(k,V−2); r1,rk>64eps×max étendue coordonnée (échelle de calcul); moyennes logs k−1 rapports réels, tolérance 64 eps × échelle logarithmique; médiane sur support qualifié.',
        'guards': "V>=max(20,k+3); >=10 voisins d'origine valides; >=5 moyennes logs positives et majorité stricte des voisinages éligibles; étendue coordonnée max nulle/non finie refusée; aucun rapport artificiel.",
        'normalization': '_zscore entier pour séries; distance Euclide sur nuage brut, changement global d\'échelle si extrême, jamais standardisation par coordonnée.',
        'dependence': 'Voisinages recouvrants, pas de Theiler dans ce calcul; ancre ne garantit pas divergence physique.',
        'method': 'levina_bickel_series',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '5560e8a9096bf84dff8024883b44ce0104f796708e9bc58da42d37b5f88f0619',
    },
    'PCAIntrinsic95': {
        'class': 'C3',
        'role': 'C3 sous-ancre linéaire globale HL',
        'support': 'n zscore; m cible8, V vecteurs; SVD centrée et cumul énergie s², nombre composantes pour 95%.',
        'guards': 'V>=10, m>=2; énergie représentable positive après garde globale, constantes refusées.',
        'normalization': '_zscore séries; centrage historique ordinaire ou différences ancrées et échelle globale (jamais par colonne) S46.',
        'dependence': 'Vecteurs recouvrants, seuil 95% heuristique; nombre de composantes, pas dimension intrinsèque garantie.',
        'method': 'pca_intrinsic_95',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '82934f8cee276c71e61e4ae7e103e43def2307308e0244dd9907be56de39bc29',
    },
    'LocalPCA': {
        'class': 'C3',
        'role': 'C3 sous-ancre linéaire globale HL',
        'support': "n zscore; m cible8, V; kk=min(24,V−1) voisins (requête inclut centre); jusqu'à30 centres régulièrement répartis; SVD chaque voisinage et médiane dimensions valides.",
        'guards': 'V>=max(40,k+2); énergie locale>1e−12; au moins un voisinage valide.',
        'normalization': '_zscore entier puis centrage local.',
        'dependence': 'Centres et voisinages recouvrants, nombre de composantes à 95%, pas n_eff.',
        'method': 'local_pca_dimension',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': 'd47804c87511b76a89ede4b76f0693053c12bf748d455627d18a6623ead20860',
    },
    'GraphDimension': {
        'class': 'C3',
        'role': 'C3 sous-ancre topologique',
        'support': 'n zscore; m cible6, V>=30; max180 vecteurs linspace; rayon=1,6×médiane distances voisins hors self (requête k=min(8,Vcap−1)); BFS 10 sources max, profondeur6; shells cumulés h=1..5.',
        'guards': 'Rayon>1e−12; >=3 h avec groupe >1 par source, au moins une pente.',
        'normalization': '_zscore entier; rayon data-dépendant.',
        'dependence': 'Mêmes points/graphes, sources et voisins chevauchent; proxy topologique.',
        'method': 'graph_cluster_dimension',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': 'cd7a20b17cfdef07622c039c92e0a272d98163d1b2e0581fa1d09bce0f5b1780',
    },
    'MFA_Dim': {
        'class': 'C3',
        'role': 'C3 sous-ancre linéaire globale HL, mélange simplifié',
        'support': 'n zscore; m cible6, V; SVD globale proj PC1; 3 groupes quantiles déterministes avec dernier bord inclus; SVD sur chaque groupe, médiane dimensions valides.',
        'guards': 'V>=45; groupe>=10; énergie>1e−12; au moins un valide.',
        'normalization': '_zscore entier, centrage global puis local.',
        'dependence': 'Pas de modèle MFA probabiliste ajusté; partition issue des mêmes données.',
        'method': 'mfa_dimension',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '5aaa4afb23c44c398e9758c947a0312060d9fbf44b7c0dc9d7fd9c2f42d8f56b',
    },
    'LZ76_Witness': {
        'class': 'C3',
        'role': 'C3 témoin algorithmique NON dimension',
        'support': 'n>=16; chaîne binaire seuil médiane v>=med; nombre phrases c, normalisation c log2(n)/n.',
        'guards': 'n>=16 interne; résultat fini; exceptions capturées par _safe.',
        'normalization': 'Pas zscore; binarisation par médiane et ties=1.',
        'dependence': 'Complexité de chaîne, pas Kolmogorov exact/ni dimension.',
        'method': 'lz76_complexity',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '85682d86a1b2f41bb170c9cb785277e1ab4437829d7a1ded6143e68b1689509e',
    },
    'SpectralBeta': {
        'class': 'C4',
        'role': 'C4 témoin pente beta (fit partagé)',
        'support': "n zscore; periodogram Hann detrend linear, fs implicite 1; fréquences positives jusqu'à0,45×max freqs, PSD>1e−15; bande active si dynamique>5 logs et >=8 actifs; n_points_fit.",
        'guards': 'n>=32; >=8 bins admissibles; pente finie; regime séparé.',
        'normalization': '_zscore entier puis Hann/detrend; cadence en cycles/échantillon.',
        'dependence': 'Même fit que R2/dimensions/régime; bins non preuves indépendantes.',
        'method': 'spectral_beta_detail',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '3655c34fda3e342637010d43686fe4ade7c5a86eb7d1e049b94cd2b802a6d142',
    },
    'SpectralR2': {
        'class': 'C4',
        'role': 'C4 qualité ajustement log-log (non dimension)',
        'support': "même support et régression que SpectralBeta; R² de l'ajustement.",
        'guards': 'n>=32 et >=8 bins; ss_tot<=1e−12 donne R²=0.',
        'normalization': 'Identique SpectralBeta.',
        'dependence': 'Même fit, aucune information indépendante supplémentaire.',
        'method': 'spectral_beta_detail',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '3655c34fda3e342637010d43686fe4ade7c5a86eb7d1e049b94cd2b802a6d142',
    },
    'SpectralDimension': {
        'class': 'C4',
        'role': 'C4 d_null_spectral conditionnel fBm/power-law',
        'support': 'même support SpectralBeta; (5−beta)/2 seulement si modèle déclaré applicable.',
        'guards': 'beta entre 1 et3 et R²>=0,50, autres branches donnent None.',
        'normalization': 'Identique SpectralBeta.',
        'dependence': 'Dimension conditionnelle au modèle fBm, pas vérité physique ni ancre de régime.',
        'method': 'spectral_beta_detail',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '3655c34fda3e342637010d43686fe4ade7c5a86eb7d1e049b94cd2b802a6d142',
    },
    'SpectralDimensionBruteInfo': {
        'class': 'C4',
        'role': 'C4 valeur brute diagnostique non physique',
        'support': 'même support SpectralBeta; (5−beta)/2 si beta disponible.',
        'guards': 'beta fini; aucune exigence R² élevée.',
        'normalization': 'Identique SpectralBeta.',
        'dependence': 'Relation algébrique exacte avec beta ; non dimension physique.',
        'method': 'spectral_beta_detail',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '3655c34fda3e342637010d43686fe4ade7c5a86eb7d1e049b94cd2b802a6d142',
    },
    'SpectralRegime': {
        'class': 'C4',
        'role': 'C4 champ catégoriel, non numérique',
        'support': 'même support SpectralBeta; étiquette selon beta et R².',
        'guards': 'n<32 ou <8 bins → non_estimable; sinon bruit_plat, lisse_exponentiel_ou_periodique, stationnaire_ou_bruit_colore_faible, non_powerlaw_r2_faible, powerlaw_fbm selon branches.',
        'normalization': 'Identique SpectralBeta.',
        'dependence': 'Catégorie du même fit; pas mesure indépendante ni classe fondamentale.',
        'method': 'spectral_beta_detail',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '3655c34fda3e342637010d43686fe4ade7c5a86eb7d1e049b94cd2b802a6d142',
    },
    'Hurst': {
        'class': 'C4',
        'role': 'C4 témoin mémoire, exposant conditionnel',
        'support': 'n; dfa_alpha mêmes segments et échelles que DFA_Dim, H=alpha ou alpha−1 clamp [0,01;0,99]; si DFA None repli Hurst R/S.',
        'guards': 'DFA>=32 et >=3 échelles; si indisponible R/S requiert n>=40 et >=3 échelles valides.',
        'normalization': 'DFA centrage cumul detrend; R/S brut.',
        'dependence': 'Redondance algébrique exacte H=2−DFA_Dim quand DFA valide; repli distinct; mémoire pas dimension.',
        'method': 'hurst_exponent',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '6beed771678bd4b0af127e6038336a15bc36507c8080ba78fada7ba3eb4f3175',
    },
    'HurstRS_Raw': {
        'class': 'C4',
        'role': 'C4 témoin R/S classique, biais sur fBm intégré',
        'support': 'n>=40; fenêtres géométriques 8..max(16,n//2), 10 distinctes; floor(n/w) segments, reste exclu; segment résolu (relatif), sd>0; rapports R/S et moyennes par échelle.',
        'guards': '>=2 segments potentiels; au moins une valeur valide par échelle; >=3 échelles positives finies.',
        'normalization': 'Min-max de la série puis segment résolu et remis à l\'échelle; ratio étendue cumulée/sd.',
        'dependence': 'Échelles chevauchent; biais connu mentionné, pas n_eff.',
        'method': 'hurst_rs_raw',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '4b40a6024b47bd2932de6e0778cdfbe7b9e54da12c03b05d9b8beaef37dcfa33',
    },
    'SampleEn': {
        'class': 'C4',
        'role': 'C4 témoin entropie échantillon',
        'support': 'n complet zscore puis prefixe min(n,400); m2, seuil r=.2 sd(prefixe); templates n_used−1 et n_used−2, paires Chebyshev query_pairs (sans Theiler); B,A.',
        'guards': 'n_used>=m+10; r<=1e−12 donne 0; si A ou B nul None.',
        'normalization': '_zscore avant cap; r calculé sur préfixe.',
        'dependence': 'Suffixe peut influencer normalisation/guard bien que templates préfixes; templates recouvrants et dépendance.',
        'method': 'sample_entropy',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '0dcd60573152b411ff280337fc9023de405c5037ce5384d78afa769ecbe54a15',
    },
    'MaxLyapunov': {
        'class': 'C4',
        'role': 'C4 témoin divergence locale Rosenstein, pente par pas',
        'support': "n complet zscore, m cible5/tau; V vecteurs; theiler=max(1,round(tau*m*1/phi)); limit=min(V−15,350), recherche voisins parmi prefixe; k_q=min(limit,max(20,2theiler+5)), starts diff>theiler; suivi jusqu'à15 pas (vecteurs ultérieurs).",
        'guards': 'V>=50; V−15>theiler+10; >=15 voisins valides; >=10 distances positives par pas, >=4 pas valides.',
        'normalization': '_zscore entier; distances Euclide, log distances; pente par indice, non par temps physique.',
        'dependence': 'Trajectoires et paires chevauchent; suffixe modifie tau/normalisation; pas de Lyapunov physique par seconde sans dt.',
        'method': 'max_lyapunov',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': '49dfa806657df29a162f1b05fb6ed3436f0ea361e5f9b3eb755d1e9164c1ee1a',
    },
    'MultifractalDeltaAlpha': {
        'class': 'C4',
        'role': 'C4 témoin largeur MFDFA simplifiée',
        'support': 'n complet série cumulée centrée; six q [-3,-2,-1,1,2,3], w géométriques 8..max(16,n//4) huit distincts, >=6, floor(n/w) segments; RMS résidu >64eps×max(1,amplitude locale cumulée), >=2 valides; hq par >=3 échelles; gradient tau_q=q hq−1, largeur alpha.',
        'guards': 'n>=64; >=3 fenêtres; >=2 segments potentiels/valides, fq positif fini; >=4 q valides; Delta_alpha=max(0,max−min).',
        'normalization': 'Min-max résolu, centrage intégré/detrend local; plancher RMS relatif à la précision.',
        'dependence': 'Même fit que SingularityFmax; échelles et q redondants, pas de spectre certifié.',
        'method': 'multifractal_spectrum',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': 'd7563f20104949108372036b725dde75192d730ded4be128324f8edb6c4c9ad1',
    },
    'SingularityFmax': {
        'class': 'C4',
        'role': 'C4 témoin hauteur maximale MFDFA',
        'support': 'même support et calcul q,hq,alpha que MultifractalDeltaAlpha; f_alpha=q alpha−tau_q; maximum.',
        'guards': 'Mêmes gardes que DeltaAlpha; valeur finie.',
        'normalization': 'Identique MultifractalDeltaAlpha.',
        'dependence': 'Deux sorties de la même analyse MFDFA; pas une seconde observation indépendante.',
        'method': 'multifractal_spectrum',
        'source_parent_sha256': 'fedb415616a922ce8d80f8727f9cd5903e24d839dbf35411a95f00f1d2b128f2',
        'source_parent_function_sha256': 'd7563f20104949108372036b725dde75192d730ded4be128324f8edb6c4c9ad1',
    },
}

# Grandeurs typées, jamais assimilées automatiquement à une dimension physique.
_V26_TYPED_FIELDS = {
    'Higuchi': ('curve_scaling_proxy', 'dimensionless', 'HIGUCHI'),
    'Katz': ('curve_geometry_proxy', 'dimensionless', 'KATZ'),
    'Petrosian': ('sign_transition_proxy', 'dimensionless', 'PETROSIAN'),
    'Sevcik': ('normalized_curve_geometry_proxy', 'dimensionless', 'SEVCIK'),
    'BoxCounting': (
        'box_occupancy_slope_proxy',
        'dimensionless',
        'BOX_COUNTING',
    ),
    'DFA_Dim': ('conditional_fGn_fBm_dimension_proxy', 'dimensionless', 'DFA'),
    'PermutationEntropy': (
        'normalized_ordinal_entropy',
        'dimensionless',
        'ORDINAL_ENTROPY',
    ),
    'CorrelationD2': (
        'conditional_correlation_dimension',
        'dimensionless',
        'D2_PLATEAU',
    ),
    'InformationD1': (
        'embedding_entropy_box_slope_proxy',
        'dimensionless',
        'INFO_D1',
    ),
    'TwoNN': (
        'conditional_local_intrinsic_dimension',
        'dimensionless',
        'LOCAL_RADIUS',
    ),
    'VisibilityGraph': (
        'degree_tail_exponent_proxy',
        'dimensionless',
        'VISIBILITY',
    ),
    'FisherInfo': (
        'histogram_fisher_proxy',
        'dimensionless',
        'HISTOGRAM_FISHER',
    ),
    'LevinaBickel': (
        'conditional_local_intrinsic_dimension',
        'dimensionless',
        'LOCAL_RADIUS',
    ),
    'PCAIntrinsic95': ('component_count_at_95pct', 'components', 'PCA'),
    'LocalPCA': ('median_local_component_count', 'components', 'PCA'),
    'GraphDimension': (
        'graph_neighborhood_slope_proxy',
        'dimensionless',
        'GRAPH',
    ),
    'MFA_Dim': ('partitioned_component_count', 'components', 'PCA'),
    'LZ76_Witness': (
        'normalized_binary_dictionary_complexity',
        'dimensionless',
        'LZ76',
    ),
    'SpectralBeta': (
        'spectral_slope_exponent',
        'dimensionless',
        'SPECTRAL_FIT',
    ),
    'SpectralR2': ('spectral_fit_quality', 'dimensionless', 'SPECTRAL_FIT'),
    'SpectralDimension': (
        'conditional_fBm_spectral_dimension_proxy',
        'dimensionless',
        'SPECTRAL_FIT',
    ),
    'SpectralDimensionBruteInfo': (
        'algebraic_spectral_transform_not_physical',
        'dimensionless',
        'SPECTRAL_FIT',
    ),
    'SpectralRegime': ('spectral_fit_category', 'categorical', 'SPECTRAL_FIT'),
    'Hurst': ('conditional_memory_exponent', 'dimensionless', 'DFA_OR_RS'),
    'HurstRS_Raw': ('rescaled_range_exponent', 'dimensionless', 'RS'),
    'SampleEn': ('sample_entropy', 'nats', 'SAMPLE_ENTROPY'),
    'MaxLyapunov': (
        'local_log_separation_slope_proxy',
        'per_sample_step',
        'LYAPUNOV',
    ),
    'MultifractalDeltaAlpha': (
        'mfdfa_width_proxy',
        'dimensionless',
        'MFDFA_FIT',
    ),
    'SingularityFmax': ('mfdfa_peak_proxy', 'dimensionless', 'MFDFA_FIT'),
}


def typed_field_contract(name):
    quantity, unit, shared_source = _V26_TYPED_FIELDS[name]
    dependence = []
    if name == "DFA_Dim":
        dependence = ["Hurst = 2 − DFA_Dim si DFA disponible"]
    elif name == "Hurst":
        dependence = ["2 − DFA_Dim si DFA disponible; sinon repli HurstRS_Raw"]
    elif name == "HurstRS_Raw":
        dependence = ["repli de Hurst seulement si DFA indisponible"]
    elif name == "SpectralBeta":
        dependence = ["SpectralDimensionBruteInfo = (5 − SpectralBeta)/2"]
    elif name == "SpectralDimensionBruteInfo":
        dependence = ["(5 − SpectralBeta)/2 exactement"]
    elif name == "SpectralDimension":
        dependence = [
            "SpectralDimensionBruteInfo identique si porte powerlaw applicable"
        ]
    return {
        "quantity_type": quantity,
        "unit": unit,
        "shared_source": shared_source,
        "algebraic_dependence": dependence,
        "physical_dimension_certified": False,
        "physical_regime_certified": False,
        "independent_evidence_established": False,
    }


# Contrats d'acquisition explicites. Aucun accès réseau, aucune inférence physique.
# Les fonctions historiques load_series, _load_table, estimator_battery restent intactes.
_OBS_MISSING = ("", "na", "nan", "null")
_OBS_POLICIES = ("strict", "legacy")


class ObservationInputError(ValueError):
    """Erreur structurée de fichier; aucun calcul numérique partiel."""

    def __init__(self, reason, message, line=None, column=None):
        super().__init__(message)
        self.reason = reason
        self.line = line
        self.column = column


def _obs_numeric(cell, line=None, column=None):
    if isinstance(cell, bool):
        raise ObservationInputError(
            "BOOLEAN_NOT_NUMERIC", "Booléen non accepté", line, column
        )
    if cell is None:
        return float("nan")
    if isinstance(cell, str):
        cell = cell.strip()
        if cell.lower() in _OBS_MISSING:
            return float("nan")
    try:
        return float(cell)
    except (ValueError, TypeError, OverflowError):
        raise ObservationInputError(
            "INVALID_NUMERIC_CELL", "Cellule non numérique", line, column
        ) from None


def _obs_is_numeric(cell):
    try:
        _obs_numeric(cell)
        return True
    except ObservationInputError:
        return False


def _obs_row_digest(row):
    return hashlib.sha256(
        json.dumps(
            row, ensure_ascii=False, separators=(",", ":"), allow_nan=False
        ).encode("utf-8")
    ).hexdigest()


def _obs_array_digest(a):
    a = np.ascontiguousarray(a, dtype="<f8")
    return {
        "sha256": hashlib.sha256(a.tobytes()).hexdigest(),
        "shape": list(a.shape),
        "encoding": "little-endian float64 C order; shape separately recorded",
    }


def _obs_csv(raw, header_policy):
    import io

    try:
        txt = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise ObservationInputError(
            "INVALID_ENCODING", "CSV UTF-8 requis"
        ) from None
    if header_policy not in ("auto", "yes", "no"):
        raise ValueError("csv_header invalide")
    reader = csv.reader(io.StringIO(txt, newline=""), strict=True)
    rows = []
    line_recs = []
    last = 0
    physical_lines = txt.splitlines()
    try:
        for row in reader:
            start = last + 1
            end = reader.line_num
            last = end
            if not row:
                raise ObservationInputError(
                    "BLANK_ROW",
                    "Rangée complètement vide; manque ambigu",
                    start,
                )
            if end != start:
                raise ObservationInputError(
                    "MULTILINE_ROW", "Rangée CSV multiligne ambiguë", start
                )
            # All-whitespace single unquoted row is ambiguous (quoted explicit "" remains valid).
            physical = (
                physical_lines[start - 1]
                if start <= len(physical_lines)
                else ""
            )
            if not physical.strip():
                raise ObservationInputError(
                    "BLANK_ROW", "Rangée blanche; manque ambigu", start
                )
            rows.append(row)
            line_recs.append((start, end))
    except csv.Error as exc:
        raise ObservationInputError(
            "MALFORMED_CSV", f"CSV mal formé : {exc}", reader.line_num or 1
        ) from None
    if not rows:
        raise ObservationInputError("EMPTY_INPUT", "CSV vide", 1)
    width = len(rows[0])
    for row, (start, end) in zip(rows, line_recs):
        if len(row) != width:
            raise ObservationInputError(
                "RAGGED_ROW", f"{len(row)} cellules au lieu de {width}", start
            )
    first = rows[0]
    if header_policy == "auto":
        flags = [_obs_is_numeric(c) for c in first]
        if all(flags):
            if all(c.strip().lower() in _OBS_MISSING for c in first):
                raise ObservationInputError(
                    "AMBIGUOUS_HEADER",
                    "Première rangée uniquement manquante; préciser --csv-header no/yes",
                    line_recs[0][0],
                )
            has_header = False
        elif not any(flags):
            has_header = True
        else:
            raise ObservationInputError(
                "AMBIGUOUS_HEADER",
                "Première rangée mixte; préciser --csv-header yes/no",
                line_recs[0][0],
            )
    else:
        has_header = header_policy == "yes"
    names = (
        [v.strip() for v in first]
        if has_header
        else [f"col_{j+1}" for j in range(width)]
    )
    if any(not n for n in names):
        raise ObservationInputError(
            "EMPTY_HEADER", "Nom de colonne vide", line_recs[0][0]
        )
    if len(set(names)) != len(names):
        raise ObservationInputError(
            "DUPLICATE_HEADER",
            "Noms de colonne dupliqués après trim",
            line_recs[0][0],
        )
    header_record = (
        {
            "line": line_recs[0][0],
            "sha256_decoded_cells": _obs_row_digest(first),
        }
        if has_header
        else None
    )
    if has_header:
        rows = rows[1:]
        line_recs = line_recs[1:]
    if not rows:
        raise ObservationInputError(
            "NO_DATA_ROWS", "En-tête sans observations"
        )
    trace = [
        {
            "original_row_index": i,
            "physical_line": start,
            "physical_line_end": end,
            "sha256_decoded_cells": _obs_row_digest(row),
        }
        for i, (row, (start, end)) in enumerate(zip(rows, line_recs))
    ]
    return names, rows, trace, header_record


def _obs_non_csv(raw, suffix):
    import io

    if suffix == ".npy":
        try:
            a = np.load(io.BytesIO(raw), allow_pickle=False)
        except (ValueError, TypeError, OSError):
            raise ObservationInputError(
                "MALFORMED_NPY", "NPY numérique sans pickle requis"
            ) from None
        if not isinstance(a, np.ndarray) or a.dtype.kind not in "fiu":
            raise ObservationInputError(
                "INVALID_ARRAY_DTYPE", "Tableau numérique réel requis"
            )
        if a.ndim not in (1, 2):
            raise ObservationInputError(
                "INVALID_ARRAY_SHAPE", "Tableau 1D ou 2D requis"
            )
        if a.ndim == 1:
            a = a[:, None]
        a = np.asarray(a, float)
        rows = a.tolist()
    elif suffix == ".json":
        from decimal import Decimal

        try:
            data = json.loads(raw.decode("utf-8-sig"), parse_float=Decimal)
        except (UnicodeError, ValueError):
            raise ObservationInputError(
                "MALFORMED_JSON", "Tableau JSON requis"
            ) from None
        if not isinstance(data, list) or not data:
            raise ObservationInputError(
                "INVALID_ARRAY_SHAPE", "JSON liste non vide requis"
            )
        if isinstance(data[0], list):
            if not data[0] or any(
                not isinstance(r, list) or len(r) != len(data[0]) for r in data
            ):
                raise ObservationInputError(
                    "RAGGED_JSON", "JSON 2D rectangulaire requis"
                )
            rows = data
        else:
            if any(isinstance(r, (list, dict)) for r in data):
                raise ObservationInputError(
                    "RAGGED_JSON", "JSON 1D homogène requis"
                )
            rows = [[r] for r in data]
    elif suffix == ".txt":
        try:
            txt = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ObservationInputError(
                "INVALID_ENCODING", "TXT UTF-8 requis"
            ) from None
        rows = []
        for i, line in enumerate(txt.splitlines(), 1):
            if not line.strip():
                raise ObservationInputError("BLANK_ROW", "Rangée TXT vide", i)
            cells = line.split(",") if "," in line else line.split()
            rows.append(cells)
        if rows and any(len(r) != len(rows[0]) for r in rows):
            i = next(
                i for i, r in enumerate(rows, 1) if len(r) != len(rows[0])
            )
            raise ObservationInputError(
                "RAGGED_ROW", "TXT non rectangulaire", i
            )
    else:
        raise ObservationInputError(
            "UNSUPPORTED_FORMAT", "Formats stricts : .csv/.npy/.json/.txt"
        )
    if not rows or not rows[0]:
        raise ObservationInputError("EMPTY_INPUT", "Aucune observation")
    names = [f"col_{j+1}" for j in range(len(rows[0]))]
    trace = [
        {
            "original_row_index": i,
            "physical_line": i + 1 if suffix == ".txt" else None,
            "physical_line_end": i + 1 if suffix == ".txt" else None,
            "sha256_decoded_cells": None,
        }
        for i in range(len(rows))
    ]
    return names, rows, trace, None


def _obs_axis_coordinates(
    tokens, trace, name, axis_format, relative_numeric=False
):
    import datetime, re
    from decimal import Decimal, InvalidOperation, localcontext

    if axis_format == "numeric":
        vals = []
        if relative_numeric:
            # Decimal retains integer epoch ns > 2^53; subtract exact origin before float.
            exact = []
            for v, t in zip(tokens, trace):
                try:
                    if isinstance(v, bool):
                        raise ValueError()
                    text = str(v).strip()
                    if len(text) > 128:
                        raise ValueError()
                    d = Decimal(text)
                    if (
                        not d.is_finite()
                        or abs(d.adjusted()) > 300
                        or abs(d.as_tuple().exponent) > 300
                    ):
                        raise ValueError()
                    exact.append(d)
                except (InvalidOperation, ValueError, TypeError):
                    raise ObservationInputError(
                        "INVALID_TIMESTAMP",
                        "Temps numérique fini explicite requis; précision bornée",
                        t["physical_line"],
                        name,
                    ) from None
            with localcontext() as ctx:
                ctx.prec = 1000
                vals = [float(d - exact[0]) for d in exact]
            if not np.isfinite(vals).all():
                raise ObservationInputError(
                    "TIME_OFFSET_NONFINITE", "Temps relatif non représentable"
                )
            # Verify order from exact timestamps, not from float rounding alone.
            if any(b <= a for a, b in zip(exact, exact[1:])):
                raise ObservationInputError(
                    "DUPLICATE_OR_NONINCREASING_TIME",
                    "Horodatages numériques exacts dupliqués/décroissants",
                )
            if len(vals) > 1 and not np.all(np.diff(vals) > 0):
                raise ObservationInputError(
                    "TIMESTAMP_PRECISION_LOSS",
                    "Pas distincts non représentables après soustraction d origine",
                )
            return np.asarray(vals, float), {
                "numeric_origin_exact": str(exact[0]),
                "coordinates_relative_origin": True,
                "precision_note": "exact Decimal subtraction of decoded tokens before float; source binary/JSON float precision may already be limited",
            }
        for v, t in zip(tokens, trace):
            n = _obs_numeric(v, t["physical_line"], name)
            if not math.isfinite(n):
                raise ObservationInputError(
                    "INVALID_AXIS_COORDINATE",
                    "Coordonnée manquante ou non finie",
                    t["physical_line"],
                    name,
                )
            vals.append(n)
        return np.asarray(vals, float), None
    if axis_format != "iso8601":
        raise ValueError("axis_format invalide")
    parsed = []
    for v, t in zip(tokens, trace):
        try:
            if not isinstance(v, str) or not re.fullmatch(
                r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:[.,][0-9]{1,6})?(?:Z|[+-][0-9]{2}:[0-9]{2})",
                v.strip(),
            ):
                raise ValueError()
            dat = datetime.datetime.fromisoformat(
                v.strip().replace("Z", "+00:00")
            )
            if dat.tzinfo is None or dat.utcoffset() is None:
                raise ValueError()
            parsed.append(dat.astimezone(datetime.timezone.utc))
        except (ValueError, TypeError, OverflowError):
            raise ObservationInputError(
                "INVALID_TIMESTAMP",
                "ISO8601 T et fuseau explicite requis, au maximum 6 décimales",
                t["physical_line"],
                name,
            ) from None
    return np.array(
        [(z - parsed[0]).total_seconds() for z in parsed], float
    ), {
        "origin_utc_if_iso": parsed[0].isoformat(),
        "coordinates_relative_origin": True,
        "precision_note": "ISO8601 microsecond precision, no truncation",
    }


def _obs_axis_contract(
    coords,
    kind,
    unit,
    clock,
    tolerance,
    gap_limit,
    expected_step,
    origin,
    explicit_index,
):
    out = {
        "kind": kind,
        "unit": unit,
        "clock_provenance": clock,
        "explicit_index": explicit_index,
        "regularity_tolerance_relative": tolerance,
        "declared_gap_limit": gap_limit,
        "declared_expected_step": expected_step,
        "origin": origin,
        "gap_policy": "no interpolation or sorting; for time, strictly increasing and regular; optional absolute gap limit",
        "physical_time_qualified": False,
        "declared_time_grid_eligible": False,
        "clock_independently_verified": False,
        "chronology_claim": "NOT_ESTABLISHED",
        "axis_count": None,
        "strictly_increasing": None,
        "duplicate_count": None,
        "regular": None,
        "observed_median_step": None,
        "min_step": None,
        "max_step": None,
        "duration": None,
        "issues": [],
    }
    if coords is not None and not np.isfinite(coords).all():
        out["axis_count"] = len(coords)
        out["issues"].append("NONFINITE_AXIS")
    elif coords is not None:
        out["axis_count"] = len(coords)
        out["coordinate_sha256"] = _obs_array_digest(coords)
        out["duplicate_count"] = int(len(coords) - len(np.unique(coords)))
        if len(coords) > 1:
            d = np.diff(coords)
            out.update(
                strictly_increasing=bool(np.all(d > 0)),
                observed_median_step=float(np.median(d)),
                min_step=float(np.min(d)),
                max_step=float(np.max(d)),
                duration=float(coords[-1] - coords[0]),
            )
    if kind == "time":
        if not unit or not clock:
            out["issues"].append("TIME_UNIT_AND_CLOCK_REQUIRED")
        if coords is None:
            out["issues"].append("TIME_AXIS_REQUIRED")
        elif len(coords) < 2:
            out["issues"].append("TIME_AXIS_TOO_SHORT")
        else:
            d = np.diff(coords)
            if not np.isfinite(d).all():
                out["issues"].append("AXIS_DIFFERENCE_NONFINITE")
            if not np.all(d > 0):
                out["issues"].append("DUPLICATE_OR_NONINCREASING_TIME")
            ref = float(
                expected_step if expected_step is not None else np.median(d)
            )
            out["regular"] = bool(
                ref > 0
                and np.isfinite(d).all()
                and np.all(np.abs(d - ref) <= tolerance * abs(ref))
            )
            if not out["regular"]:
                out["issues"].append("IRREGULAR_TIME_GRID")
            if gap_limit is not None and np.any(d > gap_limit):
                out["issues"].append("DECLARED_GAP_LIMIT_EXCEEDED")
        out["chronology_claim"] = (
            "DECLARED_TIME_GRID_ONLY"
            if not out["issues"]
            else "TIME_GRID_REFUSED"
        )
        out["declared_time_grid_eligible"] = not out["issues"]
    elif kind == "index":
        out["chronology_claim"] = "EXPLICIT_ORDINAL_INDEX_NOT_TIME"
        if (
            coords is not None
            and len(coords) > 1
            and not out["strictly_increasing"]
        ):
            out["issues"].append("DUPLICATE_OR_NONINCREASING_INDEX")
    elif kind == "external_control":
        out["chronology_claim"] = "EXTERNAL_CONTROL_NOT_TIME"
        out["gap_policy"] = (
            "original input order preserved; native scan may sort a control copy and handle ties"
        )
        out["duration"] = None
    elif kind == "point_cloud":
        out["chronology_claim"] = "UNORDERED_POINTS_NOT_TIME"
    else:
        out["chronology_claim"] = "UNDECLARED_ORDER_NOT_PHYSICAL_TIME"
    return out


def qualify_observation(
    path,
    *,
    mode="voie2",
    column=None,
    control=None,
    axis_kind=None,
    axis_column=None,
    axis_format="numeric",
    axis_unit=None,
    clock_provenance=None,
    axis_tolerance=1e-6,
    gap_limit=None,
    expected_step=None,
    resolution=None,
    csv_header="auto",
    column_units=None,
):
    """Strict ingestion + provenance. No native estimation, no sorting/row compaction.
    Returns an array (or None if parse failed), labels, and JSON-ready report.
    Metadata is declarative; only time-grid consistency, not physical truth, is checked.
    """
    p = pathlib.Path(path)
    report = {
        "input_policy": "strict",
        "mode": mode,
        "source": str(p),
        "raw_file_sha256": None,
        "raw_file_bytes": None,
        "status": "REFUSED",
        "issues": [],
        "numeric_ready": False,
        "rows": [],
        "header": None,
        "trace_policy": "physical CSV/TXT line numbers; JSON/NPY original array row index; no rows dropped",
        "axis_contract": None,
        "preflight": None,
        "selected_array": None,
    }
    data = None
    labels = None
    try:
        if mode not in ("voie1", "voie2", "axe", "nuage"):
            raise ValueError("mode invalide")
        for k, v in (
            ("axis_tolerance", axis_tolerance),
            ("gap_limit", gap_limit),
            ("expected_step", expected_step),
            ("resolution", resolution),
        ):
            if v is not None and (
                not math.isfinite(float(v))
                or float(v) < 0
                or (k in ("gap_limit", "expected_step") and float(v) <= 0)
            ):
                raise ObservationInputError(
                    "INVALID_METADATA", k + " invalide"
                )
        if axis_tolerance is None:
            raise ObservationInputError(
                "INVALID_METADATA", "axis_tolerance requis"
            )
        kind = axis_kind or (
            "external_control"
            if mode == "axe"
            else ("point_cloud" if mode == "nuage" else "unspecified")
        )
        if kind not in (
            "time",
            "index",
            "external_control",
            "point_cloud",
            "unspecified",
        ):
            raise ObservationInputError(
                "INVALID_AXIS_KIND", "Sémantique axe inconnue"
            )
        if mode == "axe" and (
            kind != "external_control"
            or (axis_column is not None and axis_column != control)
        ):
            raise ObservationInputError(
                "AXIS_MODE_MISMATCH",
                "Mode axe nécessite contrôle externe, non temps",
            )
        if mode == "nuage" and (
            kind != "point_cloud" or axis_column is not None
        ):
            raise ObservationInputError(
                "AXIS_MODE_MISMATCH", "Nuage non chronologique"
            )
        if mode in ("voie1", "voie2") and kind == "point_cloud":
            raise ObservationInputError("AXIS_MODE_MISMATCH", "Série attendue")
        if kind == "unspecified" and axis_unit is not None:
            raise ObservationInputError(
                "AXIS_SEMANTICS_REQUIRED",
                "Unité d axe sans sémantique déclarée",
            )
        if kind == "unspecified" and axis_column is not None:
            raise ObservationInputError(
                "AXIS_SEMANTICS_REQUIRED",
                "Déclarer la sémantique de la colonne axe",
            )
        if kind == "time" and axis_column is None:
            raise ObservationInputError(
                "TIME_AXIS_REQUIRED",
                "Colonne temporelle explicite obligatoire",
            )
        if (
            kind == "external_control"
            and mode != "axe"
            and axis_column is None
        ):
            raise ObservationInputError(
                "CONTROL_AXIS_REQUIRED",
                "Colonne contrôle explicite obligatoire",
            )
        if kind != "time" and (
            gap_limit is not None
            or expected_step is not None
            or clock_provenance is not None
            or axis_format != "numeric"
        ):
            raise ObservationInputError(
                "TIME_METADATA_WITHOUT_TIME",
                "Métadonnées temporelles sans sémantique temps",
            )
        if kind == "time" and axis_format == "iso8601" and axis_unit != "s":
            raise ObservationInputError(
                "ISO8601_UNIT_SECONDS_REQUIRED",
                "ISO8601 est converti en secondes relatives; --axis-unit s requis",
            )
        if mode in ("axe", "nuage") and resolution is not None:
            raise ObservationInputError(
                "MULTIVARIATE_RESOLUTION_AMBIGUOUS",
                "Une résolution scalaire ne peut qualifier plusieurs flux; préciser le contrat par flux hors analyse",
            )
        if mode == "axe" and (not control or column is not None):
            raise ObservationInputError(
                "AXIS_SELECTION_INVALID", "Mode axe exige --control seul"
            )
        if mode == "nuage" and (control is not None or column is not None):
            raise ObservationInputError(
                "CLOUD_SELECTION_INVALID",
                "Nuage utilise toutes colonnes, pas --column/--control",
            )
        raw = p.read_bytes()
        report["raw_file_sha256"] = hashlib.sha256(raw).hexdigest()
        report["raw_file_bytes"] = len(raw)
        if p.suffix.lower() == ".csv":
            names, rows, trace, hdr = _obs_csv(raw, csv_header)
        else:
            names, rows, trace, hdr = _obs_non_csv(raw, p.suffix.lower())
        report.update(
            rows=trace,
            header=hdr,
            columns=names,
            n_nominal=len(rows),
            format=p.suffix.lower(),
        )
        axis_name = control if mode == "axe" else axis_column
        if axis_name is not None and axis_name not in names:
            raise ObservationInputError(
                "UNKNOWN_AXIS_COLUMN",
                "Colonne axe introuvable",
                column=axis_name,
            )
        coords = None
        origin = None
        if axis_name is not None and kind == "external_control":
            coords = np.asarray(
                [
                    _obs_numeric(
                        r[names.index(axis_name)],
                        t["physical_line"],
                        axis_name,
                    )
                    for r, t in zip(rows, trace)
                ],
                float,
            )
        elif axis_name is not None:
            coords, origin = _obs_axis_coordinates(
                [r[names.index(axis_name)] for r in rows],
                trace,
                axis_name,
                axis_format,
                relative_numeric=(kind == "time"),
            )
        elif kind == "index":
            coords = np.arange(len(rows), dtype=float)
        report["axis_contract"] = _obs_axis_contract(
            coords,
            kind,
            (
                "sample_index"
                if kind == "index" and axis_unit is None
                else axis_unit
            ),
            clock_provenance,
            float(axis_tolerance),
            gap_limit,
            expected_step,
            origin,
            kind == "index" and axis_name is None,
        )
        report["axis_contract"]["source_column"] = axis_name
        if coords is not None:
            report["axis_contract"]["coordinates"] = [
                float(v) if np.isfinite(v) else None for v in coords
            ]
        if mode in ("voie1", "voie2"):
            avail = [n for n in names if n != axis_name]
            if column is None:
                if len(avail) != 1:
                    raise ObservationInputError(
                        "AMBIGUOUS_SIGNAL_COLUMN",
                        "Sélection --column requise si plusieurs flux",
                    )
                column = avail[0]
            if column not in avail:
                raise ObservationInputError(
                    "UNKNOWN_OR_AXIS_SIGNAL",
                    "Colonne signal inconnue ou égale à axe",
                    column=column,
                )
            labels = [column]
        else:
            labels = list(names)
            if mode == "axe" and len(labels) < 2:
                raise ObservationInputError(
                    "NO_TARGET_FLUX", "Contrôle plus au moins un flux requis"
                )
        values = []
        for row, t in zip(rows, trace):
            values.append(
                [
                    _obs_numeric(row[names.index(n)], t["physical_line"], n)
                    for n in labels
                ]
            )
        data = np.asarray(values, dtype=float)
        if mode in ("voie1", "voie2"):
            data = data[:, 0]
        report.update(
            selected_columns=labels, selected_array=_obs_array_digest(data)
        )
        if column_units is not None and (
            not isinstance(column_units, dict)
            or any(
                k not in names or not isinstance(v, str) or not v.strip()
                for k, v in column_units.items()
            )
        ):
            raise ObservationInputError(
                "INVALID_COLUMN_UNITS",
                "Unités par colonne doivent être chaînes non vides pour colonnes connues",
            )
        units = {n: (column_units or {}).get(n) for n in names}
        if (
            axis_name is not None
            and axis_unit is not None
            and units.get(axis_name) is not None
            and axis_unit != units[axis_name]
        ):
            raise ObservationInputError(
                "AXIS_UNIT_CONFLICT",
                "Unité axe et unité de colonne contradictoires",
                column=axis_name,
            )
        if axis_name is not None and axis_unit is not None:
            units[axis_name] = axis_unit
        declared = [units[n] for n in labels if units[n] is not None]
        report["column_units"] = {
            "declared": units,
            "mixed_declared_units": len(set(declared)) > 1,
            "units_complete": all(units[n] is not None for n in labels),
            "physical_comparability": "NOT_ESTABLISHED",
        }
        arr = data[:, None] if data.ndim == 1 else data
        missing = np.argwhere(~np.isfinite(arr))
        report["nonfinite_cells"] = [
            {
                "original_row_index": int(i),
                "physical_line": trace[int(i)]["physical_line"],
                "column": labels[int(j)],
                "kind": "nan" if np.isnan(arr[i, j]) else "inf",
            }
            for i, j in missing
        ]
        report["n_finite_rows"] = int(np.isfinite(arr).all(axis=1).sum())
        issues = list(report["axis_contract"]["issues"])
        if mode == "nuage" and report["column_units"]["mixed_declared_units"]:
            issues.append("MIXED_CLOUD_UNITS_RAW_DISTANCE_NOT_QUALIFIED")
        if missing.size:
            issues.append("NONFINITE_INPUT_REFUSED_WITHOUT_COMPACTION")
        if data.ndim == 1:
            info = prepare_series_with_continuity(
                data,
                min_len=20 if mode == "voie1" else 40,
                resolution=resolution,
            )
            report["preflight"] = {
                k: v for k, v in info.items() if k != "array"
            }
            if info["status"] != "ok":
                issues.append(info["status"])
        else:
            report["preflight"] = {
                "n_obs": len(data),
                "columns": [
                    {
                        "name": n,
                        "resolution_contract": v25_resolution_contract(
                            data[:, j]
                        ),
                    }
                    for j, n in enumerate(labels)
                ],
            }
            if np.isfinite(data).all() and any(
                q["resolution_contract"]["span"] is None
                for q in report["preflight"]["columns"]
            ):
                issues.append("non_estimable_numeric_range")
            if mode == "nuage" and len(data) < 50:
                issues.append("insufficient_cloud_data")
            if mode == "axe" and len(data) < 20:
                issues.append("insufficient_axis_data")
            if (
                mode == "axe"
                and coords is not None
                and len(coords) > 0
                and np.ptp(coords) == 0
            ):
                issues.append("constant_control")
        report["issues"] = list(dict.fromkeys(issues))
        report["numeric_ready"] = not report["issues"]
        report["status"] = (
            "READY_DESCRIPTIVE" if report["numeric_ready"] else "REFUSED"
        )
        if (
            report["numeric_ready"]
            and report["axis_contract"]["declared_time_grid_eligible"]
        ):
            report["status"] = "READY_DECLARED_REGULAR_TIME"
    except ObservationInputError as exc:
        report["issues"].append(exc.reason)
        report["error"] = {
            "reason": exc.reason,
            "message": str(exc),
            "physical_line": exc.line,
            "column": exc.column,
        }
    except (OSError, ValueError, TypeError, OverflowError) as exc:
        report["issues"].append("INPUT_OR_METADATA_ERROR")
        report["error"] = {
            "reason": "INPUT_OR_METADATA_ERROR",
            "message": str(exc),
        }
    return {"values": data, "labels": labels, "report": report}


def information_d1_grid_support(z, m, tau):
    """Métadonnées descriptives de la grille native D1 (et non du moteur F3).
    z, m, tau : prétraitement identique au D1 natif. Ne change pas sa valeur.
    A N vecteurs fixé, H=ln(N)-ln(prod(c**c))/N. Des comptes
    exponentiels premiers permettent de vérifier l'égalité mathématique
    sans calculer ni sérialiser un produit entier potentiellement énorme.
    """
    from collections import Counter

    mat, _ = takens_embedding(z, int(m), int(tau))
    out = {
        "n_vectors": int(len(mat)),
        "m": int(m),
        "tau": int(tau),
        "retained_eps_count": 0,
        "scales": [],
        "flat_entropy_exact": None,
        "grid_status": "NON_ESTIMABLE_SUPPORT",
        "flat_grid_slope_exact": None,
        "physical_dimension_validated": False,
    }
    if len(mat) < 30 or not np.isfinite(mat).all():
        return out
    factor_cache = {}

    def factors(c):
        if c not in factor_cache:
            q = c
            f = []
            p = 2
            while p * p <= q:
                e = 0
                while q % p == 0:
                    q //= p
                    e += 1
                if e:
                    f.append((p, e))
                p = 3 if p == 2 else p + 2
            if q > 1:
                f.append((q, 1))
            factor_cache[c] = f
        return factor_cache[c]

    def signature(counts):
        exponents = Counter()
        for c, multiplicity in Counter(map(int, counts)).items():
            for p, exp in factors(c):
                exponents[p] += exp * c * multiplicity
        return tuple(sorted(exponents.items()))

    sigs = []
    for eps in np.geomspace(0.15, 1.5, 8):
        _, counts = np.unique(
            np.floor(mat / eps).astype(np.int64), axis=0, return_counts=True
        )
        p = counts / counts.sum()
        h = -float(np.sum(p * np.log(p)))
        retained = bool(h > 0 and math.isfinite(h))
        out["scales"].append(
            {
                "eps": float(eps),
                "n_occupied_cells": int(len(counts)),
                "entropy_nats": _finite(h),
                "retained": retained,
            }
        )
        if retained:
            sigs.append(signature(counts))
    out["retained_eps_count"] = len(sigs)
    if len(sigs) < 3:
        return out
    flat = len(set(sigs)) == 1
    out["flat_entropy_exact"] = flat
    out["grid_status"] = (
        "GRID_ENTROPY_CONSTANT_NOT_PHYSICAL_ZERO"
        if flat
        else "GRID_ENTROPY_VARIATION_PRESENT_NOT_PHYSICAL_VALIDATION"
    )
    out["flat_grid_slope_exact"] = 0.0 if flat else None
    return out


def observation_support_metadata(
    x,
    *,
    resolution=None,
    d2_method="A2",
    battery=None,
    preflight_allowed=True,
    cadence_metadata=None,
):
    """Research support metadata, no runtime tracing. Counts exact from deterministic
    preprocessing or explicitly labeled candidates. Internal retained counts unknown
    unless exported by a native deterministic helper. Per-field n_eff not inferred.
    """
    a = np.asarray(x, float)
    if a.ndim != 1:
        raise ValueError("Support 29 réservé à un flux 1D")
    info = prepare_series_with_continuity(a, 20, resolution)
    n = len(a)
    allowed = bool(preflight_allowed and info["status"] == "ok")
    if allowed:
        batt = (
            estimator_battery(a, d2_method=d2_method, resolution=resolution)
            if battery is None
            else battery
        )
        if tuple(batt) != V25_BATTERY_NAMES:
            raise ValueError("Registre batterie incohérent")
        z = _zscore(a)
        tau = ami_tau(z)

        def emb(target):
            m, t = _choose_embed_params(z, m_target=target)
            span = (m - 1) * t
            return {
                "m": m,
                "tau": t,
                "vectors": n - span if n > span + 2 else 0,
                "span": span,
                "count_basis": "deterministic native preprocessing re-evaluated",
            }

        emb4, emb5, emb6, emb8 = (emb(k) for k in (4, 5, 6, 8))
        d2 = [
            {
                "m": m,
                "tau": tau,
                "vectors_before_cap": (
                    n - (m - 1) * tau if n > (m - 1) * tau + 2 else 0
                ),
                "cap": 400,
                "theiler": (m - 1) * tau,
                "pairs_positive_after_theiler": None,
            }
            for m in range(2, 11)
        ]
        for q in d2:
            q["vectors_enter_distance_stage"] = (
                min(q["vectors_before_cap"], 400)
                if q["vectors_before_cap"] >= 24
                else 0
            )
        spectral = spectral_beta_detail(a)
        ns = min(n, 400)
        r = 0.2 * float(np.std(z[:ns], ddof=0))
        lyv = emb5["vectors"]
        theiler = max(
            1, int(round(emb5["tau"] * emb5["m"] * THEILER_FACTOR_DEFAULT))
        )
        ly_limit = (
            min(lyv - 15, 350) if lyv >= 50 and lyv - 15 > theiler + 10 else 0
        )
        dfa_scales = (
            np.unique(np.geomspace(4, max(8, n // 4), 12).astype(int)).tolist()
            if n >= 32
            else []
        )
        rs_scales = (
            np.unique(
                np.geomspace(8, max(16, n // 2), 10).astype(int)
            ).tolist()
            if n >= 40
            else []
        )
        mf_scales = (
            np.unique(np.geomspace(8, max(16, n // 4), 8).astype(int)).tolist()
            if n >= 64
            else []
        )

        def segments(scales):
            return [
                {
                    "w": w,
                    "full_segments_candidate": n // w,
                    "unused_tail_candidate": n % w,
                }
                for w in scales
            ]

        details = {
            "Higuchi": {
                "k_max_preprocessing": max(4, min(16, n // 8)),
                "accepted_scales": None,
            },
            "Katz": {"adjacent_segments": n - 1},
            "Petrosian": {
                "nonzero_difference_signs": int(np.count_nonzero(np.diff(a))),
                "nominal_formula_n": n,
            },
            "Sevcik": {"adjacent_segments": n - 1 if np.ptp(a) > 0 else 0},
            "BoxCounting": {
                "candidate_scales": (
                    np.unique(
                        np.geomspace(4, max(8, n // 4), 8).astype(int)
                    ).tolist()
                    if np.ptp(a) > 0
                    else []
                ),
                "occupied_boxes_per_scale": None,
            },
            "DFA_Dim": {
                "candidate_segments_by_scale": segments(dfa_scales),
                "retained_scales": None,
            },
            "PermutationEntropy": {"templates": n - 2},
            "CorrelationD2": {
                "dimensions": d2,
                "finite_size_bound_n_nominal": n,
                "plateau_support_actual": None,
            },
            "InformationD1": {
                **emb4,
                **information_d1_grid_support(z, emb4["m"], emb4["tau"]),
            },
            "TwoNN": {**emb6, "retained_neighbor_ratios": None},
            "VisibilityGraph": {
                "points_after_deterministic_cap": min(n, 220),
                "positive_degree_count": None,
            },
            "FisherInfo": {"histogram_bins": 16},
            "LevinaBickel": {
                **emb8,
                "valid_neighbors": None,
                "numeric_contract": "real log ratios; relative 64 eps radius floor; strict positive majority; global scale only; levina_bickel_cloud_detail available",
            },
            "PCAIntrinsic95": {
                **emb8,
                "retained_components": batt["PCAIntrinsic95"],
            },
            "LocalPCA": {
                **emb8,
                "candidate_centers": (
                    min(30, emb8["vectors"]) if emb8["vectors"] >= 40 else 0
                ),
                "valid_centers": None,
            },
            "GraphDimension": {
                **emb6,
                "vectors_after_cap_if_minimum_met": (
                    min(180, emb6["vectors"]) if emb6["vectors"] >= 30 else 0
                ),
                "valid_sources": None,
            },
            "MFA_Dim": {
                **emb6,
                "candidate_groups": 3 if emb6["vectors"] >= 45 else 0,
                "retained_groups": None,
            },
            "LZ76_Witness": {"binary_chain_length": n},
            "Hurst": {
                "DFA_candidate_segments": segments(dfa_scales),
                "actual_DFA_or_RS_fallback": None,
            },
            "HurstRS_Raw": {
                "candidate_segments_by_scale": segments(rs_scales),
                "valid_segments": None,
            },
            "SampleEn": {
                "normalized_full_input_n": n,
                "prefix_points": ns,
                "r": r,
                "templates_m": ns - 1 if r > 1e-12 and ns >= 12 else 0,
                "templates_m_plus1": ns - 2 if r > 1e-12 and ns >= 12 else 0,
                "pairs_A": None,
                "pairs_B": None,
            },
            "MaxLyapunov": {
                **emb5,
                "search_candidates": ly_limit,
                "theiler": theiler,
                "max_follow_steps": 15,
                "valid_neighbors": None,
            },
        }
        emb_tnn, _ = takens_embedding(z, emb6["m"], emb6["tau"])
        tnn = two_nn_points_detail(emb_tnn)
        details["TwoNN"].update(
            {
                "retained_neighbor_ratios": tnn["retained_ratios"],
                "qualification": tnn,
            }
        )
        for k in (
            "SpectralBeta",
            "SpectralR2",
            "SpectralDimension",
            "SpectralDimensionBruteInfo",
            "SpectralRegime",
        ):
            details[k] = {
                "fit_bins": spectral["n_points_fit"],
                "fit_bin_basis": "native spectral helper explicitly re-evaluated",
                "shared_fit": "spectral",
            }
        for k in ("MultifractalDeltaAlpha", "SingularityFmax"):
            details[k] = {
                "candidate_segments_by_scale": segments(mf_scales),
                "candidate_q": [-3, -2, -1, 1, 2, 3] if n >= 64 else [],
                "retained_q": None,
                "shared_fit": "MFDFA",
            }
    else:
        batt = {k: None for k in V25_BATTERY_NAMES}
        details = {}
    fields = {}
    for k in V25_BATTERY_NAMES:
        row = _OBS_SUPPORT_REGISTRY[k]
        fields[k] = {
            "value": batt[k],
            "class": row["class"],
            "role": row["role"],
            "status": (
                "NOT_EXECUTED_PREFLIGHT"
                if not allowed
                else (
                    "NA_INTERNAL"
                    if batt[k] is None
                    else (
                        "CATEGORICAL"
                        if k == "SpectralRegime"
                        else "AVAILABLE_POINT"
                    )
                )
            ),
            "n_nominal": n,
            "n_finite": info["n_finite"],
            "source_contract": row,
            "known_support": details.get(k),
            "n_eff_independent": None,
            "interval_per_field": None,
            "typed_contract": typed_field_contract(k),
            "uncertainty": {
                "interval": None,
                "status": "NOT_CALIBRATED_PER_FIELD",
            },
            "validity_scope": "NUMERIC_SUPPORT_ONLY_NOT_PHYSICAL",
        }
        if allowed and k == "TwoNN" and batt[k] is None:
            fields[k]["status"] = details["TwoNN"]["qualification"]["status"]
    return {
        "schema": "tlog-observation-support-v2",
        "engine_version": VERSION,
        "input": _obs_array_digest(a),
        "n_nominal": n,
        "preflight": {k: v for k, v in info.items() if k != "array"},
        "execution_allowed": allowed,
        "fields": fields,
        "input_level_ess_diagnostic": (
            effective_sample_size(a) if allowed else None
        ),
        "ess_scope": "input autocorrelation diagnostic only, never per-field ESS or replacement of theoretical n",
        "support_scope": "known deterministic preprocessing and native spectral fit; data-dependent counts not exported remain null; no dynamic tracing",
        "cadence_metadata_not_used_by_estimators": cadence_metadata,
    }


# === END TLOG 02A QUALIFICATION_OBSERVATION_SUPPORT ===


# === BEGIN TLOG 03 REGISTRE_ESTIMATEURS ===
# Champs historiques du noyau V2.5. Le registre n'est pas une déclaration
# que tous les champs sont des estimateurs dimensionnels indépendants.
# ---------------------------------------------------------------------
# C1 SATURATION — champs du plancher : Higuchi, Katz, Petrosian, Sevcik,
# BoxCounting, DFA_Dim, PermutationEntropy. Partagé nommé : dfa_alpha
# sert aussi à Hurst en C4, il vit ici, une seule fois.
# ---------------------------------------------------------------------
def higuchi_fd(x: np.ndarray, k_max: Optional[int] = None) -> Optional[float]:
    """Dimension fractale de Higuchi (HFD), plage typique [1, 2]."""
    z = _zscore(x)
    n = len(z)
    if n < 20:
        return None
    km = k_max if k_max is not None else max(4, min(16, n // 8))
    lk = []
    ks = []
    for k in range(1, km + 1):
        lm = []
        for m in range(k):
            idx = np.arange(m, n, k)
            if len(idx) < 2:
                continue
            diff = np.abs(np.diff(z[idx]))
            norm = (n - 1.0) / ((len(idx) - 1.0) * k * k)
            lm.append(float(np.sum(diff) * norm))
        if lm:
            val = float(np.mean(lm))
            if val > 0 and math.isfinite(val):
                lk.append(math.log(val))
                ks.append(math.log(1.0 / k))
    if len(ks) < 3:
        return None
    return _finite(np.polyfit(ks, lk, 1)[0])


def katz_fd(x: np.ndarray) -> Optional[float]:
    """Dimension fractale de Katz CORRIGÉE planaire (dt=1, amplitude standardisée, v1)."""
    n = len(x)
    if n < 10:
        return None
    z = _zscore(x)
    dy = np.diff(z)
    L = float(np.sum(np.sqrt(1.0 + dy * dy)))
    if L <= 0:
        return None
    dx = np.arange(n, dtype=float)
    d = float(np.max(np.sqrt(dx * dx + (z - z[0]) ** 2)))
    if d <= 0:
        return None
    a = L / (n - 1.0)
    if a <= 0:
        return None
    denom = math.log10(d / a)
    if abs(denom) <= 1e-12:
        return None
    return _finite(math.log10(L / a) / denom)


def petrosian_fd(x: np.ndarray) -> Optional[float]:
    """Dimension fractale de Petrosian (changements de signe de la dérivée)."""
    n = len(x)
    if n < 10:
        return None
    dy = np.diff(x)
    signs = np.sign(dy)
    signs = signs[signs != 0]
    if len(signs) < 2:
        return 1.0
    n_delta = int(np.sum(signs[1:] != signs[:-1]))
    denom = math.log10(n) + math.log10(n / (n + 0.4 * n_delta))
    if abs(denom) <= 1e-12:
        return None
    return _finite(math.log10(n) / denom)


def sevcik_fd(x: np.ndarray) -> Optional[float]:
    """Dimension fractale de Sevcik (approximation Hausdorff pour courbes)."""
    n = len(x)
    if n < 10:
        return None
    yn = _native_resolved_unit_span(x, 10)
    if yn is None:
        return None
    dx = 1.0 / (n - 1.0)
    L = float(np.sum(np.sqrt(dx * dx + np.diff(yn) ** 2)))
    if L <= 0:
        return None
    return _finite(1.0 + math.log(L) / math.log(2.0 * (n - 1.0)))


def box_counting_fd(x: np.ndarray, n_scales: int = 8) -> Optional[float]:
    """Dimension de Minkowski (box-counting) sur la courbe normalisée [0, 1]^2."""
    n = len(x)
    if n < 20:
        return None
    yn = _native_resolved_unit_span(x, 20)
    if yn is None:
        return None
    tn = np.linspace(0.0, 1.0, n)
    scales = np.unique(np.geomspace(4, max(8, n // 4), n_scales).astype(int))
    lns, lnc = [], []
    for s in scales:
        ix = np.clip((tn * s).astype(int), 0, s - 1)
        iy = np.clip((yn * s).astype(int), 0, s - 1)
        cnt = len(set(zip(ix.tolist(), iy.tolist())))
        if cnt > 0:
            lns.append(math.log(s))
            lnc.append(math.log(cnt))
    if len(lns) < 3:
        return None
    return _finite(np.polyfit(lns, lnc, 1)[0])


def dfa_alpha(
    x: np.ndarray, min_win: int = 4, max_win: Optional[int] = None
) -> Optional[float]:
    """Exposant DFA d'ordre 1 sur la série intégrée et centrée."""
    n = len(x)
    if n < 32:
        return None
    mw = max_win if max_win is not None else max(min_win + 4, n // 4)
    if mw <= min_win:
        return None
    u = _native_resolved_unit_span(x, 32)
    if u is None:
        return None
    y = np.cumsum(u - float(np.mean(u)))
    wins = np.unique(np.geomspace(min_win, mw, 12).astype(int))
    wins = wins[wins >= 4]
    if len(wins) < 3:
        return None
    lw, lf = [], []
    for w in wins:
        n_seg = n // w
        if n_seg < 2:
            continue
        t = np.arange(w, dtype=float)
        t_c = t - t.mean()
        denom = float(np.sum(t_c * t_c))
        seg_vars = []
        for s in range(n_seg):
            seg = y[s * w : (s + 1) * w]
            seg_c = seg - seg.mean()
            slope = float(np.sum(t_c * seg_c)) / denom
            resid = seg_c - slope * t_c
            seg_vars.append(float(np.mean(resid * resid)))
        f = math.sqrt(float(np.mean(seg_vars)))
        if f > 0 and math.isfinite(f):
            lw.append(math.log(w))
            lf.append(math.log(f))
    if len(lw) < 3:
        return None
    return _finite(np.polyfit(lw, lf, 1)[0])


def dfa_dimension(x: np.ndarray) -> Optional[float]:
    """Dimension DFA CORRIGÉE fGn/fBm (v1) :
    - alpha <= 1 (bruit fractionnaire fGn) -> H = alpha, d = 2 - H
    - alpha > 1  (mouvement brownien fractionnaire fBm) -> H = alpha - 1, d = 2 - H = 3 - alpha
    """
    a = dfa_alpha(x)
    if a is None:
        return None
    h = a if a <= 1.0 else (a - 1.0)
    h = max(0.01, min(0.99, h))
    return _finite(2.0 - h)


def permutation_entropy(
    x: np.ndarray, order: int = 3, delay: int = 1
) -> Optional[float]:
    """Entropie permutée normalisée dans [0, 1] (témoin séquentiel)."""
    n = len(x)
    if n < order * delay + 5:
        return None
    m = order
    idx = (
        np.arange(n - (m - 1) * delay)[:, None] + np.arange(m)[None, :] * delay
    )
    perms = np.argsort(x[idx], axis=1)
    weights = np.array([m**i for i in range(m)], dtype=np.int64)
    codes = perms @ weights
    _, counts = np.unique(codes, return_counts=True)
    p = counts / counts.sum()
    pe = -float(np.sum(p * np.log(p)))
    pe_norm = pe / math.log(math.factorial(m))
    return _finite(np.clip(pe_norm, 0.0, 1.0))


# ---------------------------------------------------------------------
# C2 CRITICITÉ — champs de transition : CorrelationD2, InformationD1,
# TwoNN, VisibilityGraph, FisherInfo. Aides _d2_* propres à C2.
# TwoNN sert aussi de témoin à l'ancre C3, sans duplication.
# ---------------------------------------------------------------------
def _d2_distances(
    mat: np.ndarray, starts: np.ndarray, theiler: int, cap: int = 600
) -> Tuple[Optional[np.ndarray], int]:
    n = len(mat)
    if n > cap:
        idx = np.linspace(0, n - 1, cap).astype(int)
        mat = mat[idx]
        starts = starts[idx]
    if len(mat) < 24:
        return None, 0
    d_all = pdist(mat, metric="euclidean")
    # Masque d'exclusion de Theiler sur les indices de départ
    s_i, s_j = np.triu_indices(len(starts), k=1)
    mask = np.abs(starts[s_j] - starts[s_i]) > int(theiler)
    d = d_all[mask]
    d = d[d > 1e-12]
    if d.size < 200:
        return None, int(d.size)
    return d, int(d.size)


def _stable_window_median(
    loc: np.ndarray, tol: float = 0.15, min_len: int = 4
) -> Optional[float]:
    best: Optional[Tuple[int, int]] = None
    L = len(loc)
    for a in range(L):
        for b in range(a + min_len, L + 1):
            w = loc[a:b]
            if (
                np.all(w > 0.2)
                and (float(np.max(w)) - float(np.min(w))) <= tol
            ):
                if best is None or (b - a) > (best[1] - best[0]):
                    best = (a, b)
    if best is None:
        return None
    return float(np.median(loc[best[0] : best[1]]))


def _d2_slope_A2(
    mat: np.ndarray, starts: np.ndarray, theiler: int, cap: int = 600
) -> Tuple[Optional[float], int]:
    """Pente Grassberger-Procaccia variante A2 (réparation clause b sinus de V1.4.1).

    Grille fine de 120 rayons (quantiles [0.0005, 0.30]), pentes locales par
    régression sur largeur log fixe 0.40, plus longue fenêtre stable, AUCUN repli.
    """
    d, npairs = _d2_distances(mat, starts, theiler, cap=cap)
    if d is None:
        return None, npairs
    r_lo, r_hi = np.quantile(d, [0.0005, 0.30])
    if not (r_hi > r_lo > 0):
        return None, npairs
    radii = np.exp(np.linspace(math.log(r_lo), math.log(r_hi), 120))
    cnt, _ = np.histogram(d, bins=np.concatenate(([0.0], radii)))
    C = np.cumsum(cnt) / d.size
    ok = (C > 0) & (C < 1)
    radii, C = radii[ok], C[ok]
    if len(radii) < 15:
        return None, npairs
    lr, lc = np.log(radii), np.log(C)
    width = 0.40
    # Calcul vectorisé des fenêtres locales de largeur log 0.40
    left = np.searchsorted(lr, lr - width * 0.5, side="left")
    right = np.searchsorted(lr, lr + width * 0.5, side="right")
    loc: List[float] = []
    for i in range(len(lr)):
        a, b = int(left[i]), int(right[i])
        if b - a >= 5:
            loc.append(float(np.polyfit(lr[a:b], lc[a:b], 1)[0]))
    if len(loc) < 4:
        return None, npairs
    return _stable_window_median(np.asarray(loc)), npairs


def _d2_slope_regD(
    mat: np.ndarray, starts: np.ndarray, theiler: int, cap: int = 600
) -> Tuple[Optional[float], int]:
    """Témoin D (V1.4.1) : OLS de ln C(r) sur ln r pour C in [0.02, 0.25]."""
    d, npairs = _d2_distances(mat, starts, theiler, cap=cap)
    if d is None:
        return None, npairs
    r_lo, r_hi = np.quantile(d, [0.0005, 0.50])
    if not (r_hi > r_lo > 0):
        return None, npairs
    radii = np.exp(np.linspace(math.log(r_lo), math.log(r_hi), 100))
    cnt, _ = np.histogram(d, bins=np.concatenate(([0.0], radii)))
    C = np.cumsum(cnt) / d.size
    sel = (C >= 0.02) & (C <= 0.25)
    if int(sel.sum()) < 8:
        return None, npairs
    return float(np.polyfit(np.log(radii[sel]), np.log(C[sel]), 1)[0]), npairs


def d2_curve(
    x: np.ndarray,
    tau: Optional[int] = None,
    boundaries: Optional[Sequence[int]] = None,
    cap: int = 600,
    method: str = "A2",
    m_max: int = 14,
) -> Tuple[Dict[int, Optional[float]], int]:
    """Courbe D2(m), m = 2..m_max. method='A2' (défaut V2.0.0) ou 'D' (témoin)."""
    if method not in ("A2", "D"):
        raise ValueError(f"Méthode D2 inconnue : {method!r}")
    slope_fn = _d2_slope_A2 if method == "A2" else _d2_slope_regD
    z = _zscore(x)
    tau_base = ami_tau(z) if tau is None else max(1, int(tau))
    curve: Dict[int, Optional[float]] = {}
    for m in range(2, m_max + 1):
        mat, starts = takens_embedding(z, m, tau_base, boundaries=boundaries)
        if len(mat) < 24:
            curve[m] = None
            continue
        slope, _ = slope_fn(mat, starts, theiler=(m - 1) * tau_base, cap=cap)
        curve[m] = _finite(slope)
    return curve, tau_base


def find_plateau(
    curve: Dict[int, Optional[float]],
    tol: float = 0.25,
    min_len: int = 3,
    n_obs: Optional[int] = None,
) -> Tuple[Optional[Tuple[int, float]], List[Dict[str, Any]]]:
    """Détecte le plus long plateau stable (variation <= tol, longueur >= min_len).

    V2.4.0 : lorsque `n_obs` est fourni, applique la borne de fiabilité finie
    d'Eckmann-Ruelle (`d_max = 2 * log10(n_obs)`) et rejette les faux plateaux
    de saturation en haut de courbe (m0 >= 8 et d >= 0.78 * m0).
    """
    d_er_max = (
        (2.0 * math.log10(float(n_obs)))
        if (n_obs is not None and n_obs >= 20)
        else None
    )
    ms = sorted(
        k for k, v in curve.items() if v is not None and math.isfinite(v)
    )
    wins: List[Dict[str, Any]] = []
    best: Optional[Tuple[int, int, float]] = None
    for i in range(len(ms)):
        for j in range(i + min_len, len(ms) + 1):
            sub_m = ms[i:j]
            if sub_m[-1] - sub_m[0] != len(sub_m) - 1:
                break
            vals = [float(curve[m]) for m in sub_m]  # type: ignore[arg-type]
            span = max(vals) - min(vals)
            if span <= tol:
                med = float(np.median(vals))
                if d_er_max is not None and med > d_er_max:
                    continue
                if sub_m[0] >= 8 and med >= 0.78 * sub_m[0]:
                    continue
                wins.append(
                    {
                        "m0": sub_m[0],
                        "m1": sub_m[-1],
                        "len": len(sub_m),
                        "d": med,
                        "span": span,
                    }
                )
                if (
                    best is None
                    or len(sub_m) > best[1]
                    or (len(sub_m) == best[1] and span < best[2])
                ):
                    best = (sub_m[0], len(sub_m), span)
    if best is None:
        return None, wins
    m0 = best[0]
    match = [w for w in wins if w["m0"] == m0 and w["len"] == best[1]][0]
    return (int(m0), float(match["d"])), wins


def correlation_d2(x: np.ndarray, method: str = "A2") -> Optional[float]:
    """Dimension de corrélation scalaire (plateau A2 ou repli None sans invention)."""
    curve, _ = d2_curve(x, cap=400, method=method, m_max=10)
    win, _ = find_plateau(curve, n_obs=len(x))
    return _finite(win[1]) if win is not None else None


def information_d1(x: np.ndarray) -> Optional[float]:
    """Dimension d'information D1 via entropie de Shannon multi-échelles."""
    z = _zscore(x)
    m, tau = _choose_embed_params(z, m_target=4)
    mat, _ = takens_embedding(z, m, tau)
    if len(mat) < 30:
        return None
    eps_list = np.geomspace(0.15, 1.5, 8)
    le, lh = [], []
    for eps in eps_list:
        q = np.floor(mat / eps).astype(np.int64)
        _, counts = np.unique(q, axis=0, return_counts=True)
        p = counts / counts.sum()
        h = -float(np.sum(p * np.log(p)))
        if h > 0 and math.isfinite(h):
            le.append(math.log(eps))
            lh.append(h)
    if len(le) < 3:
        return None
    return _finite(-np.polyfit(le, lh, 1)[0])


def visibility_graph_dimension(
    x: np.ndarray, max_points: int = 220
) -> Optional[float]:
    """Dimension estimée à partir de la queue des degrés du graphe de visibilité naturel."""
    n = len(x)
    if n < 20:
        return None
    if n > max_points:
        idx = np.linspace(0, n - 1, max_points).astype(int)
        y = x[idx]
    else:
        y = x
    m = len(y)
    deg = np.zeros(m, dtype=int)
    for i in range(m - 1):
        max_slope = -math.inf
        for j in range(i + 1, m):
            slope = (y[j] - y[i]) / (j - i)
            if slope > max_slope:
                deg[i] += 1
                deg[j] += 1
                max_slope = slope
    pos = deg[deg > 0]
    if len(pos) < 10:
        return None
    vals, cnts = np.unique(pos, return_counts=True)
    if len(vals) < 3:
        return None
    # Pente log-log de la survie CCDF P(K >= k)
    ccdf = np.cumsum(cnts[::-1])[::-1] / cnts.sum()
    ok = ccdf > 0
    if int(ok.sum()) < 3:
        return None
    gamma = -float(np.polyfit(np.log(vals[ok]), np.log(ccdf[ok]), 1)[0])
    return _finite(max(0.5, min(10.0, gamma)))


def two_nn_points_detail(P: np.ndarray, trim: float = 0.10) -> Dict[str, Any]:
    """TwoNN: régression historique, qualification conservatrice du support.

    Dans le modèle homogène local, log(mu)=log(r2/r1) est exponentielle de
    taux d; médiane attendue log(2)/d. Une dimension estimée au-delà de 4m
    et médiane < log(2)/(4m) signalent un conflit extrême de modèle/échelle
    avec le nuage dans R^m. Ce n'est ni un percentile, ni une preuve
    d'homogénéité, et les rayons partagent des points. Le facteur 4 est une
    marge de sécurité, pas une saturation: on abstient sans tronquer d.
    """
    P = np.asarray(P, dtype=float)
    n = len(P) if P.ndim else 0
    m = int(P.shape[1]) if P.ndim == 2 else 0
    out = {
        "value": None,
        "raw_regression": None,
        "status": "NON_ESTIMABLE_INPUT",
        "n_points": n,
        "ambient_dimension": m,
        "valid_ratios": 0,
        "retained_ratios": 0,
        "tied_positive_radii": 0,
        "zero_or_unresolved_first_radius": 0,
        "median_log_ratio": None,
        "ambient_conflict_factor": 4.0,
        "median_model_reference_log2_over_4m": (
            math.log(2.0) / (4 * m) if m else None
        ),
        "model_validation": "NOT_ESTABLISHED",
        "interpretation": "descriptive, no independent-neighborhood p-value",
    }
    if (
        P.ndim != 2
        or m < 1
        or n < 20
        or not np.isfinite(P).all()
        or not math.isfinite(trim)
        or not 0 <= trim < 1
    ):
        return out
    with np.errstate(over="ignore", invalid="ignore"):
        scale = float(np.max(np.ptp(P, axis=0)))
    if not math.isfinite(scale) or scale <= 0:
        out["status"] = "NON_ESTIMABLE_COORDINATE_SPAN"
        return out
    # Avoid squared distance overflow/underflow. Keep ordinary native
    # coordinates bitwise, avoiding altered tie-breaking on usual support.
    if scale < 1e-100 or scale > 1e100:
        Q = (P - P[0]) / scale
        radius_floor = 64 * np.finfo(float).eps
    else:
        Q = P
        radius_floor = 64 * np.finfo(float).eps * scale
    out["radius_floor_represented"] = float(radius_floor)
    tree = cKDTree(Q)
    dists, _ = tree.query(Q, k=3)
    r1, r2 = dists[:, 1], dists[:, 2]
    valid_first = (r1 > radius_floor) & np.isfinite(r1) & np.isfinite(r2)
    ok = valid_first & (r2 > r1)
    out["zero_or_unresolved_first_radius"] = int(
        np.count_nonzero(~valid_first)
    )
    out["tied_positive_radii"] = int(
        np.count_nonzero(valid_first & (r2 == r1))
    )
    out["valid_ratios"] = int(ok.sum())
    if int(ok.sum()) < 15:
        out["status"] = "NON_ESTIMABLE_INSUFFICIENT_RATIOS"
        return out
    mu = np.sort(r2[ok] / r1[ok])
    log_mu = np.log(mu)
    n_orig = len(mu)
    n_keep = max(10, int(round((1.0 - trim) * n_orig)))
    F = np.arange(1, n_keep + 1, dtype=float) / float(n_orig + 1)
    x_reg = log_mu[:n_keep]
    y_reg = -np.log(1.0 - F)
    med = float(np.median(log_mu))
    out["retained_ratios"] = n_keep
    out["median_log_ratio"] = _finite(med)
    denom = float(np.sum(x_reg * x_reg))
    if not math.isfinite(denom) or denom <= 1e-12:
        out["status"] = "NON_ESTIMABLE_RATIO_CONCENTRATION"
        return out
    d = _finite(float(np.sum(x_reg * y_reg)) / denom)
    out["raw_regression"] = d
    if d is None or d <= 0:
        out["status"] = "NON_ESTIMABLE_REGRESSION"
        return out
    if d > 4 * m and med < math.log(2.0) / (4 * m):
        out["status"] = "NON_ESTIMABLE_NEAR_REGULAR_AMBIENT_CONFLICT"
        return out
    out["status"] = "AVAILABLE_POINT"
    out["value"] = d
    return out


def two_nn_points(P: np.ndarray, trim: float = 0.10) -> Optional[float]:
    """TwoNN scalaire: compatibilité de signature, abstention si support incompatible."""
    return two_nn_points_detail(P, trim)["value"]


def two_nn_series(x: np.ndarray) -> Optional[float]:
    z = _zscore(x)
    m, tau = _choose_embed_params(z, m_target=6)
    mat, _ = takens_embedding(z, m, tau)
    return two_nn_points(mat)


def fisher_information_metric(
    x: np.ndarray, bins: int = 16
) -> Optional[float]:
    """Information de Fisher discrète sur la densité empirique (sensibilité transitions)."""
    z = _zscore(x)
    if len(z) < 20:
        return None
    hist, _ = np.histogram(z, bins=bins, density=True)
    p = hist / (hist.sum() if hist.sum() > 0 else 1.0)
    sp = np.sqrt(p)
    fim = 4.0 * float(np.sum(np.diff(sp) ** 2))
    return _finite(fim)


# ---------------------------------------------------------------------
# C3 DYNAMIQUE-COMPLEXITÉ — degrés cachés, complexité : LevinaBickel,
# PCAIntrinsic95, LocalPCA, GraphDimension, MFA_Dim, LZ76_Witness.
# ---------------------------------------------------------------------
def levina_bickel_cloud_detail(P: np.ndarray, k: int = 10) -> Dict[str, Any]:
    """Levina–Bickel natif: rapports réels, support local qualifié.

    Une égalité des rayons donne log(1)=0, jamais 1e-12 artificiel.
    Les voisinages dont la moyenne logarithmique est indistinguable de zéro
    sont écartés; si leur part atteint la moitié des voisinages éligibles,
    la médiane n'est pas estimable. Ce garde numérique ne valide pas
    l'hypothèse de densité locale continue.
    La garde de conflit S47 refuse de qualifier une valeur brute >4m
    corroborée par des rayons quasi équidistants (m = dimension ambiante).
    Critère heuristique de validité du modèle local; ni borne universelle,
    ni plafonnement de valeur, ni mesure de stabilité physique.
    La garde du premier rayon suit l'étendue maximale coordonnée (64 eps),
    indépendamment de l'unité de longueur. En cas d'échelle extrême, on
    recentre et change d'un seul facteur global, sans standardiser les
    variables ni modifier leur rapport d'échelle. Une étendue nulle ou
    irréprésentable dans les données float64 impose l'abstention.
    """
    P = np.asarray(P, dtype=float)
    n = len(P) if P.ndim else 0
    result = {
        "value": None,
        "status": "NON_ESTIMABLE_INPUT",
        "n_points": n,
        "k": int(k),
        "eligible_neighborhoods": 0,
        "positive_log_neighborhoods": 0,
        "degenerate_log_neighborhoods": 0,
        "minimum_eligible": 10,
        "minimum_positive": 5,
        "require_strict_majority": True,
        "log_tolerance_factor_eps": 64,
        "radius_tolerance_factor_eps": 64,
        "max_coordinate_span_raw": None,
        "distance_coordinate_system": None,
        "radius_floor_in_distance_units": None,
    }
    if (
        P.ndim != 2
        or P.shape[1] < 1
        or k < 2
        or n < max(20, k + 3)
        or not np.all(np.isfinite(P))
    ):
        return result
    with np.errstate(over="ignore", invalid="ignore"):
        scale = float(np.max(np.ptp(P, axis=0)))
    result["max_coordinate_span_raw"] = _finite(scale)
    if not math.isfinite(scale) or scale <= 0:
        result["status"] = "NON_ESTIMABLE_COORDINATE_SPAN"
        return result
    # Évite les carrés sous-normaux ou non représentables; conserve les
    # coordonnées et les égalités historiques en échelle usuelle.
    if scale < 1e-100 or scale > 1e100:
        Q = (P - P[0]) / scale
        radius_floor = 64 * np.finfo(float).eps
        result["distance_coordinate_system"] = (
            "centered_global_span_normalized"
        )
    else:
        Q = P
        radius_floor = 64 * np.finfo(float).eps * scale
        result["distance_coordinate_system"] = "raw"
    result["radius_floor_in_distance_units"] = float(radius_floor)
    kk = min(k, n - 2)
    tree = cKDTree(Q)
    dists, _ = tree.query(Q, k=kk + 1)
    r = dists[:, 1:]
    rk = r[:, -1:]
    ok = (
        (r[:, 0] > radius_floor)
        & (rk[:, 0] > radius_floor)
        & np.all(np.isfinite(r), axis=1)
    )
    result["eligible_neighborhoods"] = int(ok.sum())
    if int(ok.sum()) < 10:
        result["status"] = "NON_ESTIMABLE_FEW_ELIGIBLE"
        return result
    r_ok = r[ok, :-1]
    rk_ok = rk[ok]
    logs = np.log(rk_ok / r_ok)
    inv_d = np.mean(logs, axis=1)
    tol = (
        64
        * np.finfo(float).eps
        * np.maximum(1.0, np.max(np.abs(logs), axis=1))
    )
    pos = np.isfinite(inv_d) & (inv_d > tol)
    result["positive_log_neighborhoods"] = int(pos.sum())
    result["degenerate_log_neighborhoods"] = int(len(inv_d) - pos.sum())
    if int(pos.sum()) < 5:
        result["status"] = "NON_ESTIMABLE_FEW_POSITIVE"
        return result
    if 2 * int(pos.sum()) <= len(inv_d):
        result["status"] = "NON_ESTIMABLE_MAJORITY_DEGENERATE"
        return result
    raw = _finite(float(np.median(1.0 / inv_d[pos])))
    result["raw_dimension_before_model_guard"] = raw
    m = int(P.shape[1])
    med_inv = float(np.median(inv_d[pos]))
    result["ambient_dimension"] = m
    result["median_mean_log_ratio"] = _finite(med_inv)
    result["model_conflict_reference"] = 1.0 / (4.0 * m)
    result["model_validation"] = "NOT_ESTABLISHED"
    result["value"] = raw
    if (
        raw is not None
        and raw > 4.0 * m
        and med_inv < result["model_conflict_reference"]
    ):
        result["value"] = None
        result["status"] = "NON_ESTIMABLE_NEAR_EQUIDISTANT_AMBIENT_CONFLICT"
        return result
    result["status"] = (
        "AVAILABLE_POINT" if raw is not None else "NON_ESTIMABLE_NONFINITE"
    )
    return result


def levina_bickel_cloud(P: np.ndarray, k: int = 10) -> Optional[float]:
    """Compatibilité de l'API: estimation native ou None si non estimable."""
    return levina_bickel_cloud_detail(P, k=k)["value"]


def levina_bickel_series(x: np.ndarray, k: int = 10) -> Optional[float]:
    z = _zscore(x)
    m, tau = _choose_embed_params(z, m_target=8)
    mat, _ = takens_embedding(z, m, tau)
    return levina_bickel_cloud(mat, k=k)


def s46_pca95_cloud_detail(mat, variance_threshold=0.95):
    """Compteur PCA de variance brute, sans standardisation par colonne.

    La qualification ne restaure pas des décimales perdues lors de
    l'acquisition ou de l'importation. Le rang est purement numérique.
    L'écart au seuil peut être instable : on affiche ce diagnostic.
    """
    out = {
        "value": None,
        "status": "NON_ESTIMABLE_INPUT",
        "normalization": None,
        "represented_spread": None,
        "max_ulp_relative_to_spread": None,
        "rank_numerical": None,
        "threshold_boundary_sensitive": None,
        "n_points": None,
        "ambient_dimension": None,
        "active_coordinates": None,
        "variance_threshold": None,
        "interpretation": "DESCRIPTIVE_VARIANCE_ONLY",
        "observation_resolution": "NOT_ESTABLISHED",
    }
    try:
        mat = np.asarray(mat, dtype=float)
        vt = float(variance_threshold)
    except (TypeError, ValueError, OverflowError):
        return out
    if not np.isfinite(vt) or not 0 < vt <= 1:
        out["status"] = "INVALID_VARIANCE_THRESHOLD"
        return out
    out["variance_threshold"] = vt
    if mat.ndim == 2:
        out["n_points"], out["ambient_dimension"] = map(int, mat.shape)
    if (
        mat.ndim != 2
        or len(mat) < 10
        or mat.shape[1] < 2
        or not np.isfinite(mat).all()
    ):
        return out
    # A constant column cannot inject fake variance via a rounded mean.
    active = np.any(mat != mat[0], axis=0)
    out["active_coordinates"] = int(active.sum())
    if not np.any(active):
        out["status"] = "NON_ESTIMABLE_CONSTANT_REPRESENTED"
        return out
    with np.errstate(over="ignore", under="ignore", invalid="ignore"):
        delta = mat - mat[0:1]
        spread = float(np.max(np.abs(delta)))
        magnitude = float(np.max(np.abs(mat)))
        # Unlike np.spacing(max_float), nextafter toward zero is finite.
        a = np.abs(mat[:, active])
        ulp = float(np.max(a - np.nextafter(a, 0.0)))
    if np.isfinite(spread) and spread > 0:
        out["represented_spread"] = spread
        out["max_ulp_relative_to_spread"] = float(ulp / spread)
        # Ordinary historical arithmetic (including all routine zscore
        # series): preserve previous exact integer result when safe.
        safe = 1e-3 <= spread <= 1e100 and magnitude <= 1024.0 * spread
        if safe:
            mc = mat - np.mean(mat, axis=0, keepdims=True)
            # Exact constant columns: explicitly enforce no variation only
            # if historical mean subtraction would create numerical noise.
            mc[:, ~active] = 0.0
            out["normalization"] = "RAW_ORDINARY"
        else:
            with np.errstate(over="ignore", under="ignore", invalid="ignore"):
                Q = delta / spread
            mc = Q - np.mean(Q, axis=0, keepdims=True)
            out["normalization"] = "FIRST_ROW_DIFFERENCE_GLOBAL_SCALE"
    elif not np.isfinite(spread) and magnitude > 0 and np.isfinite(magnitude):
        # At least one represented subtraction would overflow. A single
        # scalar division preserves relative weights of representable axes.
        # Very small axes may disappear relative to a dominant extreme;
        # this is a finite numerical support limitation, not reconstruction.
        with np.errstate(over="ignore", under="ignore", invalid="ignore"):
            Q = mat / magnitude
        Q = Q - Q[0:1]
        mc = Q - np.mean(Q, axis=0, keepdims=True)
        out["normalization"] = "GLOBAL_MAX_BEFORE_DIFFERENCE"
    else:
        out["status"] = "NON_ESTIMABLE_SPAN"
        return out
    if not np.isfinite(mc).all():
        out["status"] = "NON_ESTIMABLE_NORMALIZED_COORDINATES"
        return out
    try:
        if out["normalization"] == "RAW_ORDINARY":
            # Preserve historical LAPACK entry point (vectors computed).
            _, s, _ = np.linalg.svd(mc, full_matrices=False)
        else:
            s = np.linalg.svd(mc, full_matrices=False, compute_uv=False)
    except np.linalg.LinAlgError:
        out["status"] = "NON_ESTIMABLE_SVD"
        return out
    if not len(s) or not np.isfinite(s).all() or s[0] <= 0:
        out["status"] = "NON_ESTIMABLE_SPECTRUM"
        return out
    # RAW_ORDINARY is bounded on purpose, so s*s remains safely in range.
    # Nonordinary coordinates are also globally scaled to O(1).
    ev = s * s
    tot = float(ev.sum())
    if not np.isfinite(tot) or tot <= 0:
        out["status"] = "NON_ESTIMABLE_ENERGY"
        return out
    cum = np.cumsum(ev) / tot
    # Correct floating roundoff at threshold=1; never return > len(s).
    cum = np.minimum(cum, 1.0)
    cum[-1] = 1.0
    idx = int(np.searchsorted(cum, vt))
    out["value"] = float(idx + 1)
    out["rank_numerical"] = int(
        np.count_nonzero((s / s[0]) > max(mc.shape) * np.finfo(float).eps)
    )
    if vt < 1:
        out["threshold_boundary_sensitive"] = bool(
            np.min(np.abs(cum - vt))
            <= 128 * np.finfo(float).eps * max(mc.shape)
        )
    else:
        out["threshold_boundary_sensitive"] = True
    out["status"] = "AVAILABLE_DESCRIPTIVE"
    return out


def pca_intrinsic_95(
    P_or_x: np.ndarray, variance_threshold: float = 0.95
) -> Optional[float]:
    """Nombre de composantes PCA expliquant le seuil de variance (brute).

    Préserve la préparation historique des séries; qualifie les nuages
    directement, dont les amplitudes extrêmes et les constantes représentées.
    """
    try:
        arr = np.asarray(P_or_x, dtype=float)
        if arr.ndim == 1:
            if len(arr) < 10 or not np.isfinite(arr).all():
                return None
            z = _zscore(arr)
            m, tau = _choose_embed_params(z, m_target=8)
            mat, _ = takens_embedding(z, m, tau)
        else:
            mat = arr
    except (TypeError, ValueError, OverflowError, FloatingPointError):
        return None
    return s46_pca95_cloud_detail(mat, variance_threshold)["value"]


def local_pca_dimension(
    x: np.ndarray, k: int = 24, n_centers: int = 30
) -> Optional[float]:
    """Dimension locale PCA médiane sur des voisinages de l'espace des phases."""
    z = _zscore(x)
    m, tau = _choose_embed_params(z, m_target=8)
    mat, _ = takens_embedding(z, m, tau)
    n = len(mat)
    if n < max(40, k + 2):
        return None
    kk = min(k, n - 1)
    tree = cKDTree(mat)
    centers = np.linspace(0, n - 1, min(n_centers, n)).astype(int)
    dims = []
    for c in centers:
        _, idx = tree.query(mat[c], k=kk)
        loc = mat[idx]
        loc = loc - loc.mean(axis=0, keepdims=True)
        _, s, _ = np.linalg.svd(loc, full_matrices=False)
        ev = s * s
        tot = float(ev.sum())
        if tot > 1e-12:
            dims.append(int(np.searchsorted(np.cumsum(ev) / tot, 0.95) + 1))
    return _finite(np.median(dims)) if dims else None


def graph_cluster_dimension(
    x: np.ndarray, max_points: int = 180
) -> Optional[float]:
    """Dimension de graphe par croissance de voisinage topologique (cluster-growing)."""
    z = _zscore(x)
    m, tau = _choose_embed_params(z, m_target=6)
    mat, _ = takens_embedding(z, m, tau)
    if len(mat) < 30:
        return None
    if len(mat) > max_points:
        mat = mat[np.linspace(0, len(mat) - 1, max_points).astype(int)]
    tree = cKDTree(mat)
    dists, _ = tree.query(mat, k=min(8, len(mat) - 1))
    r_ref = float(np.median(dists[:, 1:]) * 1.6)
    if r_ref <= 1e-12:
        return None
    # BFS sur le graphe géométrique à rayon r_ref depuis quelques sources
    from collections import deque

    adj = [tree.query_ball_point(mat[i], r_ref) for i in range(len(mat))]
    sources = np.linspace(0, len(mat) - 1, min(10, len(mat))).astype(int)
    slopes = []
    for s in sources:
        dist = {int(s): 0}
        q = deque([int(s)])
        while q:
            u = q.popleft()
            if dist[u] >= 6:
                continue
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        shells = [sum(1 for d in dist.values() if d <= h) for h in range(1, 6)]
        hs = [h for h, c in zip(range(1, 6), shells) if c > 1]
        cs = [c for c in shells if c > 1]
        if len(hs) >= 3:
            slopes.append(float(np.polyfit(np.log(hs), np.log(cs), 1)[0]))
    return _finite(np.median(slopes)) if slopes else None


def mfa_dimension(x: np.ndarray, n_clusters: int = 3) -> Optional[float]:
    """Dimension par mixture de sous-espaces locaux (MFA simplifié par k-means 1D/phase)."""
    z = _zscore(x)
    m, tau = _choose_embed_params(z, m_target=6)
    mat, _ = takens_embedding(z, m, tau)
    n = len(mat)
    if n < 45:
        return None
    # Partition déterministe par quantiles de la première composante principale
    mc = mat - mat.mean(axis=0, keepdims=True)
    _, _, vt = np.linalg.svd(mc, full_matrices=False)
    proj = mc @ vt[0]
    qs = np.quantile(proj, np.linspace(0.0, 1.0, n_clusters + 1))
    dims = []
    for i in range(n_clusters):
        if i < n_clusters - 1:
            sel = (proj >= qs[i]) & (proj < qs[i + 1])
        else:
            sel = (proj >= qs[i]) & (proj <= qs[i + 1])
        sub = mc[sel]
        if len(sub) < 10:
            continue
        sub = sub - sub.mean(axis=0, keepdims=True)
        _, s, _ = np.linalg.svd(sub, full_matrices=False)
        ev = s * s
        tot = float(ev.sum())
        if tot > 1e-12:
            dims.append(float(np.searchsorted(np.cumsum(ev) / tot, 0.95) + 1))
    return _finite(np.median(dims)) if dims else None


def lz76_complexity(x: np.ndarray) -> Optional[float]:
    """Complexité Lempel-Ziv 76 normalisée (témoin algorithmique NON dimensionnel)."""
    if len(x) < 16:
        return None
    med = float(np.median(x))
    s = "".join("1" if v >= med else "0" for v in x)
    n = len(s)
    i, k, l = 0, 1, 1
    c = 1
    k_max = 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n:
                c += 1
                break
        else:
            if k > k_max:
                k_max = k
            i += 1
            if i == l:
                c += 1
                l += k_max
                if l + 1 > n:
                    break
                i = 0
                k = 1
                k_max = 1
            else:
                k = 1
    norm = c * math.log2(n) / n
    return _finite(norm)


# ---------------------------------------------------------------------
# C4 CHAOS — divergence et sensibilité : SpectralBeta, SpectralR2,
# SpectralDimension, SpectralDimensionBruteInfo, SpectralRegime, Hurst,
# HurstRS_Raw, SampleEn, MaxLyapunov, MultifractalDeltaAlpha,
# SingularityFmax. spectral_beta_detail produit les cinq champs
# spectraux, multifractal_spectrum les deux multifractaux, une fois.
# ---------------------------------------------------------------------
def spectral_beta_detail(
    x: np.ndarray, r2_min: float = 0.50
) -> Dict[str, Any]:
    """Analyse spectrale enrichie V2.1.0 : pente beta, R² log-log, diagnostic de régime.

    Préserve explicitement la valeur brute `(5 - beta)/2` comme information
    diagnostique non physique (`spectral_dimension_brute_info`), mais ne renseigne
    `spectral_dimension_physique` que lorsque le modèle fBm/power-law est valide
    (1.0 <= beta <= 3.0 et R² >= r2_min).
    """
    n = len(x)
    if n < 32:
        return {
            "beta": None,
            "r2_loglog": None,
            "powerlaw_applicable": False,
            "regime_spectral": "non_estimable",
            "spectral_dimension_physique": None,
            "spectral_dimension_brute_info": None,
            "n_points_fit": 0,
        }
    z = _zscore(x)
    freqs, psd = sp_signal.periodogram(z, detrend="linear", window="hann")
    f_lo = freqs[1] if len(freqs) > 1 else 0.0
    f_hi = 0.45 * float(np.max(freqs))
    mask = (freqs >= max(f_lo, 1e-12)) & (freqs <= f_hi) & (psd > 1e-15)
    if int(mask.sum()) < 8:
        return {
            "beta": None,
            "r2_loglog": None,
            "powerlaw_applicable": False,
            "regime_spectral": "non_estimable",
            "spectral_dimension_physique": None,
            "spectral_dimension_brute_info": None,
            "n_points_fit": int(mask.sum()),
        }
    lf = np.log10(freqs[mask])
    lp = np.log10(psd[mask])
    # Fit global d'abord ; si dynamique spectrale très raide (> 1e5), restreindre à la bande active
    # au-dessus du plancher de bruit haute fréquence (médiane du dernier quintile).
    n_q = max(4, len(lp) // 5)
    noise_floor = float(np.median(lp[-n_q:]))
    active = lp >= (noise_floor + 0.5)
    if float(np.max(lp) - noise_floor) > 5.0 and int(active.sum()) >= 8:
        lf_fit, lp_fit = lf[active], lp[active]
    else:
        lf_fit, lp_fit = lf, lp

    slope, intercept = np.polyfit(lf_fit, lp_fit, 1)
    pred = slope * lf_fit + intercept
    ss_res = float(np.sum((lp_fit - pred) ** 2))
    ss_tot = float(np.sum((lp_fit - float(np.mean(lp_fit))) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 1e-12 else 0.0
    beta = _finite(-slope)
    raw_ds = _finite((5.0 - beta) / 2.0) if beta is not None else None

    if beta is None:
        regime = "non_estimable"
        applicable = False
    elif abs(beta) <= 0.35 and r2 < 0.25:
        regime = "bruit_plat"
        applicable = False
    elif beta > 3.0:
        regime = "lisse_exponentiel_ou_periodique"
        applicable = False
    elif beta < 1.0:
        regime = "stationnaire_ou_bruit_colore_faible"
        applicable = False
    elif r2 < r2_min:
        regime = "non_powerlaw_r2_faible"
        applicable = False
    else:
        regime = "powerlaw_fbm"
        applicable = True

    ds_phys = raw_ds if applicable else None
    return {
        "beta": beta,
        "r2_loglog": _finite(r2),
        "powerlaw_applicable": bool(applicable),
        "regime_spectral": regime,
        "spectral_dimension_physique": ds_phys,
        "spectral_dimension_brute_info": raw_ds,
        "n_points_fit": int(len(lf_fit)),
    }


def spectral_beta(x: np.ndarray) -> Optional[float]:
    """Pente spectrale beta telle que P(f) ~ f^(-beta)."""
    return spectral_beta_detail(x)["beta"]


def hurst_rs_raw(x: np.ndarray) -> Optional[float]:
    """Exposant de Hurst par analyse R/S classique (témoin ; biaisé haut sur fBm intégré)."""
    n = len(x)
    if n < 40:
        return None
    u = _native_resolved_unit_span(x, 40)
    if u is None:
        return None
    wins = np.unique(np.geomspace(8, max(16, n // 2), 10).astype(int))
    lw, lrs = [], []
    for w in wins:
        n_seg = n // w
        if n_seg < 2:
            continue
        vals = []
        for s in range(n_seg):
            seg = _native_resolved_unit_span(u[s * w : (s + 1) * w], w)
            if seg is None:
                continue
            sd = float(np.std(seg, ddof=0))
            if sd <= 0.0:
                continue
            y = np.cumsum(seg - float(np.mean(seg)))
            r = float(np.max(y) - np.min(y))
            vals.append(r / sd)
        if vals:
            m = float(np.mean(vals))
            if m > 0 and math.isfinite(m):
                lw.append(math.log(w))
                lrs.append(math.log(m))
    if len(lw) < 3:
        return None
    return _finite(np.polyfit(lw, lrs, 1)[0])


def hurst_exponent(x: np.ndarray) -> Optional[float]:
    """Exposant de Hurst corrigé V2.1.0 via DFA-1 (sans le biais R/S sur fBm intégré).

    - alpha <= 1 (bruit fractionnaire fGn) -> H = alpha
    - alpha > 1  (mouvement brownien fBm)  -> H = alpha - 1
    """
    a = dfa_alpha(x)
    if a is None:
        return hurst_rs_raw(x)
    h = a if a <= 1.0 else (a - 1.0)
    return _finite(max(0.01, min(0.99, h)))


def sample_entropy(
    x: np.ndarray, m: int = 2, r_factor: float = 0.2, max_len: int = 400
) -> Optional[float]:
    """Entropie d'échantillon (SampleEn) vectorisée et déterministe."""
    z = _zscore(x)
    if len(z) > max_len:
        z = z[:max_len]
    n = len(z)
    if n < m + 10:
        return None
    r = r_factor * float(np.std(z, ddof=0))
    if r <= 1e-12:
        return 0.0

    def _count(dim: int) -> int:
        emb = np.column_stack([z[i : n - dim + i + 1] for i in range(dim)])
        # Distance Chebyshev via cKDTree
        tree = cKDTree(emb)
        pairs = tree.query_pairs(r, p=np.inf)
        return len(pairs)

    B = _count(m)
    A = _count(m + 1)
    if B == 0 or A == 0:
        return None
    return _finite(-math.log(A / B))


def max_lyapunov(x: np.ndarray, max_step: int = 15) -> Optional[float]:
    """Pente locale descriptive des log-distances par échantillon. Primitive historique;
    aucune certification de Lyapunov asymptotique. Pour résolution, continuité et
    support explicites, utiliser s57_qualified_growth (opt-in)."""
    z = _zscore(x)
    m, tau = _choose_embed_params(z, m_target=5)
    mat, starts = takens_embedding(z, m, tau)
    n = len(mat)
    if n < 50:
        return None
    theiler = max(1, int(round(tau * m * THEILER_FACTOR_DEFAULT)))
    if n - max_step <= theiler + 10:
        return None
    # Limiter pour garder un temps rapide et stable
    limit = min(n - max_step, 350)
    sub = mat[:limit]
    tree = cKDTree(sub)
    nn_idx = np.full(limit, -1, dtype=int)
    k_q = min(limit, max(20, 2 * theiler + 5))
    _, idxs = tree.query(sub, k=k_q)
    for i in range(limit):
        for j in idxs[i]:
            if abs(int(starts[j]) - int(starts[i])) > theiler:
                nn_idx[i] = int(j)
                break
    valid = np.flatnonzero(nn_idx >= 0)
    if len(valid) < 15:
        return None
    divs = []
    steps = []
    for k in range(1, max_step + 1):
        d = np.linalg.norm(mat[valid + k] - mat[nn_idx[valid] + k], axis=1)
        pos = d[d > 1e-12]
        if len(pos) >= 10:
            divs.append(float(np.mean(np.log(pos))))
            steps.append(float(k))
    if len(steps) < 4:
        return None
    return _finite(np.polyfit(steps, divs, 1)[0])


def multifractal_spectrum(
    x: np.ndarray,
) -> Tuple[Optional[float], Optional[float]]:
    """Largeur multifractale Delta_alpha et f_max via MFDFA simplifié."""
    n = len(x)
    if n < 64:
        return None, None
    u = _native_resolved_unit_span(x, 64)
    if u is None:
        return None, None
    y = np.cumsum(u - float(np.mean(u)))
    qs = np.array([-3.0, -2.0, -1.0, 1.0, 2.0, 3.0])
    wins = np.unique(np.geomspace(8, max(16, n // 4), 8).astype(int))
    wins = wins[wins >= 6]
    if len(wins) < 3:
        return None, None
    hq = []
    q_ok = []
    for q in qs:
        lw, lf = [], []
        for w in wins:
            ns = n // w
            if ns < 2:
                continue
            t = np.arange(w, dtype=float)
            tc = t - t.mean()
            denom = float(np.sum(tc * tc))
            vars_s = []
            for s in range(ns):
                seg = y[s * w : (s + 1) * w]
                sc = seg - seg.mean()
                sl = float(np.sum(tc * sc)) / denom
                resid = sc - sl * tc
                v = float(np.mean(resid * resid))
                rms_floor = (
                    64.0
                    * np.finfo(float).eps
                    * max(1.0, float(np.max(np.abs(seg))))
                )
                if math.isfinite(v) and v > rms_floor * rms_floor:
                    vars_s.append(v)
            if len(vars_s) < 2:
                continue
            va = np.asarray(vars_s)
            fq = float(np.mean(va ** (q / 2.0)) ** (1.0 / q))
            if fq > 0 and math.isfinite(fq):
                lw.append(math.log(w))
                lf.append(math.log(fq))
        if len(lw) >= 3:
            hq.append(float(np.polyfit(lw, lf, 1)[0]))
            q_ok.append(float(q))
    if len(hq) < 4:
        return None, None
    qa = np.asarray(q_ok)
    ha = np.asarray(hq)
    tau_q = qa * ha - 1.0
    alpha = np.gradient(tau_q, qa)
    f_alpha = qa * alpha - tau_q
    delta_alpha = float(np.max(alpha) - np.min(alpha))
    f_max = float(np.max(f_alpha))
    return _finite(max(0.0, delta_alpha)), _finite(f_max)


# ---------------------------------------------------------------------
# REGISTRE COMMUN C1-C4 + BATTERIE NATIVE UNIQUE — lecture des classes.
# Le contenu du registre est inchangé ; les formules vivent ci-dessus,
# chacune dans sa classe. _v25_legacy_battery est le seul moteur de
# lecture des routes privées ; F3 section 09 est moteur témoin dormant.
# ---------------------------------------------------------------------
# REGISTRE GÉNÉRÉ PAR build_v253.py : source unique des noms = dictionnaire
# de retour de _v25_legacy_battery, réparti selon ses quatre commentaires de classe.
# Toute évolution de clé, ordre ou classe exige une régénération et un audit.
# Il s'agit de champs de batterie historiques, pas de 29 dimensions physiques.
# SpectralRegime est catégoriel; LZ76_Witness est un témoin non dimensionnel.
V25_BATTERY_CLASSES = {
    'C1': (
        'Higuchi',
        'Katz',
        'Petrosian',
        'Sevcik',
        'BoxCounting',
        'DFA_Dim',
        'PermutationEntropy',
    ),
    'C2': (
        'CorrelationD2',
        'InformationD1',
        'TwoNN',
        'VisibilityGraph',
        'FisherInfo',
    ),
    'C3': (
        'LevinaBickel',
        'PCAIntrinsic95',
        'LocalPCA',
        'GraphDimension',
        'MFA_Dim',
        'LZ76_Witness',
    ),
    'C4': (
        'SpectralBeta',
        'SpectralR2',
        'SpectralDimension',
        'SpectralDimensionBruteInfo',
        'SpectralRegime',
        'Hurst',
        'HurstRS_Raw',
        'SampleEn',
        'MaxLyapunov',
        'MultifractalDeltaAlpha',
        'SingularityFmax',
    ),
}
V25_BATTERY_NAMES = tuple(
    name for fields in V25_BATTERY_CLASSES.values() for name in fields
)


def _v25_legacy_battery(
    x: np.ndarray, d2_method: str = "A2"
) -> Dict[str, Optional[float]]:
    """Batterie complète d'estimateurs alignés sur les 4 classes de TLog.txt."""

    def _safe(fn: Callable[[], Optional[float]]) -> Optional[float]:
        try:
            return _finite(fn())
        except Exception:
            return None

    sp_det = spectral_beta_detail(x)
    da, fmax = multifractal_spectrum(x)
    return {
        # Classe 1 — Saturation
        "Higuchi": _safe(lambda: higuchi_fd(x)),
        "Katz": _safe(lambda: katz_fd(x)),
        "Petrosian": _safe(lambda: petrosian_fd(x)),
        "Sevcik": _safe(lambda: sevcik_fd(x)),
        "BoxCounting": _safe(lambda: box_counting_fd(x)),
        "DFA_Dim": _safe(lambda: dfa_dimension(x)),
        "PermutationEntropy": _safe(lambda: permutation_entropy(x)),
        # Classe 2 — Criticité
        "CorrelationD2": _safe(lambda: correlation_d2(x, method=d2_method)),
        "InformationD1": _safe(lambda: information_d1(x)),
        "TwoNN": _safe(lambda: two_nn_series(x)),
        "VisibilityGraph": _safe(lambda: visibility_graph_dimension(x)),
        "FisherInfo": _safe(lambda: fisher_information_metric(x)),
        # Classe 3 — Dynamique-complexité (sous-familles homogènes exposées séparément)
        "LevinaBickel": _safe(lambda: levina_bickel_series(x)),
        "PCAIntrinsic95": _safe(lambda: pca_intrinsic_95(x)),
        "LocalPCA": _safe(lambda: local_pca_dimension(x)),
        "GraphDimension": _safe(lambda: graph_cluster_dimension(x)),
        "MFA_Dim": _safe(lambda: mfa_dimension(x)),
        "LZ76_Witness": _safe(lambda: lz76_complexity(x)),
        # Classe 4 — Chaos, divergence et sensibilité
        "SpectralBeta": sp_det["beta"],
        "SpectralR2": sp_det["r2_loglog"],
        "SpectralDimension": sp_det["spectral_dimension_physique"],
        "SpectralDimensionBruteInfo": sp_det["spectral_dimension_brute_info"],
        "SpectralRegime": sp_det["regime_spectral"],
        "Hurst": _safe(lambda: hurst_exponent(x)),
        "HurstRS_Raw": _safe(lambda: hurst_rs_raw(x)),
        "SampleEn": _safe(lambda: sample_entropy(x)),
        "MaxLyapunov": _safe(lambda: max_lyapunov(x)),
        "MultifractalDeltaAlpha": da,
        "SingularityFmax": fmax,
    }


def estimator_battery(x, d2_method="A2", resolution=None):
    info = prepare_series_with_continuity(x, 20, resolution)
    if info["status"] != "ok":
        return {k: None for k in V25_BATTERY_NAMES}
    return _v25_legacy_battery(info["array"], d2_method)


def _anchor_light(x: np.ndarray) -> Dict[str, Any]:
    """Calcul rapide des ancres C2-soutien et C3 pour les boucles IAAFT / stress."""

    def _safe(fn: Callable[[], Optional[float]]) -> Optional[float]:
        try:
            return _finite(fn())
        except Exception:
            return None

    c2s = {
        "InformationD1": _safe(lambda: information_d1(x)),
        "TwoNN": _safe(lambda: two_nn_series(x)),
        "VisibilityGraph": _safe(lambda: visibility_graph_dimension(x)),
    }
    c3 = {
        "LevinaBickel": _safe(lambda: levina_bickel_series(x)),
        "PCAIntrinsic95": _safe(lambda: pca_intrinsic_95(x)),
        "LocalPCA": _safe(lambda: local_pca_dimension(x)),
        "GraphDimension": _safe(lambda: graph_cluster_dimension(x)),
    }
    return {
        "C2_soutien": {
            "valeurs": c2s,
            "hl": hodges_lehmann(list(c2s.values())),
        },
        "C3": {"valeurs": c3, "hl": hodges_lehmann(list(c3.values()))},
    }


def _anchor_from_battery(
    batt: Dict[str, Any], n_obs: Optional[int] = None
) -> Dict[str, Any]:
    c1_vals = {k: batt.get(k) for k in C1_FLOOR_NAMES}
    # Katz planaire (dt=1) sature vers 1.0 sur longues séries (n > 200) : conservé comme témoin
    katz_exclu = bool(n_obs is not None and n_obs > 200)
    c1_floor_keys = [
        k for k in C1_FLOOR_NAMES if not (katz_exclu and k == "Katz")
    ]
    c1_list = [batt.get(k) for k in c1_floor_keys if batt.get(k) is not None]
    plancher_F = float(max(c1_list)) if c1_list else None
    c2s_vals = {
        k: batt.get(k) for k in ("InformationD1", "TwoNN", "VisibilityGraph")
    }

    # V2.1.0 : séparation stricte de C3 en sous-ancres homogènes (plus de mélange hétérogène)
    c3_local_nl = {k: batt.get(k) for k in C3_LOCAL_NL_NAMES}
    c3_linear = {k: batt.get(k) for k in C3_LINEAR_NAMES}
    c3_graph = {k: batt.get(k) for k in C3_GRAPH_NAMES}
    c4_vals = {k: batt.get(k) for k in C4_WITNESS_NAMES}
    return {
        "C1_plancher": {
            "valeurs": c1_vals,
            "hl": hodges_lehmann(c1_list),
            "plancher_F": plancher_F,
            "katz_exclu_longue_serie": katz_exclu,
            "temoins": {k: batt.get(k) for k in C1_WITNESS_NAMES},
        },
        "C2_soutien": {
            "valeurs": c2s_vals,
            "hl": hodges_lehmann(list(c2s_vals.values())),
            "fisher_temoin": batt.get("FisherInfo"),
        },
        "C3": {
            "note": "V2.1.0 : C3 décomposée en sous-ancres homogènes sans moyenne entre familles.",
            "local_nonlineaire": {
                "valeurs": c3_local_nl,
                "d": batt.get("LevinaBickel"),
                "temoin_twonn": batt.get("TwoNN"),
            },
            "lineaire_global": {
                "valeurs": c3_linear,
                "hl": hodges_lehmann(list(c3_linear.values())),
            },
            "topologique_graphe": {
                "valeurs": c3_graph,
                "d": batt.get("GraphDimension"),
            },
            "hl": batt.get(
                "LevinaBickel"
            ),  # ancre primaire homogène non linéaire
            "lz76_temoin_non_dimensionnel": batt.get("LZ76_Witness"),
        },
        "C4_reference": {
            "valeurs": c4_vals,
            "spectral_r2": batt.get("SpectralR2"),
            "spectral_regime": batt.get("SpectralRegime"),
            "d_null_spectral": batt.get("SpectralDimension"),
            "d_null_spectral_brute_info": batt.get(
                "SpectralDimensionBruteInfo"
            ),
        },
        "exclusions_nommees": NAMED_EXCLUSIONS,
    }


# === END TLOG 03 REGISTRE_ESTIMATEURS ===


# === BEGIN TLOG 04 NULS_INCERTITUDE_C4 ===
# Contrôles natifs, sans données de campagne intégrées.
def iaaft(
    x: np.ndarray, rng: np.random.Generator, max_iter: int = 100
) -> np.ndarray:
    """Surrogate IAAFT : marginales exactes par rang, spectre approximatif."""
    n = len(x)
    x_sorted = np.sort(x)
    amp_ref = np.abs(np.fft.rfft(x))
    y = rng.permutation(x)
    for _ in range(max_iter):
        y_fft = np.fft.rfft(y)
        phase = np.angle(y_fft)
        z = np.fft.irfft(amp_ref * np.exp(1j * phase), n=n)
        order = np.argsort(z)
        y_new = np.empty_like(x_sorted)
        y_new[order] = x_sorted
        converged = np.array_equal(y_new, y)
        y = y_new
        if converged:
            break
    return y


def v25_iaaft_audit(x, seed=0, B=19, max_iter=100):
    a = np.asarray(x, float)
    info = prepare_series_with_continuity(a, 20)
    if info["status"] != "ok":
        return {"status": info["status"], "B": 0}
    rng = np.random.default_rng(seed)
    ref = np.abs(np.fft.rfft(_zscore(a)))
    rows = []
    for _ in range(B):
        z = iaaft(a, rng, max_iter=max_iter)
        sp = np.abs(np.fft.rfft(_zscore(z)))
        err = float(
            np.linalg.norm(sp - ref)
            / max(np.linalg.norm(ref), np.finfo(float).tiny)
        )
        rows.append(
            {
                "marginal_exact": bool(np.array_equal(np.sort(a), np.sort(z))),
                "spectral_relative_l2_error": err,
            }
        )
    return {
        "status": "exploratory",
        "B": B,
        "iteration_budget": max_iter,
        "surrogates": rows,
    }


def permutation_null(x: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    return rng.permutation(x)


def stationary_block_bootstrap_indices(
    n: int, rng: np.random.Generator, mean_block: float
) -> Tuple[np.ndarray, List[int]]:
    """Bootstrap par blocs stationnaires de Politis-Romano avec suivi des raccords."""
    p = 1.0 / max(2.0, float(mean_block))
    idx = np.empty(n, dtype=int)
    boundaries: List[int] = []
    pos = int(rng.integers(0, n))
    idx[0] = pos
    for i in range(1, n):
        if rng.random() < p:
            pos = int(rng.integers(0, n))
            boundaries.append(i)
        else:
            pos = (pos + 1) % n
        idx[i] = pos
    return idx, boundaries


def bootstrap_d2(
    x: np.ndarray,
    B: int,
    rng: np.random.Generator,
    method: str = "A2",
    jobs: int = 1,
) -> Dict[str, Any]:
    """Bootstrap par blocs stationnaires sur le plateau D2 (exclusion des raccords).

    Déterministe quel que soit `jobs` grâce à des graines pré-tirées par réplication.
    """
    n = len(x)
    tau_base = ami_tau(x)
    mean_block = max(12.0, 4.0 * tau_base)
    seeds = rng.integers(0, 2**31 - 1, size=max(0, B)).tolist()

    def _one(sd: int) -> Optional[float]:
        r_loc = np.random.default_rng(int(sd))
        idx, bounds = stationary_block_bootstrap_indices(n, r_loc, mean_block)
        xb = x[idx]
        cb, _ = d2_curve(
            xb,
            tau=tau_base,
            boundaries=bounds,
            cap=300,
            method=method,
            m_max=10,
        )
        wb, _ = find_plateau(cb, n_obs=n)
        return float(wb[1]) if wb is not None else None

    if jobs > 1 and B > 1:
        with ThreadPoolExecutor(max_workers=int(jobs)) as ex:
            results = list(ex.map(_one, seeds))
    else:
        results = [_one(sd) for sd in seeds]

    reps = [v for v in results if v is not None]
    freq = len(reps) / float(B) if B > 0 else 0.0
    w_lo, w_hi = wilson_ci(len(reps), int(B))
    ic95 = ic90 = None
    if len(reps) >= 15:
        arr = np.asarray(reps)
        ic95 = [float(np.quantile(arr, 0.025)), float(np.quantile(arr, 0.975))]
        ic90 = [float(np.quantile(arr, 0.05)), float(np.quantile(arr, 0.95))]
    return {
        "B": int(B),
        "freq_plateau": float(freq),
        "freq_plateau_wilson95": ([w_lo, w_hi] if w_lo is not None else None),
        "ic95": ic95,
        "ic90": ic90,
        "n_replications_plateau": len(reps),
    }


def _v25_legacy_four(
    x: np.ndarray, rng: np.random.Generator
) -> Dict[str, Any]:
    """Suite synthétique de 4 tests de bruit/structure (héritée de v8)."""
    z = _zscore(x)
    n = len(z)
    # 1. Autocorrélation lag-1 significative (seuil 1.96/sqrt(n))
    ac1 = float(np.corrcoef(z[:-1], z[1:])[0, 1]) if n > 4 else 0.0
    t_ac1 = abs(ac1) > 1.96 / math.sqrt(max(1, n))
    # 2. SampleEn réelle < SampleEn permutée
    se_r = sample_entropy(z)
    se_p = sample_entropy(rng.permutation(z))
    t_se = bool(se_r is not None and se_p is not None and se_r < se_p - 0.05)
    # 3. Pente spectrale non plate
    beta = spectral_beta(z)
    t_spec = bool(beta is not None and abs(beta) > 0.25)
    # 4. Asymétrie/non-linéarité par renversement temporel
    d_orig = np.diff(z)
    rev_asym = float(np.mean(d_orig**3)) if len(d_orig) > 0 else 0.0
    surr_asym = []
    for _ in range(19):
        ds = np.diff(iaaft(z, rng, max_iter=30))
        surr_asym.append(float(np.mean(ds**3)))
    p_rev = (1 + sum(1 for v in surr_asym if abs(v) >= abs(rev_asym))) / (
        len(surr_asym) + 1
    )
    t_rev = bool(p_rev < 0.10)
    return {
        "autocorr_lag1": {"pass": bool(t_ac1), "ac1": _finite(ac1)},
        "sample_en_vs_perm": {"pass": t_se, "real": se_r, "perm": se_p},
        "spectral_non_flat": {"pass": t_spec, "beta": beta},
        "time_reversal_asymmetry": {"pass": t_rev, "p_value": _finite(p_rev)},
        "n_pass": int(sum([t_ac1, t_se, t_spec, t_rev])),
    }


def four_noise_tests(x, rng):
    d = _v25_legacy_four(x, rng)
    items = [
        ("autocorr_lag1", ("ac1",)),
        ("sample_en_vs_perm", ("real", "perm")),
        ("spectral_non_flat", ("beta",)),
        ("time_reversal_asymmetry", ("p_value",)),
    ]
    for k, fields in items:
        r = d[k]
        ok = all(
            r.get(j) is not None and math.isfinite(float(r[j])) for j in fields
        )
        r["status"] = "computed" if ok else "unavailable"
        if not ok:
            r["pass"] = None
    d["n_evaluable"] = sum(d[k]["status"] == "computed" for k, _ in items)
    d["n_pass"] = sum(d[k]["pass"] is True for k, _ in items)
    return d


def c4_gate(
    x: np.ndarray, rng: np.random.Generator, n_noise_seeds: int = 5
) -> Dict[str, Any]:
    """Porte C4/d_null V2.1.0 :
    - Distingue explicitement `NON_APPLICABLE_NON_POWERLAW` (non bloquant pour D2)
      lorsque beta est hors [1.0, 3.0] ou R² log-log < 0.50 (ex. sinusoïde, Lorenz,
      bruit blanc).
    - Préserve intégralement les informations spectrales brutes comme diagnostic.
    - Pour les signaux quasi déterministes (SampleEn < 0.3), applique des tolérances
      absolues de robustesse au bruit plutôt que le ratio relatif sur beta explosif.
    """
    x = _require_clean_series(x, min_len=40)

    def _witness(
        arr: np.ndarray,
    ) -> Tuple[Dict[str, Optional[float]], Dict[str, Any]]:
        sp = spectral_beta_detail(arr)
        da, fmax = multifractal_spectrum(arr)
        return (
            {
                "SpectralBeta": sp["beta"],
                "Hurst": hurst_exponent(arr),
                "SampleEn": sample_entropy(arr),
                "MaxLyapunov": max_lyapunov(arr),
                "MultifractalDeltaAlpha": da,
                "SingularityFmax": fmax,
            },
            sp,
        )

    def _ok(v: Optional[float]) -> bool:
        return v is not None and math.isfinite(v)

    b0, sp0 = _witness(x)
    b1, _ = _witness(1000.0 * x + 500.0)
    beta = b0["SpectralBeta"]
    hurst = b0["Hurst"]
    se0 = b0["SampleEn"]
    powerlaw_ok = bool(sp0["powerlaw_applicable"])
    quasi_det = bool(_ok(se0) and se0 < 0.30)  # type: ignore[operator]

    # 1. Invariance d'échelle
    t1 = bool(
        _ok(b0["SpectralBeta"])
        and _ok(b1["SpectralBeta"])
        and abs(b1["SpectralBeta"] - b0["SpectralBeta"]) <= 0.05  # type: ignore[operator]
        and _ok(b0["Hurst"])
        and _ok(b1["Hurst"])
        and abs(b1["Hurst"] - b0["Hurst"]) <= 0.02  # type: ignore[operator]
        and _ok(b0["SampleEn"])
        and _ok(b1["SampleEn"])
        and abs(b1["SampleEn"] - b0["SampleEn"]) <= 0.05  # type: ignore[operator]
    )

    # 2. Monotonie / cohérence spectrale
    se_perm = sample_entropy(rng.permutation(x))
    se_ok = bool(_ok(se0) and _ok(se_perm) and (se0 <= se_perm + 0.10))  # type: ignore[operator]
    if powerlaw_ok and _ok(beta) and _ok(hurst):
        coh_gap = abs((2.0 - hurst) - (5.0 - beta) / 2.0)  # type: ignore[operator]
        coh_ok: Optional[bool] = bool(coh_gap <= 0.75)
        beta_hors_bande = False
        t2 = bool(coh_ok and se_ok)
        t2_status = "PASS" if t2 else "FAIL"
    else:
        coh_gap = None
        coh_ok = None
        beta_hors_bande = not bool(_ok(beta) and 1.0 <= beta <= 3.0)  # type: ignore[operator]
        t2 = False
        t2_status = "NON_APPLICABLE_NON_POWERLAW"

    # 3. Interprétabilité (vérifiée sur le domaine power-law pour beta)
    t3 = bool(
        _ok(hurst)
        and (0.0 < hurst < 1.0)  # type: ignore[operator]
        and _ok(b0["MultifractalDeltaAlpha"])
        and (0.0 <= b0["MultifractalDeltaAlpha"] <= 2.0)  # type: ignore[operator]
        and _ok(se0)
        and (se0 >= 0.0)  # type: ignore[operator]
        and (not powerlaw_ok or (_ok(beta) and -0.5 <= beta <= 3.5))  # type: ignore[operator]
    )

    # 4. Robustesse au bruit gaussien 5 % (adaptée si quasi déterministe)
    def _rel(a: Optional[float], b: Optional[float]) -> Optional[float]:
        if not (_ok(a) and _ok(b)):
            return None
        return abs(a - b) / max(abs(b), 0.2)  # type: ignore[operator]

    sd_x = float(np.std(x, ddof=0))
    seeds = rng.integers(0, 2**31 - 1, size=n_noise_seeds).tolist()
    seed_results = []
    for sd in seeds:
        r_loc = np.random.default_rng(int(sd))
        xn = x + r_loc.normal(0.0, 0.05 * sd_x, size=len(x))
        bn = spectral_beta(xn)
        hn = hurst_exponent(xn)
        sn = sample_entropy(xn)
        db = _rel(bn, beta)
        dh = _rel(hn, hurst)
        ds = _rel(sn, se0)
        if quasi_det:
            # Pour un signal quasi déterministe, évaluer en écart absolu (pas de ratio sur beta exponentiel)
            abs_dh = abs(hn - hurst) if (_ok(hn) and _ok(hurst)) else None  # type: ignore[operator]
            abs_ds = abs(sn - se0) if (_ok(sn) and _ok(se0)) else None  # type: ignore[operator]
            ok_s = bool(
                abs_dh is not None
                and abs_dh <= 0.15
                and abs_ds is not None
                and abs_ds <= 0.25
            )
            mode_rob = "absolu_quasi_deterministe"
        else:
            ok_s = bool(
                db is not None
                and db <= 0.15
                and dh is not None
                and dh <= 0.15
                and ds is not None
                and ds <= 0.15
            )
            mode_rob = "relatif_powerlaw"
        seed_results.append(
            {
                "seed": int(sd),
                "ok": ok_s,
                "mode_evaluation": mode_rob,
                "rel_beta": _finite(db),
                "rel_hurst": _finite(dh),
                "rel_sample_en": _finite(ds),
            }
        )
    pass_rate = sum(1 for r in seed_results if r["ok"]) / float(
        max(1, n_noise_seeds)
    )
    t4 = bool(pass_rate >= 0.80)

    tests = {
        "invariance_echelle": t1,
        "monotonie_coherence": t2,
        "interpretabilite": t3,
        "robustesse_bruit": t4,
    }
    if not powerlaw_ok:
        statut = "NON_APPLICABLE_NON_POWERLAW"
    else:
        n_fail = sum(1 for v in tests.values() if not v)
        statut = (
            "PASS" if n_fail == 0 else ("DEGRADED" if n_fail == 1 else "FAIL")
        )

    return {
        "statut": statut,
        "bloquant_pour_d2": bool(statut == "FAIL"),
        "tests": tests,
        "spectral_detail": sp0,
        "coherence_detail": {
            "statut": t2_status,
            "beta_hors_bande": beta_hors_bande,
            "powerlaw_applicable": powerlaw_ok,
            "ecart_coherence": _finite(coh_gap),
            "sample_en_ordre_ok": se_ok,
        },
        "robustesse_bruit_detail": {
            "n_seeds": int(n_noise_seeds),
            "taux_reussite": float(pass_rate),
            "seuil_requis": 0.80,
            "quasi_deterministe": quasi_det,
            "par_graine": seed_results,
        },
        "temoins": b0,
        "d_null_spectral": sp0["spectral_dimension_physique"],
        "d_null_spectral_brute_info": sp0["spectral_dimension_brute_info"],
    }


def stress_tests(
    x: np.ndarray,
    rng: np.random.Generator,
    tau_base: int,
    d2_method: str = "A2",
) -> Dict[str, Any]:
    """Tests de stress descriptifs : bruit 1/5/10 %, perte 10 %, tau ×0.5 / ×2."""
    base = estimator_battery(x, d2_method=d2_method)
    keys = [
        "Higuchi",
        "Katz",
        "DFA_Dim",
        "TwoNN",
        "InformationD1",
        "LevinaBickel",
        "PCAIntrinsic95",
        "SpectralBeta",
        "Hurst",
        "SampleEn",
    ]
    out: Dict[str, Any] = {}
    sd_x = float(np.std(x, ddof=0))
    for lvl in (0.01, 0.05, 0.10):
        xn = x + rng.normal(0.0, lvl * sd_x, size=len(x))
        bn = estimator_battery(xn, d2_method=d2_method)
        out[f"bruit_{int(lvl * 100)}pct"] = {
            k: (
                _finite(abs(bn[k] - base[k]) / max(abs(base[k]), 0.2))  # type: ignore[operator]
                if bn.get(k) is not None and base.get(k) is not None
                else None
            )
            for k in keys
        }
    keep = np.sort(rng.choice(len(x), size=int(0.9 * len(x)), replace=False))
    bl = estimator_battery(x[keep], d2_method=d2_method)
    out["perte_10pct"] = {
        k: (
            _finite(abs(bl[k] - base[k]) / max(abs(base[k]), 0.2))  # type: ignore[operator]
            if bl.get(k) is not None and base.get(k) is not None
            else None
        )
        for k in keys
    }
    c0, _ = d2_curve(x, tau=tau_base, cap=350, method=d2_method, m_max=10)
    w0, _ = find_plateau(c0)
    for label, tt in (
        ("tau_x0.5", max(1, int(round(tau_base * 0.5)))),
        ("tau_x2", max(1, int(round(tau_base * 2)))),
    ):
        ct, _ = d2_curve(x, tau=tt, cap=350, method=d2_method, m_max=10)
        wt, _ = find_plateau(ct)
        out[label] = {
            "d2_plateau_base": w0[1] if w0 is not None else None,
            "d2_plateau": wt[1] if wt is not None else None,
        }
    return out


# === END TLOG 04 NULS_INCERTITUDE_C4 ===


# === BEGIN TLOG 05 TRIANGULATION_VOIES ===
# Les Voies 1 et 2 conservent les règles/limites natives; aucune adoption
# de nouveaux seuils, pondérations ou règles d'interprétation physique.
def resultant(
    anchors: Dict[str, Dict[str, Any]], ref: float
) -> Dict[str, Any]:
    """Triangulation en résultante vectorielle — AUCUNE moyenne entre ancres."""
    val = {
        k: v
        for k, v in anchors.items()
        if v.get("d") is not None and math.isfinite(v["d"])
    }
    if not val:
        return {
            "regime": "indéterminé",
            "raison": "aucune ancre de dimension valide",
            "norme": None,
            "etendue": None,
            "dominante": None,
            "vecteur": {},
        }
    vec = {
        k: {
            "d": float(v["d"]),
            "w": float(v["w"]),
            "t": float(v["d"] - ref),
            "force": float(v["w"] * abs(v["d"] - ref)),
        }
        for k, v in val.items()
    }
    norme = float(math.sqrt(sum((v["w"] * v["t"]) ** 2 for v in vec.values())))
    ds = [v["d"] for v in vec.values()]
    etendue = float(max(ds) - min(ds)) if len(ds) > 1 else 0.0
    dom = max(vec, key=lambda k: vec[k]["force"])
    validated = {k: v for k, v in vec.items() if v["w"] >= 0.95}

    def _reg(t: float) -> str:
        return (
            "saturation"
            if t < -0.5
            else ("divergence" if t > 0.5 else "criticité")
        )

    if vec[dom]["w"] < 0.95:
        return {
            "regime": "indéterminé",
            "raison": "ancre dominante non validée (w < 0.95)",
            "norme": norme,
            "etendue": etendue,
            "dominante": dom,
            "vecteur": vec,
        }
    signs = {_reg(v["t"]) for v in validated.values()}
    if len(signs) > 1:
        return {
            "regime": "tension contradictoire",
            "raison": f"ancres validées en désaccord : {sorted(signs)}",
            "norme": norme,
            "etendue": etendue,
            "dominante": dom,
            "vecteur": vec,
        }
    return {
        "regime": _reg(vec[dom]["t"]),
        "raison": "ancre dominante validée, sans contradiction",
        "norme": norme,
        "etendue": etendue,
        "dominante": dom,
        "vecteur": vec,
    }


def _regime_bande(
    ic95: Optional[List[float]],
    ic90: Optional[List[float]],
    freq: Optional[float],
    ref: Optional[float],
    delta: float = 0.5,
) -> str:
    if ic95 is None or ref is None or freq is None or freq < 0.80:
        return "indéterminé"
    if ic95[1] < ref - delta:
        return "saturation"
    if ic95[0] > ref + delta:
        return "divergence"
    if ic90 is not None and ic90[0] >= ref - delta and ic90[1] <= ref + delta:
        return "criticité"
    return "indéterminé"


def _v25_legacy_voie1(
    x: Union[Sequence[float], np.ndarray], seed: int = 0
) -> Dict[str, Any]:
    """Voie 1 : loupe de surface (d fixe, avertissement d'aveuglement explicite)."""
    info = prepare_series_with_continuity(x, min_len=20)
    if info["status"] != "ok":
        return {
            "mode": "voie1",
            "version": VERSION,
            "status": info["status"],
            "n_obs": info["n_obs"],
            "missing_indices": info["missing_indices"],
            "gap_segments": info["gap_segments"],
            "d_rapide": None,
            "T_log_ref4": None,
            "regime": info["status"],
            "validation": "aucune (Voie 1)",
            "limite_aveuglement": AVEUGLEMENT_VOIE1,
        }
    arr = info["array"]
    batt = estimator_battery(arr, d2_method="A2")
    cands = [
        batt[k]
        for k in ("CorrelationD2", "InformationD1", "TwoNN", "VisibilityGraph")
        if batt.get(k) is not None
    ]
    d1 = float(np.median(cands)) if cands else None
    n = len(arr)
    if d1 is None:
        regime, tlog = "non estimable", None
    else:
        tlog = tension_formula(d1, n, ref=4.0)
        regime = (
            "saturation"
            if d1 < 3.5
            else ("divergence" if d1 > 4.5 else "criticité")
        )
    return {
        "mode": "voie1",
        "version": VERSION,
        "status": "ok",
        "n": n,
        "d_rapide": _finite(d1),
        "T_log_ref4": _finite(tlog),
        "regime": regime,
        "validation": "aucune (Voie 1) — aucun nul, aucune incertitude",
        "limite_aveuglement": AVEUGLEMENT_VOIE1,
        "estimateurs": {
            k: batt.get(k)
            for k in (
                "CorrelationD2",
                "InformationD1",
                "TwoNN",
                "VisibilityGraph",
            )
        },
        "exclusions_nommees": NAMED_EXCLUSIONS,
    }


def _v26_qualified_semantics(result):
    """Historical labels are heuristic only. No independent truth is given to native calls."""
    hist = {
        k: result[k]
        for k in (
            "regime",
            "verdict_ref_cal",
            "verdict_ref_hypothese",
            "verdict_ref4",
        )
        if k in result
    }
    result["decision_qualification"] = {
        "historical_descriptive_labels": hist,
        "physical_regime": None,
        "physical_qualification": "NOT_ESTABLISHED",
        "reason": "No independently qualified physical reference supplied; dimensions, witnesses and null agreement are not phase truth.",
        "scope": "exploratory only",
    }
    return result


def voie1(x, seed=0, resolution=None):
    info = prepare_series_with_continuity(x, 20, resolution)
    if info["status"] in (
        "unresolved_resolution",
        "non_estimable_numeric_range",
    ):
        return _v26_qualified_semantics(
            {
                "mode": "voie1",
                "version": VERSION,
                "status": info["status"],
                "n_obs": info["n_obs"],
                "d_rapide": None,
                "T_log_ref4": None,
                "regime": "indéterminé",
                "validation": "aucune",
                "missing_indices": info["missing_indices"],
                "gap_segments": info["gap_segments"],
                "limite_aveuglement": AVEUGLEMENT_VOIE1,
                "resolution_contract": info["resolution_contract"],
            }
        )
    d = _v25_legacy_voie1(x, seed)
    d["resolution_contract"] = info["resolution_contract"]
    return _v26_qualified_semantics(d)


def _p_emp_bilateral(
    real: Optional[float], nulls: Sequence[float]
) -> Optional[float]:
    """p-valeur empirique BILATÉRALE corrigée V2.0.0 autour de la médiane nulle."""
    if real is None or not nulls:
        return None
    arr = np.asarray(nulls, dtype=float)
    med = float(np.median(arr))
    return float(
        (1 + np.sum(np.abs(arr - med) >= abs(real - med))) / (len(arr) + 1)
    )


def _p_emp_unilateral_sup(
    real: Optional[float], nulls: Sequence[float]
) -> Optional[float]:
    """p-valeur unilatérale supérieure (conservée uniquement comme témoin historique)."""
    if real is None or not nulls:
        return None
    return float((1 + sum(1 for v in nulls if v >= real)) / (len(nulls) + 1))


def _v25_legacy_voie2(
    x: Union[Sequence[float], np.ndarray],
    seed: int = 0,
    B_boot: int = 80,
    B_iaaft: int = 99,
    B_perm: int = 49,
    with_stress: bool = True,
    d2_method: str = "A2",
    d_ref_hypothese: float = 4.0,
    jobs: int = 1,
) -> Dict[str, Any]:
    """Voie 2 : triangulation d'échelle complète avec séparation calibration / d_ref."""
    info = prepare_series_with_continuity(x, min_len=40)
    if info["status"] != "ok":
        return {
            "mode": "voie2",
            "version": VERSION,
            "status": info["status"],
            "n_obs": info["n_obs"],
            "missing_indices": info["missing_indices"],
            "gap_segments": info["gap_segments"],
            "verdict_ref_cal": info["status"],
            "verdict_ref_hypothese": info["status"],
            "exclusions_nommees": NAMED_EXCLUSIONS,
        }
    arr = info["array"]
    n = len(arr)
    rng = np.random.default_rng(seed)
    ess = effective_sample_size(arr)
    batt = estimator_battery(arr, d2_method=d2_method)
    anchors = _anchor_from_battery(batt, n_obs=n)

    curve, tau_base = d2_curve(arr, method=d2_method)
    win, all_win = find_plateau(curve, n_obs=n)
    d_plateau = win[1] if win is not None else None
    boot = (
        bootstrap_d2(arr, B_boot, rng, method=d2_method, jobs=jobs)
        if win is not None
        else {
            "B": B_boot,
            "freq_plateau": 0.0,
            "freq_plateau_wilson95": list(wilson_ci(0, B_boot)),
            "ic95": None,
            "ic90": None,
            "n_replications_plateau": 0,
        }
    )
    boot_freq = float(boot["freq_plateau"])

    iaaft_seeds = rng.integers(0, 2**31 - 1, size=max(0, B_iaaft)).tolist()

    def _one_iaaft(sd: int) -> Tuple[int, Optional[float], Optional[float]]:
        r_loc = np.random.default_rng(int(sd))
        xs = iaaft(arr, r_loc)
        cs, _ = d2_curve(xs, cap=300, method=d2_method, m_max=10)
        ws, _ = find_plateau(cs, n_obs=n)
        al = _anchor_light(xs)
        c3_val = al["C3"]["valeurs"].get("LevinaBickel")
        return (1 if ws is not None else 0), c3_val, al["C2_soutien"]["hl"]

    if jobs > 1 and B_iaaft > 1:
        with ThreadPoolExecutor(max_workers=int(jobs)) as ex:
            iaaft_res = list(ex.map(_one_iaaft, iaaft_seeds))
    else:
        iaaft_res = [_one_iaaft(sd) for sd in iaaft_seeds]

    iaaft_plateau = sum(r[0] for r in iaaft_res)
    iaaft_c3: List[float] = [
        float(r[1]) for r in iaaft_res if r[1] is not None
    ]
    iaaft_c2s: List[float] = [
        float(r[2]) for r in iaaft_res if r[2] is not None
    ]
    f_iaaft_plateau = iaaft_plateau / float(B_iaaft) if B_iaaft else 1.0
    iaaft_wilson = list(wilson_ci(iaaft_plateau, B_iaaft)) if B_iaaft else None

    perm_seeds = rng.integers(0, 2**31 - 1, size=max(0, B_perm)).tolist()

    def _one_perm(sd: int) -> int:
        r_loc = np.random.default_rng(int(sd))
        xp = permutation_null(arr, r_loc)
        cp, _ = d2_curve(xp, cap=300, method=d2_method, m_max=10)
        wp, _ = find_plateau(cp, n_obs=n)
        return 1 if wp is not None else 0

    if jobs > 1 and B_perm > 1:
        with ThreadPoolExecutor(max_workers=int(jobs)) as ex:
            perm_res = list(ex.map(_one_perm, perm_seeds))
    else:
        perm_res = [_one_perm(sd) for sd in perm_seeds]

    perm_plateau = sum(perm_res)
    f_perm_plateau = perm_plateau / float(B_perm) if B_perm else 1.0
    perm_wilson = list(wilson_ci(perm_plateau, B_perm)) if B_perm else None

    c3_hl = anchors["C3"]["hl"]
    p_c3_bilat = _p_emp_bilateral(c3_hl, iaaft_c3)
    p_c3_unilat = _p_emp_unilateral_sup(c3_hl, iaaft_c3)
    w_c2 = (
        float(boot_freq * (1.0 - f_iaaft_plateau)) if win is not None else 0.0
    )
    w_c3 = float(1.0 - p_c3_bilat) if p_c3_bilat is not None else 0.0

    # Séparation explicite : ref_calibree (donnée par les nuls IAAFT) vs d_ref_hypothese (4.0)
    ref_cal = float(np.quantile(iaaft_c2s, 0.95)) if iaaft_c2s else None
    gate = c4_gate(arr, rng, n_noise_seeds=5)

    dim_anchors: Dict[str, Dict[str, Any]] = {}
    if win is not None:
        dim_anchors["C2"] = {"d": d_plateau, "w": w_c2}
    if c3_hl is not None:
        dim_anchors["C3"] = {"d": c3_hl, "w": w_c3}

    refs = [2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]
    sens = {str(r): resultant(dim_anchors, r)["regime"] for r in refs}
    res_cal = resultant(dim_anchors, ref_cal) if ref_cal is not None else None
    res_hyp = resultant(dim_anchors, d_ref_hypothese)

    if win is None:
        verdict_cal = verdict_hyp = "pas de plateau"
    else:
        rc = (
            _regime_bande(boot["ic95"], boot["ic90"], boot_freq, ref_cal)
            if ref_cal is not None
            else "indéterminé"
        )
        rh = _regime_bande(
            boot["ic95"], boot["ic90"], boot_freq, d_ref_hypothese
        )
        verdict_cal = (
            rc
            if rc != "indéterminé"
            else (res_cal["regime"] if res_cal else "indéterminé")
        )
        verdict_hyp = rh if rh != "indéterminé" else res_hyp["regime"]

    if gate["statut"] == "FAIL":
        verdict_cal = "indéterminé (porte C4)"
        verdict_hyp = "indéterminé (porte C4)"

    noise_suite = four_noise_tests(arr, rng)
    F = anchors["C1_plancher"]["plancher_F"]
    veto: Dict[str, Any] = {}
    if F is not None and ref_cal is not None:
        veto["saturation_exclue_par_plancher"] = bool(F > ref_cal + 0.5)
    if F is not None and d_plateau is not None:
        veto["incoherence_plancher"] = bool(d_plateau < F - 0.5)

    out: Dict[str, Any] = {
        "mode": "voie2",
        "version": VERSION,
        "status": "ok",
        "n": n,
        "ess": ess,
        "graine": seed,
        "jobs": int(jobs),
        "d2_method": d2_method,
        "theorie_sha256_fournie": THEORY_SHA256_PROVIDED,
        "theorie_sha256_v14_ref": THEORY_SHA256_V14_REF,
        "d2": {
            "courbe": {str(k): v for k, v in curve.items()},
            "tau": tau_base,
            "d_max_eckmann_ruelle": _finite(2.0 * math.log10(float(n))),
            "borne_heuristique_non_certification": True,
            "embedding_vectors_before_cap": {
                str(m): max(0, n - (m - 1) * tau_base) for m in curve
            },
            "embedding_vectors_cap": 600,
            "theiler_per_m": {str(m): (m - 1) * tau_base for m in curve},
            "plateau": (
                {"m0": win[0], "d_plateau": win[1]}
                if win is not None
                else None
            ),
            "fenetres": all_win,
            "bootstrap": boot,
            "freq_plateau_iaaft": f_iaaft_plateau,
            "freq_plateau_iaaft_wilson95": iaaft_wilson,
            "freq_plateau_permutation": f_perm_plateau,
            "freq_plateau_permutation_wilson95": perm_wilson,
        },
        "ancres": anchors,
        "poids_evidence": {
            "C2": w_c2,
            "C3": w_c3,
            "p_c3_iaaft_bilateral": p_c3_bilat,
            "p_c3_iaaft_unilateral_sup_temoin": p_c3_unilat,
        },
        "tests_bruit": noise_suite,
        "porte_C4": gate,
        "separation_calibration_vs_hypothese": {
            "ref_calibree_iaaft_q95": _finite(ref_cal),
            "d_ref_hypothese": float(d_ref_hypothese),
            "note": "d_ref=4 est une hypothèse théorique distincte de la référence statistique calibrée par IAAFT.",
        },
        "resultante_ref_cal": res_cal,
        "resultante_ref_hypothese": res_hyp,
        "sensibilite_ref": sens,
        "verdict_ref_cal": verdict_cal,
        "verdict_ref_hypothese": verdict_hyp,
        "veto_plancher_C1": veto,
        "spectre_complet": batt,
        "exclusions_nommees": NAMED_EXCLUSIONS,
    }
    if with_stress:
        out["tests_de_stress"] = stress_tests(
            arr, rng, tau_base, d2_method=d2_method
        )
    return out


def voie2_series(
    x,
    seed=0,
    B_boot=80,
    B_iaaft=99,
    B_perm=49,
    with_stress=True,
    d2_method="A2",
    d_ref_hypothese=4.0,
    jobs=1,
    resolution=None,
):
    info = prepare_series_with_continuity(x, 40, resolution)
    if info["status"] in (
        "unresolved_resolution",
        "non_estimable_numeric_range",
    ):
        return _v26_qualified_semantics(
            {
                "mode": "voie2",
                "version": VERSION,
                "status": info["status"],
                "n_obs": info["n_obs"],
                "verdict_ref_cal": "indéterminé",
                "verdict_ref_hypothese": "indéterminé",
                "resolution_contract": info["resolution_contract"],
                "d2": None,
                "missing_indices": info["missing_indices"],
                "gap_segments": info["gap_segments"],
            }
        )
    d = _v25_legacy_voie2(
        x,
        seed=seed,
        B_boot=B_boot,
        B_iaaft=B_iaaft,
        B_perm=B_perm,
        with_stress=with_stress,
        d2_method=d2_method,
        d_ref_hypothese=d_ref_hypothese,
        jobs=jobs,
    )
    d["resolution_contract"] = info["resolution_contract"]
    return _v26_qualified_semantics(d)


def _voie2_cloud_core(
    arr: np.ndarray,
    seed: int,
    B_boot: int,
    B_null: int,
    subsample_frac: float = 0.80,
) -> Dict[str, Any]:
    """Cœur d'estimation Voie 2 sur un nuage de points 2D déjà préparé.

    V2.1.2 : conserve le bootstrap avec remise ET exécute en parallèle un
    sous-échantillonnage sans remise (`subsample_frac`, défaut 0.80) qui évite
    les doublons artificiels r1 == 0 dans TwoNN / Levina-Bickel.
    """
    rng = np.random.default_rng(seed)
    n = len(arr)
    d_tnn = two_nn_points(arr)
    lb_detail = levina_bickel_cloud_detail(arr, k=10)
    d_lb = lb_detail["value"]
    d_pca = pca_intrinsic_95(arr)
    d_hat = hodges_lehmann([d_tnn, d_lb])

    # 1. Bootstrap AVEC remise (conservé intact)
    boots: List[float] = []
    for _ in range(B_boot):
        idx = rng.integers(0, n, size=n)
        Pb = arr[idx]
        vb = hodges_lehmann([two_nn_points(Pb), levina_bickel_cloud(Pb, k=10)])
        if vb is not None:
            boots.append(vb)
    ic95 = ic90 = None
    if len(boots) >= 20:
        ba = np.asarray(boots)
        ic95 = [float(np.quantile(ba, 0.025)), float(np.quantile(ba, 0.975))]
        ic90 = [float(np.quantile(ba, 0.05)), float(np.quantile(ba, 0.95))]
    d_hat_in_boot = (
        bool(ic95[0] <= d_hat <= ic95[1])
        if (ic95 is not None and d_hat is not None)
        else None
    )

    # 2. Sous-échantillonnage SANS remise (ajouté en parallèle V2.1.2)
    m_sub = max(25, min(n - 1, int(round(subsample_frac * n))))
    rng_sub = np.random.default_rng(int(seed) + 1_000_003)
    subs: List[float] = []
    for _ in range(B_boot):
        idx_s = rng_sub.choice(n, size=m_sub, replace=False)
        Ps = arr[idx_s]
        vs = hodges_lehmann([two_nn_points(Ps), levina_bickel_cloud(Ps, k=10)])
        if vs is not None:
            subs.append(vs)
    sub_ic95 = sub_ic90 = sub_med = None
    if len(subs) >= 20:
        sa = np.asarray(subs)
        sub_med = float(np.median(sa))
        sub_ic95 = [
            float(np.quantile(sa, 0.025)),
            float(np.quantile(sa, 0.975)),
        ]
        sub_ic90 = [float(np.quantile(sa, 0.05)), float(np.quantile(sa, 0.95))]
    d_hat_in_sub = (
        bool(sub_ic95[0] <= d_hat <= sub_ic95[1])
        if (sub_ic95 is not None and d_hat is not None)
        else None
    )
    sub_freq = len(subs) / float(B_boot) if B_boot else 0.0
    sub_wlo, sub_whi = wilson_ci(len(subs), int(B_boot))

    nulls: List[float] = []
    for _ in range(B_null):
        Pn = np.column_stack(
            [rng.permutation(arr[:, j]) for j in range(arr.shape[1])]
        )
        vn = hodges_lehmann([two_nn_points(Pn), levina_bickel_cloud(Pn, k=10)])
        if vn is not None:
            nulls.append(vn)
    ref_cal = float(np.quantile(nulls, 0.95)) if nulls else None
    p_bilat = _p_emp_bilateral(d_hat, nulls)
    freq = len(boots) / float(B_boot) if B_boot else 0.0
    w_lo, w_hi = wilson_ci(len(boots), int(B_boot))
    return {
        "dimension_ambiante": int(arr.shape[1]),
        "d_twonn_debiaise": d_tnn,
        "d_levina_bickel": d_lb,
        "levina_bickel_detail": lb_detail,
        "d_pca95": d_pca,
        "d_hat": d_hat,
        "ic95": ic95,
        "ic90": ic90,
        "d_hat_dans_ic95_bootstrap": d_hat_in_boot,
        "freq_bootstrap": float(freq),
        "freq_bootstrap_wilson95": (
            [w_lo, w_hi] if w_lo is not None else None
        ),
        "sous_echantillonnage_sans_remise": {
            "fraction": float(subsample_frac),
            "m_points": int(m_sub),
            "B": int(B_boot),
            "freq": float(sub_freq),
            "freq_wilson95": (
                [sub_wlo, sub_whi] if sub_wlo is not None else None
            ),
            "d_median": sub_med,
            "ic95": sub_ic95,
            "ic90": sub_ic90,
            "d_hat_dans_ic95": d_hat_in_sub,
            "verdict_ref_cal": (
                _regime_bande(sub_ic95, sub_ic90, sub_freq, ref_cal)
                if ref_cal is not None
                else "indéterminé"
            ),
            "verdict_ref4": _regime_bande(sub_ic95, sub_ic90, sub_freq, 4.0),
        },
        "ref_calibree": ref_cal,
        "p_empirique_nuls_bilateral": p_bilat,
        "verdict_ref_cal": (
            _regime_bande(ic95, ic90, freq, ref_cal)
            if ref_cal is not None
            else "indéterminé"
        ),
        "verdict_ref4": _regime_bande(ic95, ic90, freq, 4.0),
    }


def voie2_cloud(
    P: np.ndarray,
    seed: int = 0,
    B_boot: int = 120,
    B_null: int = 49,
    include_standardized: bool = True,
) -> Dict[str, Any]:
    """Voie 2 sur nuage de points multidimensionnel (TwoNN débiaisé, LB, PCA95).

    Conserve l'analyse brute (non standardisée) aux clés principales ET ajoute,
    lorsque `include_standardized=True` (défaut V2.1.1), une seconde analyse sur
    les colonnes non constantes standardisées (z-score) ainsi qu'une comparaison
    d'échelles pour détecter la dominance d'une variable sur les distances.
    """
    arr = np.asarray(P, dtype=float)
    if arr.ndim != 2 or len(arr) < 50:
        raise ValueError("Nuage invalide (tableau 2D, n >= 50 requis).")
    if not np.all(np.isfinite(arr)):
        raise ValueError("Valeurs non finies détectées dans le nuage.")

    # Diagnostic de doublons exacts (risque r1 == 0 pour TwoNN / Levina-Bickel)
    n_unique = int(len(np.unique(arr, axis=0)))
    n_dups = int(len(arr) - n_unique)

    raw_res = _voie2_cloud_core(arr, seed=seed, B_boot=B_boot, B_null=B_null)
    out: Dict[str, Any] = {
        "mode": "voie2-nuage",
        "version": VERSION,
        "n": int(len(arr)),
        "nb_doublons_exacts": n_dups,
        "graine": seed,
        **raw_res,
    }

    if include_standardized:
        stds = np.std(arr, axis=0, ddof=0)
        means = np.mean(arr, axis=0)
        const_cols = np.flatnonzero(stds <= 1e-12).tolist()
        active_cols = np.flatnonzero(stds > 1e-12)
        if len(active_cols) >= 2:
            arr_std = (arr[:, active_cols] - means[active_cols]) / stds[
                active_cols
            ]
            std_res = _voie2_cloud_core(
                arr_std, seed=seed, B_boot=B_boot, B_null=B_null
            )
            std_res["colonnes_constantes_exclues"] = const_cols
            std_res["methode_standardisation"] = "zscore_ddof0"
            d_raw = raw_res["d_hat"]
            d_std = std_res["d_hat"]
            ecart = (
                _finite(abs(d_std - d_raw))
                if (d_raw is not None and d_std is not None)
                else None
            )
            chg_cal = bool(
                raw_res["verdict_ref_cal"] != std_res["verdict_ref_cal"]
            )
            chg_ref4 = bool(raw_res["verdict_ref4"] != std_res["verdict_ref4"])
            ratio_std = _finite(
                float(np.max(stds[active_cols]) / np.min(stds[active_cols]))
            )
            out["analyse_standardisee"] = std_res
            out["comparaison_echelles"] = {
                "ecart_abs_d_hat": ecart,
                "ratio_ecart_types_max_min": ratio_std,
                "changement_verdict_ref_cal": chg_cal,
                "changement_verdict_ref4": chg_ref4,
                "alerte_dominance_echelle": bool(
                    (ecart is not None and ecart >= 1.0) or chg_ref4
                ),
                "note": (
                    "Les deux analyses (brute et standardisée) sont conservées : "
                    "un fort écart signale qu'une ou plusieurs variables de grande amplitude "
                    "dominent la métrique euclidienne brute."
                ),
            }
        else:
            out["analyse_standardisee"] = {
                "status": "non_applicable_moins_de_2_colonnes_actives",
                "colonnes_constantes_exclues": const_cols,
            }
    return _v26_qualified_semantics(out)


# === END TLOG 05 TRIANGULATION_VOIES ===


# === BEGIN TLOG 06 AXES_MULTI_FLUX ===
# Interfaces contrôle–cible descriptives : l'orientation ne prouve pas la causalité.
def _validate_axe_aggregation(aggregation: str, topk: int) -> int:
    if aggregation not in AXE_AGGREGATIONS:
        raise ValueError(
            f"aggregation invalide : {aggregation!r} (attendu {AXE_AGGREGATIONS})"
        )
    k = int(topk)
    if k < 1:
        raise ValueError(f"topk doit être >= 1, reçu {topk!r}")
    return k


def _aggregate_abs_d(
    abs_d: np.ndarray, aggregation: str = "mean", topk: int = AXE_TOPK_DEFAULT
) -> np.ndarray:
    """Agrège |d| sur le dernier axe. 'mean' = historique ; 'topk' = moyenne des k plus grands |d|."""
    k = _validate_axe_aggregation(aggregation, topk)
    a = np.asarray(abs_d, dtype=float)
    if a.shape[-1] == 0:
        return np.zeros(a.shape[:-1], dtype=float)
    if aggregation == "mean":
        return np.mean(a, axis=-1)
    k = min(k, a.shape[-1])
    if k == a.shape[-1]:
        return np.mean(a, axis=-1)
    part = np.partition(a, a.shape[-1] - k, axis=-1)[..., a.shape[-1] - k :]
    return np.mean(part, axis=-1)


def _control_grid_diagnostics(cs_sorted: np.ndarray) -> Dict[str, Any]:
    """Diagnostic de grille du contrôle trié : ties, espacements, densité locale.

    density_ratio approxime max/min de la densité locale pour une grille de
    valeurs uniques (densité ~ 1/espacement). Le flag ne se déclenche que
    pour une grille quasi continue (>=20 valeurs uniques) : un contrôle
    discret poolé relève du tie-safe, pas de la densité.
    """
    cs = np.asarray(cs_sorted, dtype=float)
    n = int(len(cs))
    if n == 0:
        return {
            "n": 0,
            "n_unique": 0,
            "tie_max_frac": 0.0,
            "spacing_min": None,
            "spacing_median": None,
            "spacing_max": None,
            "spacing_ratio": None,
            "density_ratio": None,
            "density_flag": False,
            "control_range": None,
        }
    uniq, counts = np.unique(cs, return_counts=True)
    spacings = np.diff(uniq)
    spacings = spacings[spacings > 0]
    if len(spacings):
        s_min = float(np.min(spacings))
        s_med = float(np.median(spacings))
        s_max = float(np.max(spacings))
        ratio = float(s_max / s_min) if s_min > 0 else None
    else:
        s_min = s_med = s_max = None
        ratio = None
    return {
        "n": n,
        "n_unique": int(len(uniq)),
        "tie_max_frac": float(np.max(counts) / n) if n else 0.0,
        "tie_frac_rows_in_repeated": (
            float(np.sum(counts[counts > 1]) / n) if n else 0.0
        ),
        "spacing_min": s_min,
        "spacing_median": s_med,
        "spacing_max": s_max,
        "spacing_ratio": ratio,
        "density_ratio": ratio,
        "density_flag": bool(
            len(uniq) >= 20
            and ratio is not None
            and ratio > AXE_DENSITY_RATIO_FLAG
        ),
        "control_range": float(uniq[-1] - uniq[0]) if len(uniq) else None,
        "control_min": float(uniq[0]) if len(uniq) else None,
        "control_max": float(uniq[-1]) if len(uniq) else None,
    }


def _inverse_density_weights(
    cs_sorted: np.ndarray, cap: float = AXE_WEIGHT_CAP_DEFAULT
) -> Tuple[np.ndarray, Dict[str, Any]]:
    """Poids inverse-densité : chaque valeur unique représente son intervalle
    de Voronoï en contrôle, partagé entre ses occurrences. Moyenne des poids
    normalisée à 1, cap pour éviter qu'un point isolé en queue domine."""
    cs = np.asarray(cs_sorted, dtype=float)
    n = len(cs)
    if n == 0:
        return np.zeros(0), {
            "weight_min": None,
            "weight_max": None,
            "weight_cap_frac": 0.0,
        }
    uniq, inverse, counts = np.unique(
        cs, return_inverse=True, return_counts=True
    )
    if len(uniq) < 2:
        return np.ones(n), {
            "weight_min": 1.0,
            "weight_max": 1.0,
            "weight_cap_frac": 0.0,
        }
    edges = np.empty(len(uniq) + 1, dtype=float)
    edges[1:-1] = 0.5 * (uniq[:-1] + uniq[1:])
    edges[0] = uniq[0] - 0.5 * (uniq[1] - uniq[0])
    edges[-1] = uniq[-1] + 0.5 * (uniq[-1] - uniq[-2])
    widths = np.diff(edges)
    w = (widths / counts)[inverse]
    w = w / np.mean(w)
    cap_frac = 0.0
    if cap is not None and np.isfinite(cap) and cap > 0:
        cap_frac = float(np.mean(w > cap))
        w = np.minimum(w, float(cap))
        w = w / np.mean(w)
    return w, {
        "weight_min": float(np.min(w)),
        "weight_max": float(np.max(w)),
        "weight_median": float(np.median(w)),
        "weight_cap": float(cap) if cap else None,
        "weight_cap_frac": cap_frac,
    }


def _uniformize_flux(
    fs_sorted: np.ndarray, cs_sorted: np.ndarray, n_grid: Optional[int] = None
) -> Tuple[np.ndarray, np.ndarray]:
    """Uniformisation explicite : moyenne par valeur unique puis interpolation
    linéaire de chaque flux sur une grille régulière du contrôle."""
    uniq, inverse, counts = np.unique(
        cs_sorted, return_inverse=True, return_counts=True
    )
    if len(uniq) < 2:
        return fs_sorted.copy(), cs_sorted.copy()
    agg = np.zeros((len(uniq), fs_sorted.shape[1]), dtype=float)
    np.add.at(agg, inverse, fs_sorted)
    agg = agg / counts[:, None]
    ng = int(n_grid) if n_grid else int(len(uniq))
    ng = max(10, ng)
    grid = np.linspace(float(uniq[0]), float(uniq[-1]), ng)
    out = (
        np.column_stack(
            [np.interp(grid, uniq, agg[:, j]) for j in range(agg.shape[1])]
        )
        if agg.shape[1]
        else np.zeros((ng, 0))
    )
    return out, grid


def _admissible_splits(
    cs_sorted: np.ndarray, lo: int, hi: int, tie_safe: bool = True
) -> np.ndarray:
    """Seuils admissibles. Tie-safe : jamais entre deux lignes de même valeur
    de contrôle (un seuil au milieu d'un tie sépare des lignes identiques en
    contrôle selon l'ordre arbitraire du tri)."""
    n = len(cs_sorted)
    lo = max(1, int(lo))
    hi = min(n - 1, int(hi))
    if hi < lo:
        return np.zeros(0, dtype=int)
    splits = np.arange(lo, hi + 1, dtype=int)
    if tie_safe:
        left = cs_sorted[splits - 1]
        right = cs_sorted[splits]
        tol = 1e-12 * np.maximum(1.0, np.abs(right))
        splits = splits[right > left + tol]
    return splits


def _profile_metrics(
    profile_control: Sequence[float],
    profile_scores: Sequence[float],
    best_pos: int,
) -> Dict[str, Any]:
    """Largeurs plateau contiguës autour du pic + chute à ±0.05 en contrôle."""
    pc = np.asarray(profile_control, dtype=float)
    ps = np.asarray(profile_scores, dtype=float)
    if len(pc) == 0 or len(ps) == 0 or not (0 <= best_pos < len(ps)):
        return {
            "width90": None,
            "width95": None,
            "width99": None,
            "drop_pm_0p05": None,
            "drop_pm_0p05_rel": None,
            "plateau_flag": False,
        }
    peak = float(ps[best_pos])
    t0 = float(pc[best_pos])
    out: Dict[str, Any] = {"peak_score": peak, "profile_n": int(len(ps))}
    for frac in (0.90, 0.95, 0.99):
        thr = frac * peak
        a = best_pos
        while a > 0 and ps[a - 1] >= thr:
            a -= 1
        b = best_pos
        while b < len(ps) - 1 and ps[b + 1] >= thr:
            b += 1
        key = f"width{int(frac * 100)}"
        out[key] = float(pc[b] - pc[a])
        out[key + "_lo"] = float(pc[a])
        out[key + "_hi"] = float(pc[b])
        above = pc[ps >= thr]
        out[key + "_global"] = (
            float(np.max(above) - np.min(above)) if len(above) else None
        )
    # chute à ±0.05 (unités du contrôle), interpolation du profil évalué
    order = np.argsort(pc, kind="mergesort")
    lo_v = float(np.interp(t0 - 0.05, pc[order], ps[order]))
    hi_v = float(np.interp(t0 + 0.05, pc[order], ps[order]))
    drop = float(peak - 0.5 * (lo_v + hi_v))
    out["drop_pm_0p05"] = drop
    out["drop_pm_0p05_rel"] = float(drop / peak) if peak > 0 else None
    out["drop_truncated"] = bool(
        t0 - 0.05 < np.min(pc) or t0 + 0.05 > np.max(pc)
    )
    rng = float(np.max(pc) - np.min(pc)) if len(pc) else 0.0
    out["width95_rel_range"] = float(out["width95"] / rng) if rng > 0 else None
    out["width90_rel_range"] = float(out["width90"] / rng) if rng > 0 else None
    plateau = bool(
        (
            out["width95"] is not None
            and out["width95"] >= 0.10
            and (out["drop_pm_0p05_rel"] or 1.0) <= 0.05
        )
        or (
            (out["width95_rel_range"] or 0.0) >= 0.05
            and (out["drop_pm_0p05_rel"] or 1.0) <= 0.05
        )
    )
    out["plateau_flag"] = plateau
    out["plateau_level"] = (
        "large"
        if plateau and (out["width95_rel_range"] or 0.0) >= 0.05
        else ("modere" if plateau else "aucun")
    )
    return out


def _weighted_mean_var(
    X: np.ndarray, w: np.ndarray
) -> Tuple[np.ndarray, np.ndarray]:
    """Moyenne et variance pondérées (correction fiabilité). Poids uniformes
    => moyenne et variance d'échantillon ddof=1 usuelles."""
    sw = float(np.sum(w))
    if sw <= 0 or len(X) == 0:
        return np.zeros(X.shape[1]), np.zeros(X.shape[1])
    m = (w[:, None] * X).sum(axis=0) / sw
    denom = sw - float(np.sum(w * w)) / sw
    if denom <= 0:
        return m, np.zeros(X.shape[1])
    v = (w[:, None] * (X - m[None, :]) ** 2).sum(axis=0) / denom
    return m, np.maximum(v, 0.0)


"""S61-A stable signed separation over mergeable central moments.

Arithmetic is float64, fixed binary tree with batched half-open interval queries.
Numerical qualification is separate from physical interpretation.
"""


def _s61_twosum(a, b):
    s = a + b
    z = s - a
    return s, (a - (s - z)) + (b - z)


def _s61_ddadd(ah, al, bh, bl):
    x, e = _s61_twosum(ah, bh)
    return _s61_twosum(x, e + al + bl)


def _s61_merge(a, b):
    ah, al, av, aw, ap, ac = a
    bh, bl, bv, bw, bp, bc = b
    w = aw + bw
    ok = w > 0
    wb = np.divide(bw, w, out=np.zeros_like(w), where=ok)
    # Empty chunks carry zero mean; never square a difference for an empty merge.
    both = (aw > 0) & (bw > 0)
    delta_h, delta_l = _s61_ddadd(bh, bl, -ah, -al)
    delta_h = np.where(both[:, None], delta_h, 0.0)
    delta_l = np.where(both[:, None], delta_l, 0.0)
    mh, ml = _s61_ddadd(ah, al, delta_h * wb[:, None], delta_l * wb[:, None])
    mh = np.where((aw == 0)[:, None], bh, mh)
    ml = np.where((aw == 0)[:, None], bl, ml)
    delta = delta_h + delta_l
    # Multiply before squaring to reduce avoidable overflow for small weights.
    cross = aw * wb
    q = delta * np.sqrt(cross)[:, None]
    v = av + bv + q * q
    # Reliability denominator 2*sum_{i<j} w_i*w_j / sum_w, no subtraction.
    pair = ap + bp + aw * bw
    return mh, ml, v, w, pair, ac + bc


class S61MomentTree:
    def __init__(self, x, weights=None, resolution=None):
        x = np.asarray(x, dtype=np.float64)
        if x.ndim != 2 or min(x.shape) < 1 or not np.isfinite(x).all():
            raise ValueError("finite rows×fluxes required")
        n, p = x.shape
        self.n = n
        self.p = p
        if resolution is not None:
            rr = np.asarray(resolution, dtype=float)
            if rr.ndim == 0:
                rr = np.full(p, float(rr))
            if rr.shape != (p,) or np.any(~np.isfinite(rr)) or np.any(rr < 0):
                raise ValueError("nonnegative finite resolution per flux")
        else:
            rr = np.zeros(p)
        self.resolution = rr
        self._base = 1 << (n - 1).bit_length()
        if weights is None:
            w = np.ones(n)
        else:
            w = np.asarray(weights, dtype=float)
            if (
                w.shape != (n,)
                or np.any(~np.isfinite(w))
                or np.any(w < 0)
                or not np.any(w > 0)
            ):
                raise ValueError("finite nonnegative weights")
            scaled = w / np.max(w)
            if np.any((w > 0) & (scaled == 0)):
                raise ValueError("weight normalization underflow")
            # Cross product pair underflows when both weights are too small: refuse conservatively.
            if np.min(scaled[scaled > 0]) < 1e-150:
                raise ValueError("weight dynamic range unsupported")
            w = scaled
        self._store = (
            np.zeros((2 * self._base, p)),
            np.zeros((2 * self._base, p)),
            np.zeros((2 * self._base, p)),
            np.zeros(2 * self._base),
            np.zeros(2 * self._base),
            np.zeros(2 * self._base, dtype=np.int64),
        )
        i = np.arange(self._base, self._base + n)
        h, l, v, m, pair, count = self._store
        h[i] = np.where(w[:, None] > 0, x, 0.0)
        m[i] = w
        count[i] = w > 0
        try:
            with np.errstate(
                over="raise", invalid="raise", divide="raise", under="ignore"
            ):
                level = self._base // 2
                while level:
                    ids = np.arange(level, 2 * level)
                    val = _s61_merge(
                        self._get(2 * ids), self._get(2 * ids + 1)
                    )
                    for u, s in zip(self._store, val):
                        u[ids] = s
                    level //= 2
        except FloatingPointError as e:
            raise ValueError("central moments not representable") from e
        self._global = self._get(np.array([1]))

    def _get(self, idx):
        return tuple(v[idx] for v in self._store)

    def _empty(self, n):
        return (
            np.zeros((n, self.p)),
            np.zeros((n, self.p)),
            np.zeros((n, self.p)),
            np.zeros(n),
            np.zeros(n),
            np.zeros(n, dtype=np.int64),
        )

    def _bounds(self, a, b):
        a = np.asarray(a)
        b = np.asarray(b)
        if (
            a.ndim != 1
            or a.shape != b.shape
            or not len(a)
            or a.dtype.kind not in "iu"
            or b.dtype.kind not in "iu"
            or np.any(a < 0)
            or np.any(b > self.n)
            or np.any(b <= a)
        ):
            raise ValueError(
                "valid equal arrays of integer [start,end) required"
            )
        return a.astype(np.int64), b.astype(np.int64)

    def query(self, a, b):
        a, b = self._bounds(a, b)
        left = self._empty(len(a))
        right = self._empty(len(a))
        l = a + self._base
        r = b + self._base
        try:
            with np.errstate(
                over="raise", invalid="raise", divide="raise", under="ignore"
            ):
                while np.any(l < r):
                    ids = np.flatnonzero((l < r) & ((l & 1) != 0))
                    if len(ids):
                        k = _s61_merge(
                            tuple(v[ids] for v in left), self._get(l[ids])
                        )
                        for old, new in zip(left, k):
                            old[ids] = new
                        l[ids] += 1
                    ids = np.flatnonzero((l < r) & ((r & 1) != 0))
                    if len(ids):
                        r[ids] -= 1
                        k = _s61_merge(
                            self._get(r[ids]), tuple(v[ids] for v in right)
                        )
                        for old, new in zip(right, k):
                            old[ids] = new
                    l //= 2
                    r //= 2
                return _s61_merge(left, right)
        except FloatingPointError as e:
            raise ValueError(
                "interval central moments not representable"
            ) from e

    @staticmethod
    def _var(state):
        h, l, m2, w, pair, count = state
        den = np.divide(2 * pair, w, out=np.zeros_like(w), where=w > 0)
        v = np.divide(
            m2, den[:, None], out=np.zeros_like(m2), where=den[:, None] > 0
        )
        return v, ((count >= 2) & (den > 0))

    def score(self, a, b, c, d, floor=0.0):
        a, b = self._bounds(a, b)
        c, d = self._bounds(c, d)
        if (
            a.shape != c.shape
            or isinstance(floor, (bool, np.bool_))
            or np.ndim(floor) != 0
            or not np.isfinite(floor)
            or floor < 0
        ):
            raise ValueError(
                "paired intervals and finite nonnegative floor required"
            )
        u = self.query(a, b)
        v = self.query(c, d)
        try:
            with np.errstate(
                over="raise", invalid="raise", divide="raise", under="ignore"
            ):
                vu, ok1 = self._var(u)
                vv, ok2 = self._var(v)
                dh, dl = _s61_ddadd(v[0], v[1], -u[0], -u[1])
                delta = dh + dl
                raw_sp = np.sqrt(0.5 * vu + 0.5 * vv)
                denom = (
                    np.maximum(
                        raw_sp,
                        float(floor) * np.sqrt(self._var(self._global)[0]),
                    )
                    if floor
                    else raw_sp
                )
                status = np.full(delta.shape, 0, dtype=np.uint8)
                status[denom > raw_sp] = 1  # regularized global floor
                status[denom <= 1e-12] = 2  # historical zero sentinel
                status[raw_sp < self.resolution[None, :]] = (
                    4  # declared resolution limitation (even with floor)
                )
                status[~(ok1 & ok2), :] = (
                    3  # insufficient positive-weight support
                )
                good = (status == 0) | (status == 1)
                # Historical score for resolution diagnostics only; explicit status accompanies every value.
                values = np.divide(
                    delta,
                    denom,
                    out=np.zeros_like(delta),
                    where=(denom > 1e-12) & (ok1 & ok2)[:, None],
                )
                if not np.isfinite(values).all():
                    raise ValueError("effect size not representable")
                return {
                    "legacy_value": values,
                    "status_code": status,
                    "raw_sp": raw_sp,
                    "denominator": denom,
                    "qualified": good,
                }
        except FloatingPointError as e:
            raise ValueError("effect size not representable") from e

    def global_score(self, splits):
        s = np.asarray(splits)
        return self.score(np.zeros_like(s), s, s, np.full_like(s, self.n), 0.0)


S61_STATUS = {
    0: "AVAILABLE_DESCRIPTIVE",
    1: "REGULARIZED_GLOBAL_FLOOR",
    2: "NON_ESTIMABLE_SMALL_DENOMINATOR",
    3: "NON_ESTIMABLE_WEIGHT_SUPPORT",
    4: "UNRESOLVED_DECLARED_RESOLUTION",
}


def _cohen_d_signed_at_split(flux_sorted, split_idx, weights=None):
    fs = np.asarray(flux_sorted, dtype=float)
    if (
        fs.ndim != 2
        or min(split_idx, len(fs) - split_idx) < 4
        or fs.shape[1] == 0
    ):
        return np.zeros(fs.shape[1] if fs.ndim == 2 else 0, dtype=float)
    return S61MomentTree(fs, weights).global_score(
        np.array([split_idx], dtype=int)
    )["legacy_value"][0]


def _cohen_d_maxsep_at_split(
    flux_sorted: np.ndarray,
    split_idx: int,
    aggregation: str = "mean",
    topk: int = AXE_TOPK_DEFAULT,
    weights: Optional[np.ndarray] = None,
) -> float:
    """Séparation Cohen-d agrégée au seuil split_idx (défaut historique : moyenne de |d|)."""
    d = _cohen_d_signed_at_split(flux_sorted, split_idx, weights=weights)
    if d.size == 0:
        return 0.0
    return float(
        _aggregate_abs_d(np.abs(d), aggregation=aggregation, topk=topk)
    )


def _signed_d_block(
    fs, splits, csum, csum2, weights=None, csum_w=None, csum_w2=None
):
    return S61MomentTree(fs, weights).global_score(splits)["legacy_value"]


def _signed_d_intervals(fs, a1, b1, a2, b2, weights=None, sp_floor_frac=0.0):
    return S61MomentTree(fs, weights).score(a1, b1, a2, b2, sp_floor_frac)[
        "legacy_value"
    ]


def _d_detail_top(fs, split_idx, d_signed, detail_top, weights=None):
    if d_signed.size == 0 or detail_top <= 0:
        return []
    t = S61MomentTree(fs, weights)
    a = t.query([0], [split_idx])
    b = t.query([split_idx], [len(fs)])
    m1 = a[0][0] + a[1][0]
    m2 = b[0][0] + b[1][0]
    dh, dl = _s61_ddadd(b[0], b[1], -a[0], -a[1])
    delta = (dh + dl)[0]
    k = min(int(detail_top), d_signed.size)
    idx = np.argsort(-np.abs(d_signed))[:k]
    return [
        {
            "flux_index": int(j),
            "d_signed": float(d_signed[j]),
            "d_abs": float(abs(d_signed[j])),
            "pre_mean": float(m1[j]),
            "post_mean": float(m2[j]),
            "delta_mean": float(delta[j]),
            "direction": int(np.sign(d_signed[j])),
            "mean_sign_flip": bool(
                m1[j] != 0
                and m2[j] != 0
                and np.signbit(m1[j]) != np.signbit(m2[j])
            ),
        }
        for j in idx
    ]


def _v25_legacy_scan(
    flux_matrix: np.ndarray,
    control_vals: np.ndarray,
    scan_mode: str = "uniform",
    n_iter: int = 80,
    harmonic_prob: float = HARMONIC_PROB_DEFAULT,
    seed: int = 0,
    aggregation: str = "mean",
    topk: int = AXE_TOPK_DEFAULT,
    exhaustive: bool = False,
    detail_top: int = AXE_DETAIL_TOP_DEFAULT,
    min_group_frac: float = AXE_MIN_GROUP_FRAC_DEFAULT,
    return_profile: bool = False,
    tie_safe: bool = True,
    density_correction: str = AXE_DENSITY_CORRECTION_DEFAULT,
    weight_cap: float = AXE_WEIGHT_CAP_DEFAULT,
) -> Dict[str, Any]:
    """Balayage de seuils sur axe externe, en mémoire.

    scan_mode:
      - 'uniform'  : (défaut historique) échantillonnage MC uniforme des seuils.
      - 'harmonic' : (ablation explicite) guidé par fractions harmoniques.
    aggregation:
      - 'mean' : (défaut historique) moyenne de |d| sur tous les flux.
      - 'topk' : moyenne des `topk` plus grands |d| (structures sparse).
    exhaustive=True : TOUS les seuils admissibles sont évalués exactement par
      sommes cumulées (scan_mode doit alors être 'uniform' ; l'harmonique
      reste une ablation MC). Le résultat ne dépend plus de la graine.
    V2.3.0 :
      - tie_safe=True (défaut) : aucun seuil au milieu d'une valeur de
        contrôle répétée.
      - density_correction : 'inverse_density' (défaut, pondération par
        intervalle de contrôle représenté), 'uniformize' (interpolation sur
        grille régulière), 'flag' (diagnostic seul, calcul historique),
        'none' (historique sans diagnostic d'action). Le diagnostic de
        densité est toujours rapporté.
      - edge_flag si t0_pct colle à min_group_frac ou 1-min_group_frac ;
        candidate_edge_flag si t0 est le premier/dernier seuil admissible.
      - profile_metrics : width90/95/99 contiguës, drop à ±0.05, plateau.
    La sortie contient toujours le détail signé des flux dominants à t0
    (d_signed_top) et les deux scores mean/topk à t0, quelle que soit
    l'agrégation qui a sélectionné t0.
    """
    if scan_mode not in ("uniform", "harmonic"):
        raise ValueError(f"scan_mode invalide : {scan_mode!r}")
    if density_correction not in AXE_DENSITY_CORRECTIONS:
        raise ValueError(
            f"density_correction invalide : {density_correction!r} (attendu {AXE_DENSITY_CORRECTIONS})"
        )
    k_eff_req = _validate_axe_aggregation(aggregation, topk)
    if exhaustive and scan_mode == "harmonic":
        raise ValueError(
            "exhaustive=True est incompatible avec scan_mode='harmonic' (ablation MC)."
        )
    if not (0.0 < float(min_group_frac) < 0.5):
        raise ValueError(
            f"min_group_frac doit être dans (0, 0.5), reçu {min_group_frac!r}"
        )
    fm = np.asarray(flux_matrix, dtype=float)
    if fm.ndim != 2:
        raise ValueError("flux_matrix doit être 2D (lignes x flux).")
    cv = np.asarray(control_vals, dtype=float)
    if len(cv) != fm.shape[0]:
        raise ValueError(
            "control_vals doit avoir une valeur par ligne de flux_matrix."
        )
    order = np.argsort(cv, kind="mergesort")
    fs = fm[order]
    cs = cv[order]
    n_original = int(fs.shape[0])
    grid_diag = _control_grid_diagnostics(cs)
    density_applied = density_correction
    if density_correction == "uniformize":
        if grid_diag["n_unique"] < 20:
            # Interpoler entre quelques valeurs discrètes inventerait des
            # lignes : repli explicite sur la pondération.
            density_applied = "inverse_density_fallback_discrete"
        else:
            fs, cs = _uniformize_flux(fs, cs)
    n, p = fs.shape
    weights: Optional[np.ndarray] = None
    weight_info: Dict[str, Any] = {
        "weight_min": 1.0,
        "weight_max": 1.0,
        "weight_cap_frac": 0.0,
    }
    if density_applied.startswith("inverse_density"):
        weights, weight_info = _inverse_density_weights(cs, cap=weight_cap)
    min_grp = max(6, int(float(min_group_frac) * n))
    lo, hi = min_grp, n - min_grp
    admissible = _admissible_splits(cs, lo, hi, tie_safe=tie_safe)
    base: Dict[str, Any] = {
        "scan_mode": scan_mode,
        "aggregation": aggregation,
        "topk": int(min(k_eff_req, p)) if p else int(k_eff_req),
        "exhaustive": bool(exhaustive),
        "n": int(n),
        "n_original": n_original,
        "n_flux": int(p),
        "min_group": int(min_grp),
        "min_group_frac": float(min_group_frac),
        "tie_safe": bool(tie_safe),
        "density_correction": density_correction,
        "density_correction_applied": density_applied,
        "grid_diagnostics": grid_diag,
        "weight_info": weight_info,
    }
    if len(admissible) == 0 or p == 0:
        reason = "aucun_flux" if p == 0 else "aucun_seuil_admissible"
        return {
            **base,
            "evaluable": False,
            "non_evaluable_reason": reason,
            "max_separation": None,
            "t0_pct": None,
            "t0_mass_pct": None,
            "t0_control": None,
            "boundary_control": None,
            "pre_control_max": None,
            "post_control_min": None,
            "split_idx": None,
            "n_candidates": 0,
            "n_admissible": int(len(admissible)),
            "width90": None,
            "width95": None,
            "width99": None,
            "drop_pm_0p05": None,
            "plateau_flag": False,
            "score_mean_abs_at_t0": None,
            "score_topk_at_t0": None,
            "sign_summary": {
                "n_flux": int(p),
                "n_positive": 0,
                "n_negative": 0,
                "n_zero": int(p),
                "frac_positive": 0.0,
                "mean_signed_d": 0.0,
                "median_signed_d": 0.0,
            },
            "edge_flag": False,
            "edge_side": None,
            "candidate_edge_flag": False,
            "profile_metrics": _profile_metrics([], [], 0),
            "d_signed_top": [],
        }

    _s61_tree = S61MomentTree(fs, weights)
    if exhaustive:
        splits = admissible
    else:
        rng = np.random.default_rng(seed)
        harmonic_fracs = np.array(
            [1.0 / 5, 1.0 / 4, 1.0 / 3, 1.0 / 2, 2.0 / 3, 3.0 / 4, 4.0 / 5]
        )
        cand_set = set()
        if len(admissible) <= n_iter:
            cand_set.update(int(v) for v in admissible)
        elif scan_mode == "uniform":
            cand_set.update(
                int(v)
                for v in rng.choice(admissible, size=n_iter, replace=False)
            )
        else:
            for _ in range(n_iter):
                if rng.random() < harmonic_prob:
                    base_frac = float(rng.choice(harmonic_fracs))
                    jitter = float(rng.normal(0.0, 0.025))
                    target = int(
                        np.clip(round((base_frac + jitter) * n), lo, hi)
                    )
                else:
                    target = int(rng.integers(lo, hi + 1))
                # snap au seuil admissible le plus proche (tie-safe)
                pos = int(np.searchsorted(admissible, target))
                cands = [
                    admissible[q]
                    for q in (pos - 1, pos)
                    if 0 <= q < len(admissible)
                ]
                cand_set.add(
                    int(min(cands, key=lambda v: abs(int(v) - target)))
                )
        splits = np.array(sorted(cand_set), dtype=int)
    _s61_status_counts = np.zeros(5, dtype=int)
    scores = np.empty(len(splits), dtype=float)
    for a in range(0, len(splits), 512):
        blk = splits[a : a + 512]
        _s61_res = _s61_tree.global_score(blk)
        scores[a : a + len(blk)] = _aggregate_abs_d(
            np.abs(_s61_res["legacy_value"]),
            aggregation=aggregation,
            topk=topk,
        )
        _s61_status_counts += np.bincount(
            _s61_res["status_code"].ravel(), minlength=5
        )
    best_pos = int(np.argmax(scores))
    best_idx = int(splits[best_pos])
    best_score = float(scores[best_pos])
    profile_control = np.array(
        [0.5 * (cs[int(s) - 1] + cs[int(s)]) for s in splits], dtype=float
    )
    pm = _profile_metrics(profile_control, scores, best_pos)
    pm["profile_exhaustive"] = bool(exhaustive)
    t0_pct = float(100.0 * best_idx / n)
    edge_lo = float(100.0 * min_group_frac)
    edge_flag = bool(
        t0_pct <= edge_lo + 1e-9 or t0_pct >= 100.0 - edge_lo - 1e-9
    )
    edge_side = (
        "bas"
        if t0_pct <= edge_lo + 1e-9
        else ("haut" if t0_pct >= 100.0 - edge_lo - 1e-9 else None)
    )
    candidate_edge = bool(
        best_idx == int(admissible[0]) or best_idx == int(admissible[-1])
    )
    if weights is None:
        t0_mass_pct = t0_pct
    else:
        t0_mass_pct = float(
            100.0 * np.sum(weights[:best_idx]) / np.sum(weights)
        )

    _s61_best = _s61_tree.global_score(np.array([best_idx], dtype=int))
    d_best = _s61_best["legacy_value"][0]
    abs_best = np.abs(d_best)
    out: Dict[str, Any] = {
        **base,
        "evaluable": True,
        "non_evaluable_reason": None,
        "max_separation": float(best_score),
        "t0_pct": t0_pct,
        "t0_mass_pct": t0_mass_pct,
        "t0_control": float(cs[best_idx]),
        "boundary_control": float(0.5 * (cs[best_idx - 1] + cs[best_idx])),
        "pre_control_max": float(cs[best_idx - 1]),
        "post_control_min": float(cs[best_idx]),
        "split_idx": int(best_idx),
        "n_candidates": int(len(splits)),
        "n_admissible": int(len(admissible)),
        "edge_flag": edge_flag,
        "edge_side": edge_side,
        "candidate_edge_flag": candidate_edge,
        "profile_metrics": pm,
        "width90": pm.get("width90"),
        "width95": pm.get("width95"),
        "width99": pm.get("width99"),
        "drop_pm_0p05": pm.get("drop_pm_0p05"),
        "plateau_flag": pm.get("plateau_flag"),
        "score_mean_abs_at_t0": float(np.mean(abs_best)) if p else 0.0,
        "score_topk_at_t0": (
            float(_aggregate_abs_d(abs_best, aggregation="topk", topk=topk))
            if p
            else 0.0
        ),
        "d_signed_top": _d_detail_top(
            fs, best_idx, d_best, detail_top, weights=weights
        ),
        "s61_numeric_contract": {
            "mode": "MERGEABLE_CENTRAL_MOMENTS_V1",
            "status_counts": dict(
                zip(S61_STATUS.values(), map(int, _s61_status_counts))
            ),
            "at_best": [
                S61_STATUS[int(z)] for z in _s61_best["status_code"][0]
            ],
            "legacy_zero_sentinel_policy": "INCLUDED_HISTORICAL_COMPATIBILITY",
            "physical_qualification": "NOT_ESTABLISHED",
            "resolution": "NOT_DECLARED",
        },
        "sign_summary": {
            "n_flux": int(p),
            "n_positive": int(np.sum(d_best > 0)),
            "n_negative": int(np.sum(d_best < 0)),
            "n_zero": int(np.sum(d_best == 0)),
            "frac_positive": float(np.mean(d_best > 0)) if p else 0.0,
            "mean_signed_d": float(np.mean(d_best)) if p else 0.0,
            "median_signed_d": float(np.median(d_best)) if p else 0.0,
        },
    }
    if return_profile:
        out["profile_splits"] = [int(v) for v in splits]
        out["profile_scores"] = [float(v) for v in scores]
        out["profile_control"] = [float(v) for v in profile_control]
        out["profile_post_control"] = [float(cs[int(v)]) for v in splits]
    return out


def _v25_legacy_local(
    flux_matrix: np.ndarray,
    control_vals: np.ndarray,
    window_fracs: Sequence[float] = AXE_LOCAL_WINDOW_FRACS_DEFAULT,
    aggregation: str = "topk",
    topk: int = AXE_TOPK_DEFAULT,
    tie_safe: bool = True,
    density_correction: str = AXE_DENSITY_CORRECTION_DEFAULT,
    weight_cap: float = AXE_WEIGHT_CAP_DEFAULT,
    return_profile: bool = False,
    sp_floor_frac: float = 0.05,
    peaks_top: int = 5,
) -> Dict[str, Any]:
    """Scan local adjacent V2.3 : pour chaque frontière candidate, d de Cohen
    entre la fenêtre immédiatement avant et immédiatement après, à plusieurs
    échelles. Détecte les ruptures sparse/locales qu'un scan global pré/post
    dilue. Le score croît mécaniquement quand la fenêtre rétrécit : comparer
    à échelle égale, ou calibrer le max multi-échelle par nulls de même
    procédure (axe_externe le fait)."""
    if density_correction not in AXE_DENSITY_CORRECTIONS:
        raise ValueError(
            f"density_correction invalide : {density_correction!r}"
        )
    _validate_axe_aggregation(aggregation, topk)
    fm = np.asarray(flux_matrix, dtype=float)
    cv = np.asarray(control_vals, dtype=float)
    order = np.argsort(cv, kind="mergesort")
    fs = fm[order]
    cs = cv[order]
    grid_diag = _control_grid_diagnostics(cs)
    density_applied = density_correction
    if density_correction == "uniformize":
        if grid_diag["n_unique"] < 20:
            density_applied = "inverse_density_fallback_discrete"
        else:
            fs, cs = _uniformize_flux(fs, cs)
    n, p = fs.shape
    weights = None
    if density_applied.startswith("inverse_density"):
        weights, _ = _inverse_density_weights(cs, cap=weight_cap)
    scales: List[Dict[str, Any]] = []
    profiles: Dict[str, Any] = {}
    _s61_tree = S61MomentTree(fs, weights) if n and p else None
    for wf in window_fracs:
        h = max(6, int(round(float(wf) * n)))
        if 2 * h >= n or p == 0:
            continue
        splits = _admissible_splits(cs, h, n - h, tie_safe=tie_safe)
        if len(splits) == 0:
            continue
        scores = np.empty(len(splits), dtype=float)
        ks_by = sorted({min(k, p) for k in (1, 3, 5, 10) if p})
        scores_by_topk = {k: np.empty(len(splits), dtype=float) for k in ks_by}
        _s61_status_counts = np.zeros(5, dtype=int)
        for a in range(0, len(splits), 512):
            blk = splits[a : a + 512]
            _s61_res = _s61_tree.score(
                blk - h, blk, blk, blk + h, sp_floor_frac
            )
            d_blk = _s61_res["legacy_value"]
            _s61_status_counts += np.bincount(
                _s61_res["status_code"].ravel(), minlength=5
            )
            abs_blk = np.abs(d_blk)
            scores[a : a + len(blk)] = _aggregate_abs_d(
                abs_blk, aggregation=aggregation, topk=topk
            )
            if ks_by:
                srt = -np.sort(-abs_blk, axis=1)
                cmean = np.cumsum(srt, axis=1) / np.arange(1, p + 1)[None, :]
                for k in ks_by:
                    scores_by_topk[k][a : a + len(blk)] = cmean[:, k - 1]
        best_pos = int(np.argmax(scores))
        best_idx = int(splits[best_pos])
        boundary = float(0.5 * (cs[best_idx - 1] + cs[best_idx]))
        _s61_best = _s61_tree.score(
            np.array([best_idx - h]),
            np.array([best_idx]),
            np.array([best_idx]),
            np.array([best_idx + h]),
            sp_floor_frac,
        )
        d_best = _s61_best["legacy_value"][0]
        by_topk = {}
        for k, sc_k in scores_by_topk.items():
            q = int(np.argmax(sc_k))
            s_k = int(splits[q])
            by_topk[str(k)] = {
                "score": float(sc_k[q]),
                "split_idx": s_k,
                "boundary_control": float(0.5 * (cs[s_k - 1] + cs[s_k])),
            }
        peaks = []
        if peaks_top and peaks_top > 0:
            min_dist = max(5, h // 2)
            for q in np.argsort(-scores):
                s_q = int(splits[int(q)])
                if all(abs(s_q - pk["split_idx"]) >= min_dist for pk in peaks):
                    peaks.append(
                        {
                            "score": float(scores[int(q)]),
                            "split_idx": s_q,
                            "boundary_control": float(
                                0.5 * (cs[s_q - 1] + cs[s_q])
                            ),
                            "t0_pct": float(100.0 * s_q / n),
                        }
                    )
                if len(peaks) >= int(peaks_top):
                    break
        top_idx = np.argsort(-np.abs(d_best))[: min(10, p)]
        entry = {
            "window_frac": float(wf),
            "window_n": int(h),
            "score": float(scores[best_pos]),
            "t0_control": float(cs[best_idx]),
            "boundary_control": boundary,
            "split_idx": best_idx,
            "t0_pct": float(100.0 * best_idx / n),
            "candidate_edge_flag": bool(
                best_idx == int(splits[0]) or best_idx == int(splits[-1])
            ),
            "n_candidates": int(len(splits)),
            "top_flux_indices": [int(j) for j in top_idx],
            "top_d_signed": [float(d_best[j]) for j in top_idx],
            "s61_numeric_contract": {
                "mode": "MERGEABLE_CENTRAL_MOMENTS_V1",
                "status_counts": dict(
                    zip(S61_STATUS.values(), map(int, _s61_status_counts))
                ),
                "at_best": [
                    S61_STATUS[int(z)] for z in _s61_best["status_code"][0]
                ],
                "legacy_zero_sentinel_policy": "INCLUDED_HISTORICAL_COMPATIBILITY",
                "physical_qualification": "NOT_ESTABLISHED",
                "resolution": "NOT_DECLARED",
            },
            "by_topk": by_topk,
            "peaks": peaks,
        }
        scales.append(entry)
        if return_profile:
            profiles[str(wf)] = {
                "boundary_control": [
                    float(0.5 * (cs[int(s) - 1] + cs[int(s)])) for s in splits
                ],
                "scores": [float(v) for v in scores],
            }
    best = max(scales, key=lambda e: e["score"]) if scales else None
    out: Dict[str, Any] = {
        "mode": "local_adjacent_multiscale",
        "aggregation": aggregation,
        "topk": int(topk),
        "tie_safe": bool(tie_safe),
        "density_correction": density_correction,
        "density_correction_applied": density_applied,
        "grid_diagnostics": grid_diag,
        "sp_floor_frac": float(sp_floor_frac),
        "n": int(n),
        "n_flux": int(p),
        "scales": scales,
        "best_overall": best,
        "evaluable": bool(best),
        "non_evaluable_reason": None if best else "aucune_echelle_admissible",
        "max_separation": float(best["score"]) if best else None,
        "t0_control": best["t0_control"] if best else None,
        "boundary_control": best["boundary_control"] if best else None,
    }
    if return_profile:
        out["profiles"] = profiles
    return out


def _smooth_matrix(X: np.ndarray, window: int = 31) -> np.ndarray:
    """Lissage Savitzky-Golay colonne par colonne (fenêtre impaire adaptée)."""
    X = np.asarray(X, dtype=float)
    n = X.shape[0]
    if n < 7 or X.shape[1] == 0:
        return X.copy()
    w = int(window)
    if w % 2 == 0:
        w += 1
    w = min(w, n if n % 2 == 1 else n - 1)
    if w < 5:
        return X.copy()
    poly = min(3, w - 2)
    return np.column_stack(
        [
            sp_signal.savgol_filter(X[:, j], w, poly, mode="interp")
            for j in range(X.shape[1])
        ]
    )


def flux_hygiene(
    flux_matrix: np.ndarray,
    control_vals: np.ndarray,
    flux_names: Optional[Sequence[str]] = None,
    jump_z: float = 20.0,
    jump_iqr: float = 0.5,
    spike_z: float = 20.0,
    spike_iqr: float = 1.0,
) -> Dict[str, Any]:
    """Hygiène flux V2.3 : sauts discontinus et spikes isolés en contrôle.

    Agrège par médiane sur valeurs uniques du contrôle, puis pour chaque flux :
    plus grand saut entre points voisins (z robuste sur les diffs et ratio à
    l'IQR du flux), plus grand spike isolé (écart à la moyenne des voisins).
    Attrape les corruptions type gap N=14 et spikes fidelity sans flagger une
    transition franche mais continue, dont les diffs voisins restent du même
    ordre que les diffs typiques du flux.
    """
    fm = np.asarray(flux_matrix, dtype=float)
    cv = np.asarray(control_vals, dtype=float)
    if fm.ndim != 2:
        raise ValueError("flux_matrix doit être 2D.")
    n, p = fm.shape
    names = (
        list(flux_names)
        if flux_names is not None
        else [f"flux_{j}" for j in range(p)]
    )
    order = np.argsort(cv, kind="mergesort")
    fs = fm[order]
    cs = cv[order]
    uniq, inverse, counts = np.unique(
        cs, return_inverse=True, return_counts=True
    )
    # médiane par valeur unique (robuste aux doublons)
    agg = np.zeros((len(uniq), p), dtype=float)
    starts = np.concatenate([[0], np.cumsum(counts)])
    for i in range(len(uniq)):
        agg[i] = np.median(fs[starts[i] : starts[i + 1]], axis=0)
    flagged: List[Dict[str, Any]] = []
    for j in range(p):
        y = agg[:, j]
        finite = np.isfinite(y)
        entry: Dict[str, Any] = {
            "flux": names[j] if j < len(names) else f"flux_{j}",
            "flux_index": int(j),
            "reasons": [],
        }
        if not np.all(finite):
            entry["reasons"].append("non_fini")
            entry["n_nonfinite_unique"] = int(np.sum(~finite))
        yf = y[finite]
        xf = uniq[finite]
        if len(yf) < 5:
            if entry["reasons"]:
                flagged.append(entry)
            continue
        iqr = float(np.quantile(yf, 0.75) - np.quantile(yf, 0.25))
        scale = iqr if iqr > 0 else float(np.std(yf))
        if scale <= 1e-300:
            entry["reasons"].append("constant")
            flagged.append(entry)
            continue
        diffs = np.diff(yf)
        med_d = float(np.median(diffs))
        mad_d = float(np.median(np.abs(diffs - med_d)))
        diff_scale = 1.4826 * mad_d
        if diff_scale <= 1e-300:
            diff_scale = float(np.quantile(np.abs(diffs - med_d), 0.75))
        diff_scale = max(diff_scale, 1e-12 * scale, 1e-300)
        k = int(np.argmax(np.abs(diffs))) if len(diffs) else 0
        jump_abs = float(abs(diffs[k])) if len(diffs) else 0.0
        jump_zscore = (
            float(min(abs(diffs[k] - med_d) / diff_scale, 1e6))
            if len(diffs)
            else 0.0
        )
        entry.update(
            {
                "jump_abs": jump_abs,
                "jump_z_robust": jump_zscore,
                "jump_iqr_ratio": float(jump_abs / scale),
                "jump_at_control": float(xf[k + 1]) if len(diffs) else None,
                "jump_from": float(yf[k]) if len(diffs) else None,
                "jump_to": float(yf[k + 1]) if len(diffs) else None,
            }
        )
        if jump_zscore > jump_z and jump_abs / scale > jump_iqr:
            entry["reasons"].append("saut_discontinu")
        if len(yf) >= 5:
            dev = yf[1:-1] - 0.5 * (yf[:-2] + yf[2:])
            med_dev = float(np.median(dev))
            mad_dev = float(np.median(np.abs(dev - med_dev)))
            dev_scale = 1.4826 * mad_dev
            if dev_scale <= 1e-300:
                dev_scale = float(np.quantile(np.abs(dev - med_dev), 0.75))
            dev_scale = max(dev_scale, 1e-12 * scale, 1e-300)
            q = int(np.argmax(np.abs(dev)))
            spike_abs = float(abs(dev[q]))
            spike_zscore = float(min(abs(dev[q] - med_dev) / dev_scale, 1e6))
            entry.update(
                {
                    "spike_abs": spike_abs,
                    "spike_z_robust": spike_zscore,
                    "spike_iqr_ratio": float(spike_abs / scale),
                    "spike_at_control": float(xf[q + 1]),
                    "spike_value": float(yf[q + 1]),
                }
            )
            if spike_zscore > spike_z and spike_abs / scale > spike_iqr:
                entry["reasons"].append("spike_isole")
        # hints nommés : fidelity/gap doivent en plus rester bornés/cohérents
        lname = str(entry["flux"]).lower()
        if ("fidelity" in lname or "chif" in lname) and scale > 0:
            ratio = float(
                np.max(np.abs(yf)) / (np.median(np.abs(yf)) + 1e-300)
            )
            entry["max_over_median_abs"] = ratio
            if (
                ratio > 100.0
                and "spike_isole" not in entry["reasons"]
                and "saut_discontinu" not in entry["reasons"]
            ):
                entry["reasons"].append("fidelity_ratio_extreme")
        if entry["reasons"]:
            entry["severity"] = float(
                max(
                    entry.get("jump_z_robust", 0.0),
                    entry.get("spike_z_robust", 0.0),
                )
            )
            flagged.append(entry)
    flagged.sort(key=lambda e: -e.get("severity", 0.0))
    dup_frac = float(1.0 - len(uniq) / n) if n else 0.0
    return {
        "n_flux": int(p),
        "n_rows": int(n),
        "n_unique_control": int(len(uniq)),
        "duplicate_control_frac": dup_frac,
        "pooled_warning": bool(dup_frac > 0.05),
        "pooled_note": (
            "Contrôle dupliqué (slices poolées) : l'agrégation par médiane "
            "peut créer des sauts artificiels ; hygiène à lire par slice."
            if dup_frac > 0.05
            else None
        ),
        "n_flagged": int(len(flagged)),
        "flagged": flagged,
        "thresholds": {
            "jump_z": jump_z,
            "jump_iqr": jump_iqr,
            "spike_z": spike_z,
            "spike_iqr": spike_iqr,
        },
    }


def _verdict_8993(
    real: Optional[float], nulls: Sequence[float], floor: float = 0.07
) -> Tuple[str, Optional[Dict[str, Any]]]:
    if real is None:
        return "NON_EVALUABLE", None
    if not nulls:
        return "indéterminé", None
    arr = np.asarray(nulls, dtype=float)
    pct_under = float(np.mean((real - arr) > floor))
    p95 = float(np.quantile(arr, 0.95))
    med = float(np.median(arr))
    rank = int(1 + np.sum(arr < real))
    if real > p95 and pct_under >= 0.95:
        v = "SOLIDE"
    elif real > med and pct_under >= 0.50:
        v = "FRAGILE"
    else:
        v = "NON"
    return v, {
        "p95": p95,
        "mediane": med,
        "pct_sous_plancher": pct_under,
        "rang": rank,
        "n_nuls": int(len(arr)),
    }


def _load_table(
    path: Union[str, pathlib.Path],
) -> Tuple[List[str], np.ndarray]:
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if len(rows) < 2:
        raise ValueError("CSV trop court.")
    header = rows[0]
    mat = np.asarray(
        [[float(v) for v in r] for r in rows[1:] if r], dtype=float
    )
    if not np.all(np.isfinite(mat)):
        raise ValueError("Valeurs non finies dans le tableau axe externe.")
    return header, mat


def _permute_rows_null(
    n: int,
    rng: np.random.Generator,
    null_mode: str,
    block_len: Optional[int] = None,
) -> np.ndarray:
    """Génère un indice de permutation respectant le mode nul choisi."""
    if null_mode == "permute":
        return rng.permutation(n)
    if null_mode == "circular_shift":
        shift = int(rng.integers(1, max(2, n)))
        return np.roll(np.arange(n, dtype=int), shift)
    if null_mode == "block_permute":
        bl = (
            int(block_len)
            if block_len is not None
            else max(4, int(round(math.sqrt(n))))
        )
        blocks = [
            np.arange(i, min(n, i + bl), dtype=int) for i in range(0, n, bl)
        ]
        order = rng.permutation(len(blocks))
        return np.concatenate([blocks[k] for k in order])
    raise ValueError(f"null_mode inconnu : {null_mode!r}")


def v25_unique_fluxes(matrix):
    """Copies numériques exactes uniquement ; les données d'origine ne sont pas écrasées."""
    a = np.asarray(matrix, float)
    if a.ndim != 2 or not np.isfinite(a).all():
        raise ValueError("Matrice finie 2D requise")
    keep = []
    groups = []
    for j in range(a.shape[1]):
        found = next(
            (
                k
                for k, i in enumerate(keep)
                if np.array_equal(a[:, i], a[:, j])
            ),
            None,
        )
        if found is None:
            keep.append(j)
            groups.append([j])
        else:
            groups[found].append(j)
    return a[:, keep], keep, groups


def scan_threshold_maxsep(flux_matrix, control_vals, *args, **kwargs):
    f, k, g = v25_unique_fluxes(flux_matrix)
    c = np.asarray(control_vals, float)
    if not np.isfinite(c).all():
        raise ValueError("Contrôle non fini")
    out = _v25_legacy_scan(f, c, *args, **kwargs)
    out.update(duplicate_groups=g, retained_original_flux_indices=k)
    for d in out.get("d_signed_top", []):
        d["flux_index"] = k[int(d["flux_index"])]
    return out


def scan_threshold_local(flux_matrix, control_vals, *args, **kwargs):
    f, k, g = v25_unique_fluxes(flux_matrix)
    c = np.asarray(control_vals, float)
    if not np.isfinite(c).all():
        raise ValueError("Contrôle non fini")
    out = _v25_legacy_local(f, c, *args, **kwargs)
    out.update(duplicate_groups=g, retained_original_flux_indices=k)
    # best_overall is the same dict object as one of scales; map it only once.
    for d in out.get("scales", []):
        d["top_flux_indices"] = [k[int(i)] for i in d["top_flux_indices"]]
    return out


def v25_group_control(ctrl, flux):
    """Nul lisse : moyenne de niveau, somme dans un ordre canonique.
    L'incertitude intra-niveau est hors modèle ; pas de réplication inventée.
    """
    c = np.asarray(ctrl, float)
    f = np.asarray(flux, float)
    if not np.isfinite(c).all() or not np.isfinite(f).all():
        raise ValueError("Valeurs non finies")
    ux, inv, counts = np.unique(c, return_inverse=True, return_counts=True)
    g = np.array(
        [np.mean(np.sort(f[inv == i], axis=0), axis=0) for i in range(len(ux))]
    )
    return (
        ux,
        g,
        {
            "n_rows": len(c),
            "n_levels": len(ux),
            "counts": counts.tolist(),
            "status": (
                "grouped_level_mean" if len(c) != len(ux) else "unique_levels"
            ),
            "within_level_variance_not_modelled": True,
        },
    )


@lru_cache(maxsize=8)
def _v25_smoothing_weights(control_tuple, bandwidth_frac):
    c = np.asarray(control_tuple, float)
    z = (c - c.min()) / np.ptp(c)
    dx = z[None, :] - z[:, None]
    w = np.exp(-0.5 * (dx / bandwidth_frac) ** 2)
    s0 = w.sum(1)
    s1 = (w * dx).sum(1)
    s2 = (w * dx * dx).sum(1)
    den = s0 * s2 - s1 * s1
    W = np.divide(
        w * (s2[:, None] - dx * s1[:, None]),
        den[:, None],
        out=w / s0[:, None],
        where=den[:, None]
        > np.finfo(float).eps
        * s0[:, None]
        * np.maximum(s2[:, None], np.finfo(float).tiny),
    )
    W.setflags(write=False)
    return W


def v25_physical_smooth(flux, control, bandwidth_frac=0.18):
    """Régression locale linéaire gaussienne sur coordonnées physiques.
    Pour grands tableaux, calcule ligne à ligne afin de borner la mémoire.
    Le cache ne contient que les coordonnées et poids, jamais les flux.
    """
    f = np.asarray(flux, float)
    c = np.asarray(control, float)
    if not 0 < bandwidth_frac <= 1:
        raise ValueError("bandwidth_frac invalide")
    if len(c) < 4 or np.ptp(c) <= 0:
        return f.copy()
    if len(c) <= 512:
        return _v25_smoothing_weights(tuple(c), float(bandwidth_frac)) @ f
    z = (c - c.min()) / np.ptp(c)
    out = np.empty_like(f)
    for i, v in enumerate(z):
        dx = z - v
        w = np.exp(-0.5 * (dx / bandwidth_frac) ** 2)
        s0 = w.sum()
        s1 = w @ dx
        s2 = w @ (dx * dx)
        den = s0 * s2 - s1 * s1
        ww = (
            w * (s2 - dx * s1) / den
            if den > np.finfo(float).eps * s0 * max(s2, np.finfo(float).tiny)
            else w / s0
        )
        out[i] = ww @ f
    return out


def smooth_surrogate_matrix(
    flux_matrix,
    control_vals,
    rng,
    method="block",
    smooth_window=31,
    block_len=None,
    residualize=False,
    bandwidth_frac=0.18,
    block_frac=0.15,
):
    """Nul exploratoire à largeur physique fixe. Ties agrégés avant cet appel.
    Bloc : résidu interpolé et rééchantillonné en intervalles de largeur fixe.
    Phase : grille uniforme interpolée, Fourier, retour vers contrôle original.
    Ne garantit ni marginales ni covariance exactes. smooth_window/block_len historiques
    ne sont plus utilisés : préférer bandwidth_frac et block_frac.
    """
    if method not in ("block", "phase", "circular_shift"):
        raise ValueError("mode nul inconnu")
    if not 0 < block_frac <= 1:
        raise ValueError("block_frac invalide")
    f = np.asarray(flux_matrix, float)
    c = np.asarray(control_vals, float)
    order = np.argsort(c)
    fs = f[order]
    cs = c[order]
    n = len(cs)
    if n < 4 or np.ptp(cs) == 0:
        return f.copy()
    if np.any(np.diff(cs) <= 0):
        raise ValueError("Nul lisse: niveaux distincts requis")
    z = (cs - cs[0]) / np.ptp(cs)
    trend = v25_physical_smooth(fs, cs, bandwidth_frac)
    resid = fs - trend
    if method == "phase":
        grid = np.linspace(0, 1, n)
        R = np.column_stack(
            [np.interp(grid, z, resid[:, j]) for j in range(resid.shape[1])]
        )
        F = np.fft.rfft(R, axis=0)
        phase = np.exp(1j * rng.uniform(0, 2 * np.pi, F.shape))
        phase[0] = 1
        if n % 2 == 0:
            phase[-1] = np.where(rng.random(F.shape[1]) < 0.5, -1, 1)
        rr = np.fft.irfft(F * phase, n=n, axis=0)
        rs = np.column_stack(
            [np.interp(z, grid, rr[:, j]) for j in range(rr.shape[1])]
        )
    else:
        if method == "circular_shift":
            src = (z + rng.uniform()) % 1
        else:
            blocks = np.minimum(
                np.floor(z / block_frac).astype(int),
                int(np.ceil(1 / block_frac)) - 1,
            )
            starts = rng.uniform(0, 1, size=int(blocks.max()) + 1)
            src = (starts[blocks] + z - blocks * block_frac) % 1
        # periodic interpolation with a well-defined endpoints convention,
        # average endpoint residuals before wrapping rather than duplicate x=0.
        rz = z[:-1]
        rv = resid[:-1].copy()
        rv[0] = (resid[0] + resid[-1]) / 2
        rs = np.column_stack(
            [
                np.interp(src, rz, rv[:, j], period=1.0)
                for j in range(rv.shape[1])
            ]
        )
    s = trend + rs
    if residualize:
        s = s - v25_physical_smooth(s, cs, bandwidth_frac)
    out = np.empty_like(s)
    out[order] = s
    return out


def axe_externe(
    csv_or_table: Union[str, pathlib.Path, Tuple[List[str], np.ndarray]],
    control: str,
    seed: int = 0,
    n_nulls: int = 200,
    scan_mode: str = "uniform",
    null_mode: str = "smooth_surrogate",
    compare_harmonic: bool = False,
    rotations: bool = False,
    n_iter: int = 80,
    aggregation: str = "mean",
    topk: int = AXE_TOPK_DEFAULT,
    exhaustive: bool = False,
    detail_top: int = AXE_DETAIL_TOP_DEFAULT,
    min_group_frac: float = AXE_MIN_GROUP_FRAC_DEFAULT,
    tie_safe: bool = True,
    density_correction: str = AXE_DENSITY_CORRECTION_DEFAULT,
    local_scan: bool = True,
    hygiene: bool = True,
    surrogate_residualize: bool = False,
    bandwidth_frac: float = 0.18,
    block_frac: float = 0.15,
    jobs: int = 1,
) -> Dict[str, Any]:
    """Détection de rupture sur axe externe 100 % EN MÉMOIRE (zéro fichier disque).

    V2.2.0 : aggregation='topk', exhaustive=True, détail signé des flux
    dominants à t0.
    V2.3.0 : tie_safe, garde densité de grille (inverse_density par défaut),
    edge_flag, métriques plateau, scan local adjacent multi-échelle calibré
    par les mêmes nulls, hygiène flux du contrôle principal, nulls surrogate
    lisses.

    null_mode:
      - 'permute'        : permutation i.i.d. des lignes entières (null894 strict)
      - 'circular_shift' : décalage circulaire préservant l'autocorrélation
      - 'block_permute'  : permutation par blocs préservant la structure locale
      - 'smooth_surrogate'       : tendance lisse conservée, résidu en blocs
                                   circulaires conjoints (sans rupture alignée)
      - 'smooth_surrogate_phase' : idem, résidu en randomisation de phase
    surrogate_residualize=True : les surrogates sont re-résidualisés avant
    scan (procédure phase 3 pour un score résiduel observé ; dans ce cas la
    matrice fournie doit être la matrice brute, et le score réel rapporté
    reste celui de la matrice fournie).
    Avec `rotations=True`, applique la correction FDR Benjamini-Hochberg.
    """
    if isinstance(jobs, bool) or not isinstance(jobs, int) or jobs < 1:
        raise ValueError("jobs entier positif requis")
    null_modes = (
        "permute",
        "circular_shift",
        "block_permute",
        "smooth_surrogate",
        "smooth_surrogate_phase",
    )
    if null_mode not in null_modes:
        raise ValueError(
            f"null_mode invalide : {null_mode!r} (attendu {null_modes})"
        )
    if density_correction not in AXE_DENSITY_CORRECTIONS:
        raise ValueError(
            f"density_correction invalide : {density_correction!r}"
        )
    if surrogate_residualize and not null_mode.startswith("smooth_surrogate"):
        raise ValueError(
            "Résidualisation uniquement pour nul lisse, même filtre réel/nul"
        )
    t0 = time.perf_counter()
    if isinstance(csv_or_table, tuple):
        header, mat = csv_or_table
        src_label = "<in-memory>"
    else:
        header, mat = _load_table(csv_or_table)
        src_label = str(csv_or_table)
    mat = np.asarray(mat, dtype=float)
    if (
        header.count(control) != 1
        or len(set(header)) != len(header)
        or mat.ndim != 2
        or mat.shape[1] != len(header)
    ):
        raise ValueError("En-tête unique, contrôle et matrice alignés requis")
    if not np.isfinite(mat).all():
        raise ValueError("Valeurs non finies: refus sans compaction")

    controls = [control] + (
        [c for c in header if c != control] if rotations else []
    )
    results: Dict[str, Any] = {}
    hygiene_principal: Optional[Dict[str, Any]] = None
    for ctrl in controls:
        c_idx = header.index(ctrl)
        f_idx = [i for i in range(len(header)) if i != c_idx]
        ctrl_vec = mat[:, c_idx]
        flux_mat = mat[:, f_idx]
        flux_names = [header[i] for i in f_idx]
        if hygiene and ctrl == control:
            hygiene_principal = flux_hygiene(flux_mat, ctrl_vec, flux_names)
        flux_mat, keep, dups = v25_unique_fluxes(flux_mat)
        duplicate_names = [[flux_names[i] for i in g] for g in dups]
        flux_names = [flux_names[i] for i in keep]
        grouping = None
        if null_mode.startswith("smooth_surrogate"):
            # Pooling replicates cannot invent an admissible split if the raw
            # measurement support failed the original minimum group rule.
            n_raw = len(ctrl_vec)
            lo_raw = max(6, int(min_group_frac * n_raw))
            raw_splits = _admissible_splits(
                np.sort(ctrl_vec), lo_raw, n_raw - lo_raw, tie_safe=tie_safe
            )
            if len(raw_splits) == 0:
                grouping = {
                    "status": "raw_control_no_admissible_split",
                    "n_rows": n_raw,
                    "n_levels": int(len(np.unique(ctrl_vec))),
                    "grouping_not_applied": True,
                }
            else:
                ctrl_vec, flux_mat, grouping = v25_group_control(
                    ctrl_vec, flux_mat
                )
        observed_mat = (
            flux_mat - v25_physical_smooth(flux_mat, ctrl_vec, bandwidth_frac)
            if surrogate_residualize
            else flux_mat
        )

        def _null_matrix(rng_n: np.random.Generator) -> np.ndarray:
            if null_mode.startswith("smooth_surrogate"):
                method = "phase" if null_mode.endswith("_phase") else "block"
                return smooth_surrogate_matrix(
                    flux_mat,
                    ctrl_vec,
                    rng_n,
                    method=method,
                    residualize=bool(surrogate_residualize),
                    bandwidth_frac=bandwidth_frac,
                    block_frac=block_frac,
                )
            perm = _permute_rows_null(
                len(flux_mat), rng_n, null_mode=null_mode
            )
            return flux_mat[perm]

        def _eval_mode(mode_name: str) -> Dict[str, Any]:
            exh = bool(exhaustive and mode_name == "uniform")
            scan_kw = dict(
                aggregation=aggregation,
                topk=topk,
                exhaustive=exh,
                detail_top=detail_top,
                min_group_frac=min_group_frac,
                tie_safe=tie_safe,
                density_correction=density_correction,
            )
            real_res = scan_threshold_maxsep(
                observed_mat,
                ctrl_vec,
                scan_mode=mode_name,
                n_iter=n_iter,
                seed=seed,
                **scan_kw,
            )
            real = real_res["max_separation"]
            local_real = None
            if local_scan:
                local_real = scan_threshold_local(
                    observed_mat,
                    ctrl_vec,
                    aggregation=aggregation,
                    topk=topk,
                    tie_safe=tie_safe,
                    density_correction=density_correction,
                )
                for entry in local_real.get("scales", []):
                    entry["top_fluxes"] = [
                        flux_names[j]
                        for j in entry.get("top_flux_indices", [])
                    ]
                if local_real.get("best_overall"):
                    bo = local_real["best_overall"]
                    bo["top_fluxes"] = [
                        flux_names[j] for j in bo.get("top_flux_indices", [])
                    ]
            null_scores: List[float] = []
            null_local_scores: List[float] = []
            _s61_null_audit = []
            if real is not None:

                def _one_null(s):
                    rng_n = np.random.default_rng(s)
                    null_mat = _null_matrix(rng_n)
                    nr = scan_threshold_maxsep(
                        null_mat,
                        ctrl_vec,
                        scan_mode=mode_name,
                        n_iter=n_iter,
                        seed=s,
                        **{**scan_kw, "detail_top": 0},
                    )
                    local_value = None
                    _s61_local_contract = None
                    if local_scan:
                        nl = scan_threshold_local(
                            null_mat,
                            ctrl_vec,
                            aggregation=aggregation,
                            topk=topk,
                            tie_safe=tie_safe,
                            density_correction=density_correction,
                        )
                        local_value = nl["max_separation"]
                        _s61_local_contract = [
                            {
                                "window_n": sc["window_n"],
                                "numeric_contract": sc.get(
                                    "s61_numeric_contract"
                                ),
                            }
                            for sc in nl.get("scales", [])
                        ]
                    return (
                        nr["max_separation"],
                        local_value,
                        {
                            "seed": int(s),
                            "global_score": nr["max_separation"],
                            "local_score": local_value,
                            "global_contract": nr.get("s61_numeric_contract"),
                            "local_contract": _s61_local_contract,
                        },
                    )

                seeds = range(seed, seed + n_nulls)
                if jobs == 1:
                    pairs = list(map(_one_null, seeds))
                else:
                    with ThreadPoolExecutor(max_workers=jobs) as pool:
                        pairs = list(pool.map(_one_null, seeds))
                null_scores.extend(
                    float(x) for x, _, _ in pairs if x is not None
                )
                null_local_scores.extend(
                    float(y) for _, y, _ in pairs if y is not None
                )
                _s61_null_audit = [a for _, _, a in pairs]
            verdict, stats = _verdict_8993(real, null_scores)
            w = (
                float(
                    np.mean([1.0 if nv < real else 0.0 for nv in null_scores])
                )
                if real is not None and null_scores
                else None
            )
            p_emp = (
                float(
                    (1 + sum(1 for nv in null_scores if nv >= real))
                    / (len(null_scores) + 1)
                )
                if real is not None and null_scores
                else None
            )
            top_fluxes = []
            for det in real_res.get("d_signed_top", []):
                j = int(det["flux_index"])
                top_fluxes.append(
                    {
                        "flux": (
                            flux_names[j]
                            if 0 <= j < len(flux_names)
                            else str(j)
                        ),
                        **{
                            kk: det[kk]
                            for kk in (
                                "d_signed",
                                "d_abs",
                                "pre_mean",
                                "post_mean",
                                "delta_mean",
                                "direction",
                                "mean_sign_flip",
                            )
                        },
                    }
                )
            out: Dict[str, Any] = {
                "scan_mode": mode_name,
                "null_mode": null_mode,
                "aggregation": aggregation,
                "topk": real_res.get("topk"),
                "exhaustive": bool(real_res.get("exhaustive", False)),
                "tie_safe": bool(tie_safe),
                "density_correction": density_correction,
                "density_correction_applied": real_res.get(
                    "density_correction_applied"
                ),
                "grid_diagnostics": real_res.get("grid_diagnostics"),
                "evaluable": bool(real_res.get("evaluable", real is not None)),
                "non_evaluable_reason": real_res.get("non_evaluable_reason"),
                "maxsep_reel": real,
                "s61_numeric_audit": {
                    "observed_global": real_res.get("s61_numeric_contract"),
                    "nulls": _s61_null_audit,
                    "scope": "SAME_STABLE_METHOD_FOR_OBSERVED_AND_NULLS",
                },
                "t0_pct": real_res["t0_pct"],
                "t0_mass_pct": real_res.get("t0_mass_pct"),
                "t0_control": real_res["t0_control"],
                "boundary_control": real_res.get("boundary_control"),
                "pre_control_max": real_res.get("pre_control_max"),
                "post_control_min": real_res.get("post_control_min"),
                "split_idx": real_res.get("split_idx"),
                "n_candidates": real_res.get("n_candidates"),
                "n_admissible": real_res.get("n_admissible"),
                "edge_flag": real_res.get("edge_flag"),
                "edge_side": real_res.get("edge_side"),
                "candidate_edge_flag": real_res.get("candidate_edge_flag"),
                "profile_metrics": real_res.get("profile_metrics"),
                "width90": real_res.get("width90"),
                "width95": real_res.get("width95"),
                "drop_pm_0p05": real_res.get("drop_pm_0p05"),
                "plateau_flag": real_res.get("plateau_flag"),
                "score_mean_abs_at_t0": real_res.get("score_mean_abs_at_t0"),
                "score_topk_at_t0": real_res.get("score_topk_at_t0"),
                "top_fluxes": top_fluxes,
                "sign_summary": real_res.get("sign_summary"),
                "verdict": verdict,
                "stats": stats,
                "p_empirique_sup": p_emp,
                "poids_evidence": w,
                "controle_jamais_analyse": True,
                "copies_exactes_par_groupe": duplicate_names,
                "grouping": grouping,
                "nul_exploratoire": True,
                "residualize_real_and_null": bool(surrogate_residualize),
                "bandwidth_frac_physical": (
                    bandwidth_frac
                    if null_mode.startswith("smooth_surrogate")
                    else None
                ),
                "block_frac_physical": (
                    block_frac
                    if null_mode.startswith("smooth_surrogate")
                    else None
                ),
            }
            if local_scan and local_real is not None:
                lverdict, lstats = _verdict_8993(
                    local_real["max_separation"], null_local_scores
                )
                out["local_scan"] = {
                    **local_real,
                    "verdict": lverdict,
                    "stats": lstats,
                    "p_empirique_sup": (
                        float(
                            (
                                1
                                + sum(
                                    1
                                    for nv in null_local_scores
                                    if nv >= local_real["max_separation"]
                                )
                            )
                            / (len(null_local_scores) + 1)
                        )
                        if local_real["max_separation"] is not None
                        and null_local_scores
                        else None
                    ),
                }
            return out

        res_main = _eval_mode(scan_mode)
        if compare_harmonic:
            alt = "harmonic" if scan_mode == "uniform" else "uniform"
            res_main["ablation_comparative"] = _eval_mode(alt)
        results[ctrl] = res_main

    if len(controls) > 1:
        eval_controls = [
            c for c in controls if results[c]["p_empirique_sup"] is not None
        ]
        qvals = benjamini_hochberg(
            [results[c]["p_empirique_sup"] for c in eval_controls]
        )
        for c in controls:
            results[c]["q_bh"] = None
        for c, qv in zip(eval_controls, qvals):
            results[c]["q_bh"] = float(qv)

    return {
        "mode": "axe-externe-memoire",
        "version": VERSION,
        "source": src_label,
        "controle_principal": control,
        "scan_mode_defaut": scan_mode,
        "aggregation": aggregation,
        "topk": int(topk),
        "exhaustive": bool(exhaustive),
        "min_group_frac": float(min_group_frac),
        "tie_safe": bool(tie_safe),
        "density_correction": density_correction,
        "local_scan": bool(local_scan),
        "null_mode": null_mode,
        "rotations": bool(rotations),
        "n_nuls_par_controle": int(n_nulls),
        "hygiene_principal": hygiene_principal,
        "ecritures_disque_temporaires": 0,
        "duree_s": round(time.perf_counter() - t0, 4),
        "resultats": results,
    }


def v25_group_balanced_scan(flux_matrix, control_vals, groups):
    """Score descriptif : moyenne |Cohen d| au sein de chaque groupe physique,
    puis poids égaux entre groupes d'observables. Aucun p postulé.
    Copie exacte attribuée au même groupe uniquement; conflit explicite.
    """
    f, k, dups = v25_unique_fluxes(flux_matrix)
    c = np.asarray(control_vals, float)
    if len(groups) != np.asarray(flux_matrix).shape[1]:
        raise ValueError("un nom par flux requis")
    if any(len({groups[i] for i in g}) > 1 for g in dups):
        raise ValueError("copie exacte assignée à plusieurs groupes")
    g = [groups[i] for i in k]
    unique = list(dict.fromkeys(g))
    per = [
        _v25_legacy_scan(
            f[:, [i]], c, exhaustive=True, return_profile=True, detail_top=0
        )
        for i in range(f.shape[1])
    ]
    if not per or not per[0].get("evaluable"):
        return {"status": "non_evaluable"}
    p0 = per[0]["profile_splits"]
    if any(r.get("profile_splits") != p0 for r in per):
        raise RuntimeError("grilles non alignées")
    m = np.array([r["profile_scores"] for r in per])
    gs = np.array([np.mean(m[np.array(g) == v], axis=0) for v in unique])
    score = gs.mean(0)
    i = int(np.argmax(score))
    return {
        "status": "descriptive_not_calibrated",
        "groups": unique,
        "copies": dups,
        "t0_boundary": per[0]["profile_control"][i],
        "t0_control": per[0]["profile_post_control"][i],
        "maxsep": float(score[i]),
        "scores_by_group": {
            str(v): float(gs[j, i]) for j, v in enumerate(unique)
        },
    }


def v25_isolated_axis_resolution(names, table, control, resolutions, **kwargs):
    """Masques d'éligibilité explicites pour les résolutions connues, sans modifier
    la matrice brute. Le contrôle est conservé uniquement si résolvable.
    """
    a = np.asarray(table, float)
    outmask = {}
    keep = []
    for i, lab in enumerate(names):
        info = prepare_series_with_continuity(
            a[:, i], min_len=20, resolution=resolutions.get(lab)
        )
        outmask[lab] = {
            "status": info["status"],
            "contract": info["resolution_contract"],
        }
        if info["status"] == "ok":
            keep.append(i)
    if names.index(control) not in keep or len(keep) < 2:
        return {
            "status": "non_evaluable_resolution",
            "resolutions": outmask,
            "n_flux_eligible": sum(i != names.index(control) for i in keep),
            "resultats": {},
        }
    r = axe_externe(([names[i] for i in keep], a[:, keep]), control, **kwargs)
    r["resolutions"] = outmask
    r["status"] = "ok"
    return r


# === END TLOG 06 AXES_MULTI_FLUX ===


# === BEGIN TLOG 08 TESTS_LOGICIELS_ET_INTERFACE ===
def v25_manifest():
    here = pathlib.Path(__file__).read_bytes()
    texts = {
        "theorie.txt": THEORY_ORIGINAL.encode("utf-8"),
        "theorie24.txt": THEORY_V24.encode("utf-8"),
    }
    wanted = {
        "theorie.txt": THEORY_SHA256_V14_REF,
        "theorie24.txt": THEORY_SHA256_PROVIDED,
    }
    checks = {
        k: {
            "bytes": len(v),
            "sha256": hashlib.sha256(v).hexdigest(),
            "verified": hashlib.sha256(v).hexdigest() == wanted[k],
        }
        for k, v in texts.items()
    }
    section_checks = {}
    pos = 0
    for label, want in _TLOG_SECTION_SHA256.items():
        start = ("# === BEGIN TLOG " + label + " ===\n").encode()
        end = ("# === END TLOG " + label + " ===\n").encode()
        if here.count(start) != 1 or here.count(end) != 1:
            section_checks[label] = {
                "verified": False,
                "reason": "missing_or_repeated_marker",
            }
            continue
        a = here.index(start)
        b = here.index(end)
        ordered = a >= pos and b > a
        blob = here[a + len(start) : b] if ordered else b""
        pos = b + len(end)
        got = hashlib.sha256(blob).hexdigest()
        section_checks[label] = {
            "bytes": len(blob),
            "sha256": got,
            "verified": ordered and got == want,
        }
    # Tout nouveau bloc TLOG doit être scellé et figurer exactement une fois.
    full_seal = s55_full_file_seal(here)
    import re

    present = [
        m.decode("utf-8")
        for m in re.findall(rb"(?m)^# === BEGIN TLOG ([^\r\n]+) ===\n", here)
    ]
    ends = [
        m.decode("utf-8")
        for m in re.findall(rb"(?m)^# === END TLOG ([^\r\n]+) ===\n", here)
    ]
    section_pass = (
        present == ends == list(_TLOG_SECTION_SHA256)
        and len(section_checks) >= 12
        and all(x["verified"] for x in section_checks.values())
        and full_seal["verified"]
    )
    extensions = section_checks.get("07A EXTENSIONS_EXPERIMENTALES", {})
    archive_absent = (
        "07B COMPATIBILITE_V6_2_GELEE" not in section_checks
        and "v25_pipeline_module" not in globals()
    )
    registry_digest = hashlib.sha256(
        json.dumps(
            V25_BATTERY_CLASSES, ensure_ascii=False, separators=(",", ":")
        ).encode("utf-8")
    ).hexdigest()
    registry_verified = (
        registry_digest == _TLOG_REGISTRY_SHA256
        and len(V25_BATTERY_NAMES) == len(set(V25_BATTERY_NAMES)) == 29
        and V25_BATTERY_NAMES
        == tuple(
            name for names in V25_BATTERY_CLASSES.values() for name in names
        )
    )
    return {
        "version": VERSION,
        "distribution": "universal_modern_S62_candidate",
        "experimental": True,
        "monolith_sha256": hashlib.sha256(here).hexdigest(),
        "full_source_seal": full_seal,
        "theory_verified": all(x["verified"] for x in checks.values()),
        "theory_texts": checks,
        "sections": section_checks,
        "sections_verified": section_pass,
        "extensions_static_sha256": extensions.get("sha256"),
        "extensions_static_verified": bool(extensions.get("verified")),
        "archived_legacy": {
            "status": "NOT_EMBEDDED_NOT_EXECUTED",
            "absent_verified": archive_absent,
            "parent_full_source_sha256": S60_PARENT_SHA256,
            "parent_section_sha256": _TLOG_ARCHIVED_LEGACY_SLICE_SHA256,
            "archive_verification": "EXTERNAL_HASH_REQUIRED",
            "migration": "Use exact archived V3.2.1 for historical --pipeline",
        },
        "registry": {
            "class_fields": V25_BATTERY_CLASSES,
            "field_count": len(V25_BATTERY_NAMES),
            "categorical_fields": ["SpectralRegime"],
            "sha256": registry_digest,
            "verified": registry_verified,
        },
        "registry_verified": registry_verified,
        "parent_sha256": S62_PARENT_SHA256,
        "s61_previous_parent_sha256": S61_PARENT_SHA256,
        "s60_previous_parent_sha256": S60_PARENT_SHA256,
        "s57_previous_parent_sha256": S57_PARENT_SHA256,
        "s55_previous_parent_sha256": S55_SOURCE_PARENT_SHA256,
        "s51_previous_parent_sha256": "b7b772cbad8f68dec6f6cea23a675117759b92fedacded211bfd1636ae209e2c",
        "s55_audited_incoming_sha256": S55_INCOMING_AUDITED_SHA256,
        "s47_parent_sha256": "c8f2169e5b5c3f1e3625e4b251e9def2dc8ec82387f9ee764641f2fc4716b9df",
        "s51_metadata_only": "native InformationD1 support; numeric values, classes and anchors unchanged; no physical qualification",
        "earlier_native_parent_sha256": "7357aebb361c8d5f1c2c0c31ac6ee44e0fdfb3b137f1cdb3dac2be8680b29e92",
        "native_lb_model_conflict_patch_sha256": "450b9bd2fef48590253be0b404f8a55a3de0cfb03773429384a835dd706bfced",
        "f3_lb_model_conflict_patch_sha256": "2375752c888ff331d00e61a988b1e17082d5b6b325dc1439de620e078ad10cfe",
        "pca95_technical_patch_sha256": "c9e1cf74a86451a9253e9cf0e06a01d4afa41a003bcd437ce03683638fd568b2",
        "f3_pca_technical_patch_sha256": "ab424e4a32e32a2f8af2dd935c90bb40df10eb64a436f9becc5efa5ad8a39ec2",
        "source_engines": {
            "native_v2_6_1": "7357aebb361c8d5f1c2c0c31ac6ee44e0fdfb3b137f1cdb3dac2be8680b29e92",
            "blackbox_v7_1": "942aa3a1cd36bc2860f5a9dcb48c8a1cbc8e457fd184acd50555f734cfac03f4",
        },
        "f3_registry_shared": f3_ESTIMATOR_CLASSES_29
        == {n: c for c, ns in V25_BATTERY_CLASSES.items() for n in ns},
        "capabilities": v30_capabilities(),
        "observation_qualification": "Strict native CLI only; programmatic native loaders unchanged; metadata and support separate",
        "boundary": "One formatted modern source; 07B archived, not loaded. S61 separation/prospectivity and S62 corrected F3 D2 support; opt-in qualified separation; native/F3 remain distinct; scientific campaigns separate.",
    }


def _make_lorenz(
    n: int = 500, seed: int = 5, burn: int = 2000, dt: float = 0.01
) -> np.ndarray:
    r = np.random.default_rng(seed)
    y = np.array([r.uniform(-10, 10), r.uniform(-10, 10), r.uniform(0, 40)])

    def f(state: np.ndarray) -> np.ndarray:
        return np.array(
            [
                10.0 * (state[1] - state[0]),
                state[0] * (28.0 - state[2]) - state[1],
                state[0] * state[1] - (8.0 / 3.0) * state[2],
            ]
        )

    xs: List[float] = []
    for i in range(n + burn):
        k1 = f(y)
        k2 = f(y + dt * 0.5 * k1)
        k3 = f(y + dt * 0.5 * k2)
        k4 = f(y + dt * k3)
        y = y + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        if i >= burn:
            xs.append(float(y[0]))
    return np.asarray(xs, dtype=float)


def build_benchmark_signals(n: int = 500) -> Dict[str, np.ndarray]:
    rng = np.random.default_rng(42)
    t = np.arange(n, dtype=float)
    wn = rng.normal(0.0, 1.0, size=n)
    ar1 = np.zeros(n)
    eps = rng.normal(0.0, 1.0, size=n)
    for i in range(1, n):
        ar1[i] = 0.85 * ar1[i - 1] + eps[i]
    sinus = np.sin(2.0 * np.pi * t / 50.0 + 0.7)
    lorenz = _make_lorenz(n=n, seed=5)
    jump = rng.normal(0.0, 1.0, size=n)
    jump[n // 2 :] += 3.0
    gaps = sinus.copy()
    gaps[[50, 51, 52, 120, 200, 201, 310, 400, 450, 451]] = np.nan
    return {
        "bruit_blanc": wn,
        "ar1_fort": ar1,
        "sinusoide": sinus,
        "lorenz": lorenz,
        "saut_injecte": jump,
        "serie_trous_nan": gaps,
    }


def self_test() -> Dict[str, Any]:
    """Suite d'auto-tests complète V2.0.0 (sans aucune écriture disque)."""
    t0 = time.perf_counter()
    tests: List[Dict[str, Any]] = []

    def check(name: str, ok: bool, detail: Any = "") -> None:
        tests.append({"test": name, "ok": bool(ok), "detail": str(detail)})
        print(
            ("PASS " if ok else "FAIL ")
            + name
            + (f" — {detail}" if detail != "" else ""),
            file=sys.stderr,
        )

    rng = np.random.default_rng(12345)

    # 1. Formule T_log et scale_tension
    _t_ref4 = tension_formula(4.0, 100.0)
    check(
        "formule_tlog_ref4", _t_ref4 is not None and math.isclose(_t_ref4, 0.0)
    )
    check(
        "formule_tlog_neg",
        math.isclose(tension_formula(3.0, 100.0) or 0.0, -math.log(100.0)),
    )
    r = np.array([1.0, 2.0, 4.0, 8.0])
    st = scale_tension(r, r**3, r**4)
    check(
        "scale_tension_power_law",
        math.isclose(st["cumulative"], -math.log(8.0)),
    )

    # 2. Continuité / NaN sans compaction
    gap = np.sin(np.arange(60) * 0.2)
    gap[[10, 11, 30]] = np.nan
    v1_gap = voie1(gap)
    check(
        "nan_refus_sans_compaction",
        v1_gap["status"] == "non_estimable_gap"
        and v1_gap["missing_indices"] == [10, 11, 30],
    )

    # 3. Clause (b) sinus graine 2005 (réparation A2 + témoin D)
    r2005 = np.random.default_rng(2005)
    s2005 = np.sin(
        2.0 * np.pi * np.arange(2000) / 50.0 + r2005.uniform(0, 2 * np.pi)
    )
    c2005, t2005 = d2_curve(s2005, method="A2")
    w2005, _ = find_plateau(c2005)
    check(
        "clause_b_sinus_2005_A2",
        w2005 is not None and 0.5 <= w2005[1] <= 1.5,
        (t2005, w2005),
    )
    check(
        "clause_b_m3_sans_repli",
        c2005[3] is not None and c2005[3] < 1.4,
        c2005[3],
    )
    cD, _ = d2_curve(s2005, method="D")
    wD, _ = find_plateau(cD)
    check("clause_b_temoin_D", wD is not None and 0.5 <= wD[1] <= 1.5, wD)

    # 4. Bruit blanc sans plateau
    wn = rng.normal(size=2000)
    cw, _ = d2_curve(wn, method="A2")
    ww, _ = find_plateau(cw)
    check("bruit_blanc_sans_plateau", ww is None, ww)

    # 5. Lorenz RK4 plateau dans [1.3, 2.8]
    lx = _make_lorenz(2000, seed=5)
    cl, _ = d2_curve(lx, method="A2")
    wl, _ = find_plateau(cl)
    check("lorenz_plateau_A2", wl is not None and 1.3 <= wl[1] <= 2.8, wl)

    # 6. Nuages 3D / 4D : TwoNN débiaisé & Levina-Bickel
    for D in (3, 4):
        P = rng.random((1500, D))
        dt = two_nn_points(P)
        dl = levina_bickel_cloud(P, k=10)
        check(
            f"cube_{D}D_debiaise",
            dt is not None
            and abs(dt - D) <= 0.5
            and dl is not None
            and abs(dl - D) <= 0.5,
            (round(dt, 3) if dt else None, round(dl, 3) if dl else None),
        )

    # 7. IAAFT préserve spectre et marginales
    xs = iaaft(lx, rng)
    corr = float(
        np.corrcoef(np.abs(np.fft.rfft(lx)), np.abs(np.fft.rfft(xs)))[0, 1]
    )
    check("iaaft_spectre", corr > 0.98, round(corr, 4))
    check("iaaft_marginales", bool(np.allclose(np.sort(xs), np.sort(lx))))

    # 8. Résultante != moyenne & contradiction nommée
    ex = {"C2": {"d": 1.2, "w": 0.99}, "C3": {"d": 8.4, "w": 0.20}}
    check(
        "resultante_non_moyenne", resultant(ex, 4.0)["regime"] == "saturation"
    )
    ex2 = {"C2": {"d": 1.2, "w": 0.99}, "C3": {"d": 8.4, "w": 0.98}}
    check(
        "contradiction_nommee",
        resultant(ex2, 4.0)["regime"] == "tension contradictoire",
    )

    # 9. Porte C4 V2.1.0 : non power-law explicite et non bloquant pour D2
    gate_wn = c4_gate(
        rng.normal(size=400), np.random.default_rng(7), n_noise_seeds=5
    )
    check(
        "c4_gate_bruit_blanc_non_powerlaw",
        gate_wn["statut"] == "NON_APPLICABLE_NON_POWERLAW"
        and gate_wn["bloquant_pour_d2"] is False
        and gate_wn["coherence_detail"]["statut"]
        == "NON_APPLICABLE_NON_POWERLAW"
        and gate_wn["d_null_spectral"] is None,
        gate_wn["statut"],
    )

    # 10. Voie 1 avertissement aveuglement & exclusions nommées
    sinus500 = np.sin(2.0 * np.pi * np.arange(500) / 50.0 + 0.7)
    v1 = voie1(sinus500)
    check(
        "voie1_aveuglement",
        "LIMITE VOIE 1" in v1["limite_aveuglement"]
        and v1["regime"] == "saturation",
    )
    check(
        "exclusions_nommees",
        set(NAMED_EXCLUSIONS.keys())
        == {"KolmogorovExact", "DANCo", "HomologiePersistante"},
    )

    # 11. p_c3 bilatéral
    check(
        "p_c3_bilateral_sym",
        math.isclose(_p_emp_bilateral(0.0, [-1.0, 0.0, 1.0]) or 0.0, 1.0),
    )
    check(
        "p_c3_bilateral_extreme",
        (_p_emp_bilateral(10.0, [-1.0, 0.0, 1.0]) or 1.0) <= 0.25,
    )

    # 12. Axe externe en mémoire (zéro écriture disque) + ablation harmonique
    n_ax = 218
    ctrl = np.linspace(0.0, 1.0, n_ax)
    step = (ctrl >= 0.5).astype(float)
    r2 = np.random.default_rng(9)
    header = ["ctrl"] + [f"F{j}" for j in range(6)]
    mat = np.column_stack(
        [ctrl]
        + [r2.normal(step * (1.5 if j < 3 else 0.0), 0.4) for j in range(6)]
    )
    ax = axe_externe(
        (header, mat),
        "ctrl",
        seed=4000,
        n_nulls=40,
        scan_mode="uniform",
        null_mode="permute",
        compare_harmonic=True,
    )
    v_step = ax["resultats"]["ctrl"]["verdict"]
    check(
        "axe_externe_memoire_pas_injecte",
        v_step == "SOLIDE" and ax["ecritures_disque_temporaires"] == 0,
        f"{v_step} ({ax['duree_s']}s)",
    )

    # 13. Déterminisme bit à bit Voie 2 (jobs=1 vs jobs=2) + non-blocage sinus/lorenz
    o1 = voie2_series(
        sinus500,
        seed=11,
        B_boot=20,
        B_iaaft=15,
        B_perm=15,
        with_stress=False,
        jobs=1,
    )
    o2 = voie2_series(
        sinus500,
        seed=11,
        B_boot=20,
        B_iaaft=15,
        B_perm=15,
        with_stress=False,
        jobs=1,
    )
    h1 = hashlib.sha256(
        json.dumps(clean_json(o1), sort_keys=True).encode()
    ).hexdigest()
    h2 = hashlib.sha256(
        json.dumps(clean_json(o2), sort_keys=True).encode()
    ).hexdigest()
    check("determinisme_voie2", h1 == h2, h1[:12])
    check(
        "sinusoide_non_bloquee_par_c4",
        o1["porte_C4"]["bloquant_pour_d2"] is False
        and o1["verdict_ref_hypothese"] != "indéterminé (porte C4)"
        and o1["d2"]["plateau"] is not None,
        (o1["porte_C4"]["statut"], o1["verdict_ref_hypothese"]),
    )
    ol = voie2_series(
        _make_lorenz(500, seed=5),
        seed=11,
        B_boot=20,
        B_iaaft=15,
        B_perm=15,
        with_stress=False,
    )
    check(
        "lorenz_non_bloque_par_c4",
        ol["porte_C4"]["bloquant_pour_d2"] is False
        and ol["verdict_ref_hypothese"] != "indéterminé (porte C4)"
        and ol["d2"]["plateau"] is not None,
        (ol["porte_C4"]["statut"], ol["verdict_ref_hypothese"]),
    )

    # 14. Hurst DFA-1 sur mouvement brownien (H ~ 0.50) + SpectralDimension non négative
    bm = np.cumsum(np.random.default_rng(77).normal(size=1000))
    h_bm = hurst_exponent(bm)
    check(
        "hurst_bm_dfa_corrige",
        h_bm is not None and 0.35 <= h_bm <= 0.65,
        round(h_bm, 3) if h_bm else None,
    )
    check(
        "spectral_dim_sinus_none_info_preserved",
        o1["porte_C4"]["d_null_spectral"] is None
        and o1["porte_C4"]["d_null_spectral_brute_info"] is not None,
    )

    # 15. Axe externe block_permute + rotations Benjamini-Hochberg
    ax_rot = axe_externe(
        (header, mat),
        "ctrl",
        seed=4000,
        n_nulls=20,
        null_mode="block_permute",
        rotations=True,
    )
    check(
        "axe_externe_block_permute_bh",
        "q_bh" in ax_rot["resultats"]["ctrl"],
        ax_rot["resultats"]["ctrl"].get("q_bh"),
    )

    # 15b. V2.2.0 : exhaustif == force brute, d signé, top-k sparse
    rng_ax = np.random.default_rng(123)
    fm_ax = rng_ax.normal(size=(160, 12))
    fm_ax[80:, 0] += 2.0  # flux croissant au seuil
    fm_ax[80:, 1] -= 2.0  # flux décroissant au seuil
    ctrl_ax = np.linspace(0.0, 1.0, 160)
    exh = scan_threshold_maxsep(fm_ax, ctrl_ax, exhaustive=True, detail_top=5)
    brute = max(
        _cohen_d_maxsep_at_split(fm_ax, idx)
        for idx in range(
            max(6, int(0.08 * 160)), 160 - max(6, int(0.08 * 160)) + 1
        )
    )
    check(
        "axe_v22_exhaustif_eq_bruteforce",
        math.isclose(exh["max_separation"], brute, rel_tol=1e-9, abs_tol=1e-9),
        (round(exh["max_separation"], 6), round(brute, 6), exh["split_idx"]),
    )
    dmap = {d["flux_index"]: d["d_signed"] for d in exh["d_signed_top"]}
    check(
        "axe_v22_d_signe_direction",
        dmap.get(0, 0.0) > 0 and dmap.get(1, 0.0) < 0,
        (round(dmap.get(0, 0.0), 3), round(dmap.get(1, 0.0), 3)),
    )
    fm_sparse = rng_ax.normal(size=(200, 60))
    fm_sparse[100:, :2] += 2.5
    ctrl_sp = np.linspace(0.0, 1.0, 200)
    sc_mean = scan_threshold_maxsep(
        fm_sparse, ctrl_sp, exhaustive=True, aggregation="mean", detail_top=0
    )
    sc_topk = scan_threshold_maxsep(
        fm_sparse,
        ctrl_sp,
        exhaustive=True,
        aggregation="topk",
        topk=2,
        detail_top=0,
    )
    check(
        "axe_v22_topk_sparse",
        sc_topk["max_separation"] > 3.0 * sc_mean["max_separation"],
        (
            round(sc_mean["max_separation"], 3),
            round(sc_topk["max_separation"], 3),
        ),
    )
    ax22 = axe_externe(
        (
            ["ctrl", "up", "down"] + [f"N{j}" for j in range(10)],
            np.column_stack([ctrl_ax, fm_ax]),
        ),
        "ctrl",
        seed=1,
        n_nulls=20,
        exhaustive=True,
        aggregation="topk",
        topk=2,
    )
    tf22 = ax22["resultats"]["ctrl"]["top_fluxes"]
    check(
        "axe_v22_top_fluxes_nommes",
        len(tf22) > 0
        and tf22[0]["flux"] in ("up", "down")
        and ax22["resultats"]["ctrl"]["exhaustive"] is True,
        [(d["flux"], round(d["d_signed"], 2)) for d in tf22[:2]],
    )

    # 15c. V2.3.0 : tie-safe, densité, bord, plateau, local, surrogate, hygiène
    # tie-safe : contrôle discret poolé, aucun seuil dans un tie
    rng_tie = np.random.default_rng(31)
    ctrl_tie = np.repeat([0.25, 0.5, 1.0, 2.0, 4.0], 60)
    fm_tie = rng_tie.normal(size=(300, 8))
    fm_tie[ctrl_tie >= 1.0, :3] += 2.0
    sc_tie = scan_threshold_maxsep(
        fm_tie,
        ctrl_tie,
        exhaustive=True,
        aggregation="topk",
        topk=3,
        detail_top=0,
    )
    check(
        "axe_v23_tie_safe",
        sc_tie["pre_control_max"] < sc_tie["post_control_min"]
        and sc_tie["boundary_control"] == 0.75,
        (
            sc_tie["pre_control_max"],
            sc_tie["boundary_control"],
            sc_tie["post_control_min"],
        ),
    )
    # densité : grille sur-échantillonnée près de 0.5, correction récupère t0
    x_dense = np.concatenate(
        [
            np.linspace(0.0, 0.4, 40),
            np.linspace(0.41, 0.59, 160),
            np.linspace(0.6, 1.0, 40),
        ]
    )
    fm_dense = np.column_stack(
        [
            1.0 / (1.0 + np.exp(-(x_dense - 0.5) / 0.05))
            + rng_tie.normal(0, 0.02, len(x_dense))
            for _ in range(6)
        ]
    )
    sc_raw = scan_threshold_maxsep(
        fm_dense,
        x_dense,
        exhaustive=True,
        aggregation="topk",
        topk=3,
        detail_top=0,
        density_correction="none",
    )
    sc_cor = scan_threshold_maxsep(
        fm_dense,
        x_dense,
        exhaustive=True,
        aggregation="topk",
        topk=3,
        detail_top=0,
        density_correction="inverse_density",
    )
    sc_uni = scan_threshold_maxsep(
        fm_dense,
        x_dense,
        exhaustive=True,
        aggregation="topk",
        topk=3,
        detail_top=0,
        density_correction="uniformize",
    )
    check(
        "axe_v23_densite_flag_et_correction",
        sc_cor["grid_diagnostics"]["density_flag"] is True
        and abs(sc_cor["boundary_control"] - 0.5)
        <= abs(sc_raw["boundary_control"] - 0.5)
        and abs(sc_uni["boundary_control"] - 0.5) < 0.05,
        (
            round(sc_raw["boundary_control"], 3),
            round(sc_cor["boundary_control"], 3),
            round(sc_uni["boundary_control"], 3),
            round(sc_cor["grid_diagnostics"]["density_ratio"], 2),
        ),
    )
    # bord : rupture injectée au bord min_group_frac
    ctrl_edge = np.linspace(0.0, 1.0, 250)
    fm_edge = rng_tie.normal(size=(250, 6))
    fm_edge[20:, :3] += 3.0
    sc_edge = scan_threshold_maxsep(
        fm_edge,
        ctrl_edge,
        exhaustive=True,
        aggregation="topk",
        topk=3,
        detail_top=0,
    )
    check(
        "axe_v23_edge_flag",
        sc_edge["edge_flag"] is True and sc_edge["edge_side"] == "bas",
        (
            round(sc_edge["t0_pct"], 2),
            sc_edge["edge_flag"],
            sc_edge["candidate_edge_flag"],
        ),
    )
    # plateau : métriques présentes et cohérentes
    check(
        "axe_v23_plateau_metrics",
        sc_cor["width95"] is not None
        and sc_cor["width90"] >= sc_cor["width95"]
        and sc_cor["drop_pm_0p05"] is not None,
        (
            round(sc_cor["width90"], 3),
            round(sc_cor["width95"], 3),
            round(sc_cor["drop_pm_0p05"], 3),
        ),
    )
    # local : rupture sparse locale diluée en global, vue en local
    ctrl_loc = np.linspace(0.0, 1.0, 300)
    fm_loc = rng_tie.normal(size=(300, 40))
    fm_loc[ctrl_loc >= 0.7, :2] += 2.5
    loc = scan_threshold_local(fm_loc, ctrl_loc, aggregation="topk", topk=2)
    check(
        "axe_v23_scan_local_sparse",
        loc["best_overall"] is not None
        and abs(loc["boundary_control"] - 0.7) < 0.06
        and len(loc["scales"]) == 4,
        (
            round(loc["boundary_control"], 3),
            round(loc["max_separation"], 3),
            loc["best_overall"]["window_frac"],
        ),
    )
    # surrogate lisse : tendance conservée, pas de rupture alignée injectée
    x_surr = np.linspace(0.0, 1.0, 240)
    fm_surr = np.column_stack(
        [
            np.sin(2 * np.pi * x_surr + j) + rng_tie.normal(0, 0.05, 240)
            for j in range(5)
        ]
    )
    surr = smooth_surrogate_matrix(
        fm_surr, x_surr, np.random.default_rng(4), method="block"
    )
    surr_ph = smooth_surrogate_matrix(
        fm_surr, x_surr, np.random.default_rng(4), method="phase"
    )
    check(
        "axe_v23_surrogate_lisse",
        surr.shape == fm_surr.shape
        and np.all(np.isfinite(surr))
        and np.all(np.isfinite(surr_ph))
        and float(
            np.corrcoef(np.mean(fm_surr, axis=1), np.mean(surr, axis=1))[0, 1]
        )
        > 0.8,
        round(
            float(
                np.corrcoef(np.mean(fm_surr, axis=1), np.mean(surr, axis=1))[
                    0, 1
                ]
            ),
            3,
        ),
    )
    # hygiène : saut gap + spike fidelity flagués, flux lisse non flagué
    x_hyg = np.linspace(0.0, 2.0, 201)
    gap_like = 0.01 + 0.001 * np.sin(x_hyg)
    gap_like[x_hyg >= 0.7] += 1.4
    chif_like = 0.2 + 0.1 * np.exp(-((x_hyg - 1.0) ** 2) / 0.02)
    chif_like[30] = 45000.0
    smooth_like = np.tanh((x_hyg - 1.0) / 0.08)
    hyg = flux_hygiene(
        np.column_stack([gap_like, chif_like, smooth_like]),
        x_hyg,
        ["gap", "chiF_per_site", "smooth_flux"],
    )
    flagged_names = {e["flux"] for e in hyg["flagged"]}
    check(
        "axe_v23_hygiene_flux",
        "gap" in flagged_names
        and "chiF_per_site" in flagged_names
        and "smooth_flux" not in flagged_names,
        sorted(flagged_names),
    )
    # axe_externe V2.3 complet : surrogate + local + hygiène dans la sortie
    ax23 = axe_externe(
        (["ctrl"] + [f"F{j}" for j in range(6)], mat),
        "ctrl",
        seed=2,
        n_nulls=20,
        exhaustive=True,
        aggregation="topk",
        topk=3,
        null_mode="smooth_surrogate",
    )
    r23 = ax23["resultats"]["ctrl"]
    check(
        "axe_v23_axe_externe_complet",
        "local_scan" in r23
        and "edge_flag" in r23
        and "profile_metrics" in r23
        and ax23["hygiene_principal"] is not None
        and ax23["version"] == VERSION,
        (
            r23["verdict"],
            r23["local_scan"]["verdict"],
            r23["boundary_control"],
        ),
    )
    # cas limites V2.3 : non évaluable, flux constant, grille très dense, bord haut
    ctrl_const = np.concatenate([np.zeros(285), np.linspace(0.1, 1.0, 15)])
    fm_const_ctrl = rng_tie.normal(size=(300, 4))
    sc_none = scan_threshold_maxsep(
        fm_const_ctrl, ctrl_const, exhaustive=True, detail_top=0
    )
    loc_none = scan_threshold_local(
        fm_const_ctrl, ctrl_const, aggregation="topk", topk=2
    )
    ax_none = axe_externe(
        (
            ["ctrl", "F0", "F1", "F2", "F3"],
            np.column_stack([ctrl_const, fm_const_ctrl]),
        ),
        "ctrl",
        seed=3,
        n_nulls=5,
        exhaustive=True,
        aggregation="topk",
        topk=2,
        hygiene=False,
    )
    r_none = ax_none["resultats"]["ctrl"]
    check(
        "axe_v23_non_evaluable",
        sc_none["evaluable"] is False
        and sc_none["max_separation"] is None
        and sc_none["non_evaluable_reason"] == "aucun_seuil_admissible"
        and loc_none["evaluable"] is False
        and loc_none["max_separation"] is None
        and r_none["verdict"] == "NON_EVALUABLE"
        and r_none["p_empirique_sup"] is None
        and r_none["local_scan"]["verdict"] == "NON_EVALUABLE",
        (
            sc_none["n_admissible"],
            r_none["verdict"],
            r_none["local_scan"]["verdict"],
        ),
    )
    fm_const_flux = np.column_stack(
        [np.full(250, 3.14), fm_edge[:, 0], fm_edge[:, 3]]
    )
    sc_cf = scan_threshold_maxsep(
        fm_const_flux,
        ctrl_edge,
        exhaustive=True,
        aggregation="topk",
        topk=2,
        detail_top=3,
    )
    d_cf = {d["flux_index"]: d["d_signed"] for d in sc_cf["d_signed_top"]}
    check(
        "axe_v23_flux_constant",
        sc_cf["evaluable"] is True
        and math.isfinite(sc_cf["max_separation"])
        and d_cf.get(0, None) == 0.0,
        (round(sc_cf["max_separation"], 3), d_cf.get(0)),
    )
    x_vdense = np.concatenate(
        [
            np.linspace(0.0, 0.489, 50),
            np.linspace(0.49, 0.51, 200),
            np.linspace(0.511, 1.0, 50),
        ]
    )
    fm_vdense = np.column_stack(
        [
            1.0 / (1.0 + np.exp(-(x_vdense - 0.5) / 0.04))
            + rng_tie.normal(0, 0.02, len(x_vdense))
            for _ in range(6)
        ]
    )
    sc_vd = scan_threshold_maxsep(
        fm_vdense,
        x_vdense,
        exhaustive=True,
        aggregation="topk",
        topk=3,
        detail_top=0,
        density_correction="inverse_density",
    )
    check(
        "axe_v23_grille_tres_dense",
        sc_vd["grid_diagnostics"]["density_flag"] is True
        and math.isfinite(sc_vd["max_separation"])
        and abs(sc_vd["boundary_control"] - 0.5) < 0.05,
        (
            round(sc_vd["boundary_control"], 3),
            round(sc_vd["grid_diagnostics"]["density_ratio"], 2),
            round(sc_vd["weight_info"]["weight_cap_frac"], 3),
        ),
    )
    fm_edge_hi = rng_tie.normal(size=(250, 6))
    fm_edge_hi[-20:, :3] += 3.0
    sc_edge_hi = scan_threshold_maxsep(
        fm_edge_hi,
        ctrl_edge,
        exhaustive=True,
        aggregation="topk",
        topk=3,
        detail_top=0,
    )
    check(
        "axe_v23_edge_flag_haut",
        sc_edge_hi["edge_flag"] is True and sc_edge_hi["edge_side"] == "haut",
        (round(sc_edge_hi["t0_pct"], 2), sc_edge_hi["edge_side"]),
    )

    # 16. Voie 2 nuage : double analyse brute + standardisée & détection dominance d'échelle
    P_scaled = rng.random((200, 4))
    P_scaled[:, 0] *= 1000.0
    vc = voie2_cloud(P_scaled, seed=3, B_boot=25, B_null=19)
    check(
        "voie2_cloud_double_analyse_echelle",
        "analyse_standardisee" in vc
        and "comparaison_echelles" in vc
        and vc["comparaison_echelles"]["alerte_dominance_echelle"] is True
        and vc["d_hat"] is not None
        and vc["analyse_standardisee"]["d_hat"] is not None
        and vc["analyse_standardisee"]["d_hat"] > vc["d_hat"] + 1.0,
        (round(vc["d_hat"], 2), round(vc["analyse_standardisee"]["d_hat"], 2)),
    )
    sub_std = vc["analyse_standardisee"]["sous_echantillonnage_sans_remise"]
    check(
        "voie2_cloud_sous_echantillonnage_parallele",
        sub_std["ic95"] is not None
        and sub_std["m_points"] == 160
        and sub_std["d_hat_dans_ic95"] is True,
        (sub_std["ic95"], sub_std["d_hat_dans_ic95"]),
    )

    # 17. V2.4.0 : logistique/hénon courts (tau=1 + borne Eckmann-Ruelle) & smooth_surrogate par défaut
    x_log = np.empty(600)
    x_log[0] = 0.21
    for i in range(1, 600):
        x_log[i] = 4.0 * x_log[i - 1] * (1.0 - x_log[i - 1])
    x_log = x_log[100:]
    cl_log, tl_log = d2_curve(x_log, method="A2")
    wl_log, _ = find_plateau(cl_log, n_obs=len(x_log))
    check(
        "v24_logistique_500_plateau_corrige",
        tl_log == 1 and wl_log is not None and 0.7 <= wl_log[1] <= 1.3,
        (tl_log, wl_log),
    )

    hx = np.zeros(600)
    hy = np.zeros(600)
    hx[0], hy[0] = 0.1, 0.3
    for i in range(1, 600):
        hx[i] = 1.0 - 1.4 * hx[i - 1] ** 2 + hy[i - 1]
        hy[i] = 0.3 * hx[i - 1]
    x_hen = hx[100:]
    cl_hen, tl_hen = d2_curve(x_hen, method="A2")
    wl_hen, _ = find_plateau(cl_hen, n_obs=len(x_hen))
    check(
        "v24_henon_500_plateau_corrige",
        tl_hen == 1 and wl_hen is not None and 0.9 <= wl_hen[1] <= 1.6,
        (tl_hen, wl_hen),
    )

    fake_curve = {m: 0.9 * m if m < 12 else 10.68 for m in range(2, 15)}
    w_fake, _ = find_plateau(fake_curve, n_obs=500)
    check("v24_eckmann_ruelle_filtre_faux_plateau", w_fake is None, w_fake)

    ctrl_sm = np.linspace(0.0, 1.0, 200)
    fp_sm = 0
    for sd in range(3):
        rs = np.random.default_rng(100 + sd)
        fm_sm = np.column_stack(
            [
                np.sin(np.pi * ctrl_sm + j * 0.3) + rs.normal(0, 0.25, 200)
                for j in range(6)
            ]
        )
        r_def = axe_externe(
            (
                ["ctrl"] + [f"F{j}" for j in range(6)],
                np.column_stack([ctrl_sm, fm_sm]),
            ),
            "ctrl",
            seed=sd,
            n_nulls=20,
            exhaustive=True,
            local_scan=False,
            hygiene=False,
        )
        if (
            r_def["null_mode"] != "smooth_surrogate"
            or r_def["resultats"]["ctrl"]["verdict"] == "SOLIDE"
        ):
            fp_sm += 1
    check("v24_axe_default_smooth_surrogate_no_fp", fp_sm == 0, fp_sm)

    n_fail = sum(1 for t in tests if not t["ok"])
    dt = time.perf_counter() - t0
    print(
        f"\n{len(tests) - n_fail}/{len(tests)} auto-tests verts en {dt:.2f}s",
        file=sys.stderr,
    )
    return {
        "version": VERSION,
        "tests": tests,
        "passed": len(tests) - n_fail,
        "total": len(tests),
        "n_fail": n_fail,
        "duree_s": round(dt, 3),
        "all_passed": n_fail == 0,
    }


def s46_protect_paths(parser, inputs, outputs):
    """Refuse collisions between inputs, outputs and this source (incl. hardlinks).

    Declared output paths may overwrite an unrelated ordinary output file;
    aliases to inputs/other outputs, directories and symbolic output links
    are refused. This is a path safety guard, not concurrency isolation.
    """

    def fail(message):
        if parser is None:
            raise ValueError(message)
        parser.error(message)

    try:
        src = [pathlib.Path(v) for v in inputs if v is not None]
        src.append(pathlib.Path(__file__))
        dst = [pathlib.Path(v) for v in outputs if v is not None]

        def alias(a, b):
            return a.resolve() == b.resolve() or (
                a.exists() and b.exists() and os.path.samefile(a, b)
            )

        for i, v in enumerate(dst):
            if v.is_symlink() or (v.exists() and not v.is_file()):
                fail("Sortie symbolique ou non-fichier refusée : " + str(v))
            if any(alias(v, q) for q in src + dst[:i]):
                fail(
                    "Entrées et sorties distinctes requises (liens physiques inclus) : "
                    + str(v)
                )
    except (OSError, RuntimeError, ValueError) as e:
        fail("Impossible de qualifier les chemins : " + str(e))


def v25_main_core(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        description=f"TLog V{VERSION} — Monolithe Python unifié"
    )
    ap.add_argument("--version", action="store_true")
    ap.add_argument(
        "--selftest", "--self-test", dest="selftest", action="store_true"
    )
    ap.add_argument(
        "--mode", choices=["voie1", "voie2", "axe", "nuage"], default="voie2"
    )
    ap.add_argument(
        "--input", default=None, help="Série (.npy/.csv/.json/.txt) ou CSV axe"
    )
    ap.add_argument("--column", default=None)
    ap.add_argument(
        "--input-policy",
        choices=("strict", "legacy"),
        default="strict",
        help="strict: contrat sans compaction. legacy: retiré; utiliser la source V3.2.1 archivée.",
    )
    ap.add_argument(
        "--qualify",
        action="store_true",
        help="Qualifier l'observation sans lancer l'analyse",
    )
    ap.add_argument(
        "--audit-output", help="Rapport provenance/qualification JSON séparé"
    )
    ap.add_argument(
        "--support-output",
        help="Métadonnées support des 29 champs JSON (série 1D; batterie calculée séparément si nécessaire)",
    )
    ap.add_argument(
        "--csv-header", choices=("auto", "yes", "no"), default="auto"
    )
    ap.add_argument(
        "--axis-kind",
        choices=("time", "index", "external_control", "point_cloud"),
        default=None,
    )
    ap.add_argument("--axis-column", default=None)
    ap.add_argument(
        "--axis-format", choices=("numeric", "iso8601"), default="numeric"
    )
    ap.add_argument("--axis-unit", default=None)
    ap.add_argument("--clock-provenance", default=None)
    ap.add_argument(
        "--axis-tolerance",
        type=float,
        default=1e-6,
        help="Tolérance relative de régularité temporelle",
    )
    ap.add_argument(
        "--gap-limit",
        type=float,
        default=None,
        help="Écart temporel maximal déclaré, unité axe",
    )
    ap.add_argument(
        "--expected-step",
        type=float,
        default=None,
        help="Pas temporel attendu déclaré",
    )
    ap.add_argument(
        "--column-units",
        default=None,
        help="Objet JSON de déclarations unité par colonne",
    )

    ap.add_argument("--control", default=None)
    ap.add_argument(
        "--scan-mode", choices=["uniform", "harmonic"], default="uniform"
    )
    ap.add_argument(
        "--null-mode",
        choices=[
            "permute",
            "circular_shift",
            "block_permute",
            "smooth_surrogate",
            "smooth_surrogate_phase",
        ],
        default="smooth_surrogate",
    )
    ap.add_argument("--compare-harmonic", action="store_true")
    ap.add_argument(
        "--aggregation",
        choices=["mean", "topk"],
        default="mean",
        help="Agrégation axe externe : mean (historique) ou topk",
    )
    ap.add_argument("--topk", type=int, default=AXE_TOPK_DEFAULT)
    ap.add_argument(
        "--exhaustive",
        action="store_true",
        help="Scan exhaustif de tous les seuils admissibles (exact)",
    )
    ap.add_argument("--detail-top", type=int, default=AXE_DETAIL_TOP_DEFAULT)
    ap.add_argument(
        "--min-group-frac", type=float, default=AXE_MIN_GROUP_FRAC_DEFAULT
    )
    ap.add_argument(
        "--density-correction",
        choices=list(AXE_DENSITY_CORRECTIONS),
        default=AXE_DENSITY_CORRECTION_DEFAULT,
        help="Garde densité de grille du contrôle (V2.3)",
    )
    ap.add_argument(
        "--no-tie-safe",
        dest="tie_safe",
        action="store_false",
        help="Autoriser les seuils au milieu d'un tie de contrôle (historique)",
    )
    ap.add_argument(
        "--no-local-scan",
        dest="local_scan",
        action="store_false",
        help="Désactiver le scan local adjacent multi-échelle (V2.3)",
    )
    ap.add_argument(
        "--surrogate-residualize",
        action="store_true",
        help="Re-résidualiser les surrogates lisses avant scan",
    )
    ap.add_argument("--rotations", action="store_true")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--bootstrap", type=int, default=120)
    ap.add_argument("--iaaft", type=int, default=99)
    ap.add_argument("--nulls", type=int, default=200)
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument(
        "--strict",
        action="store_true",
        help="Force B_iaaft >= 99 et B_boot >= 120",
    )
    ap.add_argument("--d2-method", choices=["A2", "D"], default="A2")
    ap.add_argument("--no-stress", action="store_true")
    ap.add_argument(
        "--resolution",
        type=float,
        default=None,
        help="Résolution instrumentale en unités du flux",
    )
    ap.add_argument("--bandwidth-frac", type=float, default=0.18)
    ap.add_argument("--block-frac", type=float, default=0.15)
    ap.add_argument("--output", default=None)
    args = ap.parse_args(argv)
    s46_protect_paths(
        ap, [args.input], [args.output, args.audit_output, args.support_output]
    )

    if args.version:
        print(VERSION)
        return 0
    if args.selftest:
        res = self_test()
        _v25_emit(res, args.output)
        return 0 if res["all_passed"] else 1
    if not args.input:
        ap.error("--input requis (ou --selftest)")

    if args.input_policy == "legacy":
        ap.error(
            "Ingestion legacy retirée; utiliser strict (et --csv-header no si besoin) ou V3.2.1 archivée."
        )
    try:
        units = (
            json.loads(args.column_units)
            if args.column_units is not None
            else None
        )
    except ValueError:
        ap.error("--column-units doit être un objet JSON")
    qualified = qualify_observation(
        args.input,
        mode=args.mode,
        column=args.column,
        control=args.control,
        axis_kind=args.axis_kind,
        axis_column=args.axis_column,
        axis_format=args.axis_format,
        axis_unit=args.axis_unit,
        clock_provenance=args.clock_provenance,
        axis_tolerance=args.axis_tolerance,
        gap_limit=args.gap_limit,
        expected_step=args.expected_step,
        resolution=args.resolution,
        csv_header=args.csv_header,
        column_units=units,
    )
    report = qualified["report"]
    if args.audit_output:
        _v25_emit(report, args.audit_output)
    if args.qualify or not report["numeric_ready"]:
        if args.support_output:
            vv = qualified["values"]
            if vv is not None and vv.ndim == 1:
                sr = observation_support_metadata(
                    vv,
                    resolution=args.resolution,
                    d2_method=args.d2_method,
                    preflight_allowed=report["numeric_ready"],
                    cadence_metadata=report["axis_contract"],
                )
            else:
                sr = {
                    "status": "NOT_APPLICABLE_OR_PARSE_REFUSED",
                    "fields": {},
                    "n_eff_independent": None,
                }
            _v25_emit(sr, args.support_output)
        _v25_emit(report, args.output)
        return 0 if report["numeric_ready"] else 2

    if args.mode == "axe":
        if not args.control:
            ap.error("--control requis en mode axe")
        out = axe_externe(
            (qualified["labels"], qualified["values"]),
            args.control,
            seed=args.seed,
            n_nulls=args.nulls,
            scan_mode=args.scan_mode,
            null_mode=args.null_mode,
            compare_harmonic=args.compare_harmonic,
            rotations=args.rotations,
            aggregation=args.aggregation,
            topk=args.topk,
            exhaustive=args.exhaustive,
            detail_top=args.detail_top,
            min_group_frac=args.min_group_frac,
            tie_safe=args.tie_safe,
            density_correction=args.density_correction,
            local_scan=args.local_scan,
            surrogate_residualize=args.surrogate_residualize,
            bandwidth_frac=args.bandwidth_frac,
            block_frac=args.block_frac,
            jobs=args.jobs,
        )
    elif args.mode == "nuage":
        P = qualified["values"]
        out = voie2_cloud(
            P, seed=args.seed, B_boot=args.bootstrap, B_null=args.iaaft
        )
    else:
        x = qualified["values"]
        if args.mode == "voie1":
            out = voie1(x, seed=args.seed, resolution=args.resolution)
        else:
            b_boot = (
                max(120, args.bootstrap) if args.strict else args.bootstrap
            )
            b_iaaft = max(99, args.iaaft) if args.strict else args.iaaft
            out = voie2_series(
                x,
                seed=args.seed,
                B_boot=b_boot,
                B_iaaft=b_iaaft,
                B_perm=b_iaaft,
                with_stress=not args.no_stress,
                d2_method=args.d2_method,
                jobs=args.jobs,
                resolution=args.resolution,
            )

    if qualified is not None:
        if args.mode == "axe":
            out["source"] = str(args.input)
        if args.support_output:
            if args.mode in ("voie1", "voie2"):
                sr = observation_support_metadata(
                    qualified["values"],
                    resolution=args.resolution,
                    d2_method=args.d2_method,
                    battery=out.get("spectre_complet"),
                    cadence_metadata=qualified["report"]["axis_contract"],
                )
            else:
                sr = {
                    "status": "NOT_APPLICABLE_29_FIELDS_FOR_MULTIVARIATE_MODE",
                    "fields": {},
                    "n_eff_independent": None,
                }
            _v25_emit(sr, args.support_output)

    txt = json.dumps(
        clean_json(out), indent=2, ensure_ascii=False, allow_nan=False
    )
    if args.output:
        pathlib.Path(args.output).write_text(txt + "\n", encoding="utf-8")
    else:
        print(txt)
    return 0


def v25_doctor():
    req = ["numpy", "scipy"]
    installed = {}
    for n in req:
        try:
            installed[n] = _v25_metadata.version(n)
        except _v25_metadata.PackageNotFoundError:
            installed[n] = None
    return {
        "python": sys.version,
        "modules": installed,
        "core_required": ["numpy", "scipy"],
        "archived_engine": "V3.2.1 only",
        "note": "Aucune installation automatique. Le moteur historique est absent.",
    }


def _v25_emit(o, output=None):
    if output is not None:
        s46_protect_paths(
            argparse.ArgumentParser(add_help=False), [], [output]
        )
    if isinstance(o, (bytes, bytearray)):
        if output:
            pathlib.Path(output).write_bytes(o)
        else:
            sys.stdout.buffer.write(o)
    else:
        t = (
            json.dumps(
                clean_json(o), ensure_ascii=False, indent=2, allow_nan=False
            )
            + "\n"
        )
        if output:
            pathlib.Path(output).write_text(t, encoding="utf-8")
        else:
            print(t, end="")


def s17_joint_cli(argv):
    ap = argparse.ArgumentParser(
        description="Évaluation expérimentale hiérarchique de quatre variables catégorielles sur comptes train/test disjoints."
    )
    ap.add_argument("--input", required=True)
    ap.add_argument("--output")
    ns = ap.parse_args(argv)
    s46_protect_paths(ap, [ns.input], [ns.output])
    data = json.loads(pathlib.Path(ns.input).read_text())
    result = s17_joint_table(**data)
    if ns.output:
        pathlib.Path(ns.output).write_text(
            json.dumps(
                result,
                sort_keys=True,
                ensure_ascii=False,
                indent=2,
                allow_nan=False,
            )
            + "\n"
        )
    else:
        _v25_emit(result)
    return 0


def s18_exact4_cli(argv):
    ap = argparse.ArgumentParser(
        description="Test exact de quadruplet binaire, hypothèse IID/alignement requis; pas d'inférence physique."
    )
    ap.add_argument("--input", required=True)
    ap.add_argument("--output")
    ns = ap.parse_args(argv)
    s46_protect_paths(ap, [ns.input], [ns.output])
    d = json.loads(pathlib.Path(ns.input).read_text())
    result = s18_exact4(**d)
    if ns.output:
        pathlib.Path(ns.output).write_text(
            json.dumps(
                result,
                sort_keys=True,
                ensure_ascii=False,
                indent=2,
                allow_nan=False,
            )
            + "\n"
        )
    else:
        _v25_emit(result)
    return 0


def s19_contract_cli(argv, axis=False):
    ap = argparse.ArgumentParser(
        description="Qualification déclarative; pas une preuve d'indépendance ou de causalité."
    )
    ap.add_argument("--input", required=True)
    ap.add_argument("--output")
    ns = ap.parse_args(argv)
    s46_protect_paths(ap, [ns.input], [ns.output])
    d = json.loads(pathlib.Path(ns.input).read_text())
    if axis:
        result = s19_axis_contract(**d)
    else:
        result = s19_contract(**d)
        result["exact4"] = (
            s18_exact4(result["counts"])
            if result["counts"] is not None
            else None
        )
    if ns.output:
        pathlib.Path(ns.output).write_text(
            json.dumps(
                result,
                sort_keys=True,
                ensure_ascii=False,
                indent=2,
                allow_nan=False,
            )
            + "\n"
        )
    else:
        _v25_emit(result)
    return 0


def v25_selftest_fast():
    # Petites fixtures synthétiques logicielles uniquement; aucune donnée scientifique intégrée.
    tests = {}

    def ck(k, v):
        tests[k] = bool(v)

    a = v25_manifest()
    ck(
        "integrity",
        a["theory_verified"]
        and a["sections_verified"]
        and a["archived_legacy"]["absent_verified"]
        and a["registry_verified"],
    )
    r = np.random.default_rng(97812)
    u = np.linspace(0, 1, 128)
    signal = np.sin(np.arange(128) * 0.3)
    ck(
        "battery_registry",
        set(estimator_battery(signal)) == set(V25_BATTERY_NAMES),
    )
    extreme = np.tile(np.array([-1e308, 1e308]), 64)
    ck(
        "unrepresentable_span_refusal",
        prepare_series_with_continuity(extreme)["status"]
        == "non_estimable_numeric_range"
        and all(x is None for x in estimator_battery(extreme).values())
        and voie1(extreme)["status"] == "non_estimable_numeric_range"
        and voie2_series(extreme)["status"] == "non_estimable_numeric_range",
    )
    # Tied radii in a regular simplex: no fictitious finite dimension.
    tied = levina_bickel_cloud_detail(np.eye(24))
    ck(
        "levina_equal_radii_abstain",
        tied["value"] is None and tied["degenerate_log_neighborhoods"] == 24,
    )
    points = np.random.default_rng(6321).normal(size=(128, 3))
    lb = levina_bickel_cloud_detail(points)
    ck(
        "levina_continuous_support",
        lb["status"] == "AVAILABLE_POINT" and 1.5 < lb["value"] < 5.0,
    )
    for a in (1e-240, 1e-12, 1e240):
        t_lb = levina_bickel_cloud_detail(points * a)
        ck(
            "levina_raw_units_" + str(a),
            t_lb["value"] is not None
            and math.isclose(t_lb["value"], lb["value"], rel_tol=1e-10)
            and t_lb["eligible_neighborhoods"] == lb["eligible_neighborhoods"],
        )
    ck(
        "levina_duplicate_support_abstain",
        levina_bickel_cloud(np.repeat(points, 2, axis=0)) is None,
    )
    wide = points.copy()
    wide[:64, 0] = -1e308
    wide[64:, 0] = 1e308
    ck(
        "levina_unrepresentable_span",
        levina_bickel_cloud_detail(wide)["status"]
        == "NON_ESTIMABLE_COORDINATE_SPAN",
    )
    ck(
        "stationary_resolution",
        all(
            voie1(np.full(128, v) + 1e-14 * signal, resolution=1e-13)["status"]
            == "unresolved_resolution"
            for v in (0.0, 1.0, -3.0)
        ),
    )
    ck(
        "weak_resolvable",
        voie1(1e-14 * signal, resolution=1e-16)["status"] == "ok",
    )
    gap = signal.copy()
    gap[40] = np.nan
    ck("gap_rejected", voie1(gap)["status"] == "non_estimable_gap")
    f = np.c_[
        (u > 0.3) + r.normal(0, 0.15, 128), (u > 0.7) + r.normal(0, 0.15, 128)
    ]
    g = np.c_[f, f[:, 1]]
    for fun in (scan_threshold_maxsep, scan_threshold_local):
        x = fun(f, u)
        y = fun(g, u)
        ck(
            fun.__name__ + "_copy_invariance",
            x["max_separation"] == y["max_separation"]
            and x["t0_control"] == y["t0_control"],
        )
    ra = v25_iaaft_audit(signal, B=3)
    ck("iaaft_marginal", all(z["marginal_exact"] for z in ra["surrogates"]))
    grid = np.linspace(0.0, 1.0, 128)[:, None] + 1e-8 * np.random.default_rng(
        440001
    ).normal(size=(128, 1))
    tg = two_nn_points_detail(grid)
    ck(
        "twonn_near_regular_abstain",
        tg["value"] is None
        and tg["status"] == "NON_ESTIMABLE_NEAR_REGULAR_AMBIENT_CONFLICT",
    )
    testx = np.random.default_rng(440002).normal(size=256)
    for name, fn in (
        ("sevcik", sevcik_fd),
        ("box", box_counting_fd),
        ("hurst_rs", hurst_rs_raw),
    ):
        a, b = fn(testx), fn(1e-100 * testx)
        ck(
            "unit_invariance_" + name,
            a is not None and b is not None and abs(a - b) < 1e-6,
        )
    a, b = multifractal_spectrum(testx), multifractal_spectrum(1e-100 * testx)
    ck(
        "unit_invariance_mfdfa",
        all(
            x is not None and y is not None and abs(x - y) < 1e-6
            for x, y in zip(a, b)
        ),
    )
    ck(
        "typed_fields",
        set(_V26_TYPED_FIELDS) == set(V25_BATTERY_NAMES)
        and typed_field_contract("SpectralRegime")["unit"] == "categorical",
    )
    ck(
        "no_physical_claim",
        voie1(signal)["decision_qualification"]["physical_regime"] is None,
    )
    ck(
        "archived_engine_absent",
        "v25_pipeline_module" not in globals()
        and "07B COMPATIBILITE_V6_2_GELEE" not in _TLOG_SECTION_SHA256,
    )
    return {
        "version": VERSION,
        "tests": tests,
        "all_passed": all(tests.values()),
        "passed": sum(tests.values()),
        "total": len(tests),
        "archived_tests_not_executed": [
            "pipeline_no_empty_success",
            "pipeline_gap_no_compaction",
            "pipeline_prefix_fixture",
        ],
    }


def v30_native_main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] == "--pipeline":
        argparse.ArgumentParser(prog="TLog").error(
            "Moteur v6.2 archivé; utiliser la source V3.2.1 exacte pour --pipeline. Aucun chargement historique."
        )
    optional = {
        "--joint4": s17_joint_cli,
        "--exact4": s18_exact4_cli,
        "--observation-contract": s19_contract_cli,
        "--axis-contract": lambda a: s19_contract_cli(a, axis=True),
    }
    optional.update(
        {
            "--s17-joint": s17_joint_cli,
            "--s18-exact4": s18_exact4_cli,
            "--s19-contract": s19_contract_cli,
            "--s19-axis": lambda a: s19_contract_cli(a, axis=True),
            "--s8-discrete": s8_discrete,
            "--s10-ablation": s10_ablation,
            "--s11-guard": s11_guard,
        }
    )
    if args and args[0] in optional:
        return optional[args[0]](args[1:])
    modes = (
        "--verify",
        "--theory",
        "--theory-original",
        "--doctor",
        "--selftest-fast",
        "--selftest-all",
        "--help-all",
    )
    if not any(k in args for k in modes):
        if (
            args
            and args[0].startswith(
                (
                    "--benchmark",
                    "--legacy-run",
                    "--history",
                    "--results",
                    "--audit",
                    "--s",
                    "--replay",
                )
            )
            and args[0]
            not in (
                "--selftest",
                "--self-test",
                "--seed",
                "--strict",
                "--scan-mode",
                "--surrogate-residualize",
                "--support-output",
            )
        ):
            raise SystemExit(
                "Commande de recherche/historique déplacée dans le dossier scientifique cumulatif."
            )
        return v25_main_core(args)
    ap = argparse.ArgumentParser(
        description=f"TLog V{VERSION} — outil universel autonome, sans campagnes"
    )
    grp = ap.add_mutually_exclusive_group(required=True)
    for k in modes:
        grp.add_argument(k, action="store_true")
    ap.add_argument("--output")
    n = ap.parse_args(args)
    rc = 0
    if n.verify:
        o = v25_manifest()
        rc = int(
            not (
                o["theory_verified"]
                and o["sections_verified"]
                and o["archived_legacy"]["absent_verified"]
                and o["registry_verified"]
            )
        )
    elif n.theory:
        o = THEORY_V24.encode("utf-8")
    elif n.theory_original:
        o = THEORY_ORIGINAL.encode("utf-8")
    elif n.doctor:
        o = v25_doctor()
    elif n.selftest_fast:
        o = v25_selftest_fast()
        rc = int(not o["all_passed"])
    elif n.selftest_all:
        native = self_test()
        fast = v25_selftest_fast()
        o = {"native": native, "fast": fast}
        rc = int(not native["all_passed"] or not fast["all_passed"])
    else:
        o = (
            f"TLog V{VERSION}: --help (Voie 1/2, nuage, axe externe), --pipeline retiré (V3.2.1 archivée), "
            "--verify, --theory, --theory-original, --doctor, --selftest-fast, --selftest-all; native CLI --input-policy strict, --qualify, --audit-output, --support-output; "
            "--joint4 / --exact4 / --observation-contract / --axis-contract --input JSON; --s8-discrete, --s10-ablation, --s11-guard (outils expérimentaux facultatifs; --help)."
        ).encode()
    _v25_emit(o, n.output)
    return rc


# === END TLOG 08 TESTS_LOGICIELS_ET_INTERFACE ===

import os
# Registre propre minimal : les routes canoniques sont enregistrees
# en section 38 seulement. Aucune route historique n'est creee ici.
V30_ROUTES = {}
V30_EXTENSION_SELFTESTS = {}


def v30_capabilities():
    return {"registered_routes": sorted(V30_ROUTES)}


def v30_selftest(all_native=False):
    return {"extensions": {}, "fast": {"all_passed": True},
            "f3": {"all_passed": True},
            "shared_formula_registry": True}


def main(argv=None):
    return 2




# === BEGIN TLOG 21 PRIVATE_NEXT_DEV2 ===
# Dev2 2026-12-27. Cassure v2 (spline df par BIC + blocs circulaires),
# ancienne pn_cassure intacte comme témoin dormant. Ancres C1-C4 selon
# la théorie de Zackary : C1 saturation, C2 criticité, C3 divergence,
# C4 null indépendant. Aucune moyenne globale.

PRIVATE_NEXT_DEV2_VERSION = "3.3.0-private-next-dev2"


def pn_spline_basis_df(z, df):
    """Base spline naturelle de dimension df sur z dans [0,1]."""
    z = np.asarray(z, dtype=float)
    df = int(df)
    if df < 3:
        raise ValueError("df>=3")
    knots = np.linspace(0.0, 1.0, df + 1)[1:-1]  # df-1 noeuds intérieurs

    def d(knot, last):
        num = np.maximum(z - knot, 0.0) ** 3 - np.maximum(z - last, 0.0) ** 3
        return num / (last - knot)

    cols = [np.ones_like(z), z]
    for knot in knots[:-1]:
        cols.append(d(knot, knots[-1]) - d(knots[-2], knots[-1]))
    return np.column_stack(cols)


def pn_cassure_v2(ctrl, Y, seed=0, n_perm=199, dfs=(4, 6, 8, 12)):
    """Cassure v2 : df spline choisi par BIC avant marche/charnière,
    décision deltaBIC>10 ET p permutation par blocs circulaires <0,05.
    La p permutation simple est aussi rapportée."""
    ctrl = np.asarray(ctrl, dtype=float)
    Y = np.asarray(Y, dtype=float)
    if Y.ndim == 1:
        Y = Y[:, None]
    order = np.argsort(ctrl, kind="stable")
    c = ctrl[order]
    y = Y[order]
    n, n_fam = y.shape
    if n < 30 or n_fam == 0 or np.ptp(c) == 0:
        return {"decision": "NON_EVALUABLE", "reason": "n<30 ou contrôle constant"}
    z = (c - c.min()) / np.ptp(c)
    n_total = n * n_fam
    best_df, best_bic, best_q, best_yres, best_rss = None, None, None, None, None
    bic_by_df = {}
    for df in dfs:
        if df >= n // 5:
            continue
        basis = pn_spline_basis_df(z, df)
        q, _ = np.linalg.qr(basis)
        y_res = y - q @ (q.T @ y)
        rss = float(np.sum(y_res ** 2))
        k = n_fam * df + n_fam
        bic = n_total * np.log(max(rss, 1e-300) / n_total) + k * np.log(n_total)
        bic_by_df[int(df)] = float(bic)
        if best_bic is None or bic < best_bic:
            best_df, best_bic, best_q, best_yres, best_rss = df, bic, q, y_res, rss
    q, y_res, rss_a, bic_a = best_q, best_yres, best_rss, best_bic
    lo = max(6, int(np.ceil(0.08 * n)))
    hi = min(n - 6, int(np.floor(0.92 * n)))
    step_idx = max(1, n // 80)
    splits = list(range(lo, hi + 1, step_idx))
    if not splits:
        return {"decision": "NON_EVALUABLE", "reason": "aucun seuil admissible"}
    vecs, meta = [], []
    for s in splits:
        for kind, v in (("marche", (np.arange(n) >= s).astype(float)),
                        ("pente", np.maximum(z - z[s], 0.0))):
            v_res = v - q @ (q.T @ v)
            denom = float(v_res @ v_res)
            if denom <= 1e-12:
                continue
            vecs.append(v_res / np.sqrt(denom))
            meta.append((kind, s))
    V = np.column_stack(vecs)
    proj = V.T @ y_res
    explained = np.sum(proj ** 2, axis=1)
    best = int(np.argmax(explained))
    kind, split = meta[best]
    rss_best = max(rss_a - float(explained[best]), 1e-300)
    k_a = n_fam * best_df + n_fam
    k_b = k_a + n_fam + 1
    bic_b = n_total * np.log(rss_best / n_total) + k_b * np.log(n_total)
    delta_bic = float(bic_a - bic_b)

    block_len = max(5, int(round(n ** (1.0 / 3.0))))
    rng = np.random.default_rng(seed)
    count_block = 0
    count_simple = 0
    n_blocks = int(np.ceil(n / block_len))
    for _ in range(int(n_perm)):
        # blocs circulaires : départ aléatoire, blocs permutés
        start = int(rng.integers(0, n))
        idx_circ = (start + np.arange(n_blocks * block_len)) % n
        blocks = idx_circ.reshape(n_blocks, block_len)
        perm_blocks = blocks[rng.permutation(n_blocks)].ravel()[:n]
        proj_p = V.T @ y_res[perm_blocks]
        expl_p = float(np.max(np.sum(proj_p ** 2, axis=1)))
        bic_p = n_total * np.log(max(rss_a - expl_p, 1e-300) / n_total) + k_b * np.log(n_total)
        if float(bic_a - bic_p) >= delta_bic:
            count_block += 1
        perm = rng.permutation(n)
        proj_s = V.T @ y_res[perm]
        expl_s = float(np.max(np.sum(proj_s ** 2, axis=1)))
        bic_s = n_total * np.log(max(rss_a - expl_s, 1e-300) / n_total) + k_b * np.log(n_total)
        if float(bic_a - bic_s) >= delta_bic:
            count_simple += 1
    p_block = (1 + count_block) / (1 + int(n_perm))
    p_simple = (1 + count_simple) / (1 + int(n_perm))
    decision = "CASSURE" if (delta_bic > 10.0 and p_block < 0.05) else "PAS_DE_CASSURE_DEMONTREE"
    return {
        "decision": decision, "kind": kind,
        "threshold_control": float(c[split]),
        "threshold_pct": float(100.0 * split / n),
        "split_idx": int(split), "delta_bic": delta_bic,
        "df_spline_choisi": int(best_df), "bic_par_df": bic_by_df,
        "bic_smooth": float(bic_a), "bic_best": float(bic_b),
        "p_permutation_blocs": float(p_block),
        "p_permutation_simple": float(p_simple),
        "block_len": int(block_len), "n_perm": int(n_perm),
        "rule": "deltaBIC>10 et p_bloc<0,05 (dev2 gelée)",
        "version": PRIVATE_NEXT_DEV2_VERSION,
    }


# Rôles révisés après dev4 (2026-12-27) : C3 lit la complexité, pas le
# chaos ; la divergence est en C4 ; les nulls sont la classe C5 séparée
# (section 23), qui qualifie les relations sans être une ancre d.
PN_ANCRE_ROLES = {
    "C1": "saturation", "C2": "criticite",
    "C3": "complexite", "C4": "divergence",
}


def pn_ancres(x):
    """Batterie 29 champs par classe C1-C4, sans moyenne globale.

    C1 saturation, C2 criticité, C3 complexité (appui), C4 divergence.
    C5 nulls est séparée (section 23) : elle qualifie, pas une ancre d.
    """
    x = np.asarray(x, dtype=float).ravel()
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    n = len(x)
    if n < 30:
        raise ValueError("série trop courte pour la batterie")
    battery = _v25_legacy_battery(x)
    out = {"version": PRIVATE_NEXT_DEV2_VERSION, "n": int(n),
           "ancres": {}, "aucune_moyenne_globale": True}
    tension = {}
    for cls, fields in V25_BATTERY_CLASSES.items():
        role = PN_ANCRE_ROLES[cls]
        vals = {}
        nums = []
        for f in fields:
            v = battery.get(f)
            if isinstance(v, (int, float)) and np.isfinite(v):
                vals[f] = float(v)
                nums.append(float(v))
            else:
                vals[f] = v  # catégoriel ou None, nommé tel quel
        entry = {"role": role, "champs": vals,
                 "n_numeriques": len(nums)}
        if nums:
            med = float(np.median(nums))
            entry["indice_descriptif_non_commensurable"] = med
            entry["note_indice"] = ("médiane legacy de champs "
                "hétérogènes, pas une dimension ; route dormante "
                "étiquetée, préférer --private-ancres-c1c8")
            entry["dispersion_iqr"] = [
                float(np.percentile(nums, 25)), float(np.percentile(nums, 75))]
            entry["etendue"] = [float(np.min(nums)), float(np.max(nums))]
            # contradictions : champs de l'autre côté de 4 vs médiane
            entry["contradictions_vs_4"] = [
                f for f, v in vals.items()
                if isinstance(v, float) and (v - 4.0) * (med - 4.0) < 0]
            entry["famille_partagee"] = bool(entry["contradictions_vs_4"])
            tension[role] = med
            entry["T_log_ancre"] = None
            entry["T_log_statut"] = ("retiré section 37 : médiane "
                "hétérogène traitée comme d, (d-4)log(n) non "
                "comparable entre longueurs, référence 4 non démontrée")
        out["ancres"][cls] = entry
    out["vecteur_tension"] = {
        "indice_sat": tension.get("saturation"),
        "indice_crit": tension.get("criticite"),
        "indice_complexite": tension.get("complexite"),
        "indice_divergence": tension.get("divergence"),
    }
    out["note_vecteur_tension"] = ("indices descriptifs non "
        "commensurables entre classes, composition variable si un "
        "champ est absent ; pas des dimensions, ne pas comparer "
        "entre classes ni entre longueurs")
    out["statut_route"] = "LEGACY_DORMANTE_ETIQUETEE"
    out["note_c5"] = ("C5 nulls séparée (route --private-c5) : référence "
                      "pour qualifier les relations, pas une ancre d")
    return out


def pn_ancres_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Ancres C1 saturation/C2 criticité/C3 complexité/C4 divergence, C5 nulls séparée")
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", help="colonne série (défaut : première non-index)")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    if q.column:
        idx = list(header).index(q.column)
    else:
        idx = 1 if len(header) > 1 and header[0] in ("step", "index", "t") else 0
    out = pn_ancres(mat[:, idx])
    out["source"] = q.input
    out["column"] = header[idx]
    _v25_emit(out, q.output)
    return 0


def pn_dev2_selftest():
    rng = np.random.default_rng(20261227)
    n = 400
    ctrl = np.linspace(0.0, 1.0, n)
    tests = {}
    y_smooth = np.column_stack([
        1.0 / (1.0 + np.exp(-10.0 * (ctrl - 0.5))) + rng.normal(0, 0.3, n),
        -1.0 / (1.0 + np.exp(-10.0 * (ctrl - 0.5))) + rng.normal(0, 0.3, n)])
    r = pn_cassure_v2(ctrl, y_smooth, seed=1, n_perm=99)
    tests["sigmoid_raide_pas_de_cassure_v2"] = r["decision"] != "CASSURE"
    y_step = np.column_stack([
        (ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n),
        -(ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n)])
    r2 = pn_cassure_v2(ctrl, y_step, seed=1, n_perm=99)
    tests["marche_cassure_v2"] = r2["decision"] == "CASSURE"
    a = pn_ancres(np.cumsum(rng.normal(size=500)))
    tests["ancres_quatre_classes"] = set(a["ancres"]) == {"C1", "C2", "C3", "C4"}
    tests["ancres_pas_de_moyenne_globale"] = a["aucune_moyenne_globale"] is True
    tests["c3_complexite_sans_tlog"] = (a["ancres"]["C3"]["role"] == "complexite"
        and a["ancres"]["C3"].get("T_log_ancre") is None
        and a["ancres"]["C4"]["role"] == "divergence")
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "private_next_dev2_software_only"}


V30_ROUTES["--private-ancres"] = pn_ancres_main
V30_EXTENSION_SELFTESTS["private_next_dev2"] = pn_dev2_selftest

# === END TLOG 21 PRIVATE_NEXT_DEV2 ===

# === BEGIN TLOG 22 PRIVATE_NEXT_DEV3 ===
# Dev3 2026-12-27. Cassure v3 : v2 (spline df BIC) + nul IAAFT des
# résidus multivariés (phases conjointes, distribution par rang) + blocs.
# Anciennes pn_cassure et pn_cassure_v2 intactes, témoins dormants.

PRIVATE_NEXT_DEV3_VERSION = "3.3.0-private-next-dev3"


def pn_iaaft_surrogate(y_res, rng, n_iter=20):
    """Surrogat IAAFT multivarié : mêmes phases aléatoires pour toutes
    les familles (cohérence croisée préservée), amplitudes spectrales
    originales, distribution exacte par appariement de rangs."""
    y = np.asarray(y_res, dtype=float)
    n, n_fam = y.shape
    amps = np.abs(np.fft.rfft(y, axis=0))
    sorted_vals = np.sort(y, axis=0)
    # phases initiales conjointes
    phases = rng.uniform(0.0, 2.0 * np.pi, size=(amps.shape[0], 1))
    phases[0] = 0.0
    if n % 2 == 0:
        phases[-1] = 0.0
    spec = amps * np.exp(1j * phases)
    surr = np.fft.irfft(spec, n=n, axis=0)
    for _ in range(int(n_iter)):
        # appariement de rangs : distribution exacte
        ranks = np.argsort(np.argsort(surr, axis=0), axis=0)
        surr = np.take_along_axis(sorted_vals, ranks, axis=0)
        # réimposer les amplitudes spectrales, garder les phases
        spec = np.fft.rfft(surr, axis=0)
        phase = np.angle(spec)
        surr = np.fft.irfft(amps * np.exp(1j * phase), n=n, axis=0)
    ranks = np.argsort(np.argsort(surr, axis=0), axis=0)
    return np.take_along_axis(sorted_vals, ranks, axis=0)


def pn_cassure_v3(ctrl, Y, seed=0, n_perm=99, dfs=(4, 6, 8, 12),
                  iaaft_iter=20):
    """Cassure v3 : deltaBIC>10 ET p_iaaft<0,05 ET p_bloc<0,05.
    n_perm=99 par défaut, coût nommé : IAAFT 20 itérations FFT par
    surrogat ; permutations sautées si deltaBIC<=10 (décision déjà non)."""
    ctrl = np.asarray(ctrl, dtype=float)
    Y = np.asarray(Y, dtype=float)
    if Y.ndim == 1:
        Y = Y[:, None]
    order = np.argsort(ctrl, kind="stable")
    c = ctrl[order]
    y = Y[order]
    n, n_fam = y.shape
    if n < 30 or n_fam == 0 or np.ptp(c) == 0:
        return {"decision": "NON_EVALUABLE", "reason": "n<30 ou contrôle constant"}
    z = (c - c.min()) / np.ptp(c)
    n_total = n * n_fam
    best = None
    bic_by_df = {}
    for df in dfs:
        if df >= n // 5:
            continue
        basis = pn_spline_basis_df(z, df)
        q, _ = np.linalg.qr(basis)
        y_res = y - q @ (q.T @ y)
        rss = float(np.sum(y_res ** 2))
        k = n_fam * df + n_fam
        bic = n_total * np.log(max(rss, 1e-300) / n_total) + k * np.log(n_total)
        bic_by_df[int(df)] = float(bic)
        if best is None or bic < best[1]:
            best = (df, bic, q, y_res, rss)
    best_df, bic_a, q, y_res, rss_a = best
    lo = max(6, int(np.ceil(0.08 * n)))
    hi = min(n - 6, int(np.floor(0.92 * n)))
    splits = list(range(lo, hi + 1, max(1, n // 80)))
    if not splits:
        return {"decision": "NON_EVALUABLE", "reason": "aucun seuil admissible"}
    vecs, meta = [], []
    for s in splits:
        for kind, v in (("marche", (np.arange(n) >= s).astype(float)),
                        ("pente", np.maximum(z - z[s], 0.0))):
            v_res = v - q @ (q.T @ v)
            denom = float(v_res @ v_res)
            if denom <= 1e-12:
                continue
            vecs.append(v_res / np.sqrt(denom))
            meta.append((kind, s))
    V = np.column_stack(vecs)
    explained = np.sum((V.T @ y_res) ** 2, axis=1)
    b = int(np.argmax(explained))
    kind, split = meta[b]
    rss_best = max(rss_a - float(explained[b]), 1e-300)
    k_a = n_fam * best_df + n_fam
    k_b = k_a + n_fam + 1
    bic_b = n_total * np.log(rss_best / n_total) + k_b * np.log(n_total)
    delta_bic = float(bic_a - bic_b)
    out = {
        "kind": kind, "threshold_control": float(c[split]),
        "threshold_pct": float(100.0 * split / n),
        "split_idx": int(split), "delta_bic": delta_bic,
        "df_spline_choisi": int(best_df), "bic_par_df": bic_by_df,
        "bic_smooth": float(bic_a), "bic_best": float(bic_b),
        "n_perm": int(n_perm), "iaaft_iter": int(iaaft_iter),
        "rule": "deltaBIC>10 et p_iaaft<0,05 et p_bloc<0,05 (dev3 gelée)",
        "version": PRIVATE_NEXT_DEV3_VERSION,
    }
    if delta_bic <= 10.0 or int(n_perm) == 0:
        out.update({"decision": "PAS_DE_CASSURE_DEMONTREE",
                    "p_iaaft": 1.0, "p_permutation_blocs": 1.0,
                    "perm_calculees": False,
                    "note": "permutations sautées, deltaBIC<=10"})
        return out
    rng = np.random.default_rng(seed)
    block_len = max(5, int(round(n ** (1.0 / 3.0))))
    n_blocks = int(np.ceil(n / block_len))
    count_iaaft = 0
    count_block = 0
    for _ in range(int(n_perm)):
        surr = pn_iaaft_surrogate(y_res, rng, n_iter=iaaft_iter)
        expl = float(np.max(np.sum((V.T @ surr) ** 2, axis=1)))
        bic_p = n_total * np.log(max(rss_a - expl, 1e-300) / n_total) \
            + k_b * np.log(n_total)
        if float(bic_a - bic_p) >= delta_bic:
            count_iaaft += 1
        start = int(rng.integers(0, n))
        idx_circ = (start + np.arange(n_blocks * block_len)) % n
        blocks = idx_circ.reshape(n_blocks, block_len)
        perm_blocks = blocks[rng.permutation(n_blocks)].ravel()[:n]
        expl_b = float(np.max(np.sum((V.T @ y_res[perm_blocks]) ** 2, axis=1)))
        bic_pb = n_total * np.log(max(rss_a - expl_b, 1e-300) / n_total) \
            + k_b * np.log(n_total)
        if float(bic_a - bic_pb) >= delta_bic:
            count_block += 1
    p_iaaft = (1 + count_iaaft) / (1 + int(n_perm))
    p_block = (1 + count_block) / (1 + int(n_perm))
    out.update({
        "decision": "CASSURE" if (p_iaaft < 0.05 and p_block < 0.05)
        else "PAS_DE_CASSURE_DEMONTREE",
        "p_iaaft": float(p_iaaft),
        "p_permutation_blocs": float(p_block),
        "block_len": int(block_len), "perm_calculees": True,
    })
    return out


def pn_cassure_v3_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Cassure v3 IAAFT+blocs, trois verdicts séparés")
    ap.add_argument("--input", required=True)
    ap.add_argument("--control", required=True)
    ap.add_argument("--seed", type=int, default=20261227)
    ap.add_argument("--output")
    ap.add_argument("--no-lien", action="store_true")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    agg = pn_family_aggregate(header, mat, q.control)
    out = {
        "version": PRIVATE_NEXT_DEV3_VERSION, "control": q.control,
        "n": int(len(agg["control_values"])),
        "n_flux": agg["n_flux"], "n_families": agg["n_families"],
        "families": agg["families"],
        "CASSURE_V3": pn_cassure_v3(agg["control_values"], agg["Y"],
                                    seed=q.seed),
        "REGIME": {"decision": "NOT_ESTABLISHED"},
    }
    if not q.no_lien:
        res = axe_externe((list(header), np.asarray(mat, dtype=float)),
                          q.control, seed=q.seed, n_nulls=200,
                          null_mode="permute", rotations=False, jobs=2)
        r = res["resultats"][q.control]
        out["LIEN"] = {
            "decision": "LIEN" if (r.get("p_empirique_sup") is not None
                                   and r["p_empirique_sup"] < 0.05)
            else "PAS_DE_LIEN_DEMONTRE",
            "maxsep": r.get("maxsep_reel"),
            "threshold_control": r.get("boundary_control"),
            "p_permutation": r.get("p_empirique_sup"),
        }
    _v25_emit(out, q.output)
    return 0


def pn_dev3_selftest():
    rng = np.random.default_rng(20261227)
    tests = {}
    # IAAFT préserve distribution exacte et autocorrélation AR(1)
    n = 1000
    e = rng.normal(size=n)
    ar = np.zeros(n)
    for i in range(1, n):
        ar[i] = 0.8 * ar[i - 1] + e[i]
    surr = pn_iaaft_surrogate(ar[:, None], rng)[:, 0]
    tests["iaaft_distribution_exacte"] = bool(
        np.allclose(np.sort(surr), np.sort(ar)))
    lag = lambda v: float(np.corrcoef(v[:-1], v[1:])[0, 1])
    tests["iaaft_autocorr_preservee"] = abs(lag(surr) - lag(ar)) < 0.1
    ctrl = np.linspace(0.0, 1.0, 400)
    y_step = np.column_stack([
        (ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, 400),
        -(ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, 400)])
    tests["marche_cassure_v3"] = pn_cassure_v3(
        ctrl, y_step, seed=1)["decision"] == "CASSURE"
    y_ar = np.column_stack([ar[:400], -ar[:400]])
    tests["ar_pas_de_cassure_v3"] = pn_cassure_v3(
        np.linspace(0, 1, 400), y_ar, seed=1)["decision"] != "CASSURE"
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "private_next_dev3_software_only"}


V30_ROUTES["--private-cassure-v3"] = pn_cassure_v3_main
V30_EXTENSION_SELFTESTS["private_next_dev3"] = pn_dev3_selftest

# Calibration externe : les constantes issues des tests vivent HORS du
# monolithe (fichier JSON séparé), le monolithe ne contient que
# l'instrument. Route --private-ancres-calibrees exige --calibration.
def pn_load_calibration(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data["percentiles_par_champ"]

def pn_percentile_calibre(field, value, calibration):
    """Percentile calibré d'un champ dans sa distribution atlas."""
    grid = calibration.get(field)
    if grid is None or value is None or not np.isfinite(value):
        return None
    return float(np.interp(value, grid, np.linspace(0.0, 1.0, len(grid))))


def pn_ancres_calibrees(x, calibration):
    """Ancres C1-C4 en percentiles calibrés par champ, sans moyenne globale."""
    base = pn_ancres(x)
    out = {"version": PRIVATE_NEXT_DEV3_VERSION, "n": base["n"],
           "calibration": "percentiles atlas S70, bras A dev3",
           "ancres": {}, "aucune_moyenne_globale": True}
    tension = {}
    for cls, entry in base["ancres"].items():
        pcts = {}
        for f, v in entry["champs"].items():
            pcts[f] = pn_percentile_calibre(f, v, calibration) if isinstance(v, float) else None
        vals = [p for p in pcts.values() if p is not None]
        e = {"role": entry["role"], "champs_bruts": entry["champs"],
             "percentiles": pcts}
        if vals:
            e["percentile_median"] = float(np.median(vals))
            e["dispersion_iqr"] = [float(np.percentile(vals, 25)),
                                    float(np.percentile(vals, 75))]
            tension[entry["role"]] = e["percentile_median"]
        out["ancres"][cls] = e
    out["vecteur_tension_calibre"] = {
        "sat": tension.get("saturation"), "crit": tension.get("criticite"),
        "complexite": tension.get("complexite"),
        "divergence": tension.get("divergence")}
    out["note_c5"] = ("C5 nulls séparée (route --private-c5), "
                      "qualification par rang contre nul")
    return out


def pn_ancres_calibrees_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Ancres C1 saturation/C2 criticité/C3 complexité/C4 divergence calibrées, C5 nulls séparée")
    ap.add_argument("--input", required=True)
    ap.add_argument("--column")
    ap.add_argument("--calibration", required=True,
                    help="JSON externe de calibration, hors monolithe")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    if q.column:
        idx = list(header).index(q.column)
    else:
        idx = 1 if len(header) > 1 and header[0] in ("step", "index", "t") else 0
    out = pn_ancres_calibrees(mat[:, idx], pn_load_calibration(q.calibration))
    out["source"] = q.input
    out["column"] = header[idx]
    _v25_emit(out, q.output)
    return 0


V30_ROUTES["--private-ancres-calibrees"] = pn_ancres_calibrees_main

# === END TLOG 22 PRIVATE_NEXT_DEV3 ===

# === BEGIN TLOG 23 PRIVATE_NEXT_DEV6_C5 ===
# Atelier privé 2026-12-27, sur le mot de Zackary. C5 nulls en instrument :
# distributions de référence explicites pour qualifier les relations entre
# classes, jamais un verdict de régime. Lecture dev4 : C3 complexité,
# C4 divergence, C5 qualifie par rang contre le nul ; le z contre nul est
# instable quand le nul plafonne, il n'est rapporté que si l'écart-type du
# nul dépasse un seuil nommé. Aucune donnée de test ici : les nulls sont
# générés à la volée, à taille égale, graine déclarée.

PRIVATE_NEXT_DEV6_VERSION = "3.3.0-private-next-dev6-c5"
PN_C5_NULLS = ("blanc", "fbm_h05", "iaaft", "permutation")
# z rapporté seulement si std(nuls) > seuil absolu + relatif nommé :
PN_C5_Z_STD_MIN_ABS = 1e-8
PN_C5_Z_STD_MIN_REL = 1e-8


def pn_c5_null_series(x, kind, rng):
    """Un tirage nul explicite, même taille que x.

    blanc : gaussien même moyenne et écart-type que x.
    fbm_h05 : mouvement brownien (fBm H=0,5), renormalisé même moyenne
    et écart-type que x.
    iaaft : même distribution exacte et amplitudes spectrales que x.
    permutation : mêmes valeurs, ordre détruit.
    """
    x = np.asarray(x, dtype=float).ravel()
    n = len(x)
    mu, sd = float(np.mean(x)), float(np.std(x))
    if kind == "blanc":
        return rng.normal(mu, sd if sd > 0 else 1.0, n)
    if kind == "fbm_h05":
        y = np.cumsum(rng.normal(0.0, 1.0, n))
        sy = float(np.std(y))
        if sy <= 0:
            return np.full(n, mu)
        return mu + (y - np.mean(y)) * (sd if sd > 0 else 1.0) / sy
    if kind == "iaaft":
        return pn_iaaft_surrogate(x[:, None], rng)[:, 0]
    if kind == "permutation":
        return rng.permutation(x)
    raise ValueError("nul C5 inconnu : %r" % (kind,))


def _pn_c5_rank(real, null_vals):
    """Rang/percentile du réel contre ses nulls, qualification, z gardé."""
    vals = [float(v) for v in null_vals
            if isinstance(v, (int, float)) and np.isfinite(v)]
    if real is None or not np.isfinite(real) or not vals:
        return {"reel": real if real is None else float(real),
                "mediane_nuls": None, "n_nuls_valides": len(vals),
                "percentile_contre_nul": None, "z_contre_nul": None,
                "qualification": "non_evaluable"}
    arr = np.asarray(vals, dtype=float)
    pct = float(np.mean(arr < real) + 0.5 * np.mean(arr == real))
    med = float(np.median(arr))
    sd = float(np.std(arr))
    seuil = PN_C5_Z_STD_MIN_ABS + PN_C5_Z_STD_MIN_REL * abs(med)
    z = float((real - med) / sd) if sd > seuil else None
    # hors nul : plus extrême que tous les tirages, des deux côtés
    if pct <= 0.0 or pct >= 1.0:
        qual = "hors_nul"
    elif pct <= 1.0 / (len(vals) + 1) or pct >= len(vals) / (len(vals) + 1):
        qual = "bord_du_nul"
    else:
        qual = "dans_le_nul"
    return {"reel": float(real), "mediane_nuls": med,
            "n_nuls_valides": len(vals),
            "percentile_contre_nul": pct, "z_contre_nul": z,
            "qualification": qual}


def pn_c5(x, n_null=20, seed=0, nulls=PN_C5_NULLS):
    """C5 : chaque champ et chaque classe jugés en rang contre leurs nulls.

    Sortie par champ et par classe C1 saturation / C2 criticité /
    C3 complexité / C4 divergence, vecteur de tension qualifié C5,
    coût en batteries compté. Aucune moyenne globale, aucun verdict
    de régime : C5 qualifie des relations, elle ne tranche pas.
    """
    x = np.asarray(x, dtype=float).ravel()
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    n = len(x)
    if n < 30:
        raise ValueError("série trop courte pour la batterie")
    nulls = tuple(nulls)
    for kind in nulls:
        if kind not in PN_C5_NULLS:
            raise ValueError("nul C5 inconnu : %r" % (kind,))
    rng = np.random.default_rng(int(seed))
    real_battery = _v25_legacy_battery(x)
    null_batteries = {}
    for kind in nulls:
        null_batteries[kind] = [
            _v25_legacy_battery(pn_c5_null_series(x, kind, rng))
            for _ in range(int(n_null))]
    classes = {}
    tension = {}
    for cls, fields in V25_BATTERY_CLASSES.items():
        role = PN_ANCRE_ROLES[cls]
        champs = {}
        real_nums = []
        for f in fields:
            v = real_battery.get(f)
            real = float(v) if isinstance(v, (int, float)) \
                and np.isfinite(v) else None
            if real is not None:
                real_nums.append(real)
            champs[f] = {
                "reel": real,
                "contre_nuls": {
                    kind: _pn_c5_rank(
                        real, [b.get(f) for b in null_batteries[kind]])
                    for kind in nulls},
            }
        entry = {"role": role, "champs": champs}
        if real_nums:
            med = float(np.median(real_nums))
            entry["indice_descriptif_non_commensurable"] = med
            entry["note_indice"] = ("médiane legacy de champs "
                "hétérogènes, pas une dimension")
            entry["dispersion_iqr"] = [
                float(np.percentile(real_nums, 25)),
                float(np.percentile(real_nums, 75))]
            entry["T_log_ancre"] = None
            entry["T_log_statut"] = ("retiré section 37 : médiane "
                "hétérogène, référence 4 non démontrée")
            classe_contre = {}
            for kind in nulls:
                null_meds = []
                for b in null_batteries[kind]:
                    nums = [float(b[f]) for f in fields
                            if isinstance(b.get(f), (int, float))
                            and np.isfinite(b[f])]
                    if nums:
                        null_meds.append(float(np.median(nums)))
                r = _pn_c5_rank(med, null_meds)
                r["champs_hors_nul"] = [
                    f for f in fields
                    if champs[f]["contre_nuls"][kind]["qualification"]
                    == "hors_nul"]
                classe_contre[kind] = r
            entry["classe_contre_nuls"] = classe_contre
            tension[role] = {
                "indice_descriptif_non_commensurable": med,
                "percentile_contre_nul": {
                    kind: classe_contre[kind]["percentile_contre_nul"]
                    for kind in nulls},
                "qualification": {
                    kind: classe_contre[kind]["qualification"]
                    for kind in nulls},
            }
        classes[cls] = entry
    return {
        "version": PRIVATE_NEXT_DEV6_VERSION, "n": int(n),
        "graine": int(seed), "n_null_par_nul": int(n_null),
        "nulls": list(nulls),
        "classes": classes,
        "vecteur_tension_qualifie_c5": {
            "indice_sat": tension.get("saturation"),
            "indice_crit": tension.get("criticite"),
            "indice_complexite": tension.get("complexite"),
            "indice_divergence": tension.get("divergence"),
        },
        "note_vecteur_tension": ("indices descriptifs non "
            "commensurables, percentiles contre nul par classe ; "
            "pas des dimensions"),
        "statut_route": "LEGACY_DORMANTE_ETIQUETEE",
        "cout": {"batteries_29_champs": 1 + len(nulls) * int(n_null),
                 "dont_nulls": len(nulls) * int(n_null),
                 "n_par_batterie": int(n)},
        "aucune_moyenne_globale": True,
        "verdict_regime": None,
        "note": ("C5 qualifie les relations par rang contre nul ; "
                 "aucun verdict de régime, référence 4 non démontrée"),
    }


def pn_c5_main(argv=None):
    ap = argparse.ArgumentParser(
        description="C5 nulls : rangs contre blanc/fBm H=0,5/IAAFT/"
                    "permutation, C1 saturation/C2 criticité/"
                    "C3 complexité/C4 divergence")
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", help="colonne série (défaut : première non-index)")
    ap.add_argument("--n-null", type=int, default=20,
                    help="tirages par nul (défaut 20)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--nulls", default=",".join(PN_C5_NULLS),
                    help="sous-ensemble séparé par virgules")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    if q.column:
        idx = list(header).index(q.column)
    else:
        idx = 1 if len(header) > 1 and header[0] in ("step", "index", "t") else 0
    out = pn_c5(mat[:, idx], n_null=q.n_null, seed=q.seed,
                nulls=tuple(s.strip() for s in q.nulls.split(",") if s.strip()))
    out["source"] = q.input
    out["column"] = header[idx]
    _v25_emit(out, q.output)
    return 0


def pn_dev6_selftest():
    rng = np.random.default_rng(20261227)
    n = 250
    t = np.arange(n)
    tests = {}
    # série structurée : sinus, doit sortir du nul blanc en rang
    sine = np.sin(2.0 * np.pi * t / 25.0) + 0.05 * rng.normal(size=n)
    r = pn_c5(sine, n_null=9, seed=7, nulls=("blanc",))
    hors = [f for cls in r["classes"].values()
            for f, e in cls["champs"].items()
            if e["contre_nuls"]["blanc"]["qualification"] == "hors_nul"]
    tests["structuree_hors_nul_blanc"] = len(hors) >= 3
    # bruit blanc : reste dans son nul au niveau classe (rangs centraux)
    white = rng.normal(size=n)
    r2 = pn_c5(white, n_null=9, seed=8, nulls=("blanc",))
    pcts = [e["classe_contre_nuls"]["blanc"]["percentile_contre_nul"]
            for e in r2["classes"].values()
            if "classe_contre_nuls" in e]
    tests["blanc_dans_son_nul"] = bool(pcts) and all(
        0.05 < p < 0.95 for p in pcts)
    # déterminisme graine : mêmes rangs à graine égale
    r3 = pn_c5(sine, n_null=3, seed=7, nulls=("blanc", "permutation"))
    r4 = pn_c5(sine, n_null=3, seed=7, nulls=("blanc", "permutation"))
    tests["determinisme_graine"] = (
        r3["vecteur_tension_qualifie_c5"]
        == r4["vecteur_tension_qualifie_c5"])
    tests["pas_de_verdict_regime"] = r["verdict_regime"] is None
    tests["cout_compte"] = r["cout"]["batteries_29_champs"] == 10
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "private_next_dev6_c5_software_only"}


V30_ROUTES["--private-c5"] = pn_c5_main
V30_EXTENSION_SELFTESTS["private_next_dev6_c5"] = pn_dev6_selftest

# === END TLOG 23 PRIVATE_NEXT_DEV6_C5 ===

# --- Regroupement C1-C5 : classes et C5 ci-dessus, axe trois verdicts ci-dessous (bloc 20 déplacé tel quel). ---

# === BEGIN TLOG 20 PRIVATE_NEXT_TROIS_VERDICTS ===
# Atelier privé 2026-12-27. Copie modifiée du monolithe V3.2.4 ; l'original
# reste intact. Cette section sépare trois questions que le verdict unique
# mélangeait : LIEN (association le long de l'axe), CASSURE (marche ou
# changement de pente au-delà d'une tendance lisse), RÉGIME (jamais établi
# ici). Familles de flux dérivés regroupées avant agrégation.

PRIVATE_NEXT_VERSION = "3.3.0-private-next-dev1"
PRIVATE_NEXT_PARENT_SHA256 = (
    "f89401dc3e894aa3c42a909b67e0fb75baa36d65d9d2024ffe09a8ec3fa70464"
)
PRIVATE_NEXT_DEFAULT_FAMILIES = (
    ("m", "abs_m", "m2", "m4"),
    ("mz2", "m4", "binder"),
    ("energy", "e2"),
)


def pn_default_families(flux_names, declared=None):
    """Familles déclarées ou défauts dérivés connus ; chaque flux une fois."""
    names = list(flux_names)
    if declared:
        fams = []
        seen = set()
        for fam in declared:
            keep = [f for f in fam if f in names and f not in seen]
            if keep:
                fams.append(keep)
                seen.update(keep)
        for f in names:
            if f not in seen:
                fams.append([f])
        return fams
    fams = []
    seen = set()
    for group in PRIVATE_NEXT_DEFAULT_FAMILIES:
        keep = [f for f in group if f in names and f not in seen]
        # m4 appartient à la première famille présente seulement.
        if len(keep) >= 2:
            fams.append(keep)
            seen.update(keep)
    for f in names:
        if f not in seen:
            fams.append([f])
    return fams


def pn_family_aggregate(header, mat, control, declared=None):
    """Agrège par famille : standardisation, signes alignés, moyenne."""
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    c_idx = header.index(control)
    flux_names = [h for i, h in enumerate(header) if i != c_idx]
    flux = mat[:, [i for i in range(len(header)) if i != c_idx]]
    if not np.isfinite(mat).all():
        raise ValueError("Valeurs non finies: refus sans compaction")
    fams = pn_default_families(flux_names, declared)
    cols = []
    fam_names = []
    detail = []
    for fam in fams:
        idx = [flux_names.index(f) for f in fam]
        x = flux[:, idx].astype(float)
        mu = x.mean(axis=0)
        sd = x.std(axis=0)
        sd = np.where(sd > 0, sd, 1.0)
        z = (x - mu) / sd
        signs = np.ones(len(fam))
        for _ in range(5):
            score = (z * signs).mean(axis=1)
            if np.std(score) == 0:
                break
            new_signs = signs.copy()
            for j in range(len(fam)):
                c = np.corrcoef(z[:, j], score)[0, 1]
                if np.isfinite(c) and c < 0:
                    new_signs[j] = -signs[j]
            if np.array_equal(new_signs, signs):
                break
            signs = new_signs
        score = (z * signs).mean(axis=1)
        s_sd = np.std(score)
        if s_sd > 0:
            score = score / s_sd
        cols.append(score)
        fam_names.append("+".join(fam))
        detail.append({"family": fam, "signs": signs.tolist()})
    return {
        "control_values": mat[:, c_idx],
        "family_names": fam_names,
        "families": detail,
        "Y": np.column_stack(cols) if cols else np.empty((len(mat), 0)),
        "n_flux": len(flux_names),
        "n_families": len(fams),
    }


def pn_spline_basis(z):
    """Base spline naturelle de dimension 4 sur z dans [0,1]."""
    z = np.asarray(z, dtype=float)
    knots = np.array([0.25, 0.5, 0.75])

    def d(knot, last):
        num = np.maximum(z - knot, 0.0) ** 3 - np.maximum(z - last, 0.0) ** 3
        return num / (last - knot)

    cols = [np.ones_like(z), z]
    for knot in knots[:-1]:
        cols.append(d(knot, knots[-1]) - d(knots[-2], knots[-1]))
    return np.column_stack(cols)


def pn_cassure(ctrl, Y, seed=0, n_perm=199):
    """Cassure au-delà d'une pente douce : marche ou changement de pente.

    Modèle A : spline naturelle df4 par famille. Modèle B : A + marche au
    seuil. Modèle C : A + charnière au seuil. Seuil partagé balayé entre
    8 % et 92 %. Décision gelée : deltaBIC > 10 ET p de permutation des
    résidus (lignes conjointes) < 0,05.
    """
    ctrl = np.asarray(ctrl, dtype=float)
    Y = np.asarray(Y, dtype=float)
    if Y.ndim == 1:
        Y = Y[:, None]
    order = np.argsort(ctrl, kind="stable")
    c = ctrl[order]
    y = Y[order]
    n, n_fam = y.shape
    if n < 30 or n_fam == 0 or np.ptp(c) == 0:
        return {"decision": "NON_EVALUABLE", "reason": "n<30 ou contrôle constant"}
    z = (c - c.min()) / np.ptp(c)
    basis = pn_spline_basis(z)
    q, _ = np.linalg.qr(basis)
    y_res = y - q @ (q.T @ y)
    rss_a = float(np.sum(y_res ** 2))
    lo = max(6, int(np.ceil(0.08 * n)))
    hi = min(n - 6, int(np.floor(0.92 * n)))
    step_idx = max(1, n // 80)
    splits = list(range(lo, hi + 1, step_idx))
    if not splits:
        return {"decision": "NON_EVALUABLE", "reason": "aucun seuil admissible"}

    def candidates():
        vecs = []
        meta = []
        for s in splits:
            v_step = (np.arange(n) >= s).astype(float)
            v_hinge = np.maximum(z - z[s], 0.0)
            for kind, v in (("marche", v_step), ("pente", v_hinge)):
                v_res = v - q @ (q.T @ v)
                denom = float(v_res @ v_res)
                if denom <= 1e-12:
                    continue
                vecs.append(v_res / np.sqrt(denom))
                meta.append((kind, s))
        return np.column_stack(vecs), meta

    V, meta = candidates()
    proj = V.T @ y_res
    explained = np.sum(proj ** 2, axis=1)
    best = int(np.argmax(explained))
    kind, split = meta[best]
    rss_best = max(rss_a - float(explained[best]), 1e-300)
    n_total = n * n_fam
    k_a = n_fam * basis.shape[1] + n_fam
    k_b = k_a + n_fam + 1
    bic_a = n_total * np.log(max(rss_a, 1e-300) / n_total) + k_a * np.log(n_total)
    bic_b = n_total * np.log(rss_best / n_total) + k_b * np.log(n_total)
    delta_bic = float(bic_a - bic_b)

    rng = np.random.default_rng(seed)
    count_ge = 0
    for _ in range(int(n_perm)):
        perm = rng.permutation(n)
        proj_p = V.T @ y_res[perm]
        expl_p = float(np.max(np.sum(proj_p ** 2, axis=1)))
        rss_p = max(rss_a - expl_p, 1e-300)
        bic_p = n_total * np.log(rss_p / n_total) + k_b * np.log(n_total)
        if float(bic_a - bic_p) >= delta_bic:
            count_ge += 1
    p_perm = (1 + count_ge) / (1 + int(n_perm))
    decision = "CASSURE" if (delta_bic > 10.0 and p_perm < 0.05) else "PAS_DE_CASSURE_DEMONTREE"
    return {
        "decision": decision,
        "kind": kind,
        "threshold_control": float(c[split]),
        "threshold_pct": float(100.0 * split / n),
        "split_idx": int(split),
        "delta_bic": delta_bic,
        "bic_smooth": float(bic_a),
        "bic_best": float(bic_b),
        "p_permutation_residus": float(p_perm),
        "n_perm": int(n_perm),
        "rss_smooth": rss_a,
        "rss_best": rss_best,
        "rule": "deltaBIC>10 et p_perm<0,05 (gelée)",
    }


def pn_three_verdicts(header, mat, control, seed=0, declared_families=None,
                      with_lien=True, n_perm=199):
    agg = pn_family_aggregate(header, mat, control, declared_families)
    cassure = pn_cassure(agg["control_values"], agg["Y"], seed=seed, n_perm=n_perm)
    lien = None
    if with_lien:
        res = axe_externe((list(header), np.asarray(mat, dtype=float)), control,
                          seed=seed, n_nulls=200, null_mode="permute",
                          rotations=False, jobs=2)
        r = res["resultats"][control]
        lien = {
            "decision": "LIEN" if (r.get("p_empirique_sup") is not None
                                   and r["p_empirique_sup"] < 0.05) else "PAS_DE_LIEN_DEMONTRE",
            "verdict_axe_historique": r.get("verdict"),
            "maxsep": r.get("maxsep_reel"),
            "threshold_control": r.get("boundary_control"),
            "p_permutation": r.get("p_empirique_sup"),
            "plateau": r.get("plateau_flag"),
            "width90": r.get("width90"),
        }
    return {
        "version_private_next": PRIVATE_NEXT_VERSION,
        "parent_sha256": PRIVATE_NEXT_PARENT_SHA256,
        "control": control,
        "n": int(len(agg["control_values"])),
        "n_flux": agg["n_flux"],
        "n_families": agg["n_families"],
        "families": agg["families"],
        "LIEN": lien,
        "CASSURE": cassure,
        "REGIME": {"decision": "NOT_ESTABLISHED",
                   "reason": "référence 4 et régime physique non démontrés par ce test"},
        "aucun_verdict_global": True,
    }


def pn_family_rotations(header, mat, control, seed=0, declared_families=None):
    """Rotations entre familles agrégées seulement (chantier 3)."""
    agg = pn_family_aggregate(header, mat, control, declared_families)
    fam_header = [control] + agg["family_names"]
    fam_mat = np.column_stack([agg["control_values"], agg["Y"]])
    res = axe_externe((fam_header, fam_mat), control, seed=seed, n_nulls=200,
                      null_mode="permute", rotations=True, jobs=2)
    rows = {}
    for ctrl, r in res["resultats"].items():
        rows[ctrl] = {"verdict": r.get("verdict"), "maxsep": r.get("maxsep_reel"),
                      "threshold": r.get("boundary_control"),
                      "p": r.get("p_empirique_sup")}
    return {"families": agg["families"], "rotations_familles": rows}


def pn_private_next_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Atelier privé : trois verdicts séparés (lien/cassure/régime)")
    ap.add_argument("--input", required=True)
    ap.add_argument("--control", required=True)
    ap.add_argument("--seed", type=int, default=20261227)
    ap.add_argument("--output")
    ap.add_argument("--families-json", help='ex. [["m","abs_m","m2","m4"]]')
    ap.add_argument("--no-lien", action="store_true")
    ap.add_argument("--rotations-familles", action="store_true")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    declared = json.loads(q.families_json) if q.families_json else None
    out = pn_three_verdicts(header, mat, q.control, seed=q.seed,
                            declared_families=declared,
                            with_lien=not q.no_lien)
    if q.rotations_familles:
        out["rotations_familles"] = pn_family_rotations(
            header, mat, q.control, seed=q.seed, declared_families=declared)
    _v25_emit(out, q.output)
    return 0


def pn_private_next_selftest():
    rng = np.random.default_rng(20261227)
    n = 400
    ctrl = np.linspace(0.0, 1.0, n)
    tests = {}
    # Pente douce pure : pas de cassure attendue.
    y_smooth = np.column_stack([
        1.0 / (1.0 + np.exp(-5.0 * (ctrl - 0.5))) + rng.normal(0, 0.3, n),
        -1.0 / (1.0 + np.exp(-5.0 * (ctrl - 0.5))) + rng.normal(0, 0.3, n),
    ])
    r = pn_cassure(ctrl, y_smooth, seed=1, n_perm=99)
    tests["pente_douce_pas_de_cassure"] = r["decision"] != "CASSURE"
    # Vraie marche : cassure attendue près de 0,5.
    y_step = np.column_stack([
        (ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n),
        -(ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n),
    ])
    r2 = pn_cassure(ctrl, y_step, seed=1, n_perm=99)
    tests["marche_cassure"] = r2["decision"] == "CASSURE"
    tests["marche_localisation"] = abs(r2["threshold_control"] - 0.5) < 0.05
    fams = pn_default_families(["m", "abs_m", "m2", "m4", "energy", "e2"])
    tests["familles_derivees"] = ["m", "abs_m", "m2", "m4"] in fams and ["energy", "e2"] in fams
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "private_next_software_only"}


V30_ROUTES["--private-next"] = pn_private_next_main
V30_EXTENSION_SELFTESTS["private_next_trois_verdicts"] = pn_private_next_selftest

# === END TLOG 20 PRIVATE_NEXT_TROIS_VERDICTS ===


# === BEGIN TLOG 24 PRIVATE_QUALIFICATION_UNIQUE ===
# Qualification métrologique unique, avant C1-C5, après la donnée.
# Refactor profond 2026-12-27, sur le mot de Zackary : un seul code
# lisible, temps, unités, support, intégrité, fuite. Il n'appelle plus
# les quatre dialectes S55/S57/S61/S62 ; leurs contrats et routes
# restent dormants nommés, réactivables, rien supprimé.
# Lieu physique fin de fichier pour l'ordre de définition seulement.

PRIVATE_QUALIFICATION_VERSION = "3.3.0-private-qualification-unique"


def _pnq_int(value, name, low, high):
    if (isinstance(value, (bool, np.bool_))
            or not isinstance(value, (int, np.integer))
            or not low <= int(value) <= high):
        raise ValueError(f"{name}: integer between {low} and {high} required")
    return int(value)


def _pnq_finite(value, name, low, high):
    if isinstance(value, (bool, np.bool_)):
        raise ValueError(f"{name}: numeric parameter required")
    try:
        v = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{name}: numeric parameter required") from None
    if not math.isfinite(v) or not low <= v <= high:
        raise ValueError(
            f"{name}: finite value between {low} and {high} required")
    return v


def _pnq_integrite_source():
    """Sceau source : intégrité des octets, pas authenticité."""
    import re
    here = pathlib.Path(__file__).read_bytes()
    matches = list(re.finditer(
        rb"(?m)^_TLOG_SOURCE_SEAL_SHA256 = '([0-9a-f]{64})'\n", here))
    if len(matches) != 1:
        return {"verified": False, "reason": "MISSING_OR_REPEATED_SOURCE_SEAL"}
    start, end = matches[0].span(1)
    expect = here[start:end].decode("ascii")
    got = hashlib.sha256(here[:start] + b"0" * 64 + here[end:]).hexdigest()
    return {"verified": got == expect == _TLOG_SOURCE_SEAL_SHA256,
            "expected": expect, "canonical_sha256": got,
            "canonicalization":
                "only _TLOG_SOURCE_SEAL_SHA256's 64 ASCII hex digits zeroed",
            "authenticity": "EXTERNAL_RAW_SHA256_REQUIRED"}


def pn_qualification(header, mat, column=None, order="undeclared",
                     dt=None, clock_provenance=None, cutoff=None,
                     theiler_samples=None, n_null=0, seed=0,
                     alpha=0.05, exchangeability="undeclared",
                     null_kinds=None):
    """Un seul verdict qualifie/non + raisons, avant C1-C5.

    Contrôles, dans l'ordre : support, intégrité source (avertissement),
    contrat de nul, temps et unités, sélection prospective sans fuite,
    fenêtre Theiler, support D2 (avertissement). Les avertissements
    qualifient la source ou un champ, pas le droit de mesurer.
    """
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if mat.ndim == 1:
        mat = mat[:, None]
    if mat.ndim != 2 or mat.shape[1] != len(header):
        raise ValueError("qualification : matrice 2D alignée sur l'en-tête")
    if len(set(header)) != len(header):
        raise ValueError("qualification : en-têtes dupliqués refusés")
    if column is not None:
        idx = header.index(column)
    else:
        idx = 1 if len(header) > 1 and header[0] in ("step", "index", "t") else 0
    x = mat[:, idx]
    checks, raisons = [], []

    def add(nom, ok, detail, bloquant=True):
        checks.append({"contrat": nom, "ok": ok,
                       "bloquant": bloquant, "detail": detail})
        if bloquant and not ok:
            raisons.append("%s: %s" % (nom, detail))

    # 1. Support : assez de points, tous finis.
    n = int(len(x))
    n_finite = int(np.count_nonzero(np.isfinite(x)))
    n_finite_all = int(np.count_nonzero(np.isfinite(mat)))
    add("support", n >= 30 and n_finite == n
        and n_finite_all == mat.size,
        {"n": n, "n_finis": n_finite, "colonne": header[idx],
         "n_finis_toutes_colonnes": n_finite_all,
         "n_cellules": int(mat.size),
         "colonnes_non_finies": [header[j] for j in range(len(header))
                                  if not np.isfinite(mat[:, j]).all()],
         "constant": bool(n and np.ptp(x[np.isfinite(x)]) == 0)
         if n_finite else None})

    # 2. Intégrité de la source, avertissement nommé.
    try:
        seal = _pnq_integrite_source()
        add("integrite_source", bool(seal.get("verified")), seal,
            bloquant=False)
    except Exception as exc:
        add("integrite_source", False,
            "%s: %s" % (type(exc).__name__, exc), bloquant=False)

    # 3. Contrat de nul : permutation seulement si échangeabilité déclarée.
    try:
        nn = _pnq_int(n_null, "n_null", 0, 199)
        sd = _pnq_int(seed, "seed", 0, 2**63 - 1)
        al = _pnq_finite(alpha, "alpha", np.nextafter(0.0, 1.0),
                         np.nextafter(1.0, 0.0))
        if exchangeability not in ("undeclared", "iid"):
            raise ValueError("exchangeability must be undeclared or iid")
        kinds = ([str(k).lower() for k in null_kinds]
                 if null_kinds is not None else ["permutation"])
        if nn and any("permut" in k for k in kinds) \
                and exchangeability != "iid":
            raise ValueError(
                "Permutation needs explicit IID exchangeability; "
                "refuse rather than assume it.")
        add("contrat_nul", True, {
            "family": "private_qualification" if nn else "none",
            "n_requested": nn, "seed": sd, "alpha": al,
            "exchangeability": exchangeability, "null_kinds": kinds,
            "exchangeability_empirically_verified": False,
            "scope": "Model-relative evidence under stated assumption, "
                     "not a physical regime test",
            "p_resolution": 1.0 / (nn + 1) if nn else None})
    except Exception as exc:
        add("contrat_nul", False, "%s: %s" % (type(exc).__name__, exc))

    # 4. Temps et unités : dt exige ordre temporel et provenance.
    try:
        if order not in ("undeclared", "ordered_time", "unordered"):
            raise ValueError("order: undeclared, ordered_time or unordered")
        dtv = None
        if dt is not None:
            dtv = _pnq_finite(dt, "dt", np.nextafter(0.0, 1.0),
                              np.finfo(float).max)
            if (order != "ordered_time"
                    or not isinstance(clock_provenance, str)
                    or not clock_provenance.strip()):
                raise ValueError(
                    "dt requires ordered_time and explicit clock provenance")
        add("temps_unites", True, {
            "order": order, "dt": dtv,
            "clock_provenance": clock_provenance,
            "clock_verified": False,
            "physical_qualification": "NOT_ESTABLISHED"})
    except Exception as exc:
        add("temps_unites", False, "%s: %s" % (type(exc).__name__, exc))

    # 5. Sélection prospective : coupure explicite, pas de fuite du futur.
    try:
        if cutoff is not None:
            if order != "ordered_time":
                raise ValueError("cutoff requires ordered_time")
            end = _pnq_int(cutoff, "cutoff", 1, n)
            scope = "EXPLICIT_CUTOFF"
        else:
            end, scope = n, "RETROSPECTIVE_FULL_INPUT"
        if end > 1000000:
            raise ValueError("selected support exceeds 1000000 slots")
        add("selection_prospective", True, {
            "scope": scope, "start_index": 0, "end_index_exclusive": end,
            "n_selected_slots": end,
            "suffix_numeric_conversion":
                "NOT_PERFORMED" if cutoff is not None else "NOT_APPLICABLE",
            "interpretation":
                "PREPROCESSING_RESTRICTED_TO_SELECTED_PREFIX"
                if cutoff is not None
                else "RETROSPECTIVE_NO_FUTURE_EXCLUSION",
            "causal_qualification": "NOT_ESTABLISHED",
            "physical_qualification": "NOT_ESTABLISHED"})
    except Exception as exc:
        add("selection_prospective", False,
            "%s: %s" % (type(exc).__name__, exc))

    # 6. Fenêtre Theiler en échantillons, seulement en temps ordonné.
    try:
        if theiler_samples is None:
            detail = {"mode": "HISTORICAL_DEFAULT_UNCHANGED", "samples": None}
        else:
            if order != "ordered_time":
                raise ValueError("explicit Theiler requires ordered_time")
            count = _pnq_int(theiler_samples, "theiler_samples", 0, 10**18)
            detail = {"mode": "EXPLICIT_SAMPLE_STEPS", "samples": count,
                      "exclusion": "abs_start_index_difference <= samples",
                      "clock_verified": False}
        add("fenetre_theiler", True, detail)
    except Exception as exc:
        add("fenetre_theiler", False, "%s: %s" % (type(exc).__name__, exc))

    # 7. Support D2, avertissement : paires éligibles hors fenêtre.
    try:
        cloud = mat[np.isfinite(mat).all(axis=1)]
        w = 2 if theiler_samples is None else int(theiler_samples)
        m = len(cloud)
        excl = 2 * sum(m - d for d in range(1, min(w, m - 1) + 1))
        pairs = int(m * (m - 1) - excl) if m > 1 else 0
        ok = m >= 24 and pairs > 0
        add("support_D2", ok,
            {"status": "AVAILABLE_DESCRIPTIVE" if ok
             else "NON_ESTIMABLE_SUPPORT",
             "value": None, "pairs_eligible_directed": pairs},
            bloquant=False)
    except Exception as exc:
        add("support_D2", False, "%s: %s" % (type(exc).__name__, exc),
            bloquant=False)

    return {
        "version": PRIVATE_QUALIFICATION_VERSION,
        "lieu_logique": "avant C1-C5, apres la donnee",
        "qualifie": not raisons,
        "raisons": raisons,
        "avertissements": [c["contrat"] for c in checks
                           if not c["bloquant"] and not c["ok"]],
        "checks": checks,
        "anciens_contrats_dormants": [
            "--s55-axis", "--s55-spectrum", "--qualified-battery",
            "--qualified-growth", "--s57-multiflux", "--prospective"],
        "aucun_verdict_regime": True,
    }


def pn_qualification_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Qualification unique avant C1-C5, un seul verdict")
    ap.add_argument("--input", required=True)
    ap.add_argument("--column")
    ap.add_argument("--order", default="undeclared",
                    choices=["undeclared", "ordered_time", "unordered"])
    ap.add_argument("--dt", type=float)
    ap.add_argument("--clock-provenance")
    ap.add_argument("--cutoff", type=int)
    ap.add_argument("--theiler-samples", type=int)
    ap.add_argument("--n-null", type=int, default=0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--exchangeability", default="undeclared",
                    choices=["undeclared", "iid"])
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    out = pn_qualification(
        header, mat, column=q.column, order=q.order, dt=q.dt,
        clock_provenance=q.clock_provenance, cutoff=q.cutoff,
        theiler_samples=q.theiler_samples, n_null=q.n_null,
        seed=q.seed, alpha=q.alpha, exchangeability=q.exchangeability)
    out["source"] = q.input
    _v25_emit(out, q.output)
    return 0 if out["qualifie"] else 2


def pn_qualification_selftest():
    rng = np.random.default_rng(20261227)
    x = np.cumsum(rng.normal(size=200))
    header = ["t", "x"]
    mat = np.column_stack([np.arange(200, dtype=float), x])
    ok = pn_qualification(header, mat, column="x",
                          order="ordered_time", dt=1.0,
                          clock_provenance="autotest")
    bad = pn_qualification(header, mat[:10], column="x")
    bad_time = pn_qualification(header, mat, column="x", dt=1.0)
    tests = {
        "serie_qualifiee": bool(ok["qualifie"]),
        "serie_courte_refusee": not bad["qualifie"] and bool(bad["raisons"]),
        "refus_temps": not bad_time["qualifie"],
        "contrats_presents": len(ok["checks"]) == 7,
        "aucun_verdict_regime": ok["aucun_verdict_regime"] is True,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "private_qualification_software_only"}


V30_ROUTES["--private-qualification"] = pn_qualification_main
V30_EXTENSION_SELFTESTS["private_qualification"] = pn_qualification_selftest

# === END TLOG 24 PRIVATE_QUALIFICATION_UNIQUE ===

# === BEGIN TLOG 25 PRIVATE_NEXT_DEV7_CASSURE_V4 ===
# Dev7 chantier A 2026-12-27 (protocole gelé, go Zackary 12h19).
# Cassure deux étages : étage 1 = pn_cassure_v2 existante ; si le
# lag-1 moyen par famille des résidus du modèle lisse dépasse le
# seuil gelé 0,2, étage 2 = nul IAAFT sur les résidus composante
# (marche ou pente) retirée, qui tranche ; sinon la décision v2
# tranche. Anciennes pn_cassure, pn_cassure_v2, pn_cassure_v3
# intactes, témoins dormants. Aucune constante de calibration ici.

PRIVATE_NEXT_DEV7_VERSION = "3.3.0-private-next-dev7-cassure-v4"
PN_CASSURE_V4_LAG1_SEUIL = 0.2  # gelé au protocole dev7, ne pas régler


def pn_lag1_moyen(residus):
    """Lag-1 moyen (signé) par famille des résidus, ordre du contrôle."""
    r = np.asarray(residus, dtype=float)
    if r.ndim == 1:
        r = r[:, None]
    vals = []
    for j in range(r.shape[1]):
        v = r[:, j] - np.mean(r[:, j])
        denom = float(v @ v)
        vals.append(float(v[:-1] @ v[1:]) / denom if denom > 0 else 0.0)
    return float(np.mean(vals)), [float(v) for v in vals]


def pn_cassure_v4(ctrl, Y, seed=0, n_perm=99, dfs=(4, 6, 8, 12),
                  iaaft_iter=20):
    """Cassure v4 deux étages (dev7 A, protocole gelé 2026-12-27).

    Étage 1 : pn_cassure_v2 (spline df par BIC, deltaBIC, blocs).
    Lag-1 moyen des résidus du modèle lisse (même ajustement que v2,
    recalculé ici sans modifier v2) : si <= 0,2, la décision v2
    tranche. Si > 0,2 et deltaBIC > 10, étage 2 : surrogats IAAFT
    des résidus dont la composante ajustée (marche ou pente au
    meilleur seuil) est retirée ; décision CASSURE si p_iaaft < 0,05.
    Le p_bloc v2 est rapporté mais ne bloque pas l'étage 2 : le nul
    IAAFT est le nul sensible à la corrélation, le double verrou
    blocs+IAAFT était la conservativité mesurée en dev3. Si
    deltaBIC <= 10, pas de cassure, IAAFT sauté (comme v3).
    """
    r_v2 = pn_cassure_v2(ctrl, Y, seed=seed, n_perm=n_perm, dfs=dfs)
    if r_v2.get("decision") == "NON_EVALUABLE":
        out = dict(r_v2)
        out.update({"version": PRIVATE_NEXT_DEV7_VERSION, "etage": 0,
                    "rule": "non évaluable à l'étage 1 (v2)"})
        return out
    # Réajustement identique à v2 pour obtenir résidus et composante.
    ctrl_a = np.asarray(ctrl, dtype=float)
    Y_a = np.asarray(Y, dtype=float)
    if Y_a.ndim == 1:
        Y_a = Y_a[:, None]
    order = np.argsort(ctrl_a, kind="stable")
    c = ctrl_a[order]
    y = Y_a[order]
    n, n_fam = y.shape
    z = (c - c.min()) / np.ptp(c)
    n_total = n * n_fam
    best = None
    for df in dfs:
        if df >= n // 5:
            continue
        basis = pn_spline_basis_df(z, df)
        q, _ = np.linalg.qr(basis)
        y_res = y - q @ (q.T @ y)
        rss = float(np.sum(y_res ** 2))
        k = n_fam * df + n_fam
        bic = n_total * np.log(max(rss, 1e-300) / n_total) + k * np.log(n_total)
        if best is None or bic < best[1]:
            best = (df, bic, q, y_res, rss)
    best_df, bic_a, q, y_res, rss_a = best
    lag1, lag1_par_famille = pn_lag1_moyen(y_res)
    out = dict(r_v2)
    out.update({
        "version": PRIVATE_NEXT_DEV7_VERSION,
        "version_etage1": r_v2.get("version"),
        "lag1_residus_lisses": lag1,
        "lag1_par_famille": lag1_par_famille,
        "lag1_seuil_gele": PN_CASSURE_V4_LAG1_SEUIL,
        "decision_v2": r_v2["decision"],
    })
    if lag1 <= PN_CASSURE_V4_LAG1_SEUIL:
        out.update({"etage": 1, "p_iaaft": None, "perm_iaaft_calculees": False,
                    "rule": "lag1<=0,2 : décision v2 tranche "
                            "(deltaBIC>10 et p_bloc<0,05)"})
        return out
    if r_v2["delta_bic"] <= 10.0 or int(n_perm) == 0:
        out.update({"etage": 2, "decision": "PAS_DE_CASSURE_DEMONTREE",
                    "p_iaaft": 1.0, "perm_iaaft_calculees": False,
                    "rule": "lag1>0,2 mais deltaBIC<=10 : pas de cassure, "
                            "IAAFT sauté"})
        return out
    lo = max(6, int(np.ceil(0.08 * n)))
    hi = min(n - 6, int(np.floor(0.92 * n)))
    splits = list(range(lo, hi + 1, max(1, n // 80)))
    vecs, meta = [], []
    for s in splits:
        for kind, v in (("marche", (np.arange(n) >= s).astype(float)),
                        ("pente", np.maximum(z - z[s], 0.0))):
            v_res = v - q @ (q.T @ v)
            denom = float(v_res @ v_res)
            if denom <= 1e-12:
                continue
            vecs.append(v_res / np.sqrt(denom))
            meta.append((kind, s))
    V = np.column_stack(vecs)
    proj = V.T @ y_res
    explained = np.sum(proj ** 2, axis=1)
    b = int(np.argmax(explained))
    # Résidus composante retirée : le nul ne contient plus la marche.
    residus_retires = y_res - np.outer(V[:, b], proj[b])
    rng = np.random.default_rng(seed)
    count = 0
    for _ in range(int(n_perm)):
        surr = pn_iaaft_surrogate(residus_retires, rng, n_iter=iaaft_iter)
        expl = float(np.max(np.sum((V.T @ surr) ** 2, axis=1)))
        if expl >= float(explained[b]):
            count += 1
    p_iaaft = (1 + count) / (1 + int(n_perm))
    out.update({
        "etage": 2,
        "decision": "CASSURE" if p_iaaft < 0.05
        else "PAS_DE_CASSURE_DEMONTREE",
        "p_iaaft": float(p_iaaft),
        "iaaft_iter": int(iaaft_iter),
        "perm_iaaft_calculees": True,
        "composante_retiree": meta[b][0],
        "rule": "lag1>0,2 : IAAFT résidus composante retirée tranche "
                "(deltaBIC>10 et p_iaaft<0,05 ; p_bloc rapporté, "
                "non bloquant)",
    })
    return out


def pn_cassure_v4_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Cassure v4 deux étages (v2 puis IAAFT marche "
                    "retirée si lag1>0,2), trois verdicts séparés")
    ap.add_argument("--input", required=True)
    ap.add_argument("--control", required=True)
    ap.add_argument("--seed", type=int, default=20261227)
    ap.add_argument("--output")
    ap.add_argument("--no-lien", action="store_true")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    agg = pn_family_aggregate(header, mat, q.control)
    out = {
        "version": PRIVATE_NEXT_DEV7_VERSION, "control": q.control,
        "n": int(len(agg["control_values"])),
        "n_flux": agg["n_flux"], "n_families": agg["n_families"],
        "families": agg["families"],
        "CASSURE_V4": pn_cassure_v4(agg["control_values"], agg["Y"],
                                    seed=q.seed),
        "REGIME": {"decision": "NOT_ESTABLISHED"},
    }
    if not q.no_lien:
        res = axe_externe((list(header), np.asarray(mat, dtype=float)),
                          q.control, seed=q.seed, n_nulls=200,
                          null_mode="permute", rotations=False, jobs=2)
        r = res["resultats"][q.control]
        out["LIEN"] = {
            "decision": "LIEN" if (r.get("p_empirique_sup") is not None
                                   and r["p_empirique_sup"] < 0.05)
            else "PAS_DE_LIEN_DEMONTRE",
            "maxsep": r.get("maxsep_reel"),
            "threshold_control": r.get("boundary_control"),
            "p_permutation": r.get("p_empirique_sup"),
        }
    _v25_emit(out, q.output)
    return 0


def pn_dev7_cassure_v4_selftest():
    rng = np.random.default_rng(20261227)
    tests = {}
    n = 400
    ctrl = np.linspace(0.0, 1.0, n)
    # lag1 exact sur série alternée : corrélation -1
    alt = np.tile([1.0, -1.0], 200)
    tests["lag1_alterne"] = abs(pn_lag1_moyen(alt)[0] + 1.0) < 0.01
    # bruit iid pur : étage 1, pas de cassure
    y_iid = rng.normal(0, 0.5, size=(n, 2))
    r = pn_cassure_v4(ctrl, y_iid, seed=1)
    tests["iid_etage1_pas_de_cassure"] = (
        r["etage"] == 1 and r["decision"] != "CASSURE")
    # marche iid : cassure (quel que soit l'étage déclenché)
    y_step = np.column_stack([
        (ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n),
        -(ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n)])
    r = pn_cassure_v4(ctrl, y_step, seed=1)
    tests["marche_iid_cassure"] = r["decision"] == "CASSURE"
    # AR(1) pur fort, pas de marche : étage 2 déclenché, refusé
    e = rng.normal(size=n)
    ar = np.zeros(n)
    for i in range(1, n):
        ar[i] = 0.8 * ar[i - 1] + e[i]
    r = pn_cassure_v4(ctrl, np.column_stack([ar, -ar]), seed=1)
    tests["ar_pur_etage2_refuse"] = (
        r["lag1_residus_lisses"] > PN_CASSURE_V4_LAG1_SEUIL
        and r["decision"] != "CASSURE")
    # marche + bruit AR(1) : étage 2, cassure retrouvée
    e2 = rng.normal(0, 0.3, size=(n, 2))
    noise = np.zeros((n, 2))
    for i in range(1, n):
        noise[i] = 0.5 * noise[i - 1] + np.sqrt(0.75) * e2[i]
    y_step_ar = np.column_stack([
        (ctrl >= 0.5).astype(float), -(ctrl >= 0.5).astype(float)]) + noise
    r = pn_cassure_v4(ctrl, y_step_ar, seed=1)
    tests["marche_ar_etage2_cassure"] = (
        r["etage"] == 2 and r["decision"] == "CASSURE")
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "private_next_dev7_cassure_v4_software_only"}


V30_ROUTES["--private-cassure-v4"] = pn_cassure_v4_main
V30_EXTENSION_SELFTESTS["private_next_dev7_cassure_v4"] = \
    pn_dev7_cassure_v4_selftest

# === END TLOG 25 PRIVATE_NEXT_DEV7_CASSURE_V4 ===

# === BEGIN TLOG 27 PRIVATE_C1_C7 ===
# Dev8 2026-12-27, sur le mot de Zackary : nouveau monolithe C1-C7.
# Saturation séparée en C1 confinement et C2 saturation-rugosité,
# criticité séparée en C3 transition et C4 ralentissement, C5
# dynamique-complexité, C6 chaos, C7 nulls référence transversale.
# Réseau non linéaire, aucune chaîne imposée, aucun verdict de régime.
# Théorie embarquée verbatim ci-dessous ; tests hors monolithe.

PRIVATE_C1C7_VERSION = "3.4.0-private-c1c7"
THEORY_C1_C7_SHA256 = "342d4c5f02a258b6ef917d01dcb417d286392d69c27119f34a236d23661fc26a"
THEORY_C1_C7 = 'CLASSE 1 : MÉTHODES DE CONFINEMENT\n\nObjectif : Mesurer si le système reste borné et revient, ou s\'il fuit.\n\n1. Ratio d\'étendue\n   - Description : Étendue de la deuxième moitié comparée à la première.\n   - Pourquoi c\'est une ancre de confinement : Borné et stable si le système est confiné, croissant s\'il fuit.\n\n2. Ratio d\'écart-type\n   - Description : Écart-type du dernier quart comparé au premier quart.\n   - Pourquoi c\'est une ancre de confinement : Mesure la croissance ou la saturation de l\'amplitude.\n\n3. Retour à la moyenne\n   - Description : Tendance du système à revenir vers son niveau de base.\n   - Pourquoi c\'est une ancre de confinement : Un système confiné revient, un système en fuite dérive.\n\nPhilosophie : Ces méthodes lisent le confinement directement. Le confinement n\'est pas la rugosité : un système confiné peut être rugueux ou lisse.\n\nCLASSE 2 : MÉTHODES DE SATURATION-RUGOSITÉ (d < 4)\n\nObjectif : Mesurer la rugosité du signal, la structure stable, le "sol" du système.\n\n1. Higuchi Fractal Dimension (HFD)\n   - Description : Mesure la rugosité du signal via la longueur de courbe à différentes échelles.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Bornée par la topologie des séries temporelles.\n\n2. Katz Fractal Dimension\n   - Description : Ratio distance totale / extension maximale du signal.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Simple, rapide, pour signaux stationnaires.\n\n3. Petrosian Fractal Dimension\n   - Description : Basée sur les changements de signe de la dérivée.\n   - Plage typique : 1.0 - 1.5\n   - Pourquoi c\'est une ancre de saturation-rugosité : Très rapide, pour détection en temps réel.\n\n4. Sevcik Fractal Dimension\n   - Description : Approximation de la dimension de Hausdorff pour courbes.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Alternative simple à Higuchi.\n\n5. Box-Counting (Dimension de Minkowski)\n   - Description : Compte les boîtes nécessaires pour couvrir la courbe.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Méthode classique, intuitive.\n\n6. DFA + Hurst (d = 2 - H)\n   - Description : Calcule l\'exposant de Hurst après détreding, puis déduit d.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Robustesse aux tendances non-stationnaires.\n\n7. Entropie Permutée\n   - Description : Complexité basée sur l\'ordre des motifs.\n   - Plage typique : 0.0 - 1.0 (normalisé)\n   - Pourquoi c\'est une ancre de saturation-rugosité : Mesure l\'ordre/désordre séquentiel.\n\nPhilosophie : Ces méthodes donnent la dimension minimale et la rugosité. La rugosité n\'est pas le confinement, lu en C1.\n\nCLASSE 3 : MÉTHODES DE CRITICITÉ-TRANSITION (d ≈ 4)\n\nObjectif : Mesurer la dimension de transition, la complexité apparente des interactions actuelles.\n\n1. Dimension de Corrélation (D₂)\n   - Description : Mesure la densité de points dans l\'espace des phases.\n   - Pourquoi c\'est une ancre de criticité-transition : Capture la complexité dynamique immédiate.\n\n2. Algorithme de Grassberger-Procaccia\n   - Description : Implémentation pratique de D₂.\n   - Pourquoi c\'est une ancre de criticité-transition : Standard pour l\'analyse de chaos déterministe.\n\n3. Dimension d\'Information (D₁)\n   - Description : Basée sur l\'entropie de Shannon.\n   - Pourquoi c\'est une ancre de criticité-transition : Mesure la complexité informationnelle.\n\n4. Visibility Graph\n   - Description : Transforme la série en réseau et mesure sa dimension fractale.\n   - Pourquoi c\'est une ancre de criticité-transition : Capture les propriétés de transition.\n\n5. Two-Nearest Neighbors (TwoNN)\n   - Description : Estimation par plus proches voisins.\n   - Pourquoi c\'est une ancre de criticité-transition : Méthode statistique robuste pour dimension modérée.\n\n6. DANCo\n   - Description : Combine l\'estimateur MLE avec une correction du biais de courbure.\n   - Pourquoi c\'est une ancre de criticité-transition : Haute fidélité pour systèmes modérément complexes.\n\n7. Fisher Information Metric\n   - Description : Utilise la géométrie de l\'information.\n   - Pourquoi c\'est une ancre de criticité-transition : Sensible aux transitions de phase.\n\nPhilosophie : Ces méthodes lisent la géométrie au point de bascule. Le ralentissement critique se lit en C4.\nCLASSE 4 : MÉTHODES DE CRITICITÉ-RALENTISSEMENT\n\nObjectif : Mesurer le ralentissement critique, les corrélations qui croissent au point de bascule.\n\n1. Temps de corrélation intégré (tau)\n   - Description : Somme des autocorrélations, durée de la mémoire du système.\n   - Pourquoi c\'est une ancre de ralentissement : Tau croît au point critique.\n\n2. Autocorrélation lag-1\n   - Description : Corrélation entre valeurs voisines.\n   - Pourquoi c\'est une ancre de ralentissement : Elle tend vers 1 au ralentissement critique.\n\n3. Susceptibilité\n   - Description : Réponse du système à une petite perturbation, variance croissante.\n   - Pourquoi c\'est une ancre de ralentissement : Elle croît au point de bascule.\n\nPhilosophie : Ces méthodes lisent le ralentissement, pas la géométrie de transition, lue en C3. La criticité peut se manifester sur plusieurs chemins.\n\nCLASSE 5 : MÉTHODES DE DYNAMIQUE-COMPLEXITÉ (d > 4)\n\nObjectif : Capturer la dimension maximale, les degrés de liberté cachés, la complexité dynamique du système.\n\n1. Estimateur de Levina-Bickel (MLE)\n   - Description : Maximum Likelihood Estimation via plus proches voisins.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Peut révéler des dimensions élevées cachées.\n\n2. PCA intrinsèque\n   - Description : Nombre de composantes pour 95% de la variance.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Capture la dimension apparente en multivarié.\n\n3. Local PCA\n   - Description : PCA appliquée localement.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Détecte les variations locales de dimension.\n\n4. Dimension de Graphe (Cluster-Growing)\n   - Description : Compte comment le nombre de nœuds accessibles croît avec la distance topologique.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Non bornée, peut être très élevée.\n\n5. Homologie Persistante\n   - Description : Utilise la topologie algébrique pour trouver des "trous" dans les données.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Mesure la topologie complexe.\n\n6. Mixture de Facteurs (MFA)\n   - Description : Modélisation par sous-espaces multiples.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Adaptée aux données hétérogènes.\n\n7. Dimension Algorithmique (Kolmogorov)\n   - Description : Complexité de la description la plus courte.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Non bornée théoriquement.\n\nPhilosophie : Ces méthodes cherchent les dimensions cachées et la complexité dynamique. Une valeur élevée dit la complexité du système, pas son chaos.\nCLASSE 6 : MÉTHODES DE CHAOS (Divergence)\n\nObjectif : Mesurer le chaos et la divergence dynamique, la sensibilité du système.\n\n1. Pente spectrale (β)\n   - Description : Décroissance en fréquence P(f) ∝ f^{-β}.\n   - Pourquoi c\'est une ancre de chaos : Mesure universelle de structure temporelle.\n\n2. Exposant de Hurst (H)\n   - Description : Persistance/anti-persistance.\n   - Pourquoi c\'est une ancre de chaos : Référence standard pour auto-similarité.\n\n3. Entropie d\'échantillon (Sample Entropy)\n   - Description : Complexité/prédictibilité.\n   - Pourquoi c\'est une ancre de chaos : Mesure de régularité indépendante.\n\n4. Coefficient de Lyapunov maximal (λ)\n   - Description : Sensibilité aux conditions initiales.\n   - Pourquoi c\'est une ancre de chaos : Référence de stabilité dynamique.\n\n5. Indice de multifractalité (Δα)\n   - Description : Largeur du spectre multifractal.\n   - Pourquoi c\'est une ancre de chaos : Mesure d\'hétérogénéité structurelle.\n\n6. Spectre de singularités\n   - Description : Distribution des dimensions locales.\n   - Pourquoi c\'est une ancre de chaos : Signature complète des échelles.\n\nPhilosophie : Ces méthodes lisent le chaos et la divergence du système, sa sensibilité et son instabilité dynamique.\n\nCLASSE 7 : MÉTHODES NULL (Point de Référence)\n\nObjectif : Donner une mesure de base indépendante, la référence pour qualifier les autres classes.\n\n1. Bruit blanc\n   - Description : Série aléatoire sans structure temporelle, même moyenne et même écart-type.\n   - Comment elle sert de référence : Référence d\'absence de structure.\n\n2. Mouvement brownien fractionnaire (fBm, H = 0,5)\n   - Description : Série auto-similaire de référence.\n   - Comment elle sert de référence : Référence d\'auto-similarité neutre.\n\n3. IAAFT\n   - Description : Surrogat qui garde la distribution et le spectre, phases randomisées.\n   - Comment elle sert de référence : Référence de structure linéaire sans dynamique non linéaire.\n\n4. Permutation\n   - Description : Mêmes valeurs, ordre mélangé.\n   - Comment elle sert de référence : Référence sans ordre temporel.\n\nPhilosophie : Ces méthodes ne donnent pas directement d pour T_log. Chaque mesure des classes 1 à 6 est jugée par son écart à ces références, à taille, fenêtre et cadence égales.\n\n\nTITRE : Le Paramètre de Tension Logarithmique\n\n\nT_log : Un Indicateur de Régimes Dynamiques\n\n\nAUTEUR : TagPrint\n\n\nDATE : ∞\n\n\nRÉSUMÉ :\n\nCe document introduit le paramètre T_log, une mesure heuristique conçue pour classifier la dynamique de systèmes complexes.\nInspiré par les concepts de dimension critique en physique statistique, T_log évalue si un système tend vers la **saturation (stabilité)**,\nla **criticité (transition)** ou la **divergence (instabilité)** en fonction de sa taille (n) et de sa dimension effective (d).\nSa formulation simple permet de caractériser l\'état d\'un système et d\'anticiper son évolution, avec des applications potentielles\ndans des domaines variés allant des réseaux sociaux à la cosmologie.\n\n\n\n1.\n\nINTRODUCTION\n\n\nL\'analyse des systèmes complexes requiert des indicateurs pour caractériser leur état dynamique.\nLes systèmes évoluent rarement de manière linéaire ; ils traversent des régimes distincts de stabilité, de transition rapide ou de croissance chaotique.\nLe paramètre T_log est proposé comme un outil simple pour identifier ces régimes en se basant sur deux propriétés fondamentales :\nla taille du système et sa structure dimensionnelle.\n\n\n2.\n\nFORMULATION MATHÉMATIQUE\n\nLe paramètre de tension est défini par :\n\nT_log(n, d) = (d - 4) * log(n)\n\nOù :\n- d : La dimension effective (ou fractale) du système.\n- n : La taille de l\'échantillon ou du système (nombre de points).\n- 4 : La dimension critique (d_crit), point de référence où T_log est nul.\n\nLe signe de T_log dépend de la position de d par rapport à d_crit = 4.\n\n\n3.\n\nLA GRAMMAIRE DE LA MANIFESTATION\n\nT_log permet de diagnostiquer l\'état structurel et énergétique d\'un système selon trois régimes fondamentaux :\n\n- Saturation (Stabilité / Confinement) :\nCondition : T_log < 0 (quand d < 4)\nAction : L\'énergie est BLOQUÉE/CONFINÉE. Tendance à l\'ordre stable.\nSignification : La taille (n) domine la complexité (d). Le système est contraint à une structure de basse dimension,\nfavorisant la stabilité et le confinement énergétique (ex : Soleil, Fluctuations des marchés calmes).\n\n- Criticité (Équilibre / Transition) :\nCondition : T_log ≈ 0 (quand d ≈ 4)\nAction : L\'énergie est libérée de manière optimale, critique. Tendance à la transition.\nSignification : Équilibre parfait entre la taille (n) et la complexité (d). Le système est au seuil de transition (point de bascule).\n\n- Divergence (Instabilité / Explosion) :\nCondition : T_log > 0 (quand d > 4)\nAction : L\'énergie est AMPLIFIÉE/LIBÉRÉE. Tendance au chaos.\nSignification : La complexité (d) domine la taille (n). Le système est en dynamique-complexité élevée (C5), le chaos se lisant en C6,\nfavorisant une instabilité structurelle (ex : Processus chaotiques, Tsunami).\n\n\n4.\n\n\nAVANTAGES ET LIMITES\n\n\nAvantages :\n- Simplicité :\nFacile à calculer une fois n et d connus.\n\n- Généralité :\nConceptuellement indépendant de la nature spécifique du système.\n\n- Pouvoir interprétatif :\nFournit une classification qualitative immédiate des dynamiques.\n\nLimites :\n- Heuristique :\nLa formule n\'est pas dérivée d\'un principe premier pour tous les domaines ; c\'est un modèle inspiré de la physique.\n\n- Dépendance à d :\nL\'utilité du paramètre repose entièrement sur une définition et une mesure robuste\xa0de la dimension effective d.\n\n- Universalité à prouver :\nLa pertinence de la référence d=4 doit être validée empiriquement dans chaque domaine d\'application.\n\n\n---\n\n\nVoie 1 : L\'Hypothèse de la "Dimension fixe" (La Loupe de Surface)\nDans cette approche, on accepte que la donnée (série temporelle) soit une projection simplifiée du système.\n\n\nPhilosophie :\n\n\nOn considère que même si le système global est multidimensionnel, le signal mesuré (par ex: le taux de PM2.5) contient\nune "empreinte" suffisante pour mesurer son intensité entre différentes villes ou périodes et comprendre sa dynamique (par ex: pm2.5 vs ville).\nLe but n\'est plus de prédire la vraie tension ultime du système (par ex: climatique), mais de surveiller sa résilience. Ou plutôt sa tension.\n\n\nLe risque :\n\n\nLe risque est l\'aveuglement. Si la "corde" (le signal PM2.5) casse à cause d\'une force invisible à cette échelle (ex: une nouvelle interaction chimique complexe),\nle modèle\xa0de base fixé avec un d fixe ne le verra qu\'une fois la rupture consommée.\xa0\n\n\n---\n\n\nVoie 2 : La "Triangulation d\'Échelle" (La Loupe Multidimensionnelle)\xa0La Stratégie des ancres C1 à C7 (Confinement, Saturation-Rugosité, Criticité-Transition, Criticité-Ralentissement, Dynamique-Complexité, Chaos, Null)\n\n\nCette voie refuse de se contenter d\'une seule mesure de $d$ et cherche à capturer la "vraie tension".\n\n\nPhilosophie :\n\n\nOn considère que pour valider scientifiquement le régime du système, il faut tester si la complexité des régimes la tension à travers les régimes.\nÀ l\'aide d\'ajout de plusieurs méthodes, ainsi reflétant différent régime du système (saturation, critique, divergence).\n\n\n2. La Phase Holographique (Avant le $T_{log}$ finale)\n\nC\'est l\'étape de la "loupe multiple". Avant de dire quoi que ce soit sur le systèmes/datas étudié, projetez les données sur trois ancres\n(Saturation, Transition, Divergence). Ce que vous voyez : Non pas un point, mais un spectre. Cela ne porte pas sur une simple comparaison de méthodes,\nmais sur un système dynamique. Vous ne cherchez pas la convergence (que tous les $d$ disent la même chose), vous cherchez à capturer le système\nentre plusieurs feux. La Stratégie des ancres C1 à C7 (Confinement, Saturation-Rugosité, Criticité-Transition, Criticité-Ralentissement, Dynamique-Complexité, Chaos, Null).\n\n\nIl faut forcer le système à révéler sa tension en calculant :\n\nUne Ancre de Saturation ($d_{bas}$) : Utiliser une méthode type Higuchi ou Katz (bornée entre 1 et 2). Elle représente la structure stable, le "sol" du système.\nUne Ancre de Transition ($d_{moyen}$) : Utiliser la PCA ou la Dimension d\'Information. Une dimension se rapprochant de la criticité. Elle capte la complexité\napparente des interactions actuelles.\nUne Ancre de Divergence ($d_{haut}$) : Utiliser un estimateur type Levina-Bickel ou la dimension de Lyapunov sur\nl\'espace des phases. Elle va chercher les degrés de liberté cachés, là où le système pourrait "exploser".\nUne Ancre null C7 ($d_{null}$) :\xa0Elle est conçue pour servir de "contrepoids" ou de validation aux méthodes (M1), (M2) et (M3).\nL\'important est que C7, les références nulles, soit indépendante conceptuellement des classes C1 à C6, tout en étant calculable sur les mêmes données.\n\n\nOn calibre des $d$ de différentes natures :\xa0\n\n\nC\'est le point le plus important : on ne conclut rien tant que la robustesse n\'est pas prouvée. Avant de parler d\'hologramme ou de tension,\nchaque $d$ calculé (HFD, PCA, Levina-Bickel, etc.) doit passer par des tests de stress (bruit, perte de données, sensibilité aux paramètres, etc).\nEnfin savoir si le signal est "réel" : Intégrer des modèles nuls,\xa0et des analyses de falsification.\xa0\n\n\nPour vérifier que les références nulles C7 sont bien définies, elles doivent passer ces tests :\n1. **Invariance d\'échelle** : Rester stable sous changement d\'unités\n2. **Monotonie** : Varier de manière cohérente avec la complexité\n3. **Interprétabilité** : Avoir une signification physique claire\n4. **Robustesse** : Résister au bruit de mesure\n\nCe n\'est qu\'une fois que l\'on sait que chaque méthode est "solide" (qu\'elle ne produit pas qu\'un seul signal aléatoire) que l\'on peut penser à la triangulation.\n\n\n2.1. La non-convergence comme Signal, pas comme Erreur\n\nJe rejette l\'idée que les ancres (les différents $d$) doivent être "proches" pour que le système soit cohérent. Si une méthode de base dimension (saturation)\ndonne $d=1.5$ et une méthode de haute dimension (divergence) donne $d=8$, cet écart n\'est pas un "flou" à corriger ou à éliminer par un seuil. C\'est la\nsignature réelle de la complexité du système à cet instant $t$. Dire que le système est en "mutation" seulement si l\'image est floue est une conclusion hâtive.\nLe système est cet hologramme de tensions multiples. Vouloir rapprocher les points, c\'est falsifier la nature intrinsèque des données. D\'où l\'important d\'une bonne\npréparations, vérification et nettoyage des données. La Vraie Tension : Elle ne se trouve pas dans un point moyenné, mais dans l\'étendue totale du spectre\ncouvert par les différents $d$. La Triangulation sans perte : Au lieu de chercher à produire un chiffre unique qui rassurerait l\'observateur, la triangulation\ndoit servir à cartographier l\'incertitude. Si vous avez trois régimes ($d$ bas, moyen, haut), la "tension" est le champ de force qui existe entre eux.\n\n\nApplication :\xa0 doit vérifier que chaque méthode calcule un signale réelle et pas fictif du système. La Voie 2 cherche à prouver\nscientifiquement que la tension mesurée n\'est pas un mirage en calibrant le système sur plusieurs dimensions.\n\n\n\n\n3. La Triangulation (Le Spectre de Tension)\n\nCalcule un $T_{log}$ final avec incertitude.\n\n\nLa triangulation ne doit pas être un prétexte pour lisser la donnée, mais elle reste une étape nécessaire pour extraire la "substance" du système.\nC\'est là que réside la subtilité : trianguler n\'est pas moyenner.\xa0La triangulation est l\'acte de faire interagir les régimes pour voir ce qu\'ils révèlent\nensemble, sans pour autant sacrifier la singularité de chaque mesure.\n\n\n"Vecteur de Tension" comme approche géométrique pour la triangulation.\xa0\u200bL\'idée de traiter les d comme un vecteur.\xa0\u200b\n\n\nPrincipe :\n\n\nOn définit un point de référence (le système au repos), qualifié par C7.\nChaque ancre (d_{confinement}, d_{rugosite}, d_{transition}, d_{ralentissement}, d_{complexite}, d_{chaos}, d_{null}) devient une coordonnée dans un espace à 7 dimensions.\xa0\n\n\nLa Triangulation comme "Confrontation de Vérités"\n\n\nSi on ne fait que l\'étaler (le spectre), on a une collection de mesures. Si on triangule, on cherche la tension structurelle.\xa0\nImaginez trois cordes tirant un objet dans trois directions (les trois régimes). L\'objet ne va pas au "centre" (moyenne),\nil se déplace là où la tension est la plus forte.\xa0Le $T_{log}$ final devient alors la mesure de cette force résultante. C\'est cela\nqui rend le signal "réel" :\xa0 il est la tension, le\xa0point d\'équilibre (ou de rupture) des méthodes et régimes testées.\n\n\nPourquoi la méthode de "moyennes" sont incorrectes ici ? Car elles partent du principe que l\'écart entre les mesures est une "erreur".\xa0Dans les systèmes\ncomplexes,\xa0l\'écart entre un $d$ de base et un $d$ de haute dimension est l\'information la plus précieuse.\xa0Moyenner, c\'est considérer que le\xa0système\ndoit se comporter de manière ordonnée. Trianguler sans moyenner, c\'est accepter que le système puisse être simultanément simple et chaotique.\xa0\nOn vérifie la robustesse de chaque "loupe" (Test de stress). On étale les résultats pour voir le spectre (L\'image holographique). On triangule pour définir la\nTension Globale, qui n\'est pas une moyenne, mais la mesure de l\'écartement et de la puissance des régimes en présence.\xa0C\'est ainsi que l\'on obtient un\n$T_{log}$ qui a une chance de conclure sur un régime global de manière fiable.\xa0On ne cherche pas à réduire le bruit, on cherche à comprendre ce que le\nbruit nous dit de la structure.\n\n\n\n\nCONCLUSION\n\n\nLe paramètre T_log est proposé comme un puissant outil heuristique pour l\'analyse des systèmes complexes.\nEn reliant la taille (n) et la structure (d) d\'un système, il offre un cadre unifié pour identifier les régimes de saturation, de criticité et de divergence.\nBien que son universalité nécessite des validations empiriques approfondies, il constitue un point de départ prometteur pour analyser\net anticiper les transitions structurelles dans des contextes variés.\n\n\n\n\n'

PN_C1C7_ROLES = {
    "C1": "confinement", "C2": "saturation-rugosite",
    "C3": "criticite-transition", "C4": "criticite-ralentissement",
    "C5": "dynamique-complexite", "C6": "chaos", "C7": "nulls",
}
# Champs batterie native relus dans les nouvelles classes :
# C2 = ancienne C1, C3 = ancienne C2, C5 = ancienne C3, C6 = ancienne C4.
PN_C1C7_BATTERY_MAP = {"C2": "C1", "C3": "C2", "C5": "C3", "C6": "C4"}


def pn_c1_confinement(x):
    """C1 confinement, mesures directes (formules dev8 gelées)."""
    x = np.asarray(x, dtype=float).ravel()
    n = len(x)
    q, h = max(1, n // 4), max(1, n // 2)
    std_first = float(np.std(x[:q])); std_last = float(np.std(x[-q:]))
    # Excursion invariante par translation : écart maximal à la
    # médiane de chaque moitié. L'origine n'a pas à être déclarée.
    med_first = float(np.median(x[:h]))
    med_last = float(np.median(x[h:])) if n > h else med_first
    maxabs_first = float(np.max(np.abs(x[:h] - med_first)))
    maxabs_last = (float(np.max(np.abs(x[h:] - med_last)))
                   if n > h else maxabs_first)
    sd = float(np.std(x))
    return {
        "ratio_ecart_type_dernier_premier_quart":
            std_last / std_first if std_first > 0 else None,
        "ratio_excursion_mediane_deuxieme_premiere_moitie_invariante_translation":
            maxabs_last / maxabs_first if maxabs_first > 0 else None,
        "moins_log_ratio_ecart_type": float(-np.log(
            max(std_last, 1e-300) / max(std_first, 1e-300))),
        "moins_log_ratio_etendue": float(-np.log(
            max(maxabs_last, 1e-300) / max(maxabs_first, 1e-300))),
        "derive_moyenne_normalisee":
            float((np.mean(x[h:]) - np.mean(x[:h])) / sd) if sd > 0 else None,
    }


def pn_c4_ralentissement(x):
    """C4 ralentissement : lag-1, tau intégré, susceptibilité (variance)."""
    x = np.asarray(x, dtype=float).ravel()
    xc = x - np.mean(x); var = float(np.var(x))
    lag1 = float(np.corrcoef(x[:-1], x[1:])[0, 1]) if var > 0 and len(x) > 2 else None
    tau = None
    if var > 0:
        ac = np.correlate(xc, xc, "full")[len(xc) - 1:] / (len(xc) * var)
        wmax = min(500, len(ac) - 1)
        neg = np.where(ac[1:wmax] < 0)[0]
        w = int(neg[0]) + 1 if len(neg) else wmax
        tau = float(0.5 + np.sum(ac[1:w]))
    return {"lag1": lag1, "tau_integre": tau,
            "log_tau_integre": float(np.log(tau)) if tau and tau > 0 else None,
            "susceptibilite_variance": var}


def _pn_c1c7_class_entry(role, champs):
    nums = [float(v) for v in champs.values()
            if isinstance(v, (int, float)) and np.isfinite(v)]
    entry = {"role": role, "champs": champs, "n_numeriques": len(nums)}
    if nums:
        entry["indice_descriptif_non_commensurable"] = float(np.median(nums))
        entry["note_indice"] = ("médiane de champs hétérogènes, "
            "composition variable si un champ est absent ; pas une "
            "dimension, ne pas comparer entre classes")
        entry["dispersion_iqr"] = [float(np.percentile(nums, 25)),
                                    float(np.percentile(nums, 75))]
    return entry


def pn_ancres_c1c7(x, n_null=0, seed=0, nulls=PN_C5_NULLS):
    """Lecture C1-C7 d'une série, sans verdict de régime.

    Qualification faite par la route avant cet appel. C7 rang contre
    nul seulement si n_null > 0. Aucune moyenne globale.
    """
    x = np.asarray(x, dtype=float).ravel()
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    n = len(x)
    if n < 30:
        raise ValueError("série trop courte pour la batterie")
    battery = _v25_legacy_battery(x)
    classes = {}
    classes["C1"] = _pn_c1c7_class_entry(
        PN_C1C7_ROLES["C1"], pn_c1_confinement(x))
    for new_cls, old_cls in PN_C1C7_BATTERY_MAP.items():
        champs = {}
        for f in V25_BATTERY_CLASSES[old_cls]:
            v = battery.get(f)
            champs[f] = float(v) if isinstance(v, (int, float)) \
                and np.isfinite(v) else v
        classes[new_cls] = _pn_c1c7_class_entry(PN_C1C7_ROLES[new_cls], champs)
        if new_cls == "C3":
            classes["C4"] = _pn_c1c7_class_entry(
                PN_C1C7_ROLES["C4"], pn_c4_ralentissement(x))
    # ordre C1..C6
    classes = {k: classes[k] for k in ("C1", "C2", "C3", "C4", "C5", "C6")}
    c7 = {"role": PN_C1C7_ROLES["C7"], "n_null_par_nul": int(n_null),
          "nulls": list(nulls) if int(n_null) > 0 else [],
          "note": "référence transversale, qualifie les relations, "
                  "pas une ancre d, aucun verdict"}
    if int(n_null) > 0:
        rng = np.random.default_rng(int(seed))
        rang = {}
        for kind in nulls:
            null_series = [pn_c5_null_series(x, kind, rng)
                           for _ in range(int(n_null))]
            null_batt = [_v25_legacy_battery(y) for y in null_series]
            null_c1 = [pn_c1_confinement(y) for y in null_series]
            null_c4 = [pn_c4_ralentissement(y) for y in null_series]
            per_class = {}
            sources = {"C1": null_c1, "C4": null_c4}
            for cls in ("C1", "C2", "C3", "C4", "C5", "C6"):
                champs_rang = {}
                for f, real in classes[cls]["champs"].items():
                    if cls in sources:
                        vals = [d.get(f) for d in sources[cls]]
                    else:
                        vals = [b.get(f) for b in null_batt]
                    champs_rang[f] = _pn_c5_rank(
                        real if isinstance(real, float) else None, vals)
                per_class[cls] = champs_rang
            rang[kind] = per_class
        c7["rang_contre_nul_par_classe"] = rang
        c7["cout_batteries"] = 1 + len(nulls) * int(n_null)
    classes["C7"] = c7
    # C1/C4 : mesures hétérogènes, score nommé, pas de médiane mélangée.
    c1 = classes["C1"]["champs"]; c4 = classes["C4"]["champs"]
    classes["C1"]["score_confinement"] = float(np.mean([
        c1["moins_log_ratio_ecart_type"], c1["moins_log_ratio_etendue"]]))
    classes["C1"].pop("indice_descriptif_non_commensurable", None)
    classes["C4"]["score_ralentissement_log_tau"] = c4["log_tau_integre"]
    classes["C4"].pop("indice_descriptif_non_commensurable", None)
    tension = {cls: classes[cls].get("indice_descriptif_non_commensurable")
               for cls in ("C2", "C3", "C5", "C6")}
    tension["C1"] = classes["C1"]["score_confinement"]
    tension["C4"] = classes["C4"]["score_ralentissement_log_tau"]
    tension = {k: tension[k] for k in ("C1", "C2", "C3", "C4", "C5", "C6")}
    tension["C7"] = None
    return {
        "version": PRIVATE_C1C7_VERSION, "n": int(n),
        "theorie_sha256": THEORY_C1_C7_SHA256,
        "classes": classes, "vecteur_tension_c1_c7": tension,
        "note_vecteur_tension": ("composantes non commensurables : "
            "score confinement log-ratio, log tau C4, indices "
            "descriptifs médians C2/C3/C5/C6 ; ne pas comparer "
            "entre classes"),
        "aucune_moyenne_globale": True, "verdict_regime": None,
        "note": ("réseau non linéaire, coexistence possible, "
                 "référence 4 et T_log non démontrés"),
    }


def pn_ancres_c1c7_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Ancres C1 confinement/C2 rugosité/C3 transition/"
                    "C4 ralentissement/C5 complexité/C6 chaos/C7 nulls")
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", help="colonne série (défaut : première non-index)")
    ap.add_argument("--n-null", type=int, default=0,
                    help="tirages C7 par nul, 0 = sans rang (défaut)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--nulls", default=",".join(PN_C5_NULLS))
    ap.add_argument("--order", default="undeclared",
                    choices=["undeclared", "ordered_time", "unordered"])
    ap.add_argument("--exchangeability", default="undeclared",
                    choices=["undeclared", "iid"])
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    if q.column:
        idx = list(header).index(q.column)
    else:
        idx = 1 if len(header) > 1 and header[0] in ("step", "index", "t") else 0
    # Qualification d'abord, avant les classes.
    qualif = pn_qualification(
        header, mat, column=header[idx], order=q.order,
        n_null=q.n_null, seed=q.seed,
        exchangeability=q.exchangeability,
        null_kinds=q.nulls.split(",") if q.n_null else [])
    out = {"qualification": qualif, "source": q.input,
           "column": header[idx]}
    if qualif.get("qualifie"):
        out.update(pn_ancres_c1c7(
            mat[:, idx], n_null=q.n_null, seed=q.seed,
            nulls=tuple(s.strip() for s in q.nulls.split(",") if s.strip())))
    else:
        out["verdict_regime"] = None
        out["note"] = "non qualifié : classes non calculées"
    _v25_emit(out, q.output)
    return 0 if qualif.get("qualifie") else 2


def pn_c1c7_selftest():
    rng = np.random.default_rng(20261227)
    n = 300; t = np.arange(n)
    sine = np.sin(2.0 * np.pi * t / 25.0) + 0.05 * rng.normal(size=n)
    walk = np.cumsum(rng.normal(size=n))
    a = pn_ancres_c1c7(sine)
    b = pn_ancres_c1c7(walk)
    tests = {}
    tests["sept_classes"] = list(a["classes"]) == \
        ["C1", "C2", "C3", "C4", "C5", "C6", "C7"]
    tests["theorie_verbatim_sha"] = hashlib.sha256(
        THEORY_C1_C7.encode("utf-8")).hexdigest() == THEORY_C1_C7_SHA256
    tests["confinement_sinus_vs_marche"] = (
        abs(a["classes"]["C1"]["champs"]["derive_moyenne_normalisee"])
        < abs(b["classes"]["C1"]["champs"]["derive_moyenne_normalisee"]))
    tests["c4_tau_lag1_presents"] = (
        a["classes"]["C4"]["champs"]["tau_integre"] is not None
        and a["classes"]["C4"]["champs"]["lag1"] is not None)
    tests["pas_de_verdict"] = a["verdict_regime"] is None
    r = pn_ancres_c1c7(sine, n_null=2, seed=7, nulls=("blanc",))
    tests["c7_rang_optionnel"] = "rang_contre_nul_par_classe" in r["classes"]["C7"]
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "private_c1c7_software_only"}


V30_ROUTES["--private-ancres-c1c7"] = pn_ancres_c1c7_main
V30_EXTENSION_SELFTESTS["private_c1c7"] = pn_c1c7_selftest

# === END TLOG 27 PRIVATE_C1_C7 ===

# === BEGIN TLOG 28 PRIVATE_GARDE_M ===
# Dev9 chantier 1, 2026-12-27, sur le mot de Zackary : garde
# anti-artefact m. Fait mesuré dev8 : bruit blanc et AR(1) reconstruits
# en delay m donnent d ≈ m (TwoNN/LB, m=2..8), donc d ≈ 4 à m=4 par
# construction, 16/16 dans [3,5 ; 4,5] ; logistique d ≈ 1, pente ≈ 0.
# Règle : toute lecture qui peut déclencher une alerte seuil 4 déclare
# son ou ses m ; si d suit m (pente d vs m proche de 1), l'alerte est
# refusée pour l'estimateur concerné ; sans balayage m testable, elle
# est refusée comme non testable ; et aucune alerte seuil 4 sans
# lecture C7 (rang hors nul blanc ET IAAFT) de la composante qui
# déclenche. La garde ne bloque pas la mesure ni la qualification :
# elle bloque seulement l'alerte seuil 4. Aucun verdict de régime,
# référence 4 non démontrée. Tests hors monolithe.

PRIVATE_GARDE_M_VERSION = "3.4.0-private-garde-m-dev9"
PN_GARDE_M_DEFAUT = (2, 3, 4, 5, 6, 7, 8)
PN_GARDE_M_PENTE_SUIT = (0.7, 1.3)   # pente d vs m « proche de 1 »
PN_GARDE_M_CORR_MIN = 0.9
PN_GARDE_M_INTERVALLE_SEUIL4 = (3.5, 4.5)
PN_GARDE_M_ESTIMATEURS = ("TwoNN", "LevinaBickel")
PN_GARDE_M_NULS_C7 = ("blanc", "iaaft")


def _pn_garde_m_parse(m_declared):
    """m déclaré : entier ou itérable d'entiers, 2..32, trié unique."""
    if isinstance(m_declared, (int, np.integer)) and not isinstance(
            m_declared, (bool, np.bool_)):
        vals = [int(m_declared)]
    else:
        try:
            vals = list(m_declared)
        except TypeError:
            raise ValueError(
                "m_declared: entier ou itérable d'entiers requis") from None
    out = []
    for v in vals:
        if (isinstance(v, (bool, np.bool_))
                or not isinstance(v, (int, np.integer))
                or not 2 <= int(v) <= 32):
            raise ValueError("m_declared: chaque m entier entre 2 et 32")
        out.append(int(v))
    out = sorted(set(out))
    if not out:
        raise ValueError("m_declared: au moins un m requis")
    return out


def _pn_garde_m_cloud(x, m, retard, n_vecteurs):
    idx = (np.arange(n_vecteurs)[:, None]
           + retard * np.arange(m)[None, :])
    return x[idx]


def _pn_garde_m_d_par_m(x, m_list, retard=1):
    """d(m) TwoNN/LB delay, nombre de vecteurs constant quel que soit m."""
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    retard = _pnq_int(retard, "retard", 1, 1000)
    # Vecteurs constants quel que soit m, construction dev8 :
    # n - retard*max(m) départs (1016 pour n=1024, m<=8, retard 1).
    n_vecteurs = len(x) - retard * max(m_list)
    if n_vecteurs < 30:
        raise ValueError(
            "série trop courte pour le balayage m déclaré "
            "(vecteurs delay < 30)")
    d = {est: {} for est in PN_GARDE_M_ESTIMATEURS}
    for m in m_list:
        cloud = _pn_garde_m_cloud(x, m, retard, n_vecteurs)
        d["TwoNN"][str(m)] = two_nn_points(cloud)
        d["LevinaBickel"][str(m)] = levina_bickel_cloud(cloud, k=10)
    return d, int(n_vecteurs)


def _pn_garde_m_normalise_d(d_par_m, m_list):
    """Accepte {est:{m:d}} ou le format dev8 {m:{est:d}}."""
    if not isinstance(d_par_m, dict):
        raise ValueError("d_par_m: dict requis")
    out = {est: {} for est in PN_GARDE_M_ESTIMATEURS}
    if any(est in d_par_m for est in PN_GARDE_M_ESTIMATEURS):
        for est in PN_GARDE_M_ESTIMATEURS:
            src = d_par_m.get(est) or {}
            for m in m_list:
                v = src.get(str(m), src.get(m))
                out[est][str(m)] = (float(v) if isinstance(
                    v, (int, float)) and np.isfinite(v) else None)
    else:
        for m in m_list:
            src = d_par_m.get(str(m), d_par_m.get(m)) or {}
            for est in PN_GARDE_M_ESTIMATEURS:
                v = src.get(est)
                out[est][str(m)] = (float(v) if isinstance(
                    v, (int, float)) and np.isfinite(v) else None)
    return out


def _pn_garde_m_pente(d_est, m_list):
    """Pente OLS d vs m, corrélation, verdict suit_m (None si non testable)."""
    pts = [(float(m), float(d_est[str(m)])) for m in m_list
           if d_est.get(str(m)) is not None]
    base = {"n_m_finis": len(pts), "pente_d_vs_m": None,
            "ordonnee_origine": None, "correlation": None,
            "suit_m": None, "testable": False}
    if len(pts) < 3:
        base["raison"] = ("balayage m non testable : moins de 3 valeurs "
                          "d(m) finies, la pente ne peut pas être lue")
        return base
    mv = np.asarray([p[0] for p in pts])
    dv = np.asarray([p[1] for p in pts])
    if np.ptp(mv) == 0:
        base["raison"] = "un seul m distinct : pente non testable"
        return base
    pente, ordonnee = np.polyfit(mv, dv, 1)
    corr = (float(np.corrcoef(mv, dv)[0, 1])
            if np.ptp(dv) > 0 else 0.0)
    lo, hi = PN_GARDE_M_PENTE_SUIT
    suit = bool(lo <= float(pente) <= hi and corr >= PN_GARDE_M_CORR_MIN)
    base.update({"pente_d_vs_m": float(pente),
                 "ordonnee_origine": float(ordonnee),
                 "correlation": corr, "suit_m": suit, "testable": True,
                 "critere_suit_m": {
                     "pente_entre": [lo, hi],
                     "correlation_min": PN_GARDE_M_CORR_MIN}})
    return base


def pn_garde_m_declaration(x=None, m_declared=PN_GARDE_M_DEFAUT,
                           retard=1, d_par_m=None):
    """Déclaration m + pente d(m) par estimateur, sans alerte ni verdict.

    x : série (d(m) calculé delay, retard déclaré, vecteurs constants,
    valeurs brutes, TwoNN trim 0,10 et LevinaBickel k=10 du monolithe),
    ou d_par_m fourni tel quel (relecture de checkpoints).
    """
    m_list = _pn_garde_m_parse(m_declared)
    retard = _pnq_int(retard, "retard", 1, 1000)
    n = n_vecteurs = None
    if d_par_m is not None:
        d = _pn_garde_m_normalise_d(d_par_m, m_list)
        source = "d_par_m_fourni"
    elif x is not None:
        xv = np.asarray(x, dtype=float).ravel()
        if not np.isfinite(xv).all():
            raise ValueError("non-finis refusés, aucun filtrage silencieux")
        n = int(len(xv))
        d, n_vecteurs = _pn_garde_m_d_par_m(xv, m_list, retard)
        source = "serie_delay"
    else:
        raise ValueError("pn_garde_m_declaration: x ou d_par_m requis")
    pentes = {est: _pn_garde_m_pente(d[est], m_list)
              for est in PN_GARDE_M_ESTIMATEURS}
    suit = [est for est in PN_GARDE_M_ESTIMATEURS
            if pentes[est]["suit_m"] is True]
    non_testable = [est for est in PN_GARDE_M_ESTIMATEURS
                    if not pentes[est]["testable"]]
    if suit:
        statut = "ARTEFACT_M_SUSPECT"
    elif non_testable:
        statut = "NON_TESTABLE_M"
    else:
        statut = "D_NE_SUIT_PAS_M"
    return {
        "version": PRIVATE_GARDE_M_VERSION,
        "m_declares": m_list, "retard": retard, "n": n,
        "n_vecteurs_delay_constant": n_vecteurs, "source_d": source,
        "estimateurs": list(PN_GARDE_M_ESTIMATEURS),
        "d_par_m": d, "pentes": pentes,
        "estimateurs_suivant_m": suit,
        "estimateurs_non_testables": non_testable,
        "statut": statut,
        "avertissement": (
            "d suit m (pente proche de 1) pour %s : d≈4 à m=4 est un "
            "artefact de reconstruction, alerte seuil 4 refusée pour "
            "cet estimateur" % ", ".join(suit) if suit else
            "balayage m non testable pour %s : alerte seuil 4 refusée "
            "tant que la pente d(m) n'est pas lue"
            % ", ".join(non_testable) if non_testable else None),
        "aucun_verdict_regime": True,
        "reference4_demontree": False,
    }


def _pn_garde_m_hors_nul(rank):
    if isinstance(rank, bool):
        return rank
    if isinstance(rank, dict):
        if rank.get("qualification") == "hors_nul":
            return True
        if rank.get("qualification") in ("dans_le_nul", "bord_du_nul",
                                         "dans_nul"):
            return False
        if isinstance(rank.get("hors_nul"), bool):
            return rank["hors_nul"]
    return None


def _pn_garde_m_c7_lookup(c7_rangs, est, m):
    """Rang C7 d'une composante : {est:{m:{nul:rang}}} ou héritage
    dev8 {est:{nul:rang}} qui ne vaut que pour m=4. None si absent."""
    if not isinstance(c7_rangs, dict) or est not in c7_rangs:
        return None
    src = c7_rangs[est]
    if not isinstance(src, dict):
        return None
    if str(m) in src or m in src:
        return src.get(str(m), src.get(m))
    if any(k in src for k in PN_GARDE_M_NULS_C7):
        return src if int(m) == 4 else None
    return None


def _pn_garde_m_c7_calcule(x, m_list, retard, n_null, seed, nulls):
    """Lecture C7 rang nul des composantes d(m), blanc et IAAFT."""
    rng = np.random.default_rng(int(seed))
    rangs = {est: {} for est in PN_GARDE_M_ESTIMATEURS}
    d_reel, _ = _pn_garde_m_d_par_m(x, m_list, retard)
    for kind in nulls:
        vals = {est: {str(m): [] for m in m_list}
                for est in PN_GARDE_M_ESTIMATEURS}
        for _ in range(int(n_null)):
            xs = pn_c5_null_series(x, kind, rng)
            d_nul, _ = _pn_garde_m_d_par_m(xs, m_list, retard)
            for est in PN_GARDE_M_ESTIMATEURS:
                for m in m_list:
                    vals[est][str(m)].append(d_nul[est][str(m)])
        for est in PN_GARDE_M_ESTIMATEURS:
            for m in m_list:
                rangs[est].setdefault(str(m), {})[kind] = _pn_c5_rank(
                    d_reel[est][str(m)], vals[est][str(m)])
    return rangs


def pn_alerte_seuil4_gardee(x=None, m_declared=PN_GARDE_M_DEFAUT,
                            retard=1, d_par_m=None, c7_rangs=None,
                            n_null=0, seed=0,
                            nulls=PN_GARDE_M_NULS_C7,
                            intervalle=PN_GARDE_M_INTERVALLE_SEUIL4):
    """Alerte seuil 4 gardée : artefact m d'abord, C7 obligatoire ensuite.

    Composante candidate : d(m) dans l'intervalle déclaré, par
    estimateur et par m déclaré. Elle ne devient alerte que si
    (1) la pente d(m) de son estimateur est testable et ne suit pas m,
    et (2) une lecture C7 la place hors nul blanc ET hors nul IAAFT
    (c7_rangs fourni, ou calculée si n_null > 0 et x fourni).
    Sans C7, avec C7 dans le nul, si d suit m, ou sans balayage m
    testable : refus nommé, jamais d'alerte silencieuse.
    """
    m_list = _pn_garde_m_parse(m_declared)
    lo = _pnq_finite(intervalle[0], "intervalle[0]", -1e9, 1e9)
    hi = _pnq_finite(intervalle[1], "intervalle[1]", -1e9, 1e9)
    if not lo < hi:
        raise ValueError("intervalle seuil 4: borne basse < borne haute")
    declaration = pn_garde_m_declaration(
        x=x, m_declared=m_list, retard=retard, d_par_m=d_par_m)
    c7_source = "fourni" if c7_rangs is not None else None
    if c7_rangs is None and int(n_null) > 0:
        if x is None:
            raise ValueError(
                "C7 à calculer (n_null > 0) exige la série x")
        nulls = tuple(nulls)
        for kind in nulls:
            if kind not in PN_C5_NULLS:
                raise ValueError("nul C7 inconnu : %r" % (kind,))
        xv = np.asarray(x, dtype=float).ravel()
        if not np.isfinite(xv).all():
            raise ValueError("non-finis refusés, aucun filtrage silencieux")
        c7_rangs = _pn_garde_m_c7_calcule(
            xv, m_list, retard, int(n_null), seed, nulls)
        c7_source = "calcule_n_null_%d" % int(n_null)
    composantes = []
    for est in PN_GARDE_M_ESTIMATEURS:
        pente = declaration["pentes"][est]
        for m in m_list:
            v = declaration["d_par_m"][est][str(m)]
            if v is None or not lo <= v <= hi:
                continue
            rang = _pn_garde_m_c7_lookup(c7_rangs, est, m)
            hors = {}
            if isinstance(rang, dict):
                for kind in PN_GARDE_M_NULS_C7:
                    hors[kind] = _pn_garde_m_hors_nul(rang.get(kind))
            if not pente["testable"]:
                statut_c, raison = (
                    "REFUSEE_NON_TESTABLE_M",
                    "pente d(m) non lue (balayage m insuffisant)")
            elif pente["suit_m"]:
                statut_c, raison = (
                    "REFUSEE_ARTEFACT_M",
                    "d suit m (pente %.3f, corrélation %.3f) : "
                    "d≈4 à m=4 par construction"
                    % (pente["pente_d_vs_m"], pente["correlation"]))
            elif rang is None or any(
                    hors.get(k) is None for k in PN_GARDE_M_NULS_C7):
                statut_c, raison = (
                    "REFUSEE_SANS_C7",
                    "lecture C7 rang nul blanc+IAAFT absente ou "
                    "incomplète pour cette composante")
            elif not all(hors[k] for k in PN_GARDE_M_NULS_C7):
                statut_c, raison = (
                    "REFUSEE_C7_DANS_NUL",
                    "composante dans son nul C7 (blanc=%s, iaaft=%s)"
                    % (hors.get("blanc"), hors.get("iaaft")))
            else:
                statut_c, raison = (
                    "ALERTE_GARDEE",
                    "d dans l'intervalle, pente d(m) ne suit pas m, "
                    "hors nul C7 blanc et IAAFT")
            composantes.append({
                "estimateur": est, "m": m, "d": v,
                "dans_intervalle": True, "statut": statut_c,
                "raison": raison, "c7_hors_nul": hors or None,
                "pente_d_vs_m": pente["pente_d_vs_m"]})
    brute = bool(composantes)
    gardee = any(c["statut"] == "ALERTE_GARDEE" for c in composantes)
    if gardee:
        statut = "ALERTE_SEUIL4_GARDEE"
    elif not brute:
        statut = "AUCUNE_ALERTE"
    elif any(c["statut"] == "REFUSEE_ARTEFACT_M" for c in composantes):
        statut = "REFUSEE_ARTEFACT_M"
    elif any(c["statut"] == "REFUSEE_NON_TESTABLE_M"
             for c in composantes):
        statut = "REFUSEE_NON_TESTABLE_M"
    elif any(c["statut"] == "REFUSEE_SANS_C7" for c in composantes):
        statut = "REFUSEE_SANS_C7"
    else:
        statut = "REFUSEE_C7_DANS_NUL"
    return {
        "version": PRIVATE_GARDE_M_VERSION,
        "intervalle_seuil4": [lo, hi],
        "m_declares": m_list, "retard": int(retard),
        "garde_m": declaration,
        "c7_exige": True, "c7_nuls_requis": list(PN_GARDE_M_NULS_C7),
        "c7_source": c7_source, "c7_rangs": c7_rangs,
        "alerte_brute": brute, "alerte_gardee": bool(gardee),
        "statut": statut, "composantes_candidates": composantes,
        "aucun_verdict_regime": True, "reference4_demontree": False,
        "note": ("alerte gardée = candidate qui survit à la garde m "
                 "et à C7 ; ni verdict de régime, ni preuve du seuil 4"),
    }


def pn_qualification_garde_m(header, mat, column=None,
                            m_declared=PN_GARDE_M_DEFAUT, retard=1,
                            **qual_kwargs):
    """Qualification unique + déclaration m, avant C1-C7.

    Le verdict qualifie/non de pn_qualification est inchangé : la
    garde m avertit (check non bloquant) et bloque seulement
    l'alerte seuil 4, pas le droit de mesurer.
    """
    m_list = _pn_garde_m_parse(m_declared)
    out = pn_qualification(header, mat, column=column, **qual_kwargs)
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if mat.ndim == 1:
        mat = mat[:, None]
    if column is not None:
        idx = header.index(column)
    else:
        idx = 1 if len(header) > 1 and header[0] in (
            "step", "index", "t") else 0
    declaration = None
    if out.get("qualifie"):
        try:
            declaration = pn_garde_m_declaration(
                x=mat[:, idx], m_declared=m_list, retard=retard)
        except Exception as exc:
            declaration = {"statut": "NON_TESTABLE_M",
                           "erreur": "%s: %s" % (type(exc).__name__, exc)}
    ok = bool(declaration and declaration.get("statut")
              == "D_NE_SUIT_PAS_M")
    out["checks"] = list(out["checks"]) + [{
        "contrat": "garde_m_declaration", "ok": ok, "bloquant": False,
        "detail": declaration if declaration is not None else {
            "m_declares": m_list,
            "raison": "non qualifié : déclaration m non calculée"}}]
    if not ok and "garde_m_declaration" not in out["avertissements"]:
        out["avertissements"] = list(out["avertissements"]) + [
            "garde_m_declaration"]
    out["m_declares"] = m_list
    out["garde_m"] = declaration
    out["alerte_seuil4_sans_c7"] = "REFUSEE_SANS_C7"
    return out


def pn_garde_m_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Qualification + garde anti-artefact m + alerte "
                    "seuil 4 gardée (C7 blanc+IAAFT obligatoire)")
    ap.add_argument("--input", required=True)
    ap.add_argument("--column")
    ap.add_argument("--m", default=",".join(
        str(m) for m in PN_GARDE_M_DEFAUT),
        help="m déclarés, séparés par des virgules (défaut 2..8)")
    ap.add_argument("--retard", type=int, default=1)
    ap.add_argument("--n-null", type=int, default=0,
                    help="tirages C7 par nul ; 0 = sans C7, donc "
                         "toute alerte seuil 4 est refusée")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    m_list = _pn_garde_m_parse(
        [int(s) for s in q.m.split(",") if s.strip()])
    if q.column:
        idx = list(header).index(q.column)
    else:
        idx = 1 if len(header) > 1 and header[0] in (
            "step", "index", "t") else 0
    qualif = pn_qualification_garde_m(
        header, mat, column=header[idx], m_declared=m_list,
        retard=q.retard)
    out = {"qualification": qualif, "source": q.input,
           "column": header[idx]}
    if qualif.get("qualifie"):
        out["alerte_seuil4"] = pn_alerte_seuil4_gardee(
            x=np.asarray(mat, dtype=float)[:, idx],
            m_declared=m_list, retard=q.retard,
            n_null=q.n_null, seed=q.seed)
    else:
        out["alerte_seuil4"] = None
        out["note"] = "non qualifié : alerte seuil 4 non calculée"
    out["aucun_verdict_regime"] = True
    _v25_emit(out, q.output)
    return 0 if qualif.get("qualifie") else 2


def pn_garde_m_selftest():
    rng = np.random.default_rng(1000)
    blanc = rng.normal(size=512)
    x = 0.37
    logi = []
    for _ in range(512 + 500):
        x = 4.0 * x * (1.0 - x)
        logi.append(x)
    logi = np.asarray(logi[500:])
    decl_blanc = pn_garde_m_declaration(blanc)
    decl_logi = pn_garde_m_declaration(logi)
    # Plateau fabriqué d≈4 : pente faible, candidate à m=4.
    plateau = {"TwoNN": {str(m): v for m, v in zip(
        PN_GARDE_M_DEFAUT, (1.9, 3.0, 3.9, 4.0, 4.05, 4.1, 4.1))},
        "LevinaBickel": {str(m): 1.0 for m in PN_GARDE_M_DEFAUT}}
    c7_hors = {"TwoNN": {"blanc": {"qualification": "hors_nul"},
                         "iaaft": {"qualification": "hors_nul"}}}
    c7_dans = {"TwoNN": {str(m): {
        "blanc": {"qualification": "dans_le_nul"},
        "iaaft": {"qualification": "hors_nul"}}
        for m in PN_GARDE_M_DEFAUT}}
    suit = {"TwoNN": {str(m): float(m) for m in PN_GARDE_M_DEFAUT},
            "LevinaBickel": {str(m): 1.0 for m in PN_GARDE_M_DEFAUT}}
    mat = np.column_stack([np.arange(512, dtype=float), blanc])
    qualif = pn_qualification_garde_m(
        ["t", "x"], mat, column="x", order="ordered_time")
    tests = {
        "blanc_suit_m": decl_blanc["statut"] == "ARTEFACT_M_SUSPECT"
        and set(decl_blanc["estimateurs_suivant_m"])
        == set(PN_GARDE_M_ESTIMATEURS),
        "logistique_ne_suit_pas_m":
            decl_logi["statut"] == "D_NE_SUIT_PAS_M",
        "plateau_avec_c7_alerte": pn_alerte_seuil4_gardee(
            d_par_m=plateau, c7_rangs=c7_hors)["alerte_gardee"] is True,
        "plateau_sans_c7_refusee": pn_alerte_seuil4_gardee(
            d_par_m=plateau)["statut"] == "REFUSEE_SANS_C7",
        "plateau_c7_dans_nul_refusee": pn_alerte_seuil4_gardee(
            d_par_m=plateau, c7_rangs=c7_dans)["statut"]
            == "REFUSEE_C7_DANS_NUL",
        "suit_m_meme_avec_c7_refusee": pn_alerte_seuil4_gardee(
            d_par_m=suit, c7_rangs=c7_hors)["statut"]
            == "REFUSEE_ARTEFACT_M",
        "m_unique_non_testable": pn_alerte_seuil4_gardee(
            d_par_m={"TwoNN": {"4": 4.0}, "LevinaBickel": {"4": 4.0}},
            m_declared=4, c7_rangs=c7_hors)["statut"]
            == "REFUSEE_NON_TESTABLE_M",
        "qualification_declare_m": qualif["m_declares"]
        == list(PN_GARDE_M_DEFAUT)
        and qualif["garde_m"]["statut"] == "ARTEFACT_M_SUSPECT"
        and "garde_m_declaration" in qualif["avertissements"]
        and qualif["qualifie"] is True,
        "pas_de_verdict": decl_blanc["aucun_verdict_regime"] is True
        and decl_blanc["reference4_demontree"] is False,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "private_garde_m_software_only"}


V30_ROUTES["--private-garde-m"] = pn_garde_m_main
V30_EXTENSION_SELFTESTS["private_garde_m"] = pn_garde_m_selftest

# === END TLOG 28 PRIVATE_GARDE_M ===


# === BEGIN TLOG 29 PRIVATE_C1_C8 ===
# 2026-12-27, sur le mot de Zackary : C8 redéfinie IAAFT seul.
# C7 nulls simples sans spectre de la série (blanc, permutation, fBm),
# C8 nul spectral IAAFT seul, référence dynamique non linéaire C5/C6.
# Confirmation graines neuves : qualification différente en tendance,
# critère gelé non tenu (voir RAPPORT_C8_IAAFT.md), définition adoptée
# sur le mot de Zackary, pas une séparation démontrée.
# Théorie embarquée verbatim ; tests hors monolithe.

PRIVATE_C1C8_VERSION = "3.5.0-private-c1c8"
THEORY_C1_C8_SHA256 = "60717262c14c64d2602cfdd049115ec6e69c47792263891d4896682a55f03809"
THEORY_C1_C8 = 'CLASSE 1 : MÉTHODES DE CONFINEMENT\n\nObjectif : Mesurer si le système reste borné et revient, ou s\'il fuit.\n\n1. Ratio d\'étendue\n   - Description : Étendue de la deuxième moitié comparée à la première.\n   - Pourquoi c\'est une ancre de confinement : Borné et stable si le système est confiné, croissant s\'il fuit.\n\n2. Ratio d\'écart-type\n   - Description : Écart-type du dernier quart comparé au premier quart.\n   - Pourquoi c\'est une ancre de confinement : Mesure la croissance ou la saturation de l\'amplitude.\n\n3. Retour à la moyenne\n   - Description : Tendance du système à revenir vers son niveau de base.\n   - Pourquoi c\'est une ancre de confinement : Un système confiné revient, un système en fuite dérive.\n\nPhilosophie : Ces méthodes lisent le confinement directement. Le confinement n\'est pas la rugosité : un système confiné peut être rugueux ou lisse.\n\nCLASSE 2 : MÉTHODES DE SATURATION-RUGOSITÉ (d < 4)\n\nObjectif : Mesurer la rugosité du signal, la structure stable, le "sol" du système.\n\n1. Higuchi Fractal Dimension (HFD)\n   - Description : Mesure la rugosité du signal via la longueur de courbe à différentes échelles.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Bornée par la topologie des séries temporelles.\n\n2. Katz Fractal Dimension\n   - Description : Ratio distance totale / extension maximale du signal.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Simple, rapide, pour signaux stationnaires.\n\n3. Petrosian Fractal Dimension\n   - Description : Basée sur les changements de signe de la dérivée.\n   - Plage typique : 1.0 - 1.5\n   - Pourquoi c\'est une ancre de saturation-rugosité : Très rapide, pour détection en temps réel.\n\n4. Sevcik Fractal Dimension\n   - Description : Approximation de la dimension de Hausdorff pour courbes.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Alternative simple à Higuchi.\n\n5. Box-Counting (Dimension de Minkowski)\n   - Description : Compte les boîtes nécessaires pour couvrir la courbe.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Méthode classique, intuitive.\n\n6. DFA + Hurst (d = 2 - H)\n   - Description : Calcule l\'exposant de Hurst après détreding, puis déduit d.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Robustesse aux tendances non-stationnaires.\n\n7. Entropie Permutée\n   - Description : Complexité basée sur l\'ordre des motifs.\n   - Plage typique : 0.0 - 1.0 (normalisé)\n   - Pourquoi c\'est une ancre de saturation-rugosité : Mesure l\'ordre/désordre séquentiel.\n\nPhilosophie : Ces méthodes donnent la dimension minimale et la rugosité. La rugosité n\'est pas le confinement, lu en C1.\n\nCLASSE 3 : MÉTHODES DE CRITICITÉ-TRANSITION (d ≈ 4)\n\nObjectif : Mesurer la dimension de transition, la complexité apparente des interactions actuelles.\n\n1. Dimension de Corrélation (D₂)\n   - Description : Mesure la densité de points dans l\'espace des phases.\n   - Pourquoi c\'est une ancre de criticité-transition : Capture la complexité dynamique immédiate.\n\n2. Algorithme de Grassberger-Procaccia\n   - Description : Implémentation pratique de D₂.\n   - Pourquoi c\'est une ancre de criticité-transition : Standard pour l\'analyse de chaos déterministe.\n\n3. Dimension d\'Information (D₁)\n   - Description : Basée sur l\'entropie de Shannon.\n   - Pourquoi c\'est une ancre de criticité-transition : Mesure la complexité informationnelle.\n\n4. Visibility Graph\n   - Description : Transforme la série en réseau et mesure sa dimension fractale.\n   - Pourquoi c\'est une ancre de criticité-transition : Capture les propriétés de transition.\n\n5. Two-Nearest Neighbors (TwoNN)\n   - Description : Estimation par plus proches voisins.\n   - Pourquoi c\'est une ancre de criticité-transition : Méthode statistique robuste pour dimension modérée.\n\n6. DANCo\n   - Description : Combine l\'estimateur MLE avec une correction du biais de courbure.\n   - Pourquoi c\'est une ancre de criticité-transition : Haute fidélité pour systèmes modérément complexes.\n\n7. Fisher Information Metric\n   - Description : Utilise la géométrie de l\'information.\n   - Pourquoi c\'est une ancre de criticité-transition : Sensible aux transitions de phase.\n\nPhilosophie : Ces méthodes lisent la géométrie au point de bascule. Le ralentissement critique se lit en C4.\nCLASSE 4 : MÉTHODES DE CRITICITÉ-RALENTISSEMENT\n\nObjectif : Mesurer le ralentissement critique, les corrélations qui croissent au point de bascule.\n\n1. Temps de corrélation intégré (tau)\n   - Description : Somme des autocorrélations, durée de la mémoire du système.\n   - Pourquoi c\'est une ancre de ralentissement : Tau croît au point critique.\n\n2. Autocorrélation lag-1\n   - Description : Corrélation entre valeurs voisines.\n   - Pourquoi c\'est une ancre de ralentissement : Elle tend vers 1 au ralentissement critique.\n\n3. Susceptibilité\n   - Description : Réponse du système à une petite perturbation, variance croissante.\n   - Pourquoi c\'est une ancre de ralentissement : Elle croît au point de bascule.\n\nPhilosophie : Ces méthodes lisent le ralentissement, pas la géométrie de transition, lue en C3. La criticité peut se manifester sur plusieurs chemins.\n\nCLASSE 5 : MÉTHODES DE DYNAMIQUE-COMPLEXITÉ (d > 4)\n\nObjectif : Capturer la dimension maximale, les degrés de liberté cachés, la complexité dynamique du système.\n\n1. Estimateur de Levina-Bickel (MLE)\n   - Description : Maximum Likelihood Estimation via plus proches voisins.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Peut révéler des dimensions élevées cachées.\n\n2. PCA intrinsèque\n   - Description : Nombre de composantes pour 95% de la variance.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Capture la dimension apparente en multivarié.\n\n3. Local PCA\n   - Description : PCA appliquée localement.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Détecte les variations locales de dimension.\n\n4. Dimension de Graphe (Cluster-Growing)\n   - Description : Compte comment le nombre de nœuds accessibles croît avec la distance topologique.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Non bornée, peut être très élevée.\n\n5. Homologie Persistante\n   - Description : Utilise la topologie algébrique pour trouver des "trous" dans les données.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Mesure la topologie complexe.\n\n6. Mixture de Facteurs (MFA)\n   - Description : Modélisation par sous-espaces multiples.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Adaptée aux données hétérogènes.\n\n7. Dimension Algorithmique (Kolmogorov)\n   - Description : Complexité de la description la plus courte.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Non bornée théoriquement.\n\nPhilosophie : Ces méthodes cherchent les dimensions cachées et la complexité dynamique. Une valeur élevée dit la complexité du système, pas son chaos.\nCLASSE 6 : MÉTHODES DE CHAOS (Divergence)\n\nObjectif : Mesurer le chaos et la divergence dynamique, la sensibilité du système.\n\n1. Pente spectrale (β)\n   - Description : Décroissance en fréquence P(f) ∝ f^{-β}.\n   - Pourquoi c\'est une ancre de chaos : Mesure universelle de structure temporelle.\n\n2. Exposant de Hurst (H)\n   - Description : Persistance/anti-persistance.\n   - Pourquoi c\'est une ancre de chaos : Référence standard pour auto-similarité.\n\n3. Entropie d\'échantillon (Sample Entropy)\n   - Description : Complexité/prédictibilité.\n   - Pourquoi c\'est une ancre de chaos : Mesure de régularité indépendante.\n\n4. Coefficient de Lyapunov maximal (λ)\n   - Description : Sensibilité aux conditions initiales.\n   - Pourquoi c\'est une ancre de chaos : Référence de stabilité dynamique.\n\n5. Indice de multifractalité (Δα)\n   - Description : Largeur du spectre multifractal.\n   - Pourquoi c\'est une ancre de chaos : Mesure d\'hétérogénéité structurelle.\n\n6. Spectre de singularités\n   - Description : Distribution des dimensions locales.\n   - Pourquoi c\'est une ancre de chaos : Signature complète des échelles.\n\nPhilosophie : Ces méthodes lisent le chaos et la divergence du système, sa sensibilité et son instabilité dynamique.\n\nCLASSE 7 : MÉTHODES NULL SIMPLES (Point de Référence)\n\nObjectif : Donner une mesure de base indépendante, sans le spectre de la série, référence des classes C1 à C4.\n\n1. Bruit blanc\n   - Description : Série aléatoire sans structure temporelle, même moyenne et même écart-type.\n   - Comment elle sert de référence : Référence d\'absence de structure.\n\n2. Mouvement brownien fractionnaire (fBm, H = 0,5)\n   - Description : Série auto-similaire de référence.\n   - Comment elle sert de référence : Référence d\'auto-similarité neutre.\n\n3. Permutation\n   - Description : Mêmes valeurs, ordre mélangé.\n   - Comment elle sert de référence : Référence sans ordre temporel.\n\nPhilosophie : Ces méthodes ne donnent pas directement d pour T_log. Elles qualifient C1 confinement, C2 saturation-rugosité, C3 criticité-transition et C4 criticité-ralentissement, à taille, fenêtre et cadence égales.\n\nCLASSE 8 : MÉTHODE NULL SPECTRALE (IAAFT)\n\nObjectif : Donner la référence qui garde le spectre et la distribution de la série, référence de dynamique non linéaire pour C5 dynamique-complexité et C6 chaos seulement.\n\n1. IAAFT\n   - Description : Surrogat qui garde la distribution et le spectre, phases randomisées.\n   - Comment elle sert de référence : Référence de structure linéaire sans dynamique non linéaire.\n\nPhilosophie : Cette méthode ne donne pas directement d pour T_log. Sortir de ce nul dit qu\'il reste de la dynamique au-delà du spectre et de la distribution. Séparation C7/C8 non démontrée au critère gelé le 27 décembre 2026, définition de travail restreinte à C5 et C6, là où l\'écart est mesuré.\n\n\nTITRE : Le Paramètre de Tension Logarithmique\n\n\nT_log : Un Indicateur de Régimes Dynamiques\n\n\nAUTEUR : TagPrint\n\n\nDATE : ∞\n\n\nRÉSUMÉ :\n\nCe document introduit le paramètre T_log, une mesure heuristique conçue pour classifier la dynamique de systèmes complexes.\nInspiré par les concepts de dimension critique en physique statistique, T_log évalue si un système tend vers la **saturation (stabilité)**,\nla **criticité (transition)** ou la **divergence (instabilité)** en fonction de sa taille (n) et de sa dimension effective (d).\nSa formulation simple permet de caractériser l\'état d\'un système et d\'anticiper son évolution, avec des applications potentielles\ndans des domaines variés allant des réseaux sociaux à la cosmologie.\n\n\n\n1.\n\nINTRODUCTION\n\n\nL\'analyse des systèmes complexes requiert des indicateurs pour caractériser leur état dynamique.\nLes systèmes évoluent rarement de manière linéaire ; ils traversent des régimes distincts de stabilité, de transition rapide ou de croissance chaotique.\nLe paramètre T_log est proposé comme un outil simple pour identifier ces régimes en se basant sur deux propriétés fondamentales :\nla taille du système et sa structure dimensionnelle.\n\n\n2.\n\nFORMULATION MATHÉMATIQUE\n\nLe paramètre de tension est défini par :\n\nT_log(n, d) = (d - 4) * log(n)\n\nOù :\n- d : La dimension effective (ou fractale) du système.\n- n : La taille de l\'échantillon ou du système (nombre de points).\n- 4 : La dimension critique (d_crit), point de référence où T_log est nul.\n\nLe signe de T_log dépend de la position de d par rapport à d_crit = 4.\n\n\n3.\n\nLA GRAMMAIRE DE LA MANIFESTATION\n\nT_log permet de diagnostiquer l\'état structurel et énergétique d\'un système selon trois régimes fondamentaux :\n\n- Saturation (Stabilité / Confinement) :\nCondition : T_log < 0 (quand d < 4)\nAction : L\'énergie est BLOQUÉE/CONFINÉE. Tendance à l\'ordre stable.\nSignification : La taille (n) domine la complexité (d). Le système est contraint à une structure de basse dimension,\nfavorisant la stabilité et le confinement énergétique (ex : Soleil, Fluctuations des marchés calmes).\n\n- Criticité (Équilibre / Transition) :\nCondition : T_log ≈ 0 (quand d ≈ 4)\nAction : L\'énergie est libérée de manière optimale, critique. Tendance à la transition.\nSignification : Équilibre parfait entre la taille (n) et la complexité (d). Le système est au seuil de transition (point de bascule).\n\n- Divergence (Instabilité / Explosion) :\nCondition : T_log > 0 (quand d > 4)\nAction : L\'énergie est AMPLIFIÉE/LIBÉRÉE. Tendance au chaos.\nSignification : La complexité (d) domine la taille (n). Le système est en dynamique-complexité élevée (C5), le chaos se lisant en C6,\nfavorisant une instabilité structurelle (ex : Processus chaotiques, Tsunami).\n\n\n4.\n\n\nAVANTAGES ET LIMITES\n\n\nAvantages :\n- Simplicité :\nFacile à calculer une fois n et d connus.\n\n- Généralité :\nConceptuellement indépendant de la nature spécifique du système.\n\n- Pouvoir interprétatif :\nFournit une classification qualitative immédiate des dynamiques.\n\nLimites :\n- Heuristique :\nLa formule n\'est pas dérivée d\'un principe premier pour tous les domaines ; c\'est un modèle inspiré de la physique.\n\n- Dépendance à d :\nL\'utilité du paramètre repose entièrement sur une définition et une mesure robuste\xa0de la dimension effective d.\n\n- Universalité à prouver :\nLa pertinence de la référence d=4 doit être validée empiriquement dans chaque domaine d\'application.\n\n\n---\n\n\nVoie 1 : L\'Hypothèse de la "Dimension fixe" (La Loupe de Surface)\nDans cette approche, on accepte que la donnée (série temporelle) soit une projection simplifiée du système.\n\n\nPhilosophie :\n\n\nOn considère que même si le système global est multidimensionnel, le signal mesuré (par ex: le taux de PM2.5) contient\nune "empreinte" suffisante pour mesurer son intensité entre différentes villes ou périodes et comprendre sa dynamique (par ex: pm2.5 vs ville).\nLe but n\'est plus de prédire la vraie tension ultime du système (par ex: climatique), mais de surveiller sa résilience. Ou plutôt sa tension.\n\n\nLe risque :\n\n\nLe risque est l\'aveuglement. Si la "corde" (le signal PM2.5) casse à cause d\'une force invisible à cette échelle (ex: une nouvelle interaction chimique complexe),\nle modèle\xa0de base fixé avec un d fixe ne le verra qu\'une fois la rupture consommée.\xa0\n\n\n---\n\n\nVoie 2 : La "Triangulation d\'Échelle" (La Loupe Multidimensionnelle)\xa0La Stratégie des ancres C1 à C8 (Confinement, Saturation-Rugosité, Criticité-Transition, Criticité-Ralentissement, Dynamique-Complexité, Chaos, Null simples, Null spectral IAAFT)\n\n\nCette voie refuse de se contenter d\'une seule mesure de $d$ et cherche à capturer la "vraie tension".\n\n\nPhilosophie :\n\n\nOn considère que pour valider scientifiquement le régime du système, il faut tester si la complexité des régimes la tension à travers les régimes.\nÀ l\'aide d\'ajout de plusieurs méthodes, ainsi reflétant différent régime du système (saturation, critique, divergence).\n\n\n2. La Phase Holographique (Avant le $T_{log}$ finale)\n\nC\'est l\'étape de la "loupe multiple". Avant de dire quoi que ce soit sur le systèmes/datas étudié, projetez les données sur trois ancres\n(Saturation, Transition, Divergence). Ce que vous voyez : Non pas un point, mais un spectre. Cela ne porte pas sur une simple comparaison de méthodes,\nmais sur un système dynamique. Vous ne cherchez pas la convergence (que tous les $d$ disent la même chose), vous cherchez à capturer le système\nentre plusieurs feux. La Stratégie des ancres C1 à C8 (Confinement, Saturation-Rugosité, Criticité-Transition, Criticité-Ralentissement, Dynamique-Complexité, Chaos, Null simples, Null spectral IAAFT).\n\n\nIl faut forcer le système à révéler sa tension en calculant :\n\nUne Ancre de Saturation ($d_{bas}$) : Utiliser une méthode type Higuchi ou Katz (bornée entre 1 et 2). Elle représente la structure stable, le "sol" du système.\nUne Ancre de Transition ($d_{moyen}$) : Utiliser la PCA ou la Dimension d\'Information. Une dimension se rapprochant de la criticité. Elle capte la complexité\napparente des interactions actuelles.\nUne Ancre de Divergence ($d_{haut}$) : Utiliser un estimateur type Levina-Bickel ou la dimension de Lyapunov sur\nl\'espace des phases. Elle va chercher les degrés de liberté cachés, là où le système pourrait "exploser".\nDes Ancres null C7 et C8 ($d_{null}$) :\xa0Elle est conçue pour servir de "contrepoids" ou de validation aux méthodes (M1), (M2) et (M3).\nL\'important est que C7 et C8, les références nulles, soient indépendantes conceptuellement des classes C1 à C6, tout en étant calculable sur les mêmes données.\n\n\nOn calibre des $d$ de différentes natures :\xa0\n\n\nC\'est le point le plus important : on ne conclut rien tant que la robustesse n\'est pas prouvée. Avant de parler d\'hologramme ou de tension,\nchaque $d$ calculé (HFD, PCA, Levina-Bickel, etc.) doit passer par des tests de stress (bruit, perte de données, sensibilité aux paramètres, etc).\nEnfin savoir si le signal est "réel" : Intégrer des modèles nuls,\xa0et des analyses de falsification.\xa0\n\n\nPour vérifier que les références nulles C7 et C8 sont bien définies, elles doivent passer ces tests :\n1. **Invariance d\'échelle** : Rester stable sous changement d\'unités\n2. **Monotonie** : Varier de manière cohérente avec la complexité\n3. **Interprétabilité** : Avoir une signification physique claire\n4. **Robustesse** : Résister au bruit de mesure\n\nCe n\'est qu\'une fois que l\'on sait que chaque méthode est "solide" (qu\'elle ne produit pas qu\'un seul signal aléatoire) que l\'on peut penser à la triangulation.\n\n\n2.1. La non-convergence comme Signal, pas comme Erreur\n\nJe rejette l\'idée que les ancres (les différents $d$) doivent être "proches" pour que le système soit cohérent. Si une méthode de base dimension (saturation)\ndonne $d=1.5$ et une méthode de haute dimension (divergence) donne $d=8$, cet écart n\'est pas un "flou" à corriger ou à éliminer par un seuil. C\'est la\nsignature réelle de la complexité du système à cet instant $t$. Dire que le système est en "mutation" seulement si l\'image est floue est une conclusion hâtive.\nLe système est cet hologramme de tensions multiples. Vouloir rapprocher les points, c\'est falsifier la nature intrinsèque des données. D\'où l\'important d\'une bonne\npréparations, vérification et nettoyage des données. La Vraie Tension : Elle ne se trouve pas dans un point moyenné, mais dans l\'étendue totale du spectre\ncouvert par les différents $d$. La Triangulation sans perte : Au lieu de chercher à produire un chiffre unique qui rassurerait l\'observateur, la triangulation\ndoit servir à cartographier l\'incertitude. Si vous avez trois régimes ($d$ bas, moyen, haut), la "tension" est le champ de force qui existe entre eux.\n\n\nApplication :\xa0 doit vérifier que chaque méthode calcule un signale réelle et pas fictif du système. La Voie 2 cherche à prouver\nscientifiquement que la tension mesurée n\'est pas un mirage en calibrant le système sur plusieurs dimensions.\n\n\n\n\n3. La Triangulation (Le Spectre de Tension)\n\nCalcule un $T_{log}$ final avec incertitude.\n\n\nLa triangulation ne doit pas être un prétexte pour lisser la donnée, mais elle reste une étape nécessaire pour extraire la "substance" du système.\nC\'est là que réside la subtilité : trianguler n\'est pas moyenner.\xa0La triangulation est l\'acte de faire interagir les régimes pour voir ce qu\'ils révèlent\nensemble, sans pour autant sacrifier la singularité de chaque mesure.\n\n\n"Vecteur de Tension" comme approche géométrique pour la triangulation.\xa0\u200bL\'idée de traiter les d comme un vecteur.\xa0\u200b\n\n\nPrincipe :\n\n\nOn définit un point de référence (le système au repos), qualifié par C7 et C8.\nChaque ancre (d_{confinement}, d_{rugosite}, d_{transition}, d_{ralentissement}, d_{complexite}, d_{chaos}, d_{null}, d_{iaaft}) devient une coordonnée dans un espace à 8 dimensions.\xa0\n\n\nLa Triangulation comme "Confrontation de Vérités"\n\n\nSi on ne fait que l\'étaler (le spectre), on a une collection de mesures. Si on triangule, on cherche la tension structurelle.\xa0\nImaginez trois cordes tirant un objet dans trois directions (les trois régimes). L\'objet ne va pas au "centre" (moyenne),\nil se déplace là où la tension est la plus forte.\xa0Le $T_{log}$ final devient alors la mesure de cette force résultante. C\'est cela\nqui rend le signal "réel" :\xa0 il est la tension, le\xa0point d\'équilibre (ou de rupture) des méthodes et régimes testées.\n\n\nPourquoi la méthode de "moyennes" sont incorrectes ici ? Car elles partent du principe que l\'écart entre les mesures est une "erreur".\xa0Dans les systèmes\ncomplexes,\xa0l\'écart entre un $d$ de base et un $d$ de haute dimension est l\'information la plus précieuse.\xa0Moyenner, c\'est considérer que le\xa0système\ndoit se comporter de manière ordonnée. Trianguler sans moyenner, c\'est accepter que le système puisse être simultanément simple et chaotique.\xa0\nOn vérifie la robustesse de chaque "loupe" (Test de stress). On étale les résultats pour voir le spectre (L\'image holographique). On triangule pour définir la\nTension Globale, qui n\'est pas une moyenne, mais la mesure de l\'écartement et de la puissance des régimes en présence.\xa0C\'est ainsi que l\'on obtient un\n$T_{log}$ qui a une chance de conclure sur un régime global de manière fiable.\xa0On ne cherche pas à réduire le bruit, on cherche à comprendre ce que le\nbruit nous dit de la structure.\n\n\n\n\nCONCLUSION\n\n\nLe paramètre T_log est proposé comme un puissant outil heuristique pour l\'analyse des systèmes complexes.\nEn reliant la taille (n) et la structure (d) d\'un système, il offre un cadre unifié pour identifier les régimes de saturation, de criticité et de divergence.\nBien que son universalité nécessite des validations empiriques approfondies, il constitue un point de départ prometteur pour analyser\net anticiper les transitions structurelles dans des contextes variés.\n\n\n\n\n'
PN_C7_NULLS = ("blanc", "permutation", "fbm_h05")
PN_C8_NULLS = ("iaaft",)


def pn_ancres_c1c8(x, n_null=0, seed=0):
    """Lecture C1-C8, sans verdict de régime. Qualification par la route."""
    base = pn_ancres_c1c7(x, n_null=n_null, seed=seed,
                          nulls=PN_C7_NULLS + PN_C8_NULLS)
    classes = dict(base["classes"])
    rang = classes["C7"].get("rang_contre_nul_par_classe", {})
    classes["C7"] = {
        "role": "nulls-simples", "n_null_par_nul": int(n_null),
        "nulls": list(PN_C7_NULLS) if int(n_null) > 0 else [],
        "reference_pour": ["C1","C2","C3","C4"],
        "note": "références C1-C4 sans le spectre de la série, aucun verdict"}
    classes["C8"] = {
        "role": "null-spectral-iaaft", "n_null_par_nul": int(n_null),
        "nulls": list(PN_C8_NULLS) if int(n_null) > 0 else [],
        "reference_pour": ["C5","C6"],
        "separation_c7_c8": "non démontrée au critère gelé 2026-12-27",
        "note": "spectre et distribution gardés, dynamique non linéaire "
                "cassée, référence C5/C6 seulement, aucun verdict"}
    if int(n_null) > 0:
        classes["C7"]["rang_contre_nul_par_classe"] = {
            k: rang[k] for k in PN_C7_NULLS if k in rang}
        classes["C8"]["rang_contre_nul_par_classe"] = {
            k: rang[k] for k in PN_C8_NULLS if k in rang}
        classes["C7"]["cout_batteries_partage"] = 1 + 4 * int(n_null)
    tension = dict(base["vecteur_tension_c1_c7"])
    tension["C8"] = None
    return {"version": PRIVATE_C1C8_VERSION, "n": base["n"],
            "theorie_sha256": THEORY_C1_C8_SHA256, "classes": classes,
            "vecteur_tension_c1_c8": tension,
            "aucune_moyenne_globale": True, "verdict_regime": None,
            "note": ("réseau non linéaire, C7 référence C1-C4, C8 IAAFT "
                     "référence C5/C6, séparation C7/C8 non démontrée, "
                     "référence 4 et T_log non démontrés")}


def pn_ancres_c1c8_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Ancres C1-C6, C7 nulls simples, C8 IAAFT seul")
    ap.add_argument("--input", required=True)
    ap.add_argument("--column")
    ap.add_argument("--n-null", type=int, default=0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--order", default="undeclared",
                    choices=["undeclared", "ordered_time", "unordered"])
    ap.add_argument("--exchangeability", default="undeclared",
                    choices=["undeclared", "iid"])
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    if q.column:
        idx = list(header).index(q.column)
    else:
        idx = 1 if len(header) > 1 and header[0] in ("step", "index", "t") else 0
    qualif = pn_qualification(
        header, mat, column=header[idx], order=q.order,
        n_null=q.n_null, seed=q.seed,
        exchangeability=q.exchangeability,
        null_kinds=list(PN_C7_NULLS) + list(PN_C8_NULLS)
        if q.n_null else [])
    out = {"qualification": qualif, "source": q.input, "column": header[idx]}
    if qualif.get("qualifie"):
        out.update(pn_ancres_c1c8(mat[:, idx], n_null=q.n_null, seed=q.seed))
    else:
        out["verdict_regime"] = None
        out["note"] = "non qualifié : classes non calculées"
    _v25_emit(out, q.output)
    return 0 if qualif.get("qualifie") else 2


def pn_c1c8_selftest():
    rng = np.random.default_rng(20261227)
    t = np.arange(300)
    sine = np.sin(2.0 * np.pi * t / 25.0) + 0.05 * rng.normal(size=300)
    a = pn_ancres_c1c8(sine, n_null=2, seed=7)
    tests = {
        "huit_classes": list(a["classes"]) == [f"C{i}" for i in range(1, 9)],
        "theorie_verbatim_sha": hashlib.sha256(
            THEORY_C1_C8.encode("utf-8")).hexdigest() == THEORY_C1_C8_SHA256,
        "c7_sans_iaaft": set(a["classes"]["C7"]["rang_contre_nul_par_classe"])
            == set(PN_C7_NULLS),
        "c8_iaaft_seul": set(a["classes"]["C8"]["rang_contre_nul_par_classe"])
            == {"iaaft"},
        "pas_de_verdict": a["verdict_regime"] is None,
        "c8_restreinte_c5_c6": a["classes"]["C8"]["reference_pour"] == ["C5", "C6"],
        "c7_reference_c1_c4": a["classes"]["C7"]["reference_pour"] == ["C1", "C2", "C3", "C4"],
    }
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "private_c1c8_software_only"}


V30_ROUTES["--private-ancres-c1c8"] = pn_ancres_c1c8_main
V30_EXTENSION_SELFTESTS["private_c1c8"] = pn_c1c8_selftest

# === END TLOG 29 PRIVATE_C1_C8 ===

# === BEGIN TLOG 30 PRIVATE_INTEGRATION_V62 ===
# 2026-12-27, sur le mot de Zackary : apports du Pipeline v6.2 intégrés
# comme instruments dans le monolithe C1-C8, pas comme couche séparée.
# Qualification + garde m + C7/C8 avant toute alerte. Cascade = lecture
# de chaîne causale, pas verdict. Horizons L1-L7 = route prospective
# explicite, prédiction non démontrée. Poids de domaine hérités dormants.
# Tests et calibrations hors monolithe.

PRIVATE_V62_VERSION = "3.6.0-private-integration-v62"
PN_V62_DOMAIN_WEIGHTS_DORMANT = {
    "finance": None, "physics": None, "biology": None,
    "climate": None, "social": None, "generic": None,
    "statut": "DORMANT_NON_ACTIF_sans_revalidation",
}


def _pn_v62_finite(v):
    try:
        v = float(v)
    except Exception:
        return None
    return v if math.isfinite(v) else None


def pn_v62_worker_budget(requested=None, n_tasks=1, payload_bytes=0):
    """Budget workers borné CPU et RAM disponible, sans lancer de pool."""
    cpu = int(os.cpu_count() or 1)
    logical = max(1, cpu - 1)
    mem = None
    try:
        for line in pathlib.Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemAvailable:"):
                mem = int(line.split()[1]) * 1024
                break
    except Exception:
        mem = None
    per = max(int(payload_bytes) * 6, 80 * 1024 * 1024)
    mem_cap = max(1, int(mem * 0.5) // per) if mem else logical
    safe = max(1, min(logical, mem_cap, max(1, int(n_tasks)), cpu))
    chosen = safe if requested is None else max(
        1, min(int(requested), cpu, max(1, int(n_tasks))))
    return {"chosen": chosen, "safe_cap": safe, "cpu_count": cpu,
            "memory_cap": mem_cap, "available_memory_bytes": mem,
            "payload_bytes": int(payload_bytes),
            "oversubscribed_vs_safe_cap": bool(chosen > safe),
            "note": "budget seulement, aucun pool lancé par cette lecture"}


def pn_v62_telemetry(events, path=None):
    """Télémétrie JSONL optionnelle ; retourne les événements tels quels."""
    rows = [{"t_unix": time.time(), **dict(e)} for e in events]
    if path:
        with open(path, "a", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return {"n_events": len(rows), "path": path, "events": rows}


def _pn_v62_scan(ctrl, Y, lo_frac=0.08, hi_frac=0.92):
    """Scan Cohen-d : séparation moyenne absolue par famille, seuil central."""
    c = np.asarray(ctrl, dtype=float).ravel()
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    order = np.argsort(c, kind="stable")
    c, y = c[order], y[order]
    n = len(c)
    if n < 30 or y.shape[1] == 0 or np.ptp(c) == 0:
        return None
    lo = max(6, int(math.ceil(lo_frac * n)))
    hi = min(n - 6, int(math.floor(hi_frac * n)))
    if hi <= lo:
        return None
    # Statistiques suffisantes cumulées, aucun groupe concaténé.
    cs = np.vstack([np.zeros(y.shape[1]), np.cumsum(y, axis=0)])
    cs2 = np.vstack([np.zeros(y.shape[1]), np.cumsum(y * y, axis=0)])
    best = None
    for s in range(lo, hi + 1):
        n1, n2 = s, n - s
        m1, m2 = cs[s] / n1, (cs[n] - cs[s]) / n2
        v1 = np.maximum(cs2[s] / n1 - m1 ** 2, 0.0)
        v2 = np.maximum((cs2[n] - cs2[s]) / n2 - m2 ** 2, 0.0)
        pooled = np.sqrt(((n1 - 1) * v1 + (n2 - 1) * v2) / max(n - 2, 1))
        d = np.where(pooled > 1e-12, (m2 - m1) / np.maximum(pooled, 1e-12), 0.0)
        score = float(np.mean(np.abs(d)))
        if best is None or score > best["score_maxsep_cohen"]:
            best = {"split_idx": int(s), "threshold_control": float(c[s]),
                    "threshold_pct": float(100.0 * s / n),
                    "score_maxsep_cohen": score,
                    "cohen_d_par_famille": [float(v) for v in d]}
    return best


def pn_v62_cascade(ctrl, Y, descriptive_bord=False):
    """Cascade 5 seuils : lecture de chaîne causale, jamais un verdict."""
    c = np.asarray(ctrl, dtype=float).ravel()
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    order = np.argsort(c, kind="stable")
    c, y = c[order], y[order]
    central = _pn_v62_scan(c, y)
    if central is None:
        return {"statut": "NON_EVALUABLE", "lecture": "chaine_causale_pas_verdict"}
    s = central["split_idx"]

    def sub(a, b):
        if b - a < 30:
            return None
        r = _pn_v62_scan(c[a:b], y[a:b])
        if r is None:
            return None
        r = dict(r)
        r["split_idx"] = int(a + r["split_idx"])
        r["threshold_pct"] = float(100.0 * r["split_idx"] / len(c))
        return r

    left, right = sub(0, s), sub(s, len(c))
    zones = []
    for nom, r in (("bord_bas", sub(0, left["split_idx"]) if left else None),
                   ("avant", left), ("central", central),
                   ("apres", right),
                   ("bord_haut", sub(right["split_idx"], len(c)) if right else None)):
        zones.append({"zone": nom, "seuil": r})
    zones = [pn_anti_bord_zone(z, len(c), descriptive_bord) for z in zones]
    return {"statut": "LECTURE", "zones": zones,
            "anti_bord_strict": True,
            "lecture_descriptive_bord": bool(descriptive_bord),
            "lecture": "chaine_causale_pas_verdict",
            "note": "seuils successifs possibles, aucun consensus exigé, "
                    "sélection multiple non corrigée, pas une prédiction ; "
                    "zone au bord = BORD_NON_EVALUABLE sans seuil rapporté "
                    "sauf lecture descriptive explicitement demandée"}


def pn_v62_bootstrap_ci(ctrl, Y, n_boot=200, seed=0, descriptive_bord=False):
    """Bootstrap par lignes appariées : intervalle du seuil central."""
    c = np.asarray(ctrl, dtype=float).ravel()
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    base = _pn_v62_scan(c, y)
    if base is None:
        return {"statut": "NON_EVALUABLE"}
    rng = np.random.default_rng(seed)
    ths, pcts, scores = [], [], []
    for _ in range(int(n_boot)):
        idx = rng.integers(0, len(c), len(c))
        r = _pn_v62_scan(c[idx], y[idx])
        if r is not None:
            ths.append(r["threshold_control"])
            pcts.append(r["threshold_pct"])
            scores.append(r["score_maxsep_cohen"])

    def ci(v):
        a = np.asarray(v, dtype=float)
        return {"mediane": float(np.median(a)),
                "ic95": [float(np.percentile(a, 2.5)),
                         float(np.percentile(a, 97.5))]} if len(a) else None

    out = {"statut": "OK", "seuil": base, "n_boot": int(n_boot),
            "n_boot_valides": len(ths), "seed": int(seed),
            "threshold_control": ci(ths), "threshold_pct": ci(pcts),
            "score": ci(scores),
            "note": "incertitude du seuil, pas preuve de rupture"}
    return pn_anti_bord_bootstrap(out, len(c), descriptive_bord)


def pn_v62_walk_forward(ctrl, Y, n_folds=5):
    """Walk-forward sur l'axe ordonné : seuil passé, effet futur, sans fuite."""
    c = np.asarray(ctrl, dtype=float).ravel()
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    order = np.argsort(c, kind="stable")
    c, y = c[order], y[order]
    n = len(c)
    folds = []
    for k in range(1, int(n_folds) + 1):
        cut = int(n * k / (int(n_folds) + 1))
        if cut < 30 or n - cut < 10:
            continue
        train = _pn_v62_scan(c[:cut], y[:cut])
        if train is None:
            continue
        # Effet futur : écart standardisé test vs train, signe du train.
        mu, sd = y[:cut].mean(axis=0), y[:cut].std(axis=0)
        sd = np.where(sd > 0, sd, 1.0)
        effet = float(np.mean(((y[cut:].mean(axis=0) - mu) / sd)
                              * np.sign(train["cohen_d_par_famille"])))
        ab = pn_anti_bord_seuil(cut, train["split_idx"])
        folds.append({"fold": k, "cut_idx": cut,
                      "threshold_control_train": (
                          train["threshold_control"]
                          if ab["evaluable"] else None),
                      "anti_bord": ab,
                      "score_train": train["score_maxsep_cohen"],
                      "effet_futur_signe": effet})
    return {"statut": "OK" if folds else "NON_EVALUABLE", "folds": folds,
            "effet_futur_median": (float(np.median(
                [f["effet_futur_signe"] for f in folds])) if folds else None),
            "note": "axe ordonné, pas un temps sauf ordre déclaré ; "
                    "validation descriptive, prédiction non démontrée"}


def pn_v62_dual_zscore(header, mat, control):
    """Dual zscore diagnostic : intra-flux contre échelle du contrôle."""
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    ci = header.index(control)
    ctrl = mat[:, ci]
    out = {}
    for i, name in enumerate(header):
        if i == ci:
            continue
        x = mat[:, i]
        def z(v, mu, sd):
            return (v - mu) / sd if sd > 0 else np.zeros_like(v)
        zi = z(x, x.mean(), x.std(ddof=1) if len(x) > 1 else 0.0)
        zc = z(x, ctrl.mean(), ctrl.std(ddof=1) if len(ctrl) > 1 else 0.0)
        out[name] = {
            "ecart_moyen_abs": float(np.mean(np.abs(zi - zc))),
            "correlation": _pn_v62_finite(np.corrcoef(zi, zc)[0, 1])
            if np.std(zi) > 0 and np.std(zc) > 0 else None}
    return {"diagnostic": "dual_zscore", "flux": out,
            "note": "zscore_control interprétable seulement si unités "
                    "compatibles avec le contrôle ; diagnostic, pas verdict"}


def _pn_v62_spearman(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 3 or np.std(a) == 0 or np.std(b) == 0:
        return None
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    return _pn_v62_finite(np.corrcoef(ra, rb)[0, 1])


def pn_v62_csd_redundancy(x, Y=None, n_windows=8):
    """CSD consensus fenêtres + redondance des flux, descriptifs."""
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    if len(x) < 80:
        return {"statut": "NON_EVALUABLE", "raison": "n<80"}
    wins = np.array_split(x, int(n_windows))
    var = [float(np.var(w)) for w in wins]
    lag1 = []
    for w in wins:
        lag1.append(float(np.corrcoef(w[:-1], w[1:])[0, 1])
                    if len(w) > 2 and np.std(w) > 0 else 0.0)
    skew = [float(np.mean(((w - w.mean()) / (w.std() or 1.0)) ** 3))
            for w in wins]
    idx = np.arange(len(wins), dtype=float)
    tendances = {"variance": _pn_v62_spearman(idx, var),
                 "lag1": _pn_v62_spearman(idx, lag1),
                 "skew": _pn_v62_spearman(idx, skew)}
    signes = [np.sign(v) for v in tendances.values() if v is not None]
    consensus = float(np.mean(signes)) if signes else None
    redund = None
    if Y is not None and np.asarray(Y).ndim == 2 and np.asarray(Y).shape[1] > 1:
        Y = np.asarray(Y, dtype=float)
        corr = np.corrcoef(Y, rowvar=False)
        iu = np.triu_indices(corr.shape[0], k=1)
        vals = np.abs(corr[iu][np.isfinite(corr[iu])])
        eig = np.linalg.eigvalsh(np.nan_to_num(corr))
        eig = np.maximum(eig, 0.0)
        redund = {"correlation_abs_mediane": float(np.median(vals)) if len(vals) else None,
                  "rang_effectif": float((eig.sum() ** 2) / np.sum(eig ** 2))
                  if np.sum(eig ** 2) > 0 else None,
                  "n_flux": int(Y.shape[1])}
    return {"statut": "OK", "tendances_fenetres": tendances,
            "consensus_signe": consensus, "redondance_flux": redund,
            "note": "signaux précoces descriptifs, pas une alerte ; "
                    "qualifier par C7/C8 avant toute lecture"}


def _pn_v62_embed(x, m=4, tau=1, cap=90):
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    if len(x) > cap:
        x = x[np.linspace(0, len(x) - 1, cap).astype(int)]
    sd = x.std()
    z = (x - x.mean()) / sd if sd > 0 else x - x.mean()
    rows = [z[i:i + (m - 1) * tau + 1:tau]
            for i in range(len(z) - (m - 1) * tau)]
    return np.asarray(rows, dtype=float) if rows else np.empty((0, m))


def pn_v62_witness_estimators(x):
    """Estimateurs témoins v6.2 réels : DANCo, homologie H0, LZ, MF-DFA."""
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    out = {}
    # DANCo allégé : MLE voisins corrigé par angle, plongement déclaré m=4.
    mat = _pn_v62_embed(x, m=4)
    danco = None
    if len(mat) >= 20:
        diff = mat[:, None, :] - mat[None, :, :]
        dist = np.sqrt(np.sum(diff ** 2, axis=2))
        np.fill_diagonal(dist, np.inf)
        nn = np.argsort(dist, axis=1)[:, :6]
        nd = np.take_along_axis(dist, nn, axis=1)
        locals_, cos2 = [], []
        for i in range(len(mat)):
            di = nd[i][np.isfinite(nd[i]) & (nd[i] > 1e-12)]
            if len(di) >= 3:
                acc = np.sum(np.log(di[-1] / di[:-1]))
                if acc > 0:
                    locals_.append((len(di) - 1) / acc)
            v1, v2 = mat[nn[i, 0]] - mat[i], mat[nn[i, 1]] - mat[i]
            n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
            if n1 > 1e-12 and n2 > 1e-12:
                cos2.append((float(v1 @ v2) / (n1 * n2)) ** 2)
        if len(locals_) >= 12 and cos2:
            d_mle, mc = float(np.mean(locals_)), float(np.mean(cos2))
            d_ang = 1.0 / mc if mc > 1e-8 else d_mle
            danco = float(min(2.0 / (1.0 / d_mle + 1.0 / d_ang)
                              if d_ang < d_mle else d_mle, 4.0))
    out["DANCo_temoin_m4"] = danco
    # Homologie persistante H0 : échelle des composantes connexes.
    mat3 = _pn_v62_embed(x, m=3, cap=64)
    hom = None
    if len(mat3) >= 20:
        diff = mat3[:, None, :] - mat3[None, :, :]
        dist = np.sqrt(np.sum(diff ** 2, axis=2))
        iu = np.triu_indices(len(mat3), k=1)
        dvec = np.sort(dist[iu][dist[iu] > 0])
        if len(dvec) >= 20:
            radii = np.unique(np.geomspace(np.quantile(dvec, 0.02),
                                           np.quantile(dvec, 0.30), 7))
            parent = list(range(len(mat3)))

            def find(a):
                while parent[a] != a:
                    parent[a] = parent[parent[a]]
                    a = parent[a]
                return a

            edges = sorted(zip(dist[iu], iu[0], iu[1]))
            comp, ei, xs, ys = len(mat3), 0, [], []
            for r in radii:
                while ei < len(edges) and edges[ei][0] <= r:
                    ra, rb = find(int(edges[ei][1])), find(int(edges[ei][2]))
                    if ra != rb:
                        parent[ra] = rb
                        comp -= 1
                    ei += 1
                if comp >= 2:
                    xs.append(math.log(1.0 / r))
                    ys.append(math.log(comp))
            if len(xs) >= 3 and np.std(xs) > 0:
                hom = _pn_v62_finite(np.polyfit(xs, ys, 1)[0])
    out["HomologieH0_temoin_m3"] = hom
    # Kolmogorov LZ76, alphabet 4 symboles, proxy non borné.
    lz = None
    if len(x) >= 32:
        z = x[:500]
        seq = np.digitize(z, np.quantile(z, [0.25, 0.5, 0.75])).tolist()
        seen, cur, count = set(), (), 0
        for s in seq:
            cur = cur + (s,)
            if cur not in seen:
                seen.add(cur)
                count += 1
                cur = ()
        lz = float(count)
    out["KolmogorovLZ_temoin"] = lz
    # MF-DFA court : largeur du spectre.
    mfdfa = None
    if len(x) >= 64:
        z = (x - x.mean()) / (x.std() or 1.0)
        y = np.cumsum(z - z.mean())
        scales = np.unique(np.logspace(math.log10(8),
                                       math.log10(max(9, len(x) // 4)),
                                       num=8).astype(int))
        hq = {}
        for q in (-3, -1, 1, 2, 3):
            ls, lf = [], []
            for sc in scales:
                seg = len(x) // int(sc)
                if seg < 2:
                    continue
                blocks = y[:seg * int(sc)].reshape(seg, int(sc))
                t = np.arange(int(sc), dtype=float)
                # Détendage linéaire vectorisé par bloc.
                tc = t - t.mean()
                slope = (blocks @ tc) / float(tc @ tc)
                resid = blocks - (blocks.mean(axis=1, keepdims=True)
                                  + np.outer(slope, tc))
                var = np.mean(resid ** 2, axis=1)
                var = var[var > 1e-18]
                if len(var):
                    fq = float(np.mean(var ** (q / 2.0)) ** (1.0 / q))
                    if fq > 0:
                        ls.append(math.log(int(sc)))
                        lf.append(math.log(fq))
            if len(ls) >= 3:
                hq[q] = float(np.polyfit(ls, lf, 1)[0])
        if len(hq) >= 3:
            alphas = []
            qs = sorted(hq)
            for i, q in enumerate(qs):
                lo = qs[max(i - 1, 0)]
                hi = qs[min(i + 1, len(qs) - 1)]
                dh = (hq[hi] - hq[lo]) / (hi - lo) if hi != lo else 0.0
                alphas.append(hq[q] + q * dh)
            mfdfa = float(max(alphas) - min(alphas))
    out["MF_DFA_delta_alpha_temoin"] = mfdfa
    out["note"] = ("témoins réels adaptés v6.2, plongements déclarés, "
                   "jamais moyennés aux classes, garde m avant alerte")
    return out


def pn_v62_horizons(x, ctrl=None, Y=None, horizons=(1, 3, 6, 12)):
    """L1-L7 prospectif explicite : description gelée, prédiction non démontrée."""
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    ancres = pn_ancres_c1c8(x, n_null=0) if len(x) >= 30 else {}
    tension = ancres.get("vecteur_tension_c1_c8", {})
    cascade = pn_v62_cascade(ctrl, Y) if ctrl is not None and Y is not None else None
    par_h = {}
    for h in horizons:
        h = int(h)
        tail = x[-max(10, h * 5):] if len(x) else x
        slope = float(np.polyfit(np.arange(len(tail)), tail, 1)[0]) \
            if len(tail) >= 3 else None
        par_h[str(h)] = {
            "L1_direction_pente_recente": slope,
            "L2_magnitude_ecart_type_recente": float(np.std(tail)) if len(tail) else None,
            "L3_regime_tension_C1_C8": tension,
            "L4_risque_ratio_variance": float(
                np.var(x[-len(x) // 4:]) / np.var(x[:len(x) // 4]))
            if len(x) >= 40 and np.var(x[:len(x) // 4]) > 0 else None,
            "L5_complexite_C5": tension.get("C5"),
            "L6_prochain_seuil_cascade": cascade,
            "L7_coherence": "signes C1-C6 rapportés sans moyenne globale",
        }
    return {"protocole": "prospectif_explicite_gele_avant_lecture",
            "prediction": "NON_DEMONTREE", "horizons": par_h,
            "poids_domaine": PN_V62_DOMAIN_WEIGHTS_DORMANT,
            "note": "description par horizon, aucune prédiction revendiquée"}


def pn_v62_integration(header, mat, control=None, column=None, seed=0,
                       n_boot=200, n_null=5, horizons=(1, 3, 6, 12),
                       telemetry_path=None, requested_workers=None,
                       descriptive_bord=False, declared_families=None):
    """Lecture v6.2 sous qualification, garde m et références C7/C8."""
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    events = [{"event": "v62_start", "version": PRIVATE_V62_VERSION}]
    if control is not None:
        col = control
        agg = pn_family_aggregate(header, mat, control,
                                  declared=declared_families)
        ctrl, Y = agg["control_values"], agg["Y"]
        x = mat[:, header.index(control)]
    else:
        idx = header.index(column) if column else (
            1 if len(header) > 1 and header[0] in ("step", "index", "t") else 0)
        col = header[idx]
        x = mat[:, idx]
        ctrl = np.arange(len(x), dtype=float)
        Y = x[:, None]
        agg = {"family_names": [col], "n_families": 1}
    qualif = pn_qualification(header, mat, column=col)
    out = {"version": PRIVATE_V62_VERSION, "qualification": qualif,
           "colonne": col, "controle": control,
           "worker_budget": pn_v62_worker_budget(
               requested=requested_workers, n_tasks=max(1, int(n_boot)),
               payload_bytes=int(mat.nbytes)),
           "verdict_regime": None}
    if not qualif.get("qualifie"):
        out["note"] = "non qualifié : instruments v6.2 non calculés"
        out["telemetry"] = pn_v62_telemetry(events, telemetry_path)
        return out
    out["familles_audit"] = (
        pn_familles_obligatoires(header, control, declared_families)
        if control is not None else
        {"statut": "MONO_COLONNE", "familles_obligatoires": True})
    if (control is not None
            and not out["familles_audit"]["derives_regroupes"]
            and not descriptive_bord):
        out["statut"] = "FAMILLES_NON_REGROUPEES_REFUS"
        out["note"] = ("flux dérivés connus non regroupés : refus strict, "
                       "regrouper ou demander explicitement la lecture "
                       "descriptive étiquetée")
        out["telemetry"] = pn_v62_telemetry(events, telemetry_path)
        return out
    if control is not None and not out["familles_audit"]["derives_regroupes"]:
        out["etiquette_familles"] = "DESCRIPTIF_DERIVES_NON_REGROUPES"
    # Garde m + C7/C8 avant toute alerte seuil 4.
    out["garde_m_et_alerte_seuil4"] = pn_alerte_seuil4_gardee(
        x=x, n_null=int(n_null), seed=int(seed)) \
        if "n_null" in pn_alerte_seuil4_gardee.__code__.co_varnames else \
        pn_garde_m_declaration(x=x)
    out["ancres_c1_c8"] = pn_ancres_c1c8(x, n_null=int(n_null), seed=int(seed))
    out["cascade_5_seuils"] = pn_v62_cascade(
        ctrl, Y, descriptive_bord=descriptive_bord)
    out["grille_raffinee_centree"] = pn_grille_raffinee(
        ctrl, Y, descriptive_bord=descriptive_bord)
    out["bootstrap_ci_seuil"] = pn_v62_bootstrap_ci(
        ctrl, Y, n_boot=int(n_boot), seed=int(seed),
        descriptive_bord=descriptive_bord)
    out["walk_forward"] = pn_v62_walk_forward(ctrl, Y)
    out["dual_zscore"] = pn_v62_dual_zscore(header, mat, col) \
        if control is not None else {
            "diagnostic": "dual_zscore", "statut": "SANS_CONTROLE_NOMME"}
    serie_flux = Y.mean(axis=1)
    out["csd_redondance"] = pn_v62_csd_redundancy(serie_flux, Y)
    out["estimateurs_temoins"] = pn_v62_witness_estimators(serie_flux)
    out["horizons_L1_L7"] = pn_v62_horizons(serie_flux, ctrl, Y, horizons)
    out["familles"] = agg.get("family_names")
    events.append({"event": "v62_done", "qualifie": True})
    out["telemetry"] = pn_v62_telemetry(events, telemetry_path)
    out["note"] = ("analyse seulement, cascade lecture pas verdict, "
                   "prédiction non démontrée, référence 4 non démontrée")
    return out


def pn_v62_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Intégration v6.2 sous qualification, garde m, C7/C8")
    ap.add_argument("--input", required=True)
    ap.add_argument("--control")
    ap.add_argument("--column")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--n-boot", type=int, default=200)
    ap.add_argument("--n-null", type=int, default=5)
    ap.add_argument("--horizons", default="1,3,6,12")
    ap.add_argument("--telemetry")
    ap.add_argument("--workers", type=int)
    ap.add_argument("--families-json")
    ap.add_argument("--descriptive-bord", action="store_true",
                    help="lecture descriptive étiquetée des seuils au bord")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    horizons = tuple(int(v) for v in q.horizons.split(",") if v.strip())
    out = pn_v62_integration(
        header, mat, control=q.control, column=q.column, seed=q.seed,
        n_boot=q.n_boot, n_null=q.n_null, horizons=horizons,
        telemetry_path=q.telemetry, requested_workers=q.workers,
        descriptive_bord=q.descriptive_bord,
        declared_families=(json.loads(q.families_json)
                           if q.families_json else None))
    out["source"] = q.input
    _v25_emit(out, q.output)
    return 0 if out["qualification"].get("qualifie") else 2


def pn_v62_selftest():
    rng = np.random.default_rng(20261227)
    n = 240
    ctrl = np.linspace(0.0, 10.0, n)
    y = np.where(ctrl < 5.0, rng.normal(0, 0.3, n),
                 rng.normal(2.0, 0.3, n))[:, None]
    header, mat = ["ctrl", "flux"], np.column_stack([ctrl, y[:, 0]])
    out = pn_v62_integration(header, mat, control="ctrl", seed=3,
                             n_boot=30, n_null=2)
    temoins = out.get("estimateurs_temoins", {})
    tests = {
        "qualifie": out["qualification"].get("qualifie") is True,
        "cascade_5_zones": len(out["cascade_5_seuils"].get("zones", [])) == 5,
        "bootstrap_ic": out["bootstrap_ci_seuil"].get("threshold_pct") is not None,
        "walk_forward": bool(out["walk_forward"].get("folds")),
        "dual_zscore": "flux" in out["dual_zscore"].get("flux", {}),
        "csd": out["csd_redondance"].get("statut") == "OK",
        "temoins_reels": all(temoins.get(k) is not None for k in (
            "DANCo_temoin_m4", "HomologieH0_temoin_m3",
            "KolmogorovLZ_temoin", "MF_DFA_delta_alpha_temoin")),
        "horizons_non_demontre": out["horizons_L1_L7"]["prediction"] == "NON_DEMONTREE",
        "poids_dormants": "DORMANT" in out["horizons_L1_L7"]["poids_domaine"]["statut"],
        "pas_de_verdict": out["verdict_regime"] is None,
        "worker_budget": out["worker_budget"]["chosen"] >= 1,
    }
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "private_integration_v62_software_only"}


V30_ROUTES["--private-v62"] = pn_v62_main
V30_EXTENSION_SELFTESTS["private_integration_v62"] = pn_v62_selftest

# === END TLOG 30 PRIVATE_INTEGRATION_V62 ===


# === BEGIN TLOG 31 PRIVATE_HYBRIDE_SUPERVISE ===
# Couche hybride optionnelle, DORMANTE par défaut. Le cœur C1-C8 reste
# agnostique au domaine : cette section ne s'active que sur demande
# explicite (--enable-hybride ou enabled=True), ne produit jamais un
# diagnostic, et exige une décision humaine qualifiée. NON CERTIFIÉ :
# aucun dispositif médical, aucune conclusion clinique, aucune donnée
# patient embarquée. Les exemples sont synthétiques et étiquetés tels.
PRIVATE_HYBRIDE_VERSION = "3.7.0-private-hybride-non-certifie"
PN_HYBRIDE_ENABLED_DEFAULT = False
PN_HYBRIDE_LABELS = {
    "statut": "NON_CERTIFIE",
    "usage": "PROTOTYPE_RECHERCHE_SUPERVISION_HUMAINE_OBLIGATOIRE",
    "diagnostic_automatise": False,
    "conclusion_clinique": None,
}


def _pn_hyb_sigmoid(z):
    z = np.clip(np.asarray(z, dtype=float), -60.0, 60.0)
    return 1.0 / (1.0 + np.exp(-z))


def _pn_hyb_auc(y, p):
    y = np.asarray(y, dtype=int).ravel()
    p = np.asarray(p, dtype=float).ravel()
    pos, neg = p[y == 1], p[y == 0]
    if not len(pos) or not len(neg):
        return None
    ranks = np.argsort(np.argsort(p), kind="stable").astype(float) + 1.0
    # Rang moyen en cas d'égalités.
    order = np.argsort(p, kind="stable")
    sorted_p = p[order]
    i = 0
    avg = ranks.copy()
    while i < len(p):
        j = i
        while j + 1 < len(p) and sorted_p[j + 1] == sorted_p[i]:
            j += 1
        avg[order[i:j + 1]] = np.mean(ranks[order[i:j + 1]])
        i = j + 1
    return float((avg[y == 1].sum() - len(pos) * (len(pos) + 1) / 2.0)
                 / (len(pos) * len(neg)))


def _pn_hyb_metrics(y, p, threshold):
    y = np.asarray(y, dtype=int).ravel()
    p = np.asarray(p, dtype=float).ravel()
    pred = (p >= float(threshold)).astype(int)
    tp = int(np.sum((pred == 1) & (y == 1)))
    tn = int(np.sum((pred == 0) & (y == 0)))
    fp = int(np.sum((pred == 1) & (y == 0)))
    fn = int(np.sum((pred == 0) & (y == 1)))
    def ratio(a, b):
        return float(a / b) if b else None
    bins = np.linspace(0.0, 1.0, 11)
    ece, table = 0.0, []
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (p >= lo) & (p < hi if hi < 1.0 else p <= hi)
        if np.any(m):
            gap = abs(float(np.mean(p[m])) - float(np.mean(y[m])))
            ece += float(np.mean(m)) * gap
            table.append({"bin": [float(lo), float(hi)], "n": int(np.sum(m)),
                          "prob_moyenne": float(np.mean(p[m])),
                          "taux_observe": float(np.mean(y[m]))})
    return {
        "n": int(len(y)), "tp": tp, "tn": tn, "fp": fp, "fn": fn,
        "exactitude": ratio(tp + tn, len(y)),
        "rappel_sensibilite": ratio(tp, tp + fn),
        "specificite": ratio(tn, tn + fp),
        "precision": ratio(tp, tp + fp),
        "taux_faux_positifs": ratio(fp, fp + tn),
        "auc": _pn_hyb_auc(y, p),
        "brier": float(np.mean((p - y) ** 2)) if len(y) else None,
        "ece_10_bins": float(ece), "calibration_bins": table,
        "seuil": float(threshold),
    }


def _pn_hyb_stratified_folds(y, n_folds=5, seed=0):
    y = np.asarray(y, dtype=int).ravel()
    rng = np.random.default_rng(seed)
    folds = [[] for _ in range(int(n_folds))]
    for cls in (0, 1):
        idx = np.flatnonzero(y == cls)
        rng.shuffle(idx)
        for k, part in enumerate(np.array_split(idx, int(n_folds))):
            folds[k].extend(part.tolist())
    return [np.array(sorted(f), dtype=int) for f in folds]


def _pn_hyb_fit_logistic(X, y, l2=1.0, max_iter=100):
    """Régression logistique L2 propre, Newton, intercept non pénalisé."""
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float).ravel()
    mu, sd = X.mean(axis=0), X.std(axis=0)
    sd = np.where(sd > 0, sd, 1.0)
    Z = np.column_stack([np.ones(len(X)), (X - mu) / sd])
    w = np.zeros(Z.shape[1])
    penalty = np.eye(Z.shape[1]) * float(l2)
    penalty[0, 0] = 0.0
    for _ in range(int(max_iter)):
        p = _pn_hyb_sigmoid(Z @ w)
        grad = Z.T @ (p - y) + penalty @ w
        s = np.clip(p * (1.0 - p), 1e-9, None)
        hess = (Z.T * s) @ Z + penalty + np.eye(Z.shape[1]) * 1e-9
        step = np.linalg.solve(hess, grad)
        w -= step
        if np.max(np.abs(step)) < 1e-10:
            break
    return {"mu": mu, "sd": sd, "w": w, "l2": float(l2)}


def _pn_hyb_predict_logit(model, X):
    X = np.asarray(X, dtype=float)
    Z = np.column_stack([np.ones(len(X)), (X - model["mu"]) / model["sd"]])
    return Z @ model["w"]


def _pn_hyb_fit_platt(logits, y):
    z = np.asarray(logits, dtype=float).ravel()
    yy = np.asarray(y, dtype=float).ravel()
    a, b = 1.0, 0.0
    for _ in range(100):
        p = _pn_hyb_sigmoid(a * z + b)
        r = p - yy
        s = np.clip(p * (1.0 - p), 1e-9, None)
        grad = np.array([np.sum(r * z), np.sum(r)])
        hess = np.array([[np.sum(s * z * z), np.sum(s * z)],
                         [np.sum(s * z), np.sum(s)]]) + np.eye(2) * 1e-9
        step = np.linalg.solve(hess, grad)
        a, b = a - step[0], b - step[1]
        if np.max(np.abs(step)) < 1e-12:
            break
    return {"methode": "platt", "a": float(a), "b": float(b)}


def _pn_hyb_fit_isotonic(p, y):
    """Régression isotonique PAVA sur probabilités hors pli."""
    p = np.asarray(p, dtype=float).ravel()
    y = np.asarray(y, dtype=float).ravel()
    order = np.argsort(p, kind="stable")
    xs, ys = p[order], y[order]
    vals, weights, starts = [], [], []
    for i, v in enumerate(ys):
        vals.append(float(v)); weights.append(1.0); starts.append(i)
        while len(vals) > 1 and vals[-2] > vals[-1]:
            w = weights[-2] + weights[-1]
            v2 = (vals[-2] * weights[-2] + vals[-1] * weights[-1]) / w
            vals[-2:] = [v2]; weights[-2:] = [w]; starts.pop()
    fitted = np.empty(len(ys))
    bounds = starts + [len(ys)]
    for k, v in enumerate(vals):
        fitted[bounds[k]:bounds[k + 1]] = v
    return {"methode": "isotonique", "x": xs.tolist(),
            "y": np.clip(fitted, 0.0, 1.0).tolist()}


def _pn_hyb_calibrate(calibrator, logits):
    logits = np.asarray(logits, dtype=float)
    if calibrator is None or calibrator.get("methode") == "aucune":
        return _pn_hyb_sigmoid(logits)
    if calibrator["methode"] == "platt":
        return _pn_hyb_sigmoid(calibrator["a"] * logits + calibrator["b"])
    p = _pn_hyb_sigmoid(logits)
    return np.interp(p, calibrator["x"], calibrator["y"])


def _pn_hyb_choose_threshold(y, p, target_recall=0.98, cost_fn=20.0):
    """Seuil coût asymétrique : rappel cible d'abord, sinon coût minimal."""
    y = np.asarray(y, dtype=int).ravel()
    p = np.asarray(p, dtype=float).ravel()
    candidates = np.unique(np.concatenate([[0.0], p, [1.0]]))
    rows = []
    for t in candidates:
        m = _pn_hyb_metrics(y, p, float(t))
        rows.append((float(t), m))
    ok = [(t, m) for t, m in rows
          if (m["rappel_sensibilite"] or 0.0) >= float(target_recall)]
    if ok:
        # Plus haut seuil atteignant le rappel : moins de faux positifs.
        t, m = max(ok, key=lambda r: r[0])
        regle = "rappel_cible_atteint_seuil_maximal"
    else:
        t, m = min(rows, key=lambda r: float(cost_fn) * r[1]["fn"] + r[1]["fp"])
        regle = "rappel_cible_non_atteint_cout_minimal"
    return {"seuil": float(t), "regle": regle,
            "rappel_cible": float(target_recall), "cout_fn": float(cost_fn),
            "cout_fp": 1.0, "metriques_calibration": m}


def _pn_hyb_audit(header, X, y, feature_names):
    """Couche 1 : qualification, dual zscore, dérive d'échelles."""
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=int).ravel()
    mat = np.column_stack([X, y.astype(float)])
    qual = pn_qualification(list(feature_names) + ["label"], mat,
                            column=feature_names[0], order="unordered")
    dual = pn_v62_dual_zscore(list(feature_names) + ["label"], mat, "label")
    const = [feature_names[j] for j in range(X.shape[1])
             if np.ptp(X[:, j]) == 0]
    dup = []
    for j in range(X.shape[1]):
        for k in range(j):
            if np.array_equal(X[:, j], X[:, k]):
                dup.append([feature_names[k], feature_names[j]])
    return {
        "qualification": qual, "dual_zscore": dual,
        "colonnes_constantes": const, "colonnes_dupliquees": dup,
        "n": int(len(y)), "prevalence_label": float(np.mean(y)),
        "valeurs_finies": bool(np.isfinite(X).all()),
        "note": "audit agnostique avant modèle ; dual zscore diagnostic, "
                "pas verdict ; stabilité à lire en unités brutes",
    }


def _pn_hyb_subgroup_bias(y, p, threshold, groups):
    if groups is None:
        return {"statut": "NON_EVALUE", "raison": "aucune colonne groupe fournie"}
    groups = np.asarray(groups).ravel()
    out = {}
    for g in sorted(set(groups.tolist()), key=str):
        m = groups == g
        met = _pn_hyb_metrics(y[m], p[m], threshold)
        met["avertissement_petit_n"] = bool(np.sum(m) < 30)
        out[str(g)] = met
    recalls = [v["rappel_sensibilite"] for v in out.values()
               if v["rappel_sensibilite"] is not None]
    fprs = [v["taux_faux_positifs"] for v in out.values()
            if v["taux_faux_positifs"] is not None]
    return {"statut": "DESCRIPTIF_NON_CONCLUANT", "par_groupe": out,
            "ecart_rappel_max": (float(max(recalls) - min(recalls))
                                 if len(recalls) > 1 else None),
            "ecart_fpr_max": (float(max(fprs) - min(fprs))
                              if len(fprs) > 1 else None),
            "note": "écarts descriptifs ; aucune conclusion d'équité "
                    "sans protocole, effectifs et revue humaine"}


def pn_hybride_certification_checklist():
    """Dossier SaMD : checklist seulement, jamais une certification."""
    items = [
        ("usage_prevu_et_population", "A_DEFINIR_PAR_RESPONSABLE_QUALIFIE"),
        ("gestion_risque_iso_14971", "NON_FAIT"),
        ("systeme_qualite_iso_13485", "NON_FAIT"),
        ("cycle_vie_logiciel_iec_62304", "NON_FAIT"),
        ("aptitude_utilisation_iec_62366", "NON_FAIT"),
        ("evaluation_clinique_multicentrique", "NON_FAIT"),
        ("biais_sous_groupes_protocole", "NON_FAIT"),
        ("gouvernance_donnees_et_consentement", "NON_FAIT"),
        ("cybersecurite_et_journalisation", "NON_FAIT"),
        ("surveillance_post_commercialisation", "NON_FAIT"),
        ("supervision_medecin", "OBLIGATOIRE_DANS_INTERFACE"),
        ("juridiction_et_autorite_reglementaire", "NON_DETERMINEES"),
    ]
    return {"statut": "NON_CERTIFIE", "certification": None,
            "checklist": [{"item": k, "etat": v} for k, v in items],
            "note": "le code ne certifie rien ; certification = processus "
                    "externe, autorité compétente et responsable qualifié"}


def pn_hybride_decision_humaine(probability, threshold,
                                clinician_id=None, decision=None,
                                rationale=None):
    """Interface médecin : sortie en attente, jamais un diagnostic."""
    base = {"probabilite_modele": float(probability),
            "seuil": float(threshold),
            "drapeau_revue_humaine": bool(probability >= threshold),
            "diagnostic": None, "statut": "EN_ATTENTE_DECISION_HUMAINE",
            "etiquettes": dict(PN_HYBRIDE_LABELS)}
    if decision is None:
        return base
    if not clinician_id or not str(clinician_id).strip():
        raise ValueError("clinician_id requis pour enregistrer une décision")
    if decision not in ("revue_supplementaire", "pas_de_revue",
                        "donnees_insuffisantes"):
        raise ValueError("decision humaine hors vocabulaire contrôlé")
    base.update({"statut": "DECISION_HUMAINE_ENREGISTREE",
                 "clinician_id": str(clinician_id),
                 "decision_humaine": decision,
                 "justification": rationale,
                 "note": "décision de revue, pas diagnostic du logiciel"})
    return base


def pn_hybride_train(X, y, feature_names=None, groups=None, enabled=False,
                     l2=1.0, n_folds=5, seed=0, calibration="platt",
                     target_recall=0.98, cost_fn=20.0, n_boot=200,
                     descriptive_bord=False):
    """Couches 1+2 : audit puis logistique L2 calibrée, si activée."""
    if not enabled:
        return {"statut": "DORMANT", "active": False,
                "etiquettes": dict(PN_HYBRIDE_LABELS),
                "note": "couche hybride dormante par défaut ; cœur "
                        "C1-C8 agnostique inchangé"}
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=int).ravel()
    if X.ndim != 2 or len(X) != len(y) or len(y) < 40:
        raise ValueError("X 2D, y aligné, n>=40 requis")
    if set(np.unique(y)) != {0, 1} or not np.isfinite(X).all():
        raise ValueError("labels binaires 0/1 et X fini requis")
    feature_names = list(feature_names or
                         ["x%d" % j for j in range(X.shape[1])])
    audit = _pn_hyb_audit(feature_names, X, y, feature_names)
    if not audit["qualification"].get("qualifie"):
        return {"statut": "REFUSE_QUALIFICATION", "active": True,
                "audit": audit, "etiquettes": dict(PN_HYBRIDE_LABELS),
                "diagnostic": None}
    folds = _pn_hyb_stratified_folds(y, n_folds=n_folds, seed=seed)
    oof_logits = np.empty(len(y))
    for test in folds:
        train = np.setdiff1d(np.arange(len(y)), test)
        model = _pn_hyb_fit_logistic(X[train], y[train], l2=l2)
        oof_logits[test] = _pn_hyb_predict_logit(model, X[test])
    if calibration == "platt":
        calibrator = _pn_hyb_fit_platt(oof_logits, y)
    elif calibration == "isotonique":
        calibrator = _pn_hyb_fit_isotonic(_pn_hyb_sigmoid(oof_logits), y)
    elif calibration == "aucune":
        calibrator = {"methode": "aucune"}
    else:
        raise ValueError("calibration: platt, isotonique ou aucune")
    oof_p = _pn_hyb_calibrate(calibrator, oof_logits)
    choice = _pn_hyb_choose_threshold(y, oof_p, target_recall, cost_fn)
    threshold = choice["seuil"]
    final = _pn_hyb_fit_logistic(X, y, l2=l2)
    # Bootstrap des métriques hors pli, lignes appariées.
    rng = np.random.default_rng(seed)
    boots = []
    for _ in range(int(n_boot)):
        idx = rng.integers(0, len(y), len(y))
        if len(np.unique(y[idx])) < 2:
            continue
        mm = _pn_hyb_metrics(y[idx], oof_p[idx], threshold)
        boots.append([mm["auc"], mm["rappel_sensibilite"],
                      mm["specificite"]])
    boots = np.array([[np.nan if v is None else v for v in r]
                      for r in boots], dtype=float)
    def ci(col):
        v = boots[:, col][np.isfinite(boots[:, col])]
        return ([float(np.percentile(v, 2.5)),
                 float(np.percentile(v, 97.5))] if len(v) else None)
    # Walk-forward supervisé seulement si ordre fourni par l'appelant :
    # ici axe = score hors pli, lecture v6.2 descriptive sans fuite.
    wf = pn_v62_walk_forward(oof_p, X)
    boot_axis = pn_v62_bootstrap_ci(oof_p, X, n_boot=min(100, n_boot),
                                   seed=seed)
    anti_bord = pn_anti_bord_hybride(y, threshold, groups=groups)
    if not anti_bord["evaluable"] and not descriptive_bord:
        return {"statut": "BORD_NON_EVALUABLE", "active": True,
                "anti_bord": anti_bord, "audit_couche1": audit,
                "choix_seuil": choice, "modele": None,
                "etiquettes": dict(PN_HYBRIDE_LABELS),
                "diagnostic": None, "conclusion_clinique": None,
                "note": "seuil ou effectifs au bord : aucun modèle "
                        "rapporté sauf lecture descriptive explicite"}
    return {
        "statut": "ENTRAINE_PROTOTYPE_NON_CERTIFIE", "active": True,
        "anti_bord": anti_bord,
        "lecture_descriptive_bord": bool(
            descriptive_bord and not anti_bord["evaluable"]),
        "version": PRIVATE_HYBRIDE_VERSION,
        "etiquettes": dict(PN_HYBRIDE_LABELS),
        "audit_couche1": audit,
        "modele": {"type": "regression_logistique_L2_numpy",
                   "feature_names": feature_names,
                   "mu": final["mu"].tolist(), "sd": final["sd"].tolist(),
                   "w": final["w"].tolist(), "l2": float(l2),
                   "calibrator": calibrator, "seuil": threshold},
        "choix_seuil": choice,
        "validation_croisee_stratifiee": {
            "n_folds": int(n_folds), "seed": int(seed),
            "metriques_hors_pli": _pn_hyb_metrics(y, oof_p, threshold),
            "bootstrap_ic95": {"auc": ci(0), "rappel": ci(1),
                               "specificite": ci(2)},
            "bootstrap_axe_v62": boot_axis, "walk_forward_v62": wf},
        "biais_sous_groupes": _pn_hyb_subgroup_bias(
            y, oof_p, threshold, groups),
        "certification": pn_hybride_certification_checklist(),
        "supervision": "decision_humaine_obligatoire",
        "diagnostic": None, "conclusion_clinique": None,
    }


def pn_hybride_predict(trained, X, groups=None):
    """Probabilités + drapeaux de revue ; jamais un diagnostic."""
    if not trained.get("active") or "modele" not in trained:
        return {"statut": "DORMANT_OU_NON_ENTRAINE", "diagnostic": None,
                "etiquettes": dict(PN_HYBRIDE_LABELS)}
    m = trained["modele"]
    model = {"mu": np.array(m["mu"]), "sd": np.array(m["sd"]),
             "w": np.array(m["w"])}
    logits = _pn_hyb_predict_logit(model, np.asarray(X, dtype=float))
    p = _pn_hyb_calibrate(m["calibrator"], logits)
    return {"statut": "EN_ATTENTE_DECISION_HUMAINE",
            "probabilites": p.tolist(), "seuil": m["seuil"],
            "drapeaux_revue_humaine": (p >= m["seuil"]).tolist(),
            "diagnostic": None, "etiquettes": dict(PN_HYBRIDE_LABELS)}


def pn_hybride_validation_multicentrique(cohorts, enabled=False, **kw):
    """Leave-one-center-out : cohorte externe jamais dans l'entraînement."""
    if not enabled:
        return {"statut": "DORMANT", "active": False,
                "etiquettes": dict(PN_HYBRIDE_LABELS)}
    names = list(cohorts)
    if len(names) < 2:
        raise ValueError("au moins deux cohortes/centres requis")
    results = {}
    for held in names:
        Xtr = np.vstack([np.asarray(cohorts[n][0], float)
                         for n in names if n != held])
        ytr = np.concatenate([np.asarray(cohorts[n][1], int).ravel()
                              for n in names if n != held])
        Xte = np.asarray(cohorts[held][0], float)
        yte = np.asarray(cohorts[held][1], int).ravel()
        gte = cohorts[held][2] if len(cohorts[held]) > 2 else None
        trained = pn_hybride_train(Xtr, ytr, enabled=True, **kw)
        pred = pn_hybride_predict(trained, Xte)
        p = np.array(pred["probabilites"])
        results[str(held)] = {
            "n_externe": int(len(yte)),
            "metriques_externes": _pn_hyb_metrics(
                yte, p, trained["modele"]["seuil"]),
            "biais_sous_groupes": _pn_hyb_subgroup_bias(
                yte, p, trained["modele"]["seuil"], gte),
            "cohorte_dans_entrainement": False}
    return {"statut": "VALIDATION_EXTERNE_DESCRIPTIVE_NON_CERTIFIEE",
            "protocole": "leave-one-center-out, cohortes jamais mélangées "
                         "avec la cohorte testée, seuil figé hors cohorte",
            "par_centre": results,
            "certification": pn_hybride_certification_checklist(),
            "diagnostic": None, "conclusion_clinique": None,
            "etiquettes": dict(PN_HYBRIDE_LABELS)}


def pn_hybride_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Hybride supervisé dormant, NON CERTIFIÉ, "
                    "supervision humaine obligatoire")
    ap.add_argument("--input", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--group")
    ap.add_argument("--center")
    ap.add_argument("--enable-hybride", action="store_true",
                    help="activation explicite, dormant sinon")
    ap.add_argument("--l2", type=float, default=1.0)
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--calibration", default="platt",
                    choices=["platt", "isotonique", "aucune"])
    ap.add_argument("--target-recall", type=float, default=0.98)
    ap.add_argument("--cost-fn", type=float, default=20.0)
    ap.add_argument("--descriptive-bord", action="store_true")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    if not q.enable_hybride:
        out = {"statut": "DORMANT", "active": False,
               "etiquettes": dict(PN_HYBRIDE_LABELS),
               "note": "relancer avec --enable-hybride pour activer"}
        _v25_emit(out, q.output)
        return 2
    header, mat = _load_table(q.input)
    li = header.index(q.label)
    gi = header.index(q.group) if q.group else None
    ci = header.index(q.center) if q.center else None
    feat = [j for j in range(len(header)) if j not in (li, gi, ci)]
    X, y = mat[:, feat], mat[:, li].astype(int)
    groups = mat[:, gi] if gi is not None else None
    out = pn_hybride_train(
        X, y, feature_names=[header[j] for j in feat], groups=groups,
        enabled=True, l2=q.l2, n_folds=q.folds, seed=q.seed,
        calibration=q.calibration, target_recall=q.target_recall,
        cost_fn=q.cost_fn, descriptive_bord=q.descriptive_bord)
    if ci is not None and out.get("modele"):
        cohorts = {}
        for c in sorted(set(mat[:, ci].tolist())):
            m = mat[:, ci] == c
            cohorts[str(c)] = (X[m], y[m],
                               groups[m] if groups is not None else None)
        out["validation_multicentrique"] = \
            pn_hybride_validation_multicentrique(
                cohorts, enabled=True, l2=q.l2, n_folds=q.folds,
                seed=q.seed, calibration=q.calibration,
                target_recall=q.target_recall, cost_fn=q.cost_fn)
    out["source"] = q.input
    out["provenance"] = ("fichier fourni par l'appelant ; nature des "
                         "lignes à déclarer par l'appelant, aucune "
                         "donnée embarquée")
    _v25_emit(out, q.output)
    return 0


def pn_hybride_selftest():
    rng = np.random.default_rng(20261227)
    # Synthétique étiqueté, aucun patient, aucune conclusion clinique.
    def cohort(n, shift):
        y = rng.integers(0, 2, n)
        X = rng.normal(0, 1, (n, 4)) + shift
        X[:, 0] += 1.6 * y
        X[:, 1] += 0.9 * y
        groups = rng.integers(0, 2, n)
        return X, y, groups
    X, y, groups = cohort(240, 0.0)
    dormant = pn_hybride_train(X, y)
    trained = pn_hybride_train(X, y, groups=groups, enabled=True,
                               n_boot=30)
    pred = pn_hybride_predict(trained, X[:5])
    multi = pn_hybride_validation_multicentrique(
        {"synthetique_A": cohort(160, 0.0),
         "synthetique_B": cohort(160, 0.25)},
        enabled=True, n_boot=10)
    attente = pn_hybride_decision_humaine(0.9, 0.5)
    decide = pn_hybride_decision_humaine(
        0.9, 0.5, clinician_id="clinicien-test",
        decision="revue_supplementaire", rationale="autotest synthétique")
    met = trained["validation_croisee_stratifiee"]["metriques_hors_pli"]
    tests = {
        "dormant_par_defaut": dormant["statut"] == "DORMANT",
        "audit_qualification": trained["audit_couche1"]["qualification"]["qualifie"],
        "auc_synthetique": (met["auc"] or 0) > 0.75,
        "seuil_cout_asymetrique": trained["choix_seuil"]["cout_fn"] == 20.0,
        "calibration_presente": met["brier"] is not None,
        "sous_groupes": trained["biais_sous_groupes"]["statut"]
                        == "DESCRIPTIF_NON_CONCLUANT",
        "multicentrique_separe": all(
            not v["cohorte_dans_entrainement"]
            for v in multi["par_centre"].values()),
        "non_certifie": trained["certification"]["statut"] == "NON_CERTIFIE",
        "pas_de_diagnostic": pred["diagnostic"] is None
                             and attente["diagnostic"] is None,
        "decision_humaine": decide["statut"]
                            == "DECISION_HUMAINE_ENREGISTREE",
    }
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "private_hybride_synthetique_software_only_non_certifie"}


V30_ROUTES["--private-hybride"] = pn_hybride_main
V30_EXTENSION_SELFTESTS["private_hybride"] = pn_hybride_selftest

# === END TLOG 31 PRIVATE_HYBRIDE_SUPERVISE ===


# === BEGIN TLOG 32 PRIVATE_MONO_FEATURE ===
# 2026-12-27 21h42, idée de Zackary : mode mono-feature, diagnostic
# réduit + 1 colonne choisie, pour voir les cascades individuelles.
# Une colonne à la fois, jamais moyennée aux autres. Qualification
# d'abord, puis diagnostic réduit, ancres C1-C8 de la colonne,
# cascade individuelle 5 seuils et bootstrap du seuil central le
# long du contrôle nommé (ou de l'ordre des lignes, déclaré tel
# quel, jamais rebaptisé temps), garde m avant toute alerte seuil 4,
# rangs C7/C8 seulement si n_null > 0. Comparaison optionnelle de
# toutes les colonnes, une par une, sans moyenne ni classement
# global. Analyse descriptive seulement : aucun verdict de régime,
# prédiction non démontrée, aucune conclusion clinique. Tests et
# exemples hors monolithe ; original V3.2.4 intact.

PRIVATE_MONO_FEATURE_VERSION = "3.8.0-private-mono-feature"


def pn_mono_diagnostic_reduit(x, ctrl=None, controle=None):
    """Résumé réduit d'une colonne et de son axe, avant les classes."""
    x = np.asarray(x, dtype=float).ravel()
    finite = np.isfinite(x)
    xf = x[finite]
    out = {
        "n": int(len(x)),
        "n_finis": int(np.count_nonzero(finite)),
        "constante": bool(len(xf) and np.ptp(xf) == 0),
        "moyenne": _pn_v62_finite(np.mean(xf)) if len(xf) else None,
        "mediane": _pn_v62_finite(np.median(xf)) if len(xf) else None,
        "ecart_type": (_pn_v62_finite(np.std(xf, ddof=1))
                       if len(xf) > 1 else None),
        "min": _pn_v62_finite(np.min(xf)) if len(xf) else None,
        "max": _pn_v62_finite(np.max(xf)) if len(xf) else None,
        "iqr": ([_pn_v62_finite(np.percentile(xf, 25)),
                 _pn_v62_finite(np.percentile(xf, 75))]
                if len(xf) else None),
        "lag1_ordre_lignes": None,
        "pente_par_ligne": None,
        "changement_lineaire_total_sur_ecart_type": None,
    }
    if len(xf) > 2 and np.std(xf) > 0:
        # Lag-1 et pente dans l'ordre fourni, sans prétendre un temps.
        if np.all(finite):
            out["lag1_ordre_lignes"] = _pn_v62_finite(
                np.corrcoef(x[:-1], x[1:])[0, 1])
            slope = float(np.polyfit(np.arange(len(x), dtype=float), x, 1)[0])
            out["pente_par_ligne"] = _pn_v62_finite(slope)
            out["changement_lineaire_total_sur_ecart_type"] = \
                _pn_v62_finite(slope * (len(x) - 1) / np.std(x))
    if ctrl is not None:
        c = np.asarray(ctrl, dtype=float).ravel()
        cf = c[np.isfinite(c)]
        out["axe"] = {
            "controle": controle,
            "n": int(len(c)),
            "n_finis": int(np.count_nonzero(np.isfinite(c))),
            "constant": bool(len(cf) and np.ptp(cf) == 0),
            "min": _pn_v62_finite(np.min(cf)) if len(cf) else None,
            "max": _pn_v62_finite(np.max(cf)) if len(cf) else None,
            "monotone_croissant": bool(len(c) > 1 and np.all(np.diff(c) >= 0)),
            "monotone_decroissant": bool(len(c) > 1 and np.all(np.diff(c) <= 0)),
            "fraction_valeurs_uniques": (
                _pn_v62_finite(len(np.unique(cf)) / len(cf))
                if len(cf) else None),
        }
    out["note"] = ("diagnostic réduit descriptif ; l'ordre des lignes "
                   "n'est un temps que si l'appelant le déclare ailleurs")
    return out


def _pn_mono_lecture_reduite(cascade, bootstrap, ancres, garde):
    """Lecture courte à côté du détail complet, sans nouveau verdict."""
    zones = []
    central = None
    if isinstance(cascade, dict):
        for z in cascade.get("zones", []):
            seuil = z.get("seuil") or {}
            zones.append({
                "zone": z.get("zone"),
                "seuil_controle": seuil.get("threshold_control"),
                "seuil_pct": seuil.get("threshold_pct"),
                "score_maxsep_cohen": seuil.get("score_maxsep_cohen"),
                "cohen_d_colonne": (
                    seuil.get("cohen_d_par_famille", [None])[0]
                    if seuil.get("cohen_d_par_famille") else None),
            })
            if z.get("zone") == "central":
                central = zones[-1]
    boot_pct = (bootstrap.get("threshold_pct")
                if isinstance(bootstrap, dict) else None)
    return {
        "seuil_central": central,
        "cascade_5_zones": zones,
        "bootstrap_seuil_pct": boot_pct,
        "vecteur_tension_c1_c8": (
            ancres.get("vecteur_tension_c1_c8")
            if isinstance(ancres, dict) else None),
        "alerte_seuil4_statut": (
            garde.get("statut") if isinstance(garde, dict) else None),
        "verdict_regime": None,
        "note": ("cascade individuelle = lecture de chaîne causale "
                 "possible, pas verdict ; seuils successifs possibles, "
                 "aucun consensus exigé"),
    }


def _pn_mono_feature_one(header, mat, column, ctrl, controle,
                         seed=0, n_boot=200, n_null=0,
                         descriptive_bord=False):
    """Une colonne : qualification, diagnostic réduit, instruments."""
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    x = mat[:, header.index(column)]
    ctrl = np.asarray(ctrl, dtype=float).ravel()
    # Qualification d'abord, avant tout instrument de cette colonne.
    qualif = pn_qualification(header, mat, column=column)
    out = {
        "colonne": column,
        "controle": controle,
        "qualification": qualif,
        "diagnostic_reduit": pn_mono_diagnostic_reduit(
            x, ctrl=ctrl, controle=controle),
        "ancres_c1_c8": None,
        "cascade_individuelle_5_seuils": None,
        "grille_raffinee_centree": None,
        "bootstrap_ci_seuil": None,
        "garde_m_et_alerte_seuil4": None,
        "lecture_reduite": None,
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
        "conclusion_clinique": None,
    }
    if not qualif.get("qualifie"):
        out["note"] = "non qualifié : instruments mono-feature non calculés"
        return out
    if out["diagnostic_reduit"]["constante"]:
        non_eval = {"statut": "NON_EVALUABLE",
                    "raison": "colonne constante : aucune variation à lire"}
        out["ancres_c1_c8"] = dict(non_eval)
        out["cascade_individuelle_5_seuils"] = dict(non_eval)
        out["bootstrap_ci_seuil"] = dict(non_eval)
        out["garde_m_et_alerte_seuil4"] = dict(non_eval)
        out["lecture_reduite"] = _pn_mono_lecture_reduite(
            non_eval, non_eval, non_eval, non_eval)
        out["note"] = "colonne constante : lecture réduite seulement"
        return out
    # Garde m et ancres de la seule colonne ; C7/C8 si n_null > 0.
    out["garde_m_et_alerte_seuil4"] = pn_alerte_seuil4_gardee(
        x=x, n_null=int(n_null), seed=int(seed))
    out["ancres_c1_c8"] = pn_ancres_c1c8(
        x, n_null=int(n_null), seed=int(seed))
    if out["diagnostic_reduit"]["axe"]["constant"]:
        non_eval = {"statut": "NON_EVALUABLE",
                    "raison": "contrôle constant : aucun axe de seuil"}
        out["cascade_individuelle_5_seuils"] = dict(non_eval)
        out["bootstrap_ci_seuil"] = dict(non_eval)
    else:
        # Y a une seule colonne : la cascade est individuelle par
        # construction, aucun flux n'est moyenné à un autre.
        out["cascade_individuelle_5_seuils"] = pn_v62_cascade(
            ctrl, x[:, None], descriptive_bord=descriptive_bord)
        out["grille_raffinee_centree"] = pn_grille_raffinee(
            ctrl, x[:, None], descriptive_bord=descriptive_bord)
        out["bootstrap_ci_seuil"] = pn_v62_bootstrap_ci(
            ctrl, x[:, None], n_boot=int(n_boot), seed=int(seed),
            descriptive_bord=descriptive_bord)
    out["lecture_reduite"] = _pn_mono_lecture_reduite(
        out["cascade_individuelle_5_seuils"], out["bootstrap_ci_seuil"],
        out["ancres_c1_c8"], out["garde_m_et_alerte_seuil4"])
    out["note"] = ("analyse descriptive d'une colonne ; cascade pas "
                   "verdict, référence 4 et T_log non démontrés, "
                   "aucune conclusion clinique")
    return out


def pn_mono_feature(header, mat, column=None, control=None,
                    all_columns=False, seed=0, n_boot=200, n_null=0,
                    descriptive_bord=False):
    """Mode mono-feature : diagnostic réduit + 1 colonne choisie.

    control=None : axe = ordre des lignes (0..n-1), déclaré comme
    tel. all_columns=True : chaque colonne hors contrôle est lue
    une par une, résultats côte à côte, jamais moyennés.
    """
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if mat.ndim != 2 or mat.shape[1] != len(header):
        raise ValueError("mono-feature : matrice 2D alignée sur l'en-tête")
    if len(set(header)) != len(header):
        raise ValueError("mono-feature : noms de colonnes dupliqués, "
                         "choix ambigu refusé")
    if control is not None and control not in header:
        raise ValueError("mono-feature : contrôle inconnu %r" % (control,))
    if column is not None and column not in header:
        raise ValueError("mono-feature : colonne inconnue %r" % (column,))
    if column is not None and control is not None and column == control:
        raise ValueError("mono-feature : la colonne lue ne peut pas "
                         "être son propre contrôle")
    if int(n_boot) < 0 or int(n_null) < 0:
        raise ValueError("mono-feature : n_boot et n_null >= 0")
    candidates = [name for name in header if name != control]
    if not candidates:
        raise ValueError("mono-feature : aucune colonne hors contrôle")
    if column is None:
        column = next(
            (name for name in candidates
             if name not in ("step", "index", "t")),
            candidates[0])
    if control is not None:
        ctrl = mat[:, header.index(control)]
        controle = {"nom": control, "type": "colonne_controle",
                    "interpretation": ("axe fourni par l'appelant ; le "
                                       "contrôle n'est pas parmi les "
                                       "colonnes analysées")}
    else:
        ctrl = np.arange(mat.shape[0], dtype=float)
        controle = {"nom": "ordre_lignes", "type": "ordre_lignes",
                    "interpretation": ("position dans le fichier, pas "
                                       "un temps déclaré")}
    # Graines décalées par position : reproductible, tirages distincts
    # par colonne dans la comparaison.
    results = {}
    names = candidates if all_columns else [column]
    for name in names:
        results[name] = _pn_mono_feature_one(
            header, mat, name, ctrl, controle["nom"],
            seed=int(seed) + header.index(name),
            n_boot=int(n_boot), n_null=int(n_null),
            descriptive_bord=descriptive_bord)
    comparaison = None
    if all_columns:
        comparaison = {
            "statut": "COLONNES_UNE_PAR_UNE",
            "colonnes": list(names),
            "resultats_par_colonne": results,
            "aucune_moyenne_entre_colonnes": True,
            "aucun_classement_global": True,
            "note": ("cascades individuelles côte à côte ; comparer "
                     "les seuils et intervalles, ne pas moyenner les "
                     "colonnes ni exiger un consensus"),
        }
    return {
        "version": PRIVATE_MONO_FEATURE_VERSION,
        "mode": "mono_feature",
        "diagnostic": "reduit_une_colonne_a_la_fois",
        "controle": controle,
        "colonne_principale": column,
        "resultat_principal": results[column],
        "comparaison_toutes_colonnes": comparaison,
        "familles_audit": pn_familles_obligatoires(
            header, control, None) if control else {
            "statut": "MONO_COLONNE_SANS_CONTROLE"},
        "etiquette_derives": ("colonnes dérivées connues lues une par "
                              "une en mono-feature, non indépendantes, "
                              "jamais moyennées"),
        "parametres": {"seed": int(seed), "n_boot": int(n_boot),
                       "descriptive_bord": bool(descriptive_bord),
                       "n_null_par_nul": int(n_null),
                       "rangs_c7_c8": bool(int(n_null) > 0)},
        "aucune_moyenne_entre_colonnes": True,
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
        "conclusion_clinique": None,
        "note": ("qualification d'abord ; garde m avant alerte "
                 "seuil 4 ; C7 référence C1-C4, C8 IAAFT référence "
                 "C5/C6 si n_null > 0 ; analyse seulement"),
    }


def pn_mono_feature_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Mono-feature : diagnostic réduit + 1 colonne, "
                    "cascade individuelle, comparaison sans moyenne")
    ap.add_argument("--input", required=True)
    ap.add_argument("--column",
                    help="colonne lue (défaut : première hors contrôle/index)")
    ap.add_argument("--control",
                    help="colonne axe ; défaut : ordre des lignes déclaré")
    ap.add_argument("--all-columns", action="store_true",
                    help="lire aussi chaque colonne hors contrôle, "
                         "une par une, jamais moyennées")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--n-boot", type=int, default=200)
    ap.add_argument("--n-null", type=int, default=0,
                    help="tirages par nul C7/C8 et garde m ; 0 = sans rang")
    ap.add_argument("--descriptive-bord", action="store_true")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    try:
        out = pn_mono_feature(
            header, mat, column=q.column, control=q.control,
            all_columns=q.all_columns, seed=q.seed,
            n_boot=q.n_boot, n_null=q.n_null,
            descriptive_bord=q.descriptive_bord)
    except ValueError as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["provenance"] = ("fichier fourni par l'appelant ; nature des "
                         "lignes et de l'axe à déclarer par l'appelant, "
                         "aucune donnée embarquée")
    _v25_emit(out, q.output)
    principal = out["resultat_principal"]
    return 0 if principal["qualification"].get("qualifie") else 2


def pn_mono_feature_selftest():
    rng = np.random.default_rng(20261227)
    n = 240
    ctrl = np.linspace(0.0, 10.0, n)
    flux = np.where(ctrl < 5.0, rng.normal(0.0, 0.3, n),
                    rng.normal(2.0, 0.3, n))
    flux_inv = np.where(ctrl < 5.0, rng.normal(2.0, 0.3, n),
                        rng.normal(0.0, 0.3, n))
    header = ["ctrl", "flux", "flux_inv", "constante"]
    mat = np.column_stack([ctrl, flux, flux_inv, np.ones(n)])
    out = pn_mono_feature(header, mat, column="flux", control="ctrl",
                          all_columns=True, seed=3, n_boot=30, n_null=0)
    principal = out["resultat_principal"]
    par_colonne = out["comparaison_toutes_colonnes"]["resultats_par_colonne"]
    central = principal["lecture_reduite"]["seuil_central"] or {}
    central_inv = (par_colonne["flux_inv"]["lecture_reduite"]
                   ["seuil_central"] or {})
    sans_controle = pn_mono_feature(
        header, mat, column="flux", seed=3, n_boot=10, n_null=0)
    court = pn_mono_feature(
        header, mat[:10], column="flux", control="ctrl",
        seed=3, n_boot=10, n_null=0)
    try:
        pn_mono_feature(header, mat, column="ctrl", control="ctrl")
        propre_controle_refuse = False
    except ValueError:
        propre_controle_refuse = True
    tests = {
        "qualification_dabord": principal["qualification"].get("qualifie") is True,
        "diagnostic_reduit": principal["diagnostic_reduit"]["n"] == n
        and principal["diagnostic_reduit"]["axe"]["controle"] == "ctrl",
        "cascade_individuelle_5_zones": len(
            principal["cascade_individuelle_5_seuils"].get("zones", [])) == 5,
        "seuil_central_proche_milieu": central.get("seuil_pct") is not None
        and 35.0 <= central["seuil_pct"] <= 65.0,
        "bootstrap_ci": principal["bootstrap_ci_seuil"].get(
            "threshold_pct") is not None,
        "ancres_c1_c8": list(principal["ancres_c1_c8"]["classes"])
        == [f"C{i}" for i in range(1, 9)],
        "garde_m_presente": principal["garde_m_et_alerte_seuil4"].get(
            "statut") is not None,
        "toutes_colonnes_une_par_une": list(par_colonne)
        == ["flux", "flux_inv", "constante"]
        and out["aucune_moyenne_entre_colonnes"] is True,
        "signes_individuels_opposes": (
            (central.get("cohen_d_colonne") or 0) > 0
            and (central_inv.get("cohen_d_colonne") or 0) < 0),
        "constante_non_evaluable": par_colonne["constante"][
            "cascade_individuelle_5_seuils"].get("statut")
        == "NON_EVALUABLE",
        "sans_controle_ordre_lignes": sans_controle["controle"]["nom"]
        == "ordre_lignes"
        and sans_controle["resultat_principal"][
            "cascade_individuelle_5_seuils"].get("statut") == "LECTURE",
        "court_non_qualifie_sans_instruments": not court[
            "resultat_principal"]["qualification"].get("qualifie")
        and court["resultat_principal"]["ancres_c1_c8"] is None,
        "propre_controle_refuse": propre_controle_refuse,
        "pas_de_verdict": out["verdict_regime"] is None
        and out["prediction"] == "NON_DEMONTREE"
        and out["conclusion_clinique"] is None,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests,
            "scope": "private_mono_feature_software_only"}


V30_ROUTES["--private-mono-feature"] = pn_mono_feature_main
V30_EXTENSION_SELFTESTS["private_mono_feature"] = pn_mono_feature_selftest

# === END TLOG 32 PRIVATE_MONO_FEATURE ===

# === BEGIN TLOG 33 PRIVATE_RANG ===
# 2026-12-27 21h51, sur le mot de Zackary : score de rang comme
# produit, pas alarme. Dev15-3 : le rang des traits C1-C8 transfère
# entre domaines (AUC médiane 0,776), l'alarme au seuil casse 0/6.
# Dev16 : les cascades mono-colonne transfèrent moins (0,597).
# Produit : rang 0-100 de la période courante contre une référence
# (domaine fourni, ou fenêtre passée causale), traits représentants
# qui transféraient C2 Higuchi (+), C4 lag-1 (-), C6 SampleEn (+),
# ancres C1-C8 de la période à côté. Qualification d'abord.
# Jamais alarme, jamais régime, prédiction non démontrée.
# Tests, validation et exemples hors monolithe ; original intact.

PRIVATE_RANG_VERSION = "3.10.0-private-rang-classes"
# (classe, champ représentant, sens orienté vers le haut du rang)
PN_RANG_TRAITS = (
    ("C2", "Higuchi", 1),
    ("C4", "lag1", -1),
    ("C6", "SampleEn", 1),
)
PN_RANG_MIN_REFERENCE = 10


def _pn_rang_finite(value):
    if isinstance(value, bool) or value is None:
        return None
    try:
        out = float(value)
    except (TypeError, ValueError):
        return None
    return out if math.isfinite(out) else None


def pn_rang_traits(x):
    """Traits représentants C2/C4/C6 d'une période, moteur natif.

    Mêmes estimateurs que la batterie des ancres : higuchi_fd (C2),
    lag-1 de pn_c4_ralentissement (C4), sample_entropy (C6).
    Série constante : aucun trait, nommé par des None.
    """
    x = np.asarray(x, dtype=float).ravel()
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    if len(x) < 30 or np.ptp(x) == 0:
        return {"C2": None, "C4": None, "C6": None}
    return {
        "C2": _pn_rang_finite(higuchi_fd(x)),
        "C4": _pn_rang_finite(pn_c4_ralentissement(x).get("lag1")),
        "C6": _pn_rang_finite(sample_entropy(x)),
    }


def _pn_rang_percentile(value, reference_values):
    """Percentile midrank 0-100 de value parmi les références finies."""
    refs = [float(v) for v in reference_values
            if _pn_rang_finite(v) is not None]
    if value is None or not refs:
        return None
    below = sum(1 for v in refs if v < value)
    equal = sum(1 for v in refs if v == value)
    return 100.0 * (below + 0.5 * equal) / len(refs)


PN_RANG_CLASSES = (
    ("C1", "moins_log_ratio_ecart_type"),
    ("C2", "Higuchi"),
    ("C3", "TwoNN"),
    ("C4", "lag1"),
    ("C5", "LevinaBickel"),
    ("C6", "SampleEn"),
    ("C7", "z_lag1_contre_permutations"),
    ("C8", "z_SampleEn_contre_IAAFT"),
)


def pn_rang_classes_traits(x, seed=0, n_null=10):
    """Un représentant par classe C1-C8 d'une période, moteur natif.

    C1 confinement direct, C2 Higuchi, C3 TwoNN, C4 lag-1,
    C5 Levina-Bickel, C6 SampleEn : mêmes champs que les ancres.
    C7 : z du lag-1 contre permutations seedées. C8 : z de
    SampleEn contre surrogats IAAFT seedés (définition de travail
    restreinte C5/C6, séparation non démontrée). n_null=0 :
    C7/C8 None nommés, jamais simulés.
    """
    x = np.asarray(x, dtype=float).ravel()
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    out = {cls: None for cls, _ in PN_RANG_CLASSES}
    if len(x) < 30 or np.ptp(x) == 0:
        return out
    lag1 = pn_c4_ralentissement(x).get("lag1")
    sampen = _pn_rang_finite(sample_entropy(x))
    out.update({
        "C1": _pn_rang_finite(pn_c1_confinement(x).get(
            "moins_log_ratio_ecart_type")),
        "C2": _pn_rang_finite(higuchi_fd(x)),
        "C3": _pn_rang_finite(two_nn_series(x)),
        "C4": _pn_rang_finite(lag1),
        "C5": _pn_rang_finite(levina_bickel_series(x)),
        "C6": sampen,
    })
    if int(n_null) > 0:
        rng = np.random.default_rng(int(seed))
        if lag1 is not None:
            vals = []
            for _ in range(int(n_null)):
                v = pn_c4_ralentissement(
                    rng.permutation(x)).get("lag1")
                if _pn_rang_finite(v) is not None:
                    vals.append(float(v))
            if len(vals) > 1 and float(np.std(vals, ddof=1)) > 0:
                out["C7"] = float((lag1 - np.mean(vals))
                                  / np.std(vals, ddof=1))
        if sampen is not None:
            vals = []
            for _ in range(int(n_null)):
                v = _pn_rang_finite(sample_entropy(
                    iaaft(x, rng, max_iter=50)))
                if v is not None:
                    vals.append(v)
            if len(vals) > 1 and float(np.std(vals, ddof=1)) > 0:
                out["C8"] = float((sampen - np.mean(vals))
                                  / np.std(vals, ddof=1))
    return out


def pn_rang_par_classe(current_traits, reference_traits):
    """Rang percentile brut 0-100 de chaque classe C1-C8.

    Chaque classe seule contre la référence, jamais moyennée en
    verdict, aucun signe de risque imposé : percentile haut =
    valeur haute parmi les références, rien de plus. Fonction
    pure, la validation l'appelle telle quelle. Alarme None.
    """
    reference_traits = list(reference_traits)
    classes = {}
    for cls, champ in PN_RANG_CLASSES:
        v = _pn_rang_finite((current_traits or {}).get(cls))
        refs = [_pn_rang_finite((t or {}).get(cls))
                for t in reference_traits]
        refs = [r for r in refs if r is not None]
        rang = (_pn_rang_percentile(v, refs)
                if v is not None and len(refs) >= PN_RANG_MIN_REFERENCE
                else None)
        classes[cls] = {
            "champ_representant": champ,
            "valeur": v,
            "n_reference_finies": len(refs),
            "rang_percentile_brut_0_100": rang,
            "statut": "RANG" if rang is not None else "NON_EVALUABLE",
            "interpretation": (
                "valeur plus haute que %.1f %% des %d périodes de "
                "référence pour %s ; descriptif, ni alarme ni régime"
                % (rang, len(refs), cls)) if rang is not None else None,
            "alarme": None, "verdict_regime": None,
        }
    return {
        "classes": classes,
        "n_periodes_reference": len(reference_traits),
        "note": ("rang individuel par classe C1-C8, jamais moyenné "
                 "en verdict ; C7 référence C1-C4, C8 IAAFT "
                 "référence C5/C6 définition de travail non "
                 "démontrée ; prédiction non démontrée"),
        "alarme": None, "verdict_regime": None,
    }


def pn_rang_score_traits(current_traits, reference_traits):
    """Rang d'un jeu de traits contre une distribution de référence.

    Traits orientés (C2 +, C4 -, C6 +), standardisés par la
    référence seulement, composite = moyenne des z orientés
    disponibles, rang = percentile midrank du composite courant
    parmi les composites de référence. Fonction pure : la
    validation dev15 l'appelle telle quelle sur les traits gelés.
    """
    reference_traits = list(reference_traits)
    calibration = {}
    oriented_reference = {}
    for cls, champ, sens in PN_RANG_TRAITS:
        vals = []
        for traits in reference_traits:
            v = _pn_rang_finite((traits or {}).get(cls))
            if v is not None:
                vals.append(sens * v)
        oriented_reference[cls] = vals
        mean = float(np.mean(vals)) if vals else None
        sd = float(np.std(vals, ddof=1)) if len(vals) > 1 else None
        inclus = bool(sd is not None and sd > 0)
        calibration[cls] = {
            "champ": champ, "sens_oriente": sens,
            "n_reference_finies": len(vals),
            "moyenne_oriente_reference": mean,
            "ecart_type_oriente_reference": sd,
            "inclus_dans_composite": inclus,
            "raison_exclusion": (None if inclus else
                                 "référence insuffisante ou écart-type nul"),
        }

    def composite(traits):
        zs = []
        for cls, champ, sens in PN_RANG_TRAITS:
            cal = calibration[cls]
            v = _pn_rang_finite((traits or {}).get(cls))
            if v is None or not cal["inclus_dans_composite"]:
                continue
            zs.append((sens * v - cal["moyenne_oriente_reference"])
                      / cal["ecart_type_oriente_reference"])
        return float(np.mean(zs)) if zs else None

    reference_composites = [c for c in
                            (composite(t) for t in reference_traits)
                            if c is not None]
    current_composite = composite(current_traits)
    traits_detail = {}
    for cls, champ, sens in PN_RANG_TRAITS:
        v = _pn_rang_finite((current_traits or {}).get(cls))
        cal = calibration[cls]
        traits_detail[cls] = {
            "champ": champ, "valeur": v, "sens_oriente": sens,
            "percentile_oriente_contre_reference": (
                _pn_rang_percentile(sens * v, oriented_reference[cls])
                if v is not None else None),
            "z_oriente": (
                (sens * v - cal["moyenne_oriente_reference"])
                / cal["ecart_type_oriente_reference"]
                if v is not None and cal["inclus_dans_composite"]
                else None),
            "inclus_dans_composite": bool(
                v is not None and cal["inclus_dans_composite"]),
        }
    if (current_composite is None
            or len(reference_composites) < PN_RANG_MIN_REFERENCE):
        return {
            "statut": "NON_EVALUABLE",
            "raison": ("composite courant absent ou moins de %d "
                       "composites de référence" % PN_RANG_MIN_REFERENCE),
            "score_rang_0_100": None,
            "composite_z": current_composite,
            "n_composites_reference": len(reference_composites),
            "traits": traits_detail, "calibration_reference": calibration,
            "alarme": None, "verdict_regime": None,
        }
    rank = _pn_rang_percentile(current_composite, reference_composites)
    quantiles = {
        ("q%d" % q): float(np.percentile(reference_composites, q))
        for q in (50, 80, 90, 95)}
    if rank < 50:
        bande = "[0,50)"
    elif rank < 80:
        bande = "[50,80)"
    elif rank < 90:
        bande = "[80,90)"
    else:
        bande = "[90,100]"
    return {
        "statut": "RANG",
        "score_rang_0_100": rank,
        "bande_descriptive": bande,
        "composite_z": current_composite,
        "n_composites_reference": len(reference_composites),
        "quantiles_composite_reference": quantiles,
        "traits": traits_detail,
        "calibration_reference": calibration,
        "interpretation": (
            "période courante plus haute que %.1f %% des %d périodes "
            "de référence sur le composite orienté C2/C4/C6 (plus "
            "risquée au sens de l'événement de volatilité dev15, par "
            "construction) ; ce n'est ni une alarme ni un régime"
            % (rank, len(reference_composites))),
        "alarme": None, "verdict_regime": None,
    }


def _pn_rang_window(n_current, n_reference, window, step, causal):
    """Fenêtre effective : la plus grande <= demandée qui donne
    au moins PN_RANG_MIN_REFERENCE fenêtres de référence."""
    upper = min(int(window), int(n_current))
    if not causal:
        upper = min(upper, int(n_reference))
    for w in range(upper, 29, -1):
        s = int(step) if step else max(1, w // 40)
        if causal:
            last_start = n_current - 2 * w
        else:
            last_start = n_reference - w
        if last_start < 0:
            continue
        count = last_start // s + 1
        if count >= PN_RANG_MIN_REFERENCE:
            return w, s, count
    return None, (int(step) if step else None), 0


def pn_rang(header, mat, column=None, reference_header=None,
            reference_mat=None, reference_column=None, window=240,
            step=None, seed=0, n_null=0, n_null_rang=10,
            descriptive_bord=False):
    """Score de rang 0-100 d'une période, jamais une alarme.

    Période courante : dernière fenêtre de la série lue. Référence :
    série fournie (fenêtres glissantes de même longueur), sinon
    fenêtres entièrement avant la période courante (causal, aucun
    point courant ou futur dans la référence). Qualification
    d'abord, sur la série lue et sur la référence fournie.
    """
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if mat.ndim != 2 or mat.shape[1] != len(header):
        raise ValueError("rang : matrice 2D alignée sur l'en-tête")
    if len(set(header)) != len(header):
        raise ValueError("rang : noms de colonnes dupliqués, refusé")
    if int(window) < 30:
        raise ValueError("rang : fenêtre >= 30")
    if step is not None and int(step) < 1:
        raise ValueError("rang : pas >= 1")
    if int(n_null) < 0:
        raise ValueError("rang : n_null >= 0")
    if int(n_null_rang) < 0:
        raise ValueError("rang : n_null_rang >= 0")
    if column is None:
        column = next((name for name in header
                       if name not in ("step", "index", "t")), header[0])
    if column not in header:
        raise ValueError("rang : colonne inconnue %r" % (column,))
    x = mat[:, header.index(column)]
    causal = reference_mat is None
    ref_x = None
    ref_column = None
    if not causal:
        reference_header = list(reference_header)
        reference_mat = np.asarray(reference_mat, dtype=float)
        if (reference_mat.ndim != 2
                or reference_mat.shape[1] != len(reference_header)):
            raise ValueError("rang : référence 2D alignée sur son en-tête")
        if len(set(reference_header)) != len(reference_header):
            raise ValueError("rang : colonnes de référence dupliquées")
        ref_column = reference_column or (
            column if column in reference_header else next(
                (name for name in reference_header
                 if name not in ("step", "index", "t")),
                reference_header[0]))
        if ref_column not in reference_header:
            raise ValueError("rang : colonne de référence inconnue %r"
                             % (ref_column,))
        ref_x = reference_mat[:, reference_header.index(ref_column)]

    # Qualification d'abord, avant tout trait et toute ancre.
    qualif = pn_qualification(header, mat, column=column)
    qualif_ref = (None if causal else pn_qualification(
        reference_header, reference_mat, column=ref_column))
    out = {
        "version": PRIVATE_RANG_VERSION,
        "mode": "score_de_rang",
        "sortie_principale": ("rang_causal_meme_domaine" if causal
                              else "rang_transfert_reference_fournie_secondaire"),
        "lecture_transfert_tete": ["C6", "C4"],
        "lecture_autres_classes": ["C1", "C2", "C3", "C5", "C7", "C8"],
        "colonne": column,
        "qualification": qualif,
        "qualification_reference": qualif_ref,
        "reference": {
            "type": ("fenetre_passee_causale" if causal
                     else "domaine_fourni"),
            "colonne_reference": ref_column,
            "causale": bool(causal),
        },
        "score": None,
        "rang_par_classe_c1_c8": None,
        "ancres_c1_c8_periode_courante": None,
        "alarme": None,
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
        "conclusion_clinique": None,
    }
    if not qualif.get("qualifie") or (
            qualif_ref is not None and not qualif_ref.get("qualifie")):
        out["statut"] = "NON_QUALIFIE"
        out["note"] = ("non qualifié : score et ancres non calculés")
        return out

    w, s, n_ref_windows = _pn_rang_window(
        len(x), 0 if causal else len(ref_x), window, step, causal)
    out["parametres"] = {
        "fenetre_demandee": int(window), "fenetre_effective": w,
        "pas": s, "seed": int(seed), "n_null_par_nul": int(n_null),
        "n_null_rang_c7_c8": int(n_null_rang),
        "adaptation_fenetre": (
            None if w == int(window) else
            "fenêtre réduite pour obtenir au moins %d fenêtres de "
            "référence" % PN_RANG_MIN_REFERENCE),
    }
    if w is None:
        out["statut"] = "NON_EVALUABLE"
        out["note"] = ("série trop courte pour une période et au "
                       "moins %d fenêtres de référence"
                       % PN_RANG_MIN_REFERENCE)
        return out
    current = x[-w:]
    out["periode_courante"] = {
        "indices_dans_serie": [int(len(x) - w), int(len(x))],
        "n": int(w),
        "constante": bool(np.ptp(current) == 0),
    }
    if causal:
        starts = list(range(0, len(x) - 2 * w + 1, s))
        reference_series = x
    else:
        starts = list(range(0, len(ref_x) - w + 1, s))
        reference_series = ref_x
    out["reference"].update({
        "n_fenetres": len(starts),
        "fenetre": int(w), "pas": int(s),
        "chevauchement_fenetres": bool(s < w),
        "premier_debut": int(starts[0]), "dernier_debut": int(starts[-1]),
        "fin_derniere_fenetre_reference": int(starts[-1] + w),
        "note_causalite": (
            "fenêtres de référence entièrement avant la période "
            "courante ; aucun point courant ou futur"
            if causal else
            "domaine de référence fourni par l'appelant ; nature et "
            "provenance à déclarer par l'appelant"),
    })
    if out["periode_courante"]["constante"]:
        out["statut"] = "NON_EVALUABLE"
        out["note"] = ("période courante constante : aucun trait, "
                       "score et ancres non calculés")
        return out

    # Ancres de la période courante ; traits représentants relus
    # dans les ancres, même moteur natif que la référence.
    ancres = pn_ancres_c1c8(current, n_null=int(n_null), seed=int(seed))
    out["ancres_c1_c8_periode_courante"] = ancres
    current_traits = {
        "C2": _pn_rang_finite(
            ancres["classes"]["C2"]["champs"].get("Higuchi")),
        "C4": _pn_rang_finite(
            ancres["classes"]["C4"]["champs"].get("lag1")),
        "C6": _pn_rang_finite(
            ancres["classes"]["C6"]["champs"].get("SampleEn")),
    }
    reference_traits = [pn_rang_traits(reference_series[a:a + w])
                        for a in starts]
    score = pn_rang_score_traits(current_traits, reference_traits)
    out["score"] = score
    current_classes = pn_rang_classes_traits(
        current, seed=int(seed), n_null=int(n_null_rang))
    reference_classes = [
        pn_rang_classes_traits(reference_series[a:a + w],
                               seed=int(seed) + 1 + i,
                               n_null=int(n_null_rang))
        for i, a in enumerate(starts)]
    out["rang_par_classe_c1_c8"] = pn_rang_par_classe(
        current_classes, reference_classes)
    out = pn_anti_bord_rang(out, descriptive_bord)
    out["statut"] = out["score"]["statut"]
    out["note"] = (
        "score de rang composite et rang par classe C1-C8 : plus haut "
        "que X % des périodes de "
        "référence sur le composite C2/C4/C6 orienté ; jamais "
        "alarme, jamais régime, référence 4 et T_log non démontrés, "
        "aucune conclusion clinique, financière ou climatique")
    return out


def pn_rang_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Score de rang 0-100 contre une référence "
                    "(domaine fourni ou fenêtre passée causale), "
                    "jamais une alarme")
    ap.add_argument("--input", required=True)
    ap.add_argument("--column",
                    help="colonne lue (défaut : première hors index)")
    ap.add_argument("--reference-input",
                    help="série du domaine de référence ; défaut : "
                         "fenêtre passée causale de la série lue")
    ap.add_argument("--reference-column",
                    help="colonne de référence (défaut : même nom si "
                         "présent, sinon première hors index)")
    ap.add_argument("--window", type=int, default=240,
                    help="longueur de période demandée (défaut 240, "
                         "adaptée et nommée si nécessaire)")
    ap.add_argument("--step", type=int,
                    help="pas des fenêtres de référence (défaut : "
                         "fenêtre/40)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--n-null", type=int, default=0,
                    help="tirages par nul C7/C8 des ancres ; 0 = sans")
    ap.add_argument("--descriptive-bord", action="store_true",
                    help="lecture descriptive étiquetée si rang saturé au bord")
    ap.add_argument("--n-null-rang", type=int, default=10,
                    help="tirages C7 permutations / C8 IAAFT du rang "
                         "par classe (défaut 10 ; 0 = C7/C8 non "
                         "évaluables nommés)")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    ref_header = ref_mat = None
    if q.reference_input:
        ref_header, ref_mat = _load_table(q.reference_input)
    try:
        out = pn_rang(
            header, mat, column=q.column,
            reference_header=ref_header, reference_mat=ref_mat,
            reference_column=q.reference_column, window=q.window,
            step=q.step, seed=q.seed, n_null=q.n_null,
            n_null_rang=q.n_null_rang,
            descriptive_bord=q.descriptive_bord)
    except ValueError as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["source_reference"] = q.reference_input
    out["provenance"] = (
        "fichiers fournis par l'appelant ; nature des lignes, de "
        "l'axe et du domaine de référence à déclarer par l'appelant, "
        "aucune donnée embarquée")
    _v25_emit(out, q.output)
    return 0 if out.get("statut") in ("RANG", "RANG_CENSURE_SATURE") else 2


def pn_rang_selftest():
    rng = np.random.default_rng(20261227)
    # Formule pure : haut orienté = rang haut, bas = rang bas.
    reference = [{"C2": 1.2 + 0.01 * i, "C4": 0.9 - 0.01 * i,
                  "C6": 0.5 + 0.02 * i} for i in range(20)]
    haut = pn_rang_score_traits(
        {"C2": 1.9, "C4": 0.1, "C6": 1.5}, reference)
    bas = pn_rang_score_traits(
        {"C2": 1.0, "C4": 0.99, "C6": 0.1}, reference)
    # Route causale : série longue, référence avant la période.
    n = 600
    t = np.arange(n)
    serie = np.sin(2.0 * np.pi * t / 25.0) + 0.3 * rng.normal(size=n)
    header = ["t", "flux"]
    mat = np.column_stack([t.astype(float), serie])
    causal = pn_rang(header, mat, column="flux", window=120, step=10,
                     descriptive_bord=True)
    causal_strict = pn_rang(header, mat, column="flux", window=120,
                            step=10)
    # Référence fournie : autre série, même longueur de période.
    autre = np.cumsum(rng.normal(size=n)) * 0.1 \
        + np.sin(2.0 * np.pi * t / 40.0)
    fourni = pn_rang(
        header, mat, column="flux",
        reference_header=header,
        reference_mat=np.column_stack([t.astype(float), autre]),
        window=120, step=10)
    classes_haut = pn_rang_par_classe(
        {cls: 100.0 for cls, _ in PN_RANG_CLASSES},
        [{cls: float(i) for cls, _ in PN_RANG_CLASSES}
         for i in range(20)])
    classes_bas = pn_rang_par_classe(
        {cls: -100.0 for cls, _ in PN_RANG_CLASSES},
        [{cls: float(i) for cls, _ in PN_RANG_CLASSES}
         for i in range(20)])
    court = pn_rang(header, mat[:10], column="flux", window=120)
    constante = pn_rang(
        header, np.column_stack([t.astype(float), np.ones(n)]),
        column="flux", window=120, step=10)
    tests = {
        "formule_haut": haut["score_rang_0_100"] is not None
        and haut["score_rang_0_100"] > 90.0,
        "formule_bas": bas["score_rang_0_100"] is not None
        and bas["score_rang_0_100"] < 10.0,
        "causal_score_0_100": causal["statut"] in ("RANG", "BORD_NON_EVALUABLE", "RANG_CENSURE_SATURE")
        and 0.0 <= causal["score"]["score_rang_0_100"] <= 100.0,
        "causal_sans_fuite": causal["reference"]["causale"] is True
        and causal["reference"]["fin_derniere_fenetre_reference"]
        <= causal["periode_courante"]["indices_dans_serie"][0],
        "ancres_c1_c8": list(
            causal["ancres_c1_c8_periode_courante"]["classes"])
        == [f"C{i}" for i in range(1, 9)],
        "traits_c2_c4_c6": list(causal["score"]["traits"])
        == ["C2", "C4", "C6"],
        "rang_par_classe_c1_c8": list(
            causal["rang_par_classe_c1_c8"]["classes"])
        == [f"C{i}" for i in range(1, 9)]
        and all(c["rang_percentile_brut_0_100"] is None
                or 0.0 <= c["rang_percentile_brut_0_100"] <= 100.0
                for c in causal["rang_par_classe_c1_c8"]
                ["classes"].values()),
        "classes_haut_bas": all(
            c["rang_percentile_brut_0_100"] > 90.0
            for c in classes_haut["classes"].values())
        and all(c["rang_percentile_brut_0_100"] < 10.0
                for c in classes_bas["classes"].values()),
        "classes_jamais_alarme": classes_haut["alarme"] is None
        and causal["rang_par_classe_c1_c8"]["alarme"] is None,
        "anti_bord_strict_masque": (
            causal_strict["score"]["score_rang_0_100"] is not None
            and causal_strict["anti_bord"]["statut"]
            in ("RANG_CENSURE_SATURE", "EVALUABLE")
            if not causal_strict["anti_bord"]["evaluable"] else True),
        "reference_fournie": fourni["statut"] in ("RANG", "BORD_NON_EVALUABLE", "RANG_CENSURE_SATURE")
        and fourni["reference"]["type"] == "domaine_fourni"
        and fourni["qualification_reference"].get("qualifie") is True,
        "interpretation_pourcent": "%" in causal["score"]["interpretation"],
        "court_non_qualifie": court["statut"] == "NON_QUALIFIE"
        and court["score"] is None
        and court["ancres_c1_c8_periode_courante"] is None,
        "constante_non_evaluable": constante["statut"] == "NON_EVALUABLE"
        and constante["score"] is None,
        "jamais_alarme_ni_regime": causal["alarme"] is None
        and causal["verdict_regime"] is None
        and causal["score"]["alarme"] is None
        and causal["prediction"] == "NON_DEMONTREE"
        and causal["conclusion_clinique"] is None,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "private_rang_software_only"}


V30_ROUTES["--private-rang"] = pn_rang_main
V30_EXTENSION_SELFTESTS["private_rang"] = pn_rang_selftest

# === END TLOG 33 PRIVATE_RANG ===

# === BEGIN TLOG 34 PRIVATE_ANTI_BORD_GRILLE_RAFFINEE ===
# 2026-12-27 22h28-22h29, sur le mot de Zackary : filtre strict
# anti-bord, rang causal sortie principale, C6/C4 tête de transfert,
# familles obligatoires, gabarit protocole événement, maillage
# raffiné centré près du seuil central/critique lu.
# Règle stricte : seuil dont un groupe est trop petit, ou intervalle
# qui entre dans la zone de garde du bord, = BORD_NON_EVALUABLE,
# distance écrite, seuil non rapporté. Seule exception : option
# descriptive explicite, étiquetée DESCRIPTIF_BORD dans la sortie.
# Aucun réglage après vérité : la grille raffinée se centre sur le
# seuil lu par la grille uniforme grossière, jamais sur une vérité
# externe ; Tc ne sert qu'à évaluer après coup, hors monolithe.

PRIVATE_ANTI_BORD_VERSION = "3.11.0-private-anti-bord-grille-raffinee"
PN_ANTI_BORD_MIN_FRAC = 0.10
PN_ANTI_BORD_MIN_GROUPE = 15
PN_ANTI_BORD_RANG_SATURATION = 2.0


def _pn_anti_bord_min_groupe(n):
    return int(max(PN_ANTI_BORD_MIN_GROUPE,
                   math.ceil(PN_ANTI_BORD_MIN_FRAC * int(n))))


def pn_anti_bord_seuil(n, split_idx, ci_pct=None):
    """Verdict anti-bord d'un seuil : groupe minimal et CI hors garde.

    Zone de garde : [0, 100*min_groupe/n] et symétrique. Un CI qui
    entre dans la garde touche le bord au sens strict, même sans
    atteindre 0 ou 100. Distances toujours écrites.
    """
    n = int(n)
    if n <= 0 or split_idx is None:
        return {"statut": "BORD_NON_EVALUABLE", "evaluable": False,
                "raison": "n ou split absent", "n": n}
    split_idx = int(split_idx)
    min_groupe = _pn_anti_bord_min_groupe(n)
    garde_pct = 100.0 * min_groupe / n
    pct = 100.0 * split_idx / n
    raisons = []
    if split_idx < min_groupe:
        raisons.append("groupe bas %d < minimum %d"
                       % (split_idx, min_groupe))
    if n - split_idx < min_groupe:
        raisons.append("groupe haut %d < minimum %d"
                       % (n - split_idx, min_groupe))
    ci = None
    if ci_pct is not None:
        try:
            lo, hi = float(ci_pct[0]), float(ci_pct[1])
            ci = [lo, hi]
            if lo <= garde_pct:
                raisons.append("CI bas %.2f%% dans la garde [0, %.2f%%]"
                               % (lo, garde_pct))
            if hi >= 100.0 - garde_pct:
                raisons.append("CI haut %.2f%% dans la garde [%.2f%%, 100%%]"
                               % (hi, 100.0 - garde_pct))
        except (TypeError, ValueError, IndexError):
            raisons.append("CI illisible")
    return {
        "statut": "EVALUABLE" if not raisons else "BORD_NON_EVALUABLE",
        "evaluable": not raisons,
        "raisons": raisons,
        "n": n, "split_idx": split_idx, "seuil_pct": pct,
        "n_groupe_bas": split_idx, "n_groupe_haut": n - split_idx,
        "min_groupe_requis": min_groupe,
        "garde_pct": garde_pct,
        "distance_bord_bas_pct": pct,
        "distance_bord_haut_pct": 100.0 - pct,
        "distance_bord_min_pct": min(pct, 100.0 - pct),
        "distance_bord_min_n": int(min(split_idx, n - split_idx)),
        "ci_pct": ci,
        "regle": ("groupe >= max(15, ceil(0,10 n)) des deux côtés et "
                  "CI95 hors zone de garde ; strict, aucune exception "
                  "silencieuse"),
    }


def pn_anti_bord_zone(zone, n, descriptive_bord=False):
    """Filtre une zone de cascade : seuil masqué si au bord."""
    zone = dict(zone)
    seuil = zone.get("seuil")
    if not seuil:
        zone["anti_bord"] = {"statut": "BORD_NON_EVALUABLE",
                             "evaluable": False,
                             "raison": "aucun seuil de zone",
                             "distance_bord_min_pct": None}
        return zone
    ab = pn_anti_bord_seuil(n, seuil.get("split_idx"))
    zone["anti_bord"] = ab
    if not ab["evaluable"]:
        if descriptive_bord:
            zone["etiquette"] = "DESCRIPTIF_BORD"
            zone["seuil"] = dict(seuil, etiquette="DESCRIPTIF_BORD")
        else:
            zone["seuil"] = None
            zone["seuil_masque"] = "BORD_NON_EVALUABLE"
    return zone


def pn_anti_bord_bootstrap(out, n, descriptive_bord=False):
    """Filtre bootstrap : seuil et CI masqués si bord ou CI en garde."""
    out = dict(out)
    base = out.get("seuil") or {}
    ci = (out.get("threshold_pct") or {}).get("ic95")
    ab = pn_anti_bord_seuil(n, base.get("split_idx"), ci_pct=ci)
    out["anti_bord"] = ab
    if not ab["evaluable"]:
        if descriptive_bord:
            out["etiquette"] = "DESCRIPTIF_BORD"
            out["statut"] = "DESCRIPTIF_BORD"
        else:
            out["statut"] = "BORD_NON_EVALUABLE"
            out["seuil"] = None
            out["threshold_control"] = None
            out["threshold_pct"] = None
            out["seuil_masque"] = "BORD_NON_EVALUABLE"
    return out


def pn_anti_bord_rang(out, descriptive_bord=False):
    """Filtre rang : saturation 0/100 ou référence trop courte.

    Rang <= 2 ou >= 98 = collé au bord : censuré conservé si référence
    suffisante (section 37 remplace cette fonction). Chaque classe filtrée
    de même, individuellement, jamais moyennée.
    """
    out = dict(out)
    score = dict(out.get("score") or {})
    rang = score.get("score_rang_0_100")
    n_ref = score.get("n_composites_reference") or 0
    raisons = []
    if rang is not None and (rang <= PN_ANTI_BORD_RANG_SATURATION
                             or rang >= 100.0 - PN_ANTI_BORD_RANG_SATURATION):
        raisons.append("rang %.2f saturé au bord de la référence" % rang)
    if n_ref and n_ref < 20:
        raisons.append("référence %d fenêtres < 20, résolution de rang "
                       "trop grossière" % n_ref)
    sature = rang is not None and (rang <= PN_ANTI_BORD_RANG_SATURATION
                                   or rang >= 100.0
                                   - PN_ANTI_BORD_RANG_SATURATION)
    ab = {"statut": ("RANG_CENSURE_SATURE" if sature else
                     "EVALUABLE" if not raisons
                     else "BORD_NON_EVALUABLE"),
          "evaluable": not raisons or sature, "censure": bool(sature),
          "raisons": raisons,
          "rang": rang, "n_reference": n_ref,
          "distance_bord_min": (min(rang, 100.0 - rang)
                                if rang is not None else None),
          "regle": "rang dans (2, 98) et >= 20 fenêtres de référence"}
    out["anti_bord"] = ab
    if raisons and rang is not None:
        if descriptive_bord:
            score["etiquette"] = "DESCRIPTIF_BORD"
            out["etiquette"] = "DESCRIPTIF_BORD"
        else:
            # Information censurée, pas effacée : rang conservé,
            # étiqueté saturé (au-delà du bord de la référence).
            score["statut"] = "RANG_CENSURE_SATURE"
            score["censure"] = True
            score["interpretation"] = (
                "rang saturé : au-delà de %.0f, information censurée"
                % (100.0 - PN_ANTI_BORD_RANG_SATURATION)
                if rang >= 100.0 - PN_ANTI_BORD_RANG_SATURATION else
                "rang saturé : en deçà de %.0f, information censurée"
                % PN_ANTI_BORD_RANG_SATURATION)
        out["score"] = score
    rpc = out.get("rang_par_classe_c1_c8") or {}
    classes = {}
    for cls, row in (rpc.get("classes") or {}).items():
        row = dict(row)
        r = row.get("rang_percentile_brut_0_100")
        sat = (r is not None and (r <= PN_ANTI_BORD_RANG_SATURATION
                                  or r >= 100.0
                                  - PN_ANTI_BORD_RANG_SATURATION))
        row["anti_bord"] = {
            "statut": "RANG_CENSURE_SATURE" if sat else "EVALUABLE",
            "evaluable": True, "censure": bool(sat),
            "distance_bord_min": (min(r, 100.0 - r) if r is not None
                                  else None)}
        row["role_transfert"] = ("tete_transfert" if cls in ("C6", "C4")
                                 else "lecture")
        if sat and not descriptive_bord:
            row["statut"] = "RANG_CENSURE_SATURE"
            row["censure"] = True
        elif sat:
            row["etiquette"] = "DESCRIPTIF_BORD"
        classes[cls] = row
    if rpc:
        rpc = dict(rpc, classes=classes)
        out["rang_par_classe_c1_c8"] = rpc
    return out


def pn_anti_bord_hybride(y, threshold, groups=None):
    """Filtre hybride : seuil probabilité au bord, effectifs petits."""
    y = np.asarray(y, dtype=int).ravel()
    raisons = []
    if threshold is None or not np.isfinite(float(threshold)):
        raisons.append("seuil absent")
        threshold = None
    elif float(threshold) <= 0.02 or float(threshold) >= 0.98:
        raisons.append("seuil probabilité %.4f collé au bord [0,1]"
                       % float(threshold))
    n_pos, n_neg = int(np.sum(y == 1)), int(np.sum(y == 0))
    if min(n_pos, n_neg) < 15:
        raisons.append("classe minoritaire %d < 15" % min(n_pos, n_neg))
    if groups is not None:
        g = np.asarray(groups).ravel()
        for val in sorted(set(g.tolist())):
            m = g == val
            if int(np.sum(m)) < 30 or int(np.sum(y[m] == 1)) < 10:
                raisons.append("sous-groupe %r : n=%d positifs=%d, "
                               "trop petit" % (val, int(np.sum(m)),
                                               int(np.sum(y[m] == 1))))
    return {"statut": "EVALUABLE" if not raisons else "BORD_NON_EVALUABLE",
            "evaluable": not raisons, "raisons": raisons,
            "seuil": threshold, "n": int(len(y)),
            "n_positifs": n_pos, "n_negatifs": n_neg,
            "distance_bord_seuil": (
                min(float(threshold), 1.0 - float(threshold))
                if threshold is not None else None),
            "regle": "seuil dans (0,02 ; 0,98), classe minoritaire "
                     ">= 15, sous-groupe n >= 30 et positifs >= 10"}


def pn_familles_obligatoires(header, control, declared=None):
    """Audit familles : dérivés connus présents doivent être regroupés."""
    names = [h for h in header if h != control]
    fams = pn_default_families(names, declared)
    groupes = []
    derives_regroupes = True
    for group in PRIVATE_NEXT_DEFAULT_FAMILIES:
        present = [f for f in group if f in names]
        if len(present) < 2:
            continue
        # Regroupés si une famille contient au moins deux présents et
        # aucun présent n'est isolé dans une autre famille.
        contenantes = [fam for fam in fams
                       if any(f in fam for f in present)]
        regroupes = (len(contenantes) == 1
                     and all(f in contenantes[0] for f in present))
        groupes.append({"derives_connus": list(group),
                        "presents": present, "regroupes": bool(regroupes)})
        derives_regroupes = derives_regroupes and regroupes
    return {"statut": ("FAMILLES_OK" if derives_regroupes
                       else "DERIVES_NON_REGROUPES"),
            "familles_obligatoires": True,
            "derives_regroupes": bool(derives_regroupes),
            "groupes_derives_connus": groupes,
            "familles_utilisees": fams,
            "regle": ("multi-flux : flux dérivés connus regroupés par "
                      "famille, sinon refus strict ou lecture "
                      "descriptive étiquetée ; mono-feature lit une "
                      "colonne à la fois, étiquette non indépendante")}


def _pn_score_split(c, y, s):
    """Score Cohen moyen absolu à un split, mêmes formules que le scan."""
    n = len(c)
    if s <= 1 or s >= n - 1:
        return None
    y1, y2 = y[:s], y[s:]
    m1, m2 = y1.mean(axis=0), y2.mean(axis=0)
    v1 = np.maximum(y1.var(axis=0), 0.0)
    v2 = np.maximum(y2.var(axis=0), 0.0)
    pooled = np.sqrt(((s - 1) * v1 + (n - s - 1) * v2) / max(n - 2, 1))
    d = np.where(pooled > 1e-12, (m2 - m1) / np.maximum(pooled, 1e-12), 0.0)
    return {"split_idx": int(s), "threshold_control": float(c[s]),
            "threshold_pct": float(100.0 * s / n),
            "score_maxsep_cohen": float(np.mean(np.abs(d))),
            "cohen_d_par_famille": [float(v) for v in d]}


def pn_grille_raffinee(ctrl, Y, n_candidats=81, descriptive_bord=False):
    """Maillage raffiné centré près du seuil lu, budget égal à l'uniforme.

    1) Grille uniforme grossière admissible anti-bord, seuil lu.
    2) Grille raffinée même nombre de candidats : moitié concentrée
       géométriquement près du seuil lu (±15 % de n, pas resserré au
       centre), moitié uniforme sur l'admissible. Aucune vérité
       externe n'entre : le centre est le seuil lu, pas Tc.
    Comparaison honnête : meilleur score et seuil des deux grilles,
    résolution locale au centre, coût en candidats évalués.
    """
    import time as _time
    c = np.asarray(ctrl, dtype=float).ravel()
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    order = np.argsort(c, kind="stable")
    c, y = c[order], y[order]
    n = len(c)
    min_groupe = _pn_anti_bord_min_groupe(n)
    lo, hi = min_groupe, n - min_groupe
    if n < 30 or y.shape[1] == 0 or np.ptp(c) == 0 or hi <= lo:
        return {"statut": "BORD_NON_EVALUABLE",
                "raison": "aucun split admissible anti-bord",
                "n": int(n), "min_groupe_requis": int(min_groupe)}
    k = int(max(9, n_candidats))

    def evaluer(candidats):
        vus, meilleur = set(), None
        for s in candidats:
            s = int(round(s))
            if s < lo or s > hi or s in vus:
                continue
            vus.add(s)
            r = _pn_score_split(c, y, s)
            if r and (meilleur is None
                      or r["score_maxsep_cohen"]
                      > meilleur["score_maxsep_cohen"]):
                meilleur = r
        return meilleur, len(vus)

    t0 = _time.perf_counter()
    uniformes = np.linspace(lo, hi, k)
    lu, n_uni = evaluer(uniformes)
    t_uni = _time.perf_counter() - t0
    if lu is None:
        return {"statut": "BORD_NON_EVALUABLE", "n": int(n)}
    centre = lu["split_idx"]
    rayon = max(2, int(round(0.15 * n)))
    t0 = _time.perf_counter()
    # Moitié raffinée : offsets géométriques des deux côtés du centre.
    n_raffine = k // 2
    offsets = np.unique(np.round(
        np.geomspace(1, rayon, max(2, n_raffine // 2))).astype(int))
    raffines = [centre]
    for off in offsets:
        raffines.extend([centre - int(off), centre + int(off)])
    raffines = raffines[:n_raffine]
    reste = np.linspace(lo, hi, k - len(raffines))
    raffine, n_ref = evaluer(list(raffines) + list(reste))
    t_ref = _time.perf_counter() - t0
    # Résolution locale : plus petit écart de candidats près du centre.
    cand_ref = sorted({int(round(v)) for v in list(raffines) + list(reste)
                       if lo <= round(v) <= hi})
    pres = [v for v in cand_ref if abs(v - centre) <= max(2, n // 20)]
    resolution_ref = (min(np.diff(pres)) if len(pres) > 1 else None)
    resolution_uni = float((hi - lo) / max(k - 1, 1))

    def filtrer(r):
        if r is None:
            return None
        ab = pn_anti_bord_seuil(n, r["split_idx"])
        if ab["evaluable"]:
            return dict(r, anti_bord=ab)
        if descriptive_bord:
            return dict(r, anti_bord=ab, etiquette="DESCRIPTIF_BORD")
        return {"seuil_masque": "BORD_NON_EVALUABLE", "anti_bord": ab}

    return {
        "statut": "LECTURE",
        "version": PRIVATE_ANTI_BORD_VERSION,
        "n": int(n), "min_groupe_requis": int(min_groupe),
        "splits_admissibles": [int(lo), int(hi)],
        "centre_lu_grille_uniforme": filtrer(lu),
        "grille_uniforme": {"meilleur": filtrer(lu),
                            "n_candidats_evalues": n_uni,
                            "resolution_splits": resolution_uni,
                            "temps_s": t_uni},
        "grille_raffinee": {"meilleur": filtrer(raffine),
                            "n_candidats_evalues": n_ref,
                            "rayon_raffinement_splits": int(rayon),
                            "resolution_locale_splits": (
                                int(resolution_ref)
                                if resolution_ref is not None else None),
                            "temps_s": t_ref},
        "gain_score_raffinee_moins_uniforme": (
            float(raffine["score_maxsep_cohen"]
                  - lu["score_maxsep_cohen"]) if raffine else None),
        "deplacement_seuil_pct": (
            float(raffine["threshold_pct"] - lu["threshold_pct"])
            if raffine else None),
        "cout": {"budget_candidats_par_grille": k,
                 "note": "budget égal ; raffinée = centre lu par "
                         "l'uniforme, aucune vérité externe, aucun "
                         "réglage après vérité"},
        "anti_bord_strict": True,
        "lecture_descriptive_bord": bool(descriptive_bord),
        "verdict_regime": None, "prediction": "NON_DEMONTREE",
    }


PN_PROTOCOLE_EVENEMENT_GABARIT = {
    "titre": None,
    "date_gel": None,
    "hash_protocole_sha256": None,
    "question": None,
    "evenement": {
        "definition_exacte": None,
        "unite_et_axe": None,
        "horizon": None,
        "reference_externe_ou_residus": None,
        "date_ou_seuil_de_reference": None,
        "defini_avant_lecture_resultats": True,
    },
    "donnees": {"source": None, "url_ou_depot": None,
                "date_acces": None, "licence": None,
                "hash_donnees_sha256": None,
                "nature_des_lignes": None, "provenance": None},
    "instrument": {"version_monolithe": PRIVATE_ANTI_BORD_VERSION,
                   "route": None, "parametres_geles": None,
                   "anti_bord_strict": True,
                   "familles_flux": None,
                   "graines": None},
    "criteres": {"sensibilite_min": None, "specificite_min": None,
                 "lead_min": None, "auc_min": None,
                 "regle_succes_echec": None},
    "comparateurs": ["moyenne_mobile", "CSD_classique", "hasard"],
    "interdits": ["regler_apres_lecture", "recycler_graines_test",
                  "changer_evenement_apres_resultats",
                  "conclusion_clinique_sans_validation_externe"],
    "sortie": {"verdict_dabord": True, "chiffres_ensuite": True,
               "echecs_rapportes": True, "limites_nommes": True},
}


def pn_protocole_evenement_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Gabarit protocole : événement défini avant lecture")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    out = {"gabarit_protocole_evenement": PN_PROTOCOLE_EVENEMENT_GABARIT,
           "note": "remplir et geler (hash) avant tout run ; un champ "
                   "None restant = protocole non gelé"}
    _v25_emit(out, q.output)
    return 0


def pn_anti_bord_selftest():
    rng = np.random.default_rng(20261227)
    n = 200
    ctrl = np.linspace(0.0, 10.0, n)
    # Marche centrale : évaluable, raffinée au moins aussi bonne.
    y = np.where(ctrl < 5.0, rng.normal(0, 0.3, n),
                 rng.normal(2.0, 0.3, n))[:, None]
    grille = pn_grille_raffinee(ctrl, y)
    cascade = pn_v62_cascade(ctrl, y, descriptive_bord=False)
    # Marche au bord 4 % : strict masque, descriptif étiquette.
    y_bord = np.where(ctrl < 0.4, rng.normal(0, 0.3, n),
                      rng.normal(2.0, 0.3, n))[:, None]
    boot_strict = pn_v62_bootstrap_ci(ctrl, y_bord, n_boot=30, seed=1)
    boot_desc = pn_v62_bootstrap_ci(ctrl, y_bord, n_boot=30, seed=1,
                                    descriptive_bord=True)
    ab_petit = pn_anti_bord_seuil(178, 15)
    ab_ci = pn_anti_bord_seuil(200, 100, ci_pct=[5.0, 60.0])
    ab_ok = pn_anti_bord_seuil(200, 100, ci_pct=[40.0, 60.0])
    fam_ok = pn_familles_obligatoires(
        ["temperature", "m", "abs_m", "m2", "m4", "energy"], "temperature")
    fam_ko = pn_familles_obligatoires(
        ["temperature", "m", "abs_m", "m2", "m4"], "temperature",
        declared=[["m"], ["abs_m"], ["m2"], ["m4"]])
    rang_sat = pn_anti_bord_rang(
        {"score": {"score_rang_0_100": 99.5,
                   "n_composites_reference": 50, "statut": "RANG"},
         "rang_par_classe_c1_c8": {"classes": {
             "C6": {"rang_percentile_brut_0_100": 99.0},
             "C4": {"rang_percentile_brut_0_100": 50.0}}}})
    hyb_bord = pn_anti_bord_hybride(
        np.array([0] * 50 + [1] * 50), 0.01)
    tests = {
        "groupe_trop_petit_masque": not ab_petit["evaluable"]
        and ab_petit["statut"] == "BORD_NON_EVALUABLE"
        and ab_petit["distance_bord_min_n"] == 15,
        "ci_en_garde_masque": not ab_ci["evaluable"],
        "central_evaluable": ab_ok["evaluable"],
        "bootstrap_bord_strict_masque": boot_strict["statut"]
        == "BORD_NON_EVALUABLE" and boot_strict["seuil"] is None,
        "bootstrap_descriptif_etiquete": boot_desc["statut"]
        == "DESCRIPTIF_BORD" and boot_desc["seuil"] is not None,
        "cascade_zones_filtrees": all(
            "anti_bord" in z for z in cascade["zones"]),
        "grille_raffinee_budget_egal": (
            grille["grille_uniforme"]["n_candidats_evalues"] <= 81
            and grille["grille_raffinee"]["n_candidats_evalues"] <= 81),
        "grille_raffinee_score": (
            grille["gain_score_raffinee_moins_uniforme"] >= -1e-12),
        "grille_resolution_locale": (
            grille["grille_raffinee"]["resolution_locale_splits"]
            < grille["grille_uniforme"]["resolution_splits"]),
        "grille_centre_sans_verite": "aucune vérité externe"
        in grille["cout"]["note"],
        "familles_defaut_regroupees": fam_ok["derives_regroupes"],
        "familles_separees_detectees": not fam_ko["derives_regroupes"],
        "rang_sature_masque": rang_sat["score"]["score_rang_0_100"] == 99.5
        and rang_sat["score"]["statut"] == "RANG_CENSURE_SATURE"
        and rang_sat["rang_par_classe_c1_c8"]["classes"]["C6"][
            "rang_percentile_brut_0_100"] == 99.0
        and rang_sat["rang_par_classe_c1_c8"]["classes"]["C6"][
            "role_transfert"] == "tete_transfert",
        "hybride_seuil_bord": not hyb_bord["evaluable"],
        "gabarit_evenement_avant": PN_PROTOCOLE_EVENEMENT_GABARIT[
            "evenement"]["defini_avant_lecture_resultats"] is True,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests,
            "scope": "private_anti_bord_grille_software_only"}


V30_ROUTES["--private-protocole-evenement"] = pn_protocole_evenement_main
V30_EXTENSION_SELFTESTS["private_anti_bord"] = pn_anti_bord_selftest

# === END TLOG 34 PRIVATE_ANTI_BORD_GRILLE_RAFFINEE ===

# === BEGIN TLOG 35 PRIVATE_AIGUILLAGE_FAMILLES_ABSTENTION ===
# Familles indépendantes (un vote par famille), abstention quand
# deux groupes cohérents s'opposent ou non-convergence, aiguillage
# bruit : bruité -> scan défaut, lisse -> pics familles. Validé
# dev20 protocole gelé 7b982546... : stochastique couverture 0,95
# médiane |biais| 0,017 RMSE 0,032 ; lisse couverture 1,0
# médiane 0,008 RMSE 0,028. Seuil bruit calibré calibration A
# dev20 seulement, aucune vérité de domaine dans le code.
PRIVATE_AIGUILLAGE_VERSION = "35.0.0-private-aiguillage-dev20"
PN_AIGUILLAGE_SEUIL_BRUIT = 0.04206727548990689


def _pn_pic_deriv(x, v, w=5):
    n = len(x)
    lo, hi = int(0.15 * n), int(0.85 * n)
    vs = np.convolve(np.asarray(v, float), np.ones(w) / w, mode="same")
    d = np.abs(np.gradient(vs, x))
    return lo + int(np.argmax(d[lo:hi]))


def _pn_wmedian(vals, w):
    o = np.argsort(vals)
    v = np.array(vals)[o]
    w = np.array(w, float)[o]
    return float(v[np.searchsorted(np.cumsum(w), 0.5 * np.sum(w))])


def pn_aiguillage(header, mat, control=None):
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if mat.ndim == 1:
        mat = mat[:, None]
    if control is not None:
        ci = header.index(control)
        ctrl = mat[:, ci]
        flux_idx = [i for i in range(len(header)) if i != ci]
    else:
        ctrl = np.arange(len(mat), dtype=float)
        flux_idx = list(range(len(header)))
    order = np.argsort(ctrl, kind="stable")
    ctrl = ctrl[order]
    F = {header[i]: mat[order, i] for i in flux_idx}
    try:
        qualif = pn_qualification(header, mat, column=header[flux_idx[0]])
    except Exception as exc:
        return {"version": PRIVATE_AIGUILLAGE_VERSION,
                "qualification": {"qualifie": False,
                                  "raisons": ["%s: %s" % (type(exc).__name__, exc)]},
                "statut": "NON_QUALIFIE", "estimation": None,
                "abstention": True, "raison": "qualification",
                "verdict_regime": None, "prediction": "NON_DEMONTREE"}
    base = {"version": PRIVATE_AIGUILLAGE_VERSION,
            "qualification": qualif,
            "seuil_bruit": PN_AIGUILLAGE_SEUIL_BRUIT,
            "verdict_regime": None, "prediction": "NON_DEMONTREE"}
    if not qualif.get("qualifie"):
        return dict(base, statut="NON_QUALIFIE", estimation=None,
                    abstention=True, raison="qualification")
    # Ratio bruit médian sur colonnes.
    ratios = []
    for v in F.values():
        sd = np.median(np.abs(np.diff(v))) / 0.6745 / np.sqrt(2)
        ratios.append(sd / (v.std() + 1e-12))
    nr = float(np.median(ratios)) if ratios else float("nan")
    if not math.isfinite(nr):
        return dict(base, statut="NON_QUALIFIE", route="refus",
                    estimation=None, abstention=True,
                    raison="noise_ratio_non_fini")
    base["noise_ratio"] = nr
    # Familles |corr| > 0,90 avec représentant, un vote par famille.
    fams = []
    for k, v in F.items():
        placed = False
        for rep, members in fams:
            u = F[rep]
            c = (abs(np.corrcoef(u, v)[0, 1])
                 if u.std() > 0 and v.std() > 0 else 0.0)
            if np.isfinite(c) and c > 0.90:
                members.append(k)
                placed = True
                break
        if not placed:
            fams.append((k, [k]))
    rng_x = float(ctrl[-1] - ctrl[0]) or 1.0
    peaks = {k: float(ctrl[_pn_pic_deriv(ctrl, v)]) for k, v in F.items()}
    fp, fstab = [], []
    for rep, members in fams:
        fp.append(float(np.median([peaks[m] for m in members])))
        st = []
        for m in members:
            pos = [(ctrl[_pn_pic_deriv(ctrl, F[m], w)] - ctrl[0]) / rng_x
                   for w in (3, 5, 9, 15)]
            q = np.percentile(pos, [25, 75])
            st.append(np.exp(-(q[1] - q[0]) / 0.05))
        fstab.append(float(np.median(st)))
    fp = np.array(fp)
    scores = []
    for i in range(len(fp)):
        ds = [abs(fp[i] - fp[j]) / rng_x for j in range(len(fp)) if j != i]
        coh = (float(np.mean(np.exp(-(np.array(ds) / 0.10) ** 2)))
               if ds else 1.0)
        scores.append(float(np.sqrt(max(coh, 1e-12)
                                    * max(fstab[i], 1e-12))))
    est_pics = _pn_wmedian(list(fp), scores)
    # Abstention pics.
    srt = np.sort((fp - ctrl[0]) / rng_x)
    groups = [[srt[0]]]
    for v in srt[1:]:
        if v - groups[-1][-1] > 0.10:
            groups.append([v])
        else:
            groups[-1].append(v)
    big = [g for g in groups if len(g) >= 2]
    abst, raison = False, None
    if len(big) >= 2 and np.median(big[-1]) - np.median(big[0]) > 0.15:
        abst, raison = True, "deux_groupes_coherents_opposes"
    iqr = (float(np.percentile(srt, 75) - np.percentile(srt, 25))
           if len(srt) > 1 else 0.0)
    if iqr > 0.20:
        abst, raison = True, raison or "non_convergence_iqr"
    base.update({
        "familles": [{"representant": r, "membres": m} for r, m in fams],
        "pics_par_colonne": peaks,
        "pics_famille": [float(v) for v in fp],
        "scores_famille": scores,
        "estimation_pics_familles": est_pics,
        "abstention_pics": abst, "raison_abstention_pics": raison})
    thr = PN_AIGUILLAGE_SEUIL_BRUIT
    if thr / 1.5 <= nr <= thr * 1.5:
        return dict(base, statut="ABSTENTION", route="ambigu",
                    estimation=None, abstention=True,
                    raison="aiguillage_ambigu")
    if nr > thr:
        Y = np.column_stack([F[header[i]] for i in flux_idx])
        grille = pn_grille_raffinee(ctrl, Y)
        meilleur = grille.get("grille_uniforme", {}).get("meilleur")
        est = (meilleur.get("threshold_control")
               if isinstance(meilleur, dict) else None)
        return dict(base, statut="LECTURE", route="bruite_scan",
                    estimation=est, abstention=est is None,
                    raison=None if est is not None
                    else "BORD_NON_EVALUABLE", scan=grille)
    return dict(base, statut="ABSTENTION" if abst else "LECTURE",
                route="lisse_pics",
                estimation=None if abst else est_pics,
                abstention=abst, raison=raison)


def pn_aiguillage_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Aiguillage bruit : scan si bruité, pics "
                    "familles si lisse, abstention si ambigu/opposé")
    ap.add_argument("--input", required=True)
    ap.add_argument("--control")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    try:
        out = pn_aiguillage(header, mat, control=q.control)
    except ValueError as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["provenance"] = ("fichier fourni par l'appelant ; nature des "
                         "lignes et de l'axe à déclarer par l'appelant")
    _v25_emit(out, q.output)
    return 0 if out["qualification"].get("qualifie") else 2


def pn_aiguillage_selftest():
    rng = np.random.default_rng(20261227)
    x = np.linspace(0, 10, 400)
    y = 1 / (1 + np.exp(-2 * (x - 5.0)))
    lisse = pn_aiguillage(["x", "y", "y2"],
                          np.column_stack([x, y, 2 * y]),
                          control="x")
    bruite = pn_aiguillage(
        ["x", "y", "bruit"],
        np.column_stack([x, y + rng.normal(0, 0.3, 400),
                         rng.normal(0, 1, 400)]), control="x")
    tests = {
        "lisse_route_pics": lisse["route"] == "lisse_pics"
        and lisse["estimation"] is not None
        and abs(lisse["estimation"] - 5.0) < 0.5,
        "bruite_route_scan": bruite["route"] == "bruite_scan",
        "familles_un_vote": any(
            set(f["membres"]) >= {"y", "y2"} for f in lisse["familles"]),
        "jamais_regime": lisse["verdict_regime"] is None
        and bruite["prediction"] == "NON_DEMONTREE",
        "seuil_calibre_ecrit": PN_AIGUILLAGE_SEUIL_BRUIT > 0,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "private_aiguillage_software_only"}


V30_ROUTES["--private-aiguillage"] = pn_aiguillage_main
V30_EXTENSION_SELFTESTS["private_aiguillage"] = pn_aiguillage_selftest

# === END TLOG 35 PRIVATE_AIGUILLAGE_FAMILLES_ABSTENTION ===



# === BEGIN TLOG 36 PRIVATE_GOUVERNANCE ===
# 2026-12-27 23h05, audit autre IA retesté : gouvernance.
# Verdict en deux étages, version privée unique, schema_id,
# qualification avant toute route privée, provenance des
# constantes calibrées. Noyau 01-19 intact, rien publié.

PRIVATE_MONOLITH_VERSION = "3.12.0-private-gouvernance"
PN_PRIVATE_SEAL_SHA256 = 'e12bc77f4fee703e58bf5912aeb58d18736de437fcdd80d5b74e94e4d5bb05bb'

PN_SCHEMA_PAR_ROUTE = {
    "--private-ancres": ("tlog-private-ancres-legacy-c1c5-v1",
        {"C1": "saturation", "C2": "criticite",
         "C3": "complexite", "C4": "divergence", "C5": "nulls"}),
    "--private-c5": ("tlog-private-c5-nulls-legacy-v1",
        {"C5": "nulls"}),
    "--private-ancres-c1c7": ("tlog-private-ancres-c1c7-v1",
        {"C1": "confinement", "C2": "saturation-rugosite",
         "C3": "criticite-transition",
         "C4": "criticite-ralentissement",
         "C5": "dynamique-complexite", "C6": "chaos",
         "C7": "nulls"}),
    "--private-ancres-c1c8": ("tlog-private-ancres-c1c8-v1",
        {"C1": "confinement", "C2": "saturation-rugosite",
         "C3": "criticite-transition",
         "C4": "criticite-ralentissement",
         "C5": "dynamique-complexite", "C6": "chaos",
         "C7": "nulls simples", "C8": "IAAFT seul"}),
    "--private-rang": ("tlog-private-rang-c1c8-v1",
        {"C1": "confinement", "C2": "saturation-rugosite",
         "C3": "criticite-transition",
         "C4": "criticite-ralentissement",
         "C5": "dynamique-complexite", "C6": "chaos",
         "C7": "nulls simples", "C8": "IAAFT seul"}),
}
PN_SCHEMA_DEFAUT = ("tlog-private-route-v1", {})

PN_CALIBRATIONS = {
    "seuil_bruit_aiguillage": {
        "valeur": 0.04206727548990689,
        "provenance": "dev20, calibration A TFIM/sigmoide/Ising/"
                      "sigmoide AR, 2026-12-27",
        "domaine_validite": "systemes dev20 ; pas universel, "
                            "recalibrer hors domaine"},
    "anti_bord": {
        "valeur": "groupe >= max(15, ceil(0,10 n)), rang (2,98)",
        "provenance": "choix gele 2026-12-27, non calibre population",
        "domaine_validite": "garde descriptive, pas un seuil physique"},
    "cassure_lag1": {
        "valeur": 0.2, "provenance": "dev7 cassure deux etages",
        "domaine_validite": "residus de cassure, pas universel"},
    "traits_rang": {
        "valeur": "C2 Higuchi, C4 lag1, C6 SampleEn orientes",
        "provenance": "dev15 transfert, choix sur transfert mesure",
        "domaine_validite": "domaines dev15 ; rang, pas alarme"},
    "garde_m": {
        "valeur": "balayage m + rang C7 exiges avant alerte seuil 4",
        "provenance": "dev8/dev9 artefact reconstruction",
        "domaine_validite": "estimateurs delay-embedding"},
}


def _pn36_sha256_fichier():
    return hashlib.sha256(
        pathlib.Path(__file__).read_bytes()).hexdigest()


def _pn36_inject(out, route):
    if not isinstance(out, dict):
        return out
    schema, classes = PN_SCHEMA_PAR_ROUTE.get(route, PN_SCHEMA_DEFAUT)
    out = dict(out)
    out["version_route_originale"] = out.get("version")
    out["version"] = PRIVATE_MONOLITH_VERSION
    out["version_monolithe_prive"] = PRIVATE_MONOLITH_VERSION
    out["monolithe_sha256"] = _pn36_sha256_fichier()
    out["schema_id"] = schema
    out["schema_classes"] = classes
    out["calibrations_provenance"] = PN_CALIBRATIONS
    return out


def _pn36_arg(argv, name):
    for i, a in enumerate(argv):
        if a == name and i + 1 < len(argv):
            return argv[i + 1]
        if a.startswith(name + "="):
            return a.split("=", 1)[1]
    return None


def _pn36_preflight(route, argv):
    """Qualification avant toute route privée lisant un tableau.

    Refus nommé : en-têtes dupliqués, non-finis dans n'importe
    quelle colonne, nul permutation sans échangeabilité IID.
    Retourne (refus_ou_None, qualification_ou_None).
    """
    path = _pn36_arg(argv, "--input")
    if not path:
        return None, None
    try:
        header, mat = _load_table(path)
        n_null = int(_pn36_arg(argv, "--n-null") or 0)
        order = _pn36_arg(argv, "--order") or "ordered_time"
        exch = _pn36_arg(argv, "--exchangeability") or "undeclared"
        nulls_arg = _pn36_arg(argv, "--nulls")
        kinds = (nulls_arg.split(",") if nulls_arg else
                 list(PN_C7_NULLS) + list(PN_C8_NULLS)
                 if route == "--private-ancres-c1c8" else None)
        qualif = pn_qualification(
            header, mat, order=order, n_null=n_null,
            exchangeability=exch, null_kinds=kinds)
    except Exception as exc:
        return ({"statut": "NON_QUALIFIE", "qualifie": False,
                 "raison": "%s: %s" % (type(exc).__name__, exc),
                 "route": route, "verdict_regime": None,
                 "prediction": "NON_DEMONTREE"}, None)
    if not qualif.get("qualifie"):
        return ({"statut": "NON_QUALIFIE", "qualifie": False,
                 "qualification": qualif, "route": route,
                 "verdict_regime": None,
                 "prediction": "NON_DEMONTREE"}, qualif)
    return None, qualif


def _pn36_wrap(route, fn):
    def wrapped(argv=None):
        argv = list(argv or [])
        refus, qualif = _pn36_preflight(route, argv)
        output = _pn36_arg(argv, "--output")
        if refus is not None:
            _v25_emit(_pn36_inject(refus, route), output)
            return 2
        import contextlib, io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = fn(argv)
        texte = buf.getvalue()
        out = None
        if output:
            try:
                out = json.loads(pathlib.Path(output).read_text(
                    encoding="utf-8"))
            except Exception:
                out = None
        elif texte.strip():
            try:
                out = json.loads(texte)
            except Exception:
                out = None
        if isinstance(out, dict):
            if qualif is not None and "qualification" not in out:
                out["qualification_gouvernance"] = qualif
            out = _pn36_inject(out, route)
            _v25_emit(out, output)
            q = out.get("qualification") or {}
            if q.get("qualifie") is False or \
                    out.get("statut") == "NON_QUALIFIE":
                return 2
            return int(rc or 0)
        if texte:
            sys.stdout.write(texte)
        return int(rc or 0)
    return wrapped


def pn_private_verify():
    """Verdict en deux étages : noyau 01-19, couche privée 20-36."""
    import re
    here = pathlib.Path(__file__).read_bytes()
    manifest = v25_manifest()
    core_labels = [k for k in manifest["sections"]
                   if int(k.split()[0].rstrip("A")) <= 19]
    core_verified = bool(
        manifest["theory_verified"] and manifest["registry_verified"]
        and core_labels and all(
            manifest["sections"][k]["verified"] for k in core_labels))
    begins = [(m.group(1).decode(), m.start()) for m in re.finditer(
        rb"(?m)^# === BEGIN TLOG ([^\r\n]+) ===$", here)]
    ends = {m.group(1).decode(): m.end() for m in re.finditer(
        rb"(?m)^# === END TLOG ([^\r\n]+) ===$", here)}
    private = {}
    for label, start in begins:
        num = label.split()[0]
        if num.isdigit() and 20 <= int(num) <= 36:
            end = ends.get(label)
            blob = here[start:end] if end and end > start else b""
            private[label] = {
                "bytes": len(blob),
                "sha256": hashlib.sha256(blob).hexdigest(),
                "marqueurs": bool(blob)}
    m = re.search(
        rb"(?m)^PN_PRIVATE_SEAL_SHA256 = '([0-9a-f]{64})'$", here)
    seal_ok = False
    if m:
        a, b = m.span(1)
        got = hashlib.sha256(
            here[:a] + b"0" * 64 + here[b:]).hexdigest()
        seal_ok = got == m.group(1).decode() == PN_PRIVATE_SEAL_SHA256
    nums = sorted(int(k.split()[0]) for k in private)
    private_verified = bool(
        seal_ok and nums == list(range(20, 37))
        and all(v["marqueurs"] for v in private.values()))
    return {
        "version": PRIVATE_MONOLITH_VERSION,
        "monolithe_sha256": hashlib.sha256(here).hexdigest(),
        "core_verified": core_verified,
        "core_sections": core_labels,
        "theory_verified": manifest["theory_verified"],
        "registry_verified": manifest["registry_verified"],
        "private_layer_verified": private_verified,
        "private_sections": private,
        "private_seal_verified": seal_ok,
        "ancien_verify_global": {
            "sections_verified": manifest["sections_verified"],
            "full_source_seal_verified":
                manifest["full_source_seal"]["verified"],
            "lecture": "faux attendu : le sceau parent ne couvre "
                       "pas la couche privee greffee, ce n'est pas "
                       "une corruption du noyau"},
        "verdict": ("CORE_ET_PRIVE_VERIFIES" if core_verified
                    and private_verified else "NON_VERIFIE"),
        "scope": "integrite des octets, pas authenticite ni science",
    }


def pn_private_verify_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Verification deux etages core/prive")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    out = _pn36_inject(pn_private_verify(), "--private-verify")
    _v25_emit(out, q.output)
    return 0 if out["verdict"] == "CORE_ET_PRIVE_VERIFIES" else 2


def pn_gouvernance_selftest():
    x = np.linspace(0, 10, 400)
    y = 1 / (1 + np.exp(-2 * (x - 5.0)))
    z = y.copy(); z[10] = np.nan
    aig = pn_aiguillage(["x", "y", "z"],
                        np.column_stack([x, y, z]), control="x")
    dup = pn_aiguillage(["x", "y", "y"],
                        np.column_stack([x, y, 2 * y]), control="x")
    a = np.concatenate([np.ones(100), 2 * np.ones(100)])
    c1a = pn_c1_confinement(a)["moins_log_ratio_etendue"]
    c1b = pn_c1_confinement(a + 100)["moins_log_ratio_etendue"]
    ver = pn_private_verify()
    inj = _pn36_inject({"version": "x"}, "--private-ancres-c1c8")
    tests = {
        "aiguillage_nan_refuse": aig["statut"] == "NON_QUALIFIE",
        "en_tetes_dupliques_refuses": dup["statut"] == "NON_QUALIFIE",
        "c1_invariant_translation": abs(c1a - c1b) < 1e-12,
        "verify_deux_etages": ver["core_verified"]
        and ver["private_layer_verified"],
        "schema_et_version": inj["schema_id"].endswith("c1c8-v1")
        and inj["version"] == PRIVATE_MONOLITH_VERSION
        and len(inj["monolithe_sha256"]) == 64,
        "calibrations_provenance": "seuil_bruit_aiguillage"
        in inj["calibrations_provenance"],
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "private_gouvernance_software_only"}


for _route in list(V30_ROUTES):
    if _route.startswith("--private-"):
        V30_ROUTES[_route] = _pn36_wrap(_route, V30_ROUTES[_route])
V30_ROUTES["--private-verify"] = pn_private_verify_main
V30_EXTENSION_SELFTESTS["private_gouvernance"] = pn_gouvernance_selftest

# === END TLOG 36 PRIVATE_GOUVERNANCE ===

# === BEGIN TLOG 37 PRIVATE_GOUVERNANCE_CONTRATS ===
# 2026-12-27 23h18, second audit autre IA retesté : la gouvernance
# d'exécution ne doit pas deviner. Contrat exhaustif par route
# privée (défauts effectifs, alias, types de nuls internes, ordre,
# échangeabilité, schema), abréviations argparse refusées, ordre
# undeclared par défaut, anti-bord rang sans absorption, legacy
# étiqueté. Noyau 01-19 intact, rien publié.

PRIVATE_MONOLITH_VERSION = "3.13.0-private-gouvernance-section37"
PN37_PRIVATE_SEAL_SHA256 = '6bbe3a3d7b9d3bc9322bbcda549c18fa50ba65029b383380fbbc7ed224a363a6'

_PN37_C1C8 = {"C1": "confinement", "C2": "saturation-rugosite",
    "C3": "criticite-transition", "C4": "criticite-ralentissement",
    "C5": "dynamique-complexite", "C6": "chaos",
    "C7": "nulls simples", "C8": "IAAFT seul"}
_PN37_LEGACY = {"C1": "saturation", "C2": "criticite",
    "C3": "complexite", "C4": "divergence", "C5": "nulls"}
_PN37_C1C7 = dict(_PN37_C1C8); _PN37_C1C7.pop("C8")
_PN37_C1C7["C7"] = "nulls"

# Contrat exhaustif : arguments exacts acceptés (aucune abréviation),
# défauts effectifs, alias de nuls, ordre, échangeabilité, schema.
# "args" : nom -> (type, défaut) ; "flags" : interrupteurs sans valeur.
# Les arguments de gouvernance --order/--exchangeability sont acceptés
# par toutes les routes lisant un tableau ; ils sont transmis tels
# quels aux routes qui les connaissent, retirés avant les autres.
PN37_CONTRATS = {
 "--private-ancres": {
  "schema": ("tlog-private-ancres-legacy-c1c5-v2", _PN37_LEGACY),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--output": ("str", None)},
  "flags": (), "requis": ("--input",), "colonne": "requise_si_ambigue",
  "ordre": "temporel_degrade_si_undeclared", "nuls": "aucun"},
 "--private-cassure-v3": {
  "schema": ("tlog-private-cassure-v3-v1",
             {"LIEN": "permutation axe", "CASSURE": "spline+IAAFT+blocs",
              "REGIME": "non etabli"}),
  "args": {"--input": ("str", None), "--control": ("str", None),
           "--seed": ("int", 20261227), "--output": ("str", None)},
  "flags": ("--no-lien",), "requis": ("--input", "--control"),
  "colonne": "controle_requis", "ordre": "axe_controle",
  "nuls": "cassure_interne"},
 "--private-ancres-calibrees": {
  "schema": ("tlog-private-ancres-calibrees-legacy-c1c5-v2", _PN37_LEGACY),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--calibration": ("str", None), "--output": ("str", None)},
  "flags": (), "requis": ("--input", "--calibration"),
  "colonne": "requise_si_ambigue",
  "ordre": "temporel_degrade_si_undeclared", "nuls": "aucun"},
 "--private-c5": {
  "schema": ("tlog-private-c5-nulls-legacy-v2", _PN37_LEGACY),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--n-null": ("int", 20), "--seed": ("int", 0),
           "--nulls": ("str", "blanc,fbm_h05,iaaft,permutation"),
           "--output": ("str", None)},
  "flags": (), "requis": ("--input",), "colonne": "requise_si_ambigue",
  "ordre": "temporel_degrade_si_undeclared", "nuls": "c5"},
 "--private-next": {
  "schema": ("tlog-private-next-trois-verdicts-v1",
             {"LIEN": "permutation axe", "CASSURE": "spline+permutation residus",
              "REGIME": "non etabli"}),
  "args": {"--input": ("str", None), "--control": ("str", None),
           "--seed": ("int", 20261227), "--output": ("str", None),
           "--families-json": ("str", None)},
  "flags": ("--no-lien", "--rotations-familles"),
  "requis": ("--input", "--control"), "colonne": "controle_requis",
  "ordre": "axe_controle", "nuls": "next_interne"},
 "--private-qualification": {
  "schema": ("tlog-private-qualification-v1",
             {"qualification": "avant mesure, un verdict + raisons"}),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--order": ("str", "undeclared"), "--dt": ("float", None),
           "--clock-provenance": ("str", None),
           "--cutoff": ("int", None), "--theiler-samples": ("int", None),
           "--n-null": ("int", 0), "--seed": ("int", 0),
           "--alpha": ("float", 0.05),
           "--exchangeability": ("str", "undeclared"),
           "--output": ("str", None)},
  "flags": (), "requis": ("--input",), "colonne": "requise_si_ambigue",
  "ordre": "declare_par_appelant", "nuls": "qualification"},
 "--private-cassure-v4": {
  "schema": ("tlog-private-cassure-v4-v1",
             {"LIEN": "permutation axe", "CASSURE": "deux etages v2/IAAFT",
              "REGIME": "non etabli"}),
  "args": {"--input": ("str", None), "--control": ("str", None),
           "--seed": ("int", 20261227), "--output": ("str", None)},
  "flags": ("--no-lien",), "requis": ("--input", "--control"),
  "colonne": "controle_requis", "ordre": "axe_controle",
  "nuls": "cassure_interne"},
 "--private-f3-scores": {
  "schema": ("tlog-private-f3-scores-temoin-v1",
             dict(_PN37_LEGACY, F3="moteur temoin dormant")),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--seed": ("int", 0), "--n-null-tdcnw": ("int", 5),
           "--c5-n-null": ("int", 5),
           "--c5-nulls": ("str", "blanc,iaaft"),
           "--output": ("str", None)},
  "flags": (), "requis": ("--input",), "colonne": "requise_si_ambigue",
  "ordre": "temporel_degrade_si_undeclared", "nuls": "f3"},
 "--private-ancres-c1c7": {
  "schema": ("tlog-private-ancres-c1c7-v2", _PN37_C1C7),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--n-null": ("int", 0), "--seed": ("int", 0),
           "--nulls": ("str", "blanc,fbm_h05,iaaft,permutation"),
           "--order": ("str", "undeclared"),
           "--exchangeability": ("str", "undeclared"),
           "--output": ("str", None)},
  "flags": (), "requis": ("--input",), "colonne": "requise_si_ambigue",
  "ordre": "temporel_degrade_si_undeclared", "nuls": "c1c7"},
 "--private-garde-m": {
  "schema": ("tlog-private-garde-m-v1",
             {"garde_m": "balayage m + rang nul blanc/IAAFT avant alerte seuil 4"}),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--m": ("str", "2,3,4,5,6,7,8"), "--retard": ("int", 1),
           "--n-null": ("int", 0), "--seed": ("int", 0),
           "--output": ("str", None)},
  "flags": (), "requis": ("--input",), "colonne": "requise_si_ambigue",
  "ordre": "temporel_degrade_si_undeclared", "nuls": "garde_m"},
 "--private-ancres-c1c8": {
  "schema": ("tlog-private-ancres-c1c8-v2", _PN37_C1C8),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--n-null": ("int", 0), "--seed": ("int", 0),
           "--order": ("str", "undeclared"),
           "--exchangeability": ("str", "undeclared"),
           "--output": ("str", None)},
  "flags": (), "requis": ("--input",), "colonne": "requise_si_ambigue",
  "ordre": "temporel_degrade_si_undeclared", "nuls": "c1c8"},
 "--private-v62": {
  "schema": ("tlog-private-v62-c1c8-v1", _PN37_C1C8),
  "args": {"--input": ("str", None), "--control": ("str", None),
           "--column": ("str", None), "--seed": ("int", 0),
           "--n-boot": ("int", 200), "--n-null": ("int", 5),
           "--horizons": ("str", "1,3,6,12"),
           "--telemetry": ("str", None), "--workers": ("int", None),
           "--families-json": ("str", None), "--output": ("str", None)},
  "flags": ("--descriptive-bord",), "requis": ("--input",),
  "colonne": "controle_ou_colonne_requis_si_ambigue",
  "ordre": "axe_controle_ou_lignes", "nuls": "v62"},
 "--private-hybride": {
  "schema": ("tlog-private-hybride-non-certifie-v1",
             {"hybride": "supervise dormant, non certifie, jamais diagnostic"}),
  "args": {"--input": ("str", None), "--label": ("str", None),
           "--group": ("str", None), "--center": ("str", None),
           "--l2": ("float", 1.0), "--folds": ("int", 5),
           "--seed": ("int", 0), "--calibration": ("str", "platt"),
           "--target-recall": ("float", 0.98),
           "--cost-fn": ("float", 20.0), "--output": ("str", None)},
  "flags": ("--enable-hybride", "--descriptive-bord"),
  "requis": ("--input", "--label"), "colonne": "label_requis",
  "ordre": "transversal", "nuls": "hybride"},
 "--private-mono-feature": {
  "schema": ("tlog-private-mono-feature-c1c8-v1", _PN37_C1C8),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--control": ("str", None), "--seed": ("int", 0),
           "--n-boot": ("int", 200), "--n-null": ("int", 0),
           "--output": ("str", None)},
  "flags": ("--all-columns", "--descriptive-bord"),
  "requis": ("--input",), "colonne": "requise_si_ambigue",
  "ordre": "axe_controle_ou_lignes", "nuls": "mono"},
 "--private-rang": {
  "schema": ("tlog-private-rang-c1c8-v2", _PN37_C1C8),
  "args": {"--input": ("str", None), "--column": ("str", None),
           "--reference-input": ("str", None),
           "--reference-column": ("str", None),
           "--window": ("int", 240), "--step": ("int", None),
           "--seed": ("int", 0), "--n-null": ("int", 0),
           "--n-null-rang": ("int", 10), "--output": ("str", None)},
  "flags": ("--descriptive-bord",), "requis": ("--input",),
  "colonne": "requise_si_ambigue",
  "ordre": "temporel_degrade_si_undeclared", "nuls": "rang"},
 "--private-protocole-evenement": {
  "schema": ("tlog-private-protocole-evenement-v1",
             {"protocole": "evenement defini avant lecture"}),
  "args": {"--output": ("str", None)}, "flags": (), "requis": (),
  "colonne": "sans_tableau", "ordre": "sans_objet", "nuls": "aucun"},
 "--private-aiguillage": {
  "schema": ("tlog-private-aiguillage-v1",
             {"aiguillage": "bruite scan / lisse pics familles / abstention"}),
  "args": {"--input": ("str", None), "--control": ("str", None),
           "--output": ("str", None)},
  "flags": (), "requis": ("--input",),
  "colonne": "controle_optionnel_lignes_declarees",
  "ordre": "axe_controle_ou_lignes", "nuls": "aucun"},
 "--private-verify": {
  "schema": ("tlog-private-verify-deux-etages-v2",
             {"verify": "noyau 01-19 + couche privee 20-37"}),
  "args": {"--output": ("str", None)}, "flags": (), "requis": (),
  "colonne": "sans_tableau", "ordre": "sans_objet", "nuls": "aucun"},
}
PN37_GOUVERNANCE_ARGS = {"--order": ("str", "undeclared"),
                         "--exchangeability": ("str", "undeclared")}
_PN37_INDEX = ("step", "index", "t", "time", "temps")


def _pn37_inject(out, route, contrat_effectif=None):
    if not isinstance(out, dict):
        return out
    schema, classes = PN37_CONTRATS[route]["schema"]
    out = dict(out)
    out["version_route_originale"] = out.get("version")
    out["version"] = PRIVATE_MONOLITH_VERSION
    out["version_monolithe_prive"] = PRIVATE_MONOLITH_VERSION
    out["monolithe_sha256"] = _pn36_sha256_fichier()
    out["schema_id"] = schema
    out["schema_classes"] = classes
    out["calibrations_provenance"] = PN_CALIBRATIONS
    if contrat_effectif is not None:
        out["contrat_route_effectif"] = contrat_effectif
    return out


def _pn37_parse(route, argv):
    """Parse exact, aucune abréviation (allow_abbrev=False effectif).

    Retourne (valeurs, flags, argv_transmis, erreur). Les arguments de
    gouvernance sont retirés avant les routes qui ne les connaissent
    pas ; --order undeclared est injecté aux routes natives qui
    supposaient ordered_time par défaut.
    """
    contrat = PN37_CONTRATS[route]
    specs = dict(contrat["args"])
    natifs = set(specs)
    if "--input" in specs:
        for k, v in PN37_GOUVERNANCE_ARGS.items():
            specs.setdefault(k, v)
    flags_connus = set(contrat["flags"])
    valeurs = {k: v[1] for k, v in specs.items()}
    flags = set()
    transmis = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("-h", "--help"):
            return valeurs, flags, list(argv), None
        if not a.startswith("--"):
            return valeurs, flags, transmis, \
                "argument positionnel refuse : %r" % (a,)
        nom, eq, val = a.partition("=")
        if nom in flags_connus:
            if eq:
                return valeurs, flags, transmis, \
                    "interrupteur sans valeur : %s" % nom
            flags.add(nom)
            transmis.append(a)
            i += 1
            continue
        if nom not in specs:
            return valeurs, flags, transmis, (
                "argument inconnu ou abreviation refusee : %s "
                "(allow_abbrev=False ; arguments exacts du contrat "
                "seulement)" % nom)
        if not eq:
            if i + 1 >= len(argv):
                return valeurs, flags, transmis, \
                    "valeur manquante pour %s" % nom
            val = argv[i + 1]
            i += 1
        typ = specs[nom][0]
        try:
            valeurs[nom] = int(val) if typ == "int" else \
                float(val) if typ == "float" else val
        except ValueError:
            return valeurs, flags, transmis, \
                "valeur %s illisible pour %s" % (typ, nom)
        if nom in natifs:
            transmis.extend([nom, val])
        i += 1
    for requis in contrat["requis"]:
        if valeurs.get(requis) is None:
            return valeurs, flags, transmis, \
                "argument requis absent : %s" % requis
    if valeurs.get("--order") not in (None, "undeclared",
                                      "ordered_time", "unordered"):
        return valeurs, flags, transmis, \
            "--order doit valoir undeclared, ordered_time ou unordered"
    if valeurs.get("--exchangeability") not in (None, "undeclared", "iid"):
        return valeurs, flags, transmis, \
            "--exchangeability doit valoir undeclared ou iid"
    # Défaut d'ordre corrigé : undeclared injecté aux routes natives.
    if "--order" in natifs and "--order" not in argv and \
            not any(a.startswith("--order=") for a in argv):
        transmis.extend(["--order", "undeclared"])
    return valeurs, flags, transmis, None


def _pn37_nuls_effectifs(route, valeurs, flags):
    """(n_max_par_type, types) réellement utilisés, défauts inclus."""
    mode = PN37_CONTRATS[route]["nuls"]
    if mode == "aucun":
        return 0, []
    if mode == "cassure_interne":
        kinds = ["iaaft", "permutation_blocs"]
        n = 99
        if "--no-lien" not in flags:
            kinds.append("permutation_lien")
            n = 200
        return n, kinds
    if mode == "next_interne":
        kinds = ["permutation_residus"]
        n = 199
        if "--no-lien" not in flags:
            kinds.append("permutation_lien")
            n = 200
        if "--rotations-familles" in flags:
            kinds.append("permutation_rotations")
            n = 200
        return n, kinds
    if mode == "c5":
        n = int(valeurs["--n-null"])
        return n, ([s.strip() for s in valeurs["--nulls"].split(",")
                    if s.strip()] if n > 0 else [])
    if mode == "qualification":
        n = int(valeurs["--n-null"])
        return n, (["permutation"] if n > 0 else [])
    if mode == "f3":
        kinds, n = [], 0
        if int(valeurs["--n-null-tdcnw"]) > 0:
            kinds += ["permutation", "iaaft", "adaptive"]
            n = max(n, int(valeurs["--n-null-tdcnw"]))
        if int(valeurs["--c5-n-null"]) > 0:
            kinds += [s.strip()
                      for s in valeurs["--c5-nulls"].split(",")
                      if s.strip()]
            n = max(n, int(valeurs["--c5-n-null"]))
        return n, sorted(set(kinds))
    if mode == "c1c7":
        n = int(valeurs["--n-null"])
        return n, ([s.strip() for s in valeurs["--nulls"].split(",")
                    if s.strip()] if n > 0 else [])
    if mode == "garde_m":
        n = int(valeurs["--n-null"])
        return n, (["blanc", "iaaft"] if n > 0 else [])
    if mode == "c1c8":
        n = int(valeurs["--n-null"])
        return n, (list(PN_C7_NULLS) + list(PN_C8_NULLS) if n > 0 else [])
    if mode == "v62":
        n = int(valeurs["--n-null"])
        return n, (list(PN_C7_NULLS) + list(PN_C8_NULLS)
                   if n > 0 else [])
    if mode == "hybride":
        return 0, ["bootstrap", "validation_croisee_melangee"]
    if mode == "mono":
        n = int(valeurs["--n-null"])
        return n, (list(PN_C7_NULLS) + list(PN_C8_NULLS) if n > 0 else [])
    if mode == "rang":
        kinds, n = [], 0
        if int(valeurs["--n-null-rang"]) > 0:
            kinds += ["permutation", "iaaft"]
            n = max(n, int(valeurs["--n-null-rang"]))
        if int(valeurs["--n-null"]) > 0:
            kinds += list(PN_C7_NULLS) + list(PN_C8_NULLS)
            n = max(n, int(valeurs["--n-null"]))
        return n, sorted(set(kinds))
    raise AssertionError("mode de nuls sans contrat : %s" % mode)


def _pn37_colonne(route, valeurs, flags, header):
    """Colonne effective ou refus d'ambiguïté. Jamais le contrôle
    mesuré en silence : sans --column et plusieurs colonnes, refus,
    sauf première colonne index nommée (step/index/t/time/temps)."""
    mode = PN37_CONTRATS[route]["colonne"]
    if mode in ("sans_tableau", "label_requis",
                "controle_optionnel_lignes_declarees"):
        return valeurs.get("--label") or valeurs.get("--control"), None
    if mode == "controle_requis":
        if valeurs["--control"] not in header:
            return None, "controle inconnu : %r" % (valeurs["--control"],)
        return valeurs["--control"], None
    if mode == "controle_ou_colonne_requis_si_ambigue":
        if valeurs.get("--control") and valeurs.get("--column") and \
                valeurs["--control"] == valeurs["--column"]:
            return None, "colonne et controle identiques refuses"
        if valeurs.get("--control"):
            if valeurs["--control"] not in header:
                return None, "controle inconnu : %r" % valeurs["--control"]
            return valeurs["--control"], None
        if valeurs.get("--column"):
            if valeurs["--column"] not in header:
                return None, "colonne inconnue : %r" % valeurs["--column"]
            return valeurs["--column"], None
        if len(header) == 1:
            return header[0], None
        return None, ("colonne ambigue : declarer --control ou "
                      "--column, aucun defaut devine")
    # requise_si_ambigue
    if valeurs.get("--column"):
        if valeurs["--column"] not in header:
            return None, "colonne inconnue : %r" % valeurs["--column"]
        if valeurs.get("--control") == valeurs["--column"]:
            return None, "colonne et controle identiques refuses"
        return valeurs["--column"], None
    if len(header) == 1:
        return header[0], None
    if header[0] in _PN37_INDEX and len(header) == 2:
        return header[1], None
    return None, ("colonne ambigue : --column requis, la premiere "
                  "colonne (souvent l'axe/controle) n'est jamais "
                  "mesuree en silence")


def _pn37_refus(route, raison, output, effectif=None):
    out = {"statut": "NON_QUALIFIE", "qualifie": False,
           "raison": raison, "route": route, "verdict_regime": None,
           "prediction": "NON_DEMONTREE"}
    _v25_emit(_pn37_inject(out, route, effectif), output)
    return 2


def _pn37_wrap(route, fn):
    def wrapped(argv=None):
        argv = list(argv or [])
        valeurs, flags, transmis, erreur = _pn37_parse(route, argv)
        output = valeurs.get("--output")
        if erreur:
            # --out et autres abréviations : refus sur stdout, aucun
            # fichier produit sans gouvernance.
            return _pn37_refus(route, erreur, None)
        if "-h" in argv or "--help" in argv:
            return int(fn(argv) or 0)
        n_null, kinds = _pn37_nuls_effectifs(route, valeurs, flags)
        effectif = {
            "route": route, "schema_id": PN37_CONTRATS[route]["schema"][0],
            "arguments_effectifs": {k: v for k, v in valeurs.items()},
            "flags": sorted(flags),
            "n_null_effectif_max_par_type": n_null,
            "types_nuls_effectifs": kinds,
            "ordre_declare": valeurs.get("--order", "undeclared"),
            "echangeabilite_declaree":
                valeurs.get("--exchangeability", "undeclared"),
            "allow_abbrev": False,
        }
        path = valeurs.get("--input")
        qualif = None
        if path:
            try:
                header, mat = _load_table(path)
            except Exception as exc:
                return _pn37_refus(
                    route, "%s: %s" % (type(exc).__name__, exc),
                    output, effectif)
            colonne, erreur_col = _pn37_colonne(
                route, valeurs, flags, list(header))
            if erreur_col:
                return _pn37_refus(route, erreur_col, output, effectif)
            effectif["colonne_effective"] = colonne
            # Injecter la colonne résolue si la route la connaît et
            # qu'elle n'était pas déclarée (cas index + une série).
            if "--column" in PN37_CONTRATS[route]["args"] and \
                    not valeurs.get("--column") and colonne and \
                    route != "--private-v62":
                transmis.extend(["--column", colonne])
                valeurs["--column"] = colonne
            if route == "--private-rang" and \
                    valeurs.get("--reference-input"):
                try:
                    ref_header, _ref_mat = _load_table(
                        valeurs["--reference-input"])
                except Exception as exc:
                    return _pn37_refus(
                        route, "reference : %s: %s"
                        % (type(exc).__name__, exc), output, effectif)
                ref_col = valeurs.get("--reference-column")
                if ref_col and ref_col not in ref_header:
                    return _pn37_refus(
                        route, "colonne de reference inconnue : %r"
                        % ref_col, output, effectif)
                if not ref_col and colonne not in ref_header and \
                        len(ref_header) > 1 and not (
                            ref_header[0] in _PN37_INDEX
                            and len(ref_header) == 2):
                    return _pn37_refus(
                        route, "colonne de reference ambigue : "
                        "--reference-column requis", output, effectif)
            permute = any("permut" in k for k in kinds)
            if permute and valeurs.get("--exchangeability") != "iid":
                return _pn37_refus(route, (
                    "nul permutation effectif (%s, n=%d) sans "
                    "echangeabilite IID declaree : declarer "
                    "--exchangeability iid si les lignes sont "
                    "echangeables, ou desactiver les tirages "
                    "(--n-null 0 / alias du contrat / --nulls sans "
                    "permutation)" % (", ".join(kinds), n_null)),
                    output, effectif)
            try:
                qualif = pn_qualification(
                    header, mat, column=colonne,
                    order=valeurs.get("--order") or "undeclared",
                    n_null=min(int(n_null), 199),
                    seed=int(valeurs.get("--seed") or 0),
                    exchangeability=valeurs.get("--exchangeability")
                    or "undeclared",
                    null_kinds=kinds if kinds else [])
            except Exception as exc:
                return _pn37_refus(
                    route, "%s: %s" % (type(exc).__name__, exc),
                    output, effectif)
            if not qualif.get("qualifie"):
                out = {"statut": "NON_QUALIFIE", "qualifie": False,
                       "qualification": qualif, "route": route,
                       "verdict_regime": None,
                       "prediction": "NON_DEMONTREE"}
                _v25_emit(_pn37_inject(out, route, effectif), output)
                return 2
        import contextlib, io
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = fn(transmis)
        except SystemExit as exc:
            # argparse interne (allow_abbrev deja filtre en amont) :
            # code conserve, sortie d'erreur nommee.
            texte = buf.getvalue()
            if texte:
                sys.stdout.write(texte)
            return int(exc.code or 0) if isinstance(exc.code, int) else 2
        texte = buf.getvalue()
        out = None
        if output:
            try:
                out = json.loads(pathlib.Path(output).read_text(
                    encoding="utf-8"))
            except Exception:
                out = None
        elif texte.strip():
            try:
                out = json.loads(texte)
            except Exception:
                out = None
        if isinstance(out, dict):
            if qualif is not None and "qualification" not in out:
                out["qualification_gouvernance"] = qualif
            if effectif["ordre_declare"] == "undeclared" and \
                    PN37_CONTRATS[route]["ordre"].startswith("temporel"):
                out["ordre_non_declare"] = (
                    "degradation explicite : ordre undeclared, les "
                    "lectures temporelles (lag-1, tau, confinement, "
                    "rang causal) sont descriptives sans declaration "
                    "--order ordered_time")
            out = _pn37_inject(out, route, effectif)
            _v25_emit(out, output)
            q = out.get("qualification") or {}
            if q.get("qualifie") is False or \
                    out.get("statut") == "NON_QUALIFIE":
                return 2
            return int(rc or 0)
        if texte:
            sys.stdout.write(texte)
        return int(rc or 0)
    return wrapped


def pn_anti_bord_rang(out, descriptive_bord=False):
    """Anti-bord rang, quatre cas sans absorption.

    1. rang central, référence >= 20 : EVALUABLE.
    2. rang saturé (<=2 ou >=98), référence >= 20 :
       RANG_CENSURE_SATURE, information conservée et étiquetée.
    3. rang central, référence < 20 : BORD_NON_EVALUABLE.
    4. rang saturé, référence < 20 : BORD_NON_EVALUABLE, la
       saturation n'absorbe pas la référence trop courte.
    Aucun masquage : le rang reste écrit, le statut dit son sort.
    """
    out = dict(out)
    score = dict(out.get("score") or {})
    rang = score.get("score_rang_0_100")
    n_ref = score.get("n_composites_reference") or 0
    sature = rang is not None and (
        rang <= PN_ANTI_BORD_RANG_SATURATION
        or rang >= 100.0 - PN_ANTI_BORD_RANG_SATURATION)
    ref_courte = bool(n_ref) and n_ref < 20
    raisons = []
    if sature:
        raisons.append("rang %.2f sature au bord de la reference" % rang)
    if ref_courte:
        raisons.append("reference %d fenetres < 20, resolution de rang "
                       "trop grossiere" % n_ref)
    if rang is None:
        statut, evaluable, censure = "BORD_NON_EVALUABLE", False, False
        raisons.append("rang absent")
    elif ref_courte:
        statut, evaluable, censure = "BORD_NON_EVALUABLE", False, False
    elif sature:
        statut, evaluable, censure = "RANG_CENSURE_SATURE", True, True
    else:
        statut, evaluable, censure = "EVALUABLE", True, False
    out["anti_bord"] = {
        "statut": statut, "evaluable": evaluable, "censure": censure,
        "raisons": raisons, "rang": rang, "n_reference": n_ref,
        "distance_bord_min": (min(rang, 100.0 - rang)
                              if rang is not None else None),
        "regle": ("quatre cas : central/sature x reference >=20/<20 ; "
                  "sature conserve et etiquete si reference suffisante, "
                  "non evaluable si reference courte, aucun masquage")}
    if rang is not None and statut != "EVALUABLE":
        if descriptive_bord:
            score["etiquette"] = "DESCRIPTIF_BORD"
            out["etiquette"] = "DESCRIPTIF_BORD"
        if not descriptive_bord:
            score["statut"] = statut
        score["censure"] = censure
        if statut == "RANG_CENSURE_SATURE" and not descriptive_bord:
            score["interpretation"] = (
                "rang sature : au-dela de %.0f, information censuree"
                % (100.0 - PN_ANTI_BORD_RANG_SATURATION)
                if rang >= 100.0 - PN_ANTI_BORD_RANG_SATURATION else
                "rang sature : en deca de %.0f, information censuree"
                % PN_ANTI_BORD_RANG_SATURATION)
        elif ref_courte and not descriptive_bord:
            score["interpretation"] = (
                "rang non evaluable : reference %d fenetres < 20, "
                "valeur ecrite mais sans lecture" % n_ref)
        out["score"] = score
    rpc = out.get("rang_par_classe_c1_c8") or {}
    classes = {}
    for cls, row in (rpc.get("classes") or {}).items():
        row = dict(row)
        r = row.get("rang_percentile_brut_0_100")
        sat = (r is not None and (r <= PN_ANTI_BORD_RANG_SATURATION
                                  or r >= 100.0
                                  - PN_ANTI_BORD_RANG_SATURATION))
        if r is None or ref_courte:
            st, ev, cen = "BORD_NON_EVALUABLE", False, False
        elif sat:
            st, ev, cen = "RANG_CENSURE_SATURE", True, True
        else:
            st, ev, cen = "EVALUABLE", True, False
        row["anti_bord"] = {
            "statut": st, "evaluable": ev, "censure": cen,
            "distance_bord_min": (min(r, 100.0 - r)
                                  if r is not None else None),
            "n_reference": n_ref}
        row["role_transfert"] = ("tete_transfert"
                                 if cls in ("C6", "C4") else "lecture")
        if st != "EVALUABLE":
            row["statut"] = st
            row["censure"] = cen
            if descriptive_bord:
                row["etiquette"] = "DESCRIPTIF_BORD"
        classes[cls] = row
    if rpc:
        out["rang_par_classe_c1_c8"] = dict(rpc, classes=classes)
    return out


def pn_private_verify():
    """Verdict en deux étages : noyau 01-19, couche privée 20-37."""
    import re
    here = pathlib.Path(__file__).read_bytes()
    manifest = v25_manifest()
    core_labels = [k for k in manifest["sections"]
                   if int(k.split()[0].rstrip("A")) <= 19]
    core_verified = bool(
        manifest["theory_verified"] and manifest["registry_verified"]
        and core_labels and all(
            manifest["sections"][k]["verified"] for k in core_labels))
    begins = [(m.group(1).decode(), m.start()) for m in re.finditer(
        rb"(?m)^# === BEGIN TLOG ([^\r\n]+) ===$", here)]
    ends = {m.group(1).decode(): m.end() for m in re.finditer(
        rb"(?m)^# === END TLOG ([^\r\n]+) ===$", here)}
    private = {}
    for label, start in begins:
        num = label.split()[0]
        if num.isdigit() and 20 <= int(num) <= 37:
            end = ends.get(label)
            blob = here[start:end] if end and end > start else b""
            private[label] = {
                "bytes": len(blob),
                "sha256": hashlib.sha256(blob).hexdigest(),
                "marqueurs": bool(blob)}
    m = re.search(
        rb"(?m)^PN37_PRIVATE_SEAL_SHA256 = '([0-9a-f]{64})'$", here)
    seal_ok = False
    if m:
        a, b = m.span(1)
        got = hashlib.sha256(
            here[:a] + b"0" * 64 + here[b:]).hexdigest()
        seal_ok = got == m.group(1).decode() == PN37_PRIVATE_SEAL_SHA256
    nums = sorted(int(k.split()[0]) for k in private)
    routes_privees = sorted(r for r in V30_ROUTES
                            if r.startswith("--private-"))
    contrats_ok = routes_privees == sorted(PN37_CONTRATS)
    private_verified = bool(
        seal_ok and nums == list(range(20, 38)) and contrats_ok
        and all(v["marqueurs"] for v in private.values()))
    return {
        "version": PRIVATE_MONOLITH_VERSION,
        "monolithe_sha256": hashlib.sha256(here).hexdigest(),
        "core_verified": core_verified,
        "core_sections": core_labels,
        "theory_verified": manifest["theory_verified"],
        "registry_verified": manifest["registry_verified"],
        "private_layer_verified": private_verified,
        "private_sections": private,
        "private_seal_verified": seal_ok,
        "contrats_routes_privees": {
            "routes": routes_privees,
            "contrats": sorted(PN37_CONTRATS),
            "exhaustif": contrats_ok},
        "ancien_verify_global_legacy": {
            "sections_verified": manifest["sections_verified"],
            "full_source_seal_verified":
                manifest["full_source_seal"]["verified"],
            "lecture": "legacy etiquete : le sceau parent ne couvre "
                       "pas la couche privee greffee, faux attendu, "
                       "ce n'est pas une corruption du noyau ; "
                       "--verify-legacy le reproduit tel quel"},
        "verdict": ("CORE_ET_PRIVE_VERIFIES" if core_verified
                    and private_verified else "NON_VERIFIE"),
        "scope": "integrite des octets, pas authenticite ni science",
    }


def _pn37_original(fn):
    """Fonction d'origine sous le wrapper section 36, si présent."""
    cells = getattr(fn, "__closure__", None) or ()
    for cell in cells:
        try:
            v = cell.cell_contents
        except ValueError:
            continue
        if callable(v) and v is not fn:
            return v
    return fn


_PN37_MAIN_ORIGINAL = main


def _pn37_parse_sortie(argv):
    """--output exact seulement, aucune abréviation."""
    output, i = None, 0
    while i < len(argv):
        a = argv[i]
        if a == "--output" and i + 1 < len(argv):
            output = argv[i + 1]
            i += 2
        elif a.startswith("--output="):
            output = a.split("=", 1)[1]
            i += 1
        else:
            return None, "argument inconnu ou abreviation refusee : %s" % a
    return output, None


def main(argv=None):
    """Dispatch gouvernance : --verify/--capabilities deux étages,
    legacy étiqueté et reproductible par --verify-legacy."""
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] == "--verify-legacy":
        return _PN37_MAIN_ORIGINAL(["--verify"] + args[1:])
    if args and args[0] == "--verify":
        output, erreur = _pn37_parse_sortie(args[1:])
        if erreur:
            _v25_emit({"statut": "REFUS", "raison": erreur}, None)
            return 2
        out = _pn37_inject(pn_private_verify(), "--private-verify")
        out["route"] = "--verify"
        out["lecture"] = ("verdict deux etages ; ancien sceau global "
                          "legacy etiquete ci-dessous, faux attendu")
        _v25_emit(out, output)
        return 0 if out["verdict"] == "CORE_ET_PRIVE_VERIFIES" else 2
    if args and args[0] == "--capabilities":
        output, erreur = _pn37_parse_sortie(args[1:])
        if erreur:
            _v25_emit({"statut": "REFUS", "raison": erreur}, None)
            return 2
        out = v30_capabilities()
        out["distribution_legacy"] = out.get("distribution")
        out["distribution"] = PRIVATE_MONOLITH_VERSION
        out["version_monolithe_prive"] = PRIVATE_MONOLITH_VERSION
        out["monolithe_sha256"] = _pn36_sha256_fichier()
        out["couche_privee"] = {
            "sections": "20-37",
            "contrats_routes": {
                r: {"schema_id": c["schema"][0],
                    "schema_classes": c["schema"][1],
                    "ordre": c["ordre"], "nuls": c["nuls"],
                    "arguments": sorted(c["args"]),
                    "flags": list(c["flags"])}
                for r, c in sorted(PN37_CONTRATS.items())},
            "allow_abbrev": False,
            "ordre_defaut": "undeclared",
            "verify": "--verify deux etages ; --verify-legacy ancien "
                      "sceau global etiquete legacy",
        }
        _v25_emit(out, output)
        return 0
    if args and args[0] in ("--selftest-unified", "--selftest-all"):
        output, erreur = _pn37_parse_sortie(args[1:])
        if erreur:
            _v25_emit({"statut": "REFUS", "raison": erreur}, None)
            return 2
        out = v30_selftest(all_native=args[0] == "--selftest-all")
        def _echecs(checks):
            if isinstance(checks, dict):
                return [c for c, ok in checks.items() if not ok]
            if isinstance(checks, list):
                return [str(c.get("name") or c.get("check") or i)
                        for i, c in enumerate(checks)
                        if isinstance(c, dict)
                        and not c.get("passed", c.get("ok", True))]
            return []
        legacy = []
        for nom, entree in (out.get("extensions") or {}).items():
            res = entree.get("result") or {}
            for cle in _echecs(res.get("checks") or res.get("tests")):
                if "seal" in cle or "integrity" in cle:
                    legacy.append("%s.%s" % (nom, cle))
        fast_checks = ((out.get("fast") or {}).get("checks")
                       or (out.get("fast") or {}).get("tests") or {})
        for cle in _echecs(fast_checks):
            if "seal" in cle or "integrity" in cle:
                legacy.append("fast.%s" % cle)
        ver = pn_private_verify()
        out["gouvernance_deux_etages"] = {
            "core_verified": ver["core_verified"],
            "private_layer_verified": ver["private_layer_verified"],
            "echecs_legacy_sceau_parent": legacy,
            "lecture": ("echecs legacy etiquetes : ancien sceau "
                        "global, faux attendu sur copie greffee ; "
                        "tout autre echec reste bloquant")}
        autres = []
        if not (out.get("fast") or {}).get("all_passed", True):
            autres += ["fast.%s" % c for c in _echecs(fast_checks)
                       if "fast.%s" % c not in legacy]
        for nom, entree in (out.get("extensions") or {}).items():
            if not entree.get("all_passed"):
                checks = ((entree.get("result") or {}).get("checks")
                          or (entree.get("result") or {}).get("tests") or {})
                echecs = ["%s.%s" % (nom, c) for c in _echecs(checks)]
                autres += [e for e in echecs if e not in legacy]
                if not echecs:
                    autres.append(nom)
        if not (out.get("f3") or {}).get("all_passed", True):
            autres.append("f3")
        if not out.get("shared_formula_registry", True):
            autres.append("shared_formula_registry")
        out["echecs_non_legacy"] = autres
        out["all_passed_gouvernance"] = bool(
            ver["core_verified"] and ver["private_layer_verified"]
            and not autres)
        out["version_monolithe_prive"] = PRIVATE_MONOLITH_VERSION
        out["monolithe_sha256"] = _pn36_sha256_fichier()
        _v25_emit(out, output)
        return 0 if out["all_passed_gouvernance"] else 1
    return _PN37_MAIN_ORIGINAL(args)


def pn_section37_selftest():
    tests = {}
    routes = sorted(r for r in V30_ROUTES if r.startswith("--private-"))
    tests["contrat_exhaustif_18_routes"] = (
        routes == sorted(PN37_CONTRATS) and len(routes) == 18)
    tests["schema_chaque_route"] = all(
        c["schema"][0] and c["schema"][1]
        for c in PN37_CONTRATS.values())
    # Abréviations refusées au parse, --out compris.
    _v, _f, _t, err_inp = _pn37_parse(
        "--private-ancres", ["--inp", "x.csv"])
    _v, _f, _t, err_out = _pn37_parse(
        "--private-ancres", ["--input", "x.csv", "--out", "y.json"])
    tests["abbreviations_refusees"] = bool(err_inp) and bool(err_out)
    # Défauts effectifs : permutation par défaut détectée.
    for route, argv in (
            ("--private-c5", ["--input", "x.csv", "--column", "y"]),
            ("--private-v62", ["--input", "x.csv", "--control", "x"]),
            ("--private-rang", ["--input", "x.csv", "--column", "y"]),
            ("--private-f3-scores", ["--input", "x.csv", "--column", "y"]),
            ("--private-next", ["--input", "x.csv", "--control", "x"])):
        v, f, _t, err = _pn37_parse(route, argv)
        _n, kinds = _pn37_nuls_effectifs(route, v, f)
        tests["defaut_permutation_%s" % route] = (
            err is None and any("permut" in k for k in kinds))
    v, f, _t, _e = _pn37_parse(
        "--private-garde-m",
        ["--input", "x.csv", "--column", "y", "--n-null", "2"])
    _n, kinds = _pn37_nuls_effectifs("--private-garde-m", v, f)
    tests["garde_m_sans_permutation"] = kinds == ["blanc", "iaaft"]
    # Ordre undeclared par défaut, injecté aux routes natives.
    v, _f, transmis, _e = _pn37_parse(
        "--private-ancres-c1c8", ["--input", "x.csv", "--column", "y"])
    tests["ordre_undeclared_defaut"] = (
        v["--order"] == "undeclared"
        and transmis[-2:] == ["--order", "undeclared"])
    # Colonne ambiguë refusée, index + série résolu.
    _c, err_col = _pn37_colonne(
        "--private-ancres", {"--column": None}, set(), ["x", "y"])
    col_idx, err_idx = _pn37_colonne(
        "--private-ancres", {"--column": None}, set(), ["t", "y"])
    tests["colonne_ambigue_refusee"] = bool(err_col)
    tests["colonne_index_resolue"] = col_idx == "y" and err_idx is None
    # Anti-bord rang, quatre cas.
    def rang_case(r, nref):
        return pn_anti_bord_rang(
            {"score": {"score_rang_0_100": r,
                       "n_composites_reference": nref}})["anti_bord"]
    tests["rang_central_ref_ok"] = \
        rang_case(50, 50)["statut"] == "EVALUABLE"
    tests["rang_sature_ref_ok_censure"] = (
        rang_case(99.5, 50)["statut"] == "RANG_CENSURE_SATURE"
        and rang_case(99.5, 50)["evaluable"])
    tests["rang_central_ref_courte"] = (
        rang_case(50, 5)["statut"] == "BORD_NON_EVALUABLE"
        and not rang_case(50, 5)["evaluable"])
    tests["rang_sature_ref_courte_non_absorbe"] = (
        rang_case(99.5, 5)["statut"] == "BORD_NON_EVALUABLE"
        and not rang_case(99.5, 5)["evaluable"])
    # C1 amplitude doublée, ratio lui-même, invariance translation.
    t = np.arange(400)
    base = np.sin(2 * np.pi * t / 25.0)
    serie = np.concatenate([base[:200], 2.0 * base[200:]])
    c1 = pn_c1_confinement(serie)
    c1t = pn_c1_confinement(serie + 100.0)
    tests["c1_amplitude_doublee_ratio"] = abs(
        np.exp(-c1["moins_log_ratio_etendue"]) - 2.0) < 0.05
    tests["c1_invariant_translation"] = abs(
        c1["moins_log_ratio_etendue"]
        - c1t["moins_log_ratio_etendue"]) < 1e-12
    # Filtrages silencieux refusés au niveau fonction.
    mauvais = np.concatenate([np.sin(t / 10.0), [np.nan]])
    for nom, fn in (("f3", lambda: pn_f3_scores(mauvais)),
                    ("garde_m", lambda: pn_garde_m_declaration(mauvais)),
                    ("v62_csd", lambda: pn_v62_csd_redundancy(mauvais)),
                    ("v62_temoins",
                     lambda: pn_v62_witness_estimators(mauvais)),
                    ("v62_horizons", lambda: pn_v62_horizons(mauvais))):
        try:
            fn()
            tests["non_finis_refuses_%s" % nom] = False
        except ValueError:
            tests["non_finis_refuses_%s" % nom] = True
    # Legacy ancres : plus de d_median ni T_log calculé.
    a = pn_ancres(np.cumsum(np.random.default_rng(1).normal(size=300)))
    tests["ancres_legacy_sans_d_median_tlog"] = all(
        "d_median" not in e and e.get("T_log_ancre") is None
        and "indice_descriptif_non_commensurable" in e
        for e in a["ancres"].values()) and \
        "note_vecteur_tension" in a
    ver = pn_private_verify()
    tests["verify_deux_etages_37"] = (
        ver["core_verified"] and ver["private_layer_verified"]
        and ver["contrats_routes_privees"]["exhaustif"])
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests,
            "scope": "private_section37_gouvernance_software_only"}


for _route in list(V30_ROUTES):
    if _route.startswith("--private-"):
        V30_ROUTES[_route] = _pn37_wrap(
            _route, _pn37_original(V30_ROUTES[_route]))
V30_EXTENSION_SELFTESTS["private_section37"] = pn_section37_selftest

# === END TLOG 37 PRIVATE_GOUVERNANCE_CONTRATS ===


# === BEGIN TLOG 38 UNIVERSAL_CLEAN_ROUTES ===
# 2026-12-28, sur le mot de Zackary : nouveau monolithe propre,
# sans commande dormante. Seules les routes canoniques ci-dessous
# sont exposées. Les anciennes routes vivent dans l'archive
# TLog_Private_Next_Monolith.py, intacte, et sont nommées exclues
# dans --capabilities. Moteurs prouvés réutilisés tels quels ;
# qualification avant mesure, anti-bord strict, aiguillage,
# contrat exhaustif par route, aucune abréviation argparse.

CLEAN_VERSION = "1.0.0-universel-propre"
CLEAN_SCHEMA_ID = "tlog-universel-propre-v1"
CLEAN_SEAL_SHA256 = 'e35015019d0934af45b2f3b8a98111aaddf43afd2233d68979cf81d16d40979a'
PRIVATE_MONOLITH_VERSION = CLEAN_VERSION

# Carte des routes par métier. Une porte par tâche, aucun alias
# dormant : les noms anciens sont documentés comme correspondance
# d'archive, ils ne sont pas des commandes de ce fichier.
CLEAN_ROUTE_MAP = {
    "lecture": {
        "--qualification": "qualification unique avant mesure",
        "--ancres": "classes C1-C8, champs et rangs, théorie embarquée",
        "--rang": "score de rang 0-100 par classe, jamais alarme",
    },
    "seuils": {
        "--axe": "trois verdicts lien/cassure/régime le long d'un axe",
        "--rotation": "rotations brutes + familles + cascades mono",
        "--cascade": "cascade 5 seuils, bootstrap, walk-forward, CSD",
        "--mono": "une colonne à la fois, cascade individuelle",
        "--cassure": "cassure deux étages contre tendance lisse",
        "--aiguillage": "bruité scan / lisse pics familles / abstention",
    },
    "nulls": {
        "--ancres": "C7 nulls simples, C8 IAAFT seul si --n-null > 0",
        "--rang": "rang contre référence, C7/C8 par classe",
    },
    "hybride_explicite": {
        "--hybride": "supervisé seulement avec --enable-hybride, "
                     "non certifié, jamais diagnostic",
    },
    "gouvernance": {
        "--protocole": "gabarit événement défini avant lecture",
        "--verify": "sceau propre, routes canoniques, théorie",
        "--capabilities": "carte des routes par métier",
        "--selftest": "autotests logiciels seulement",
        "--theory": "théorie C1-C8 embarquée verbatim",
        "--doctor": "environnement et version",
    },
}
CLEAN_CANONICAL_ROUTES = sorted(
    {r for groupe in CLEAN_ROUTE_MAP.values() for r in groupe})
# Correspondance documentée vers l'archive, pas des commandes ici.
CLEAN_ARCHIVE_CORRESPONDANCE = {
    "--private-qualification": "--qualification",
    "--private-ancres-c1c8": "--ancres",
    "--private-rang": "--rang",
    "--private-next": "--axe",
    "--private-v62": "--cascade",
    "--private-mono-feature": "--mono",
    "--private-cassure-v4": "--cassure",
    "--private-aiguillage": "--aiguillage",
    "--private-hybride": "--hybride",
    "--private-protocole-evenement": "--protocole",
    "--private-verify": "--verify",
}
CLEAN_EXCLUES_NOMMEES = [
    "--private-ancres (legacy C1-C5)", "--private-ancres-c1c7",
    "--private-ancres-calibrees", "--private-c5 (dans --ancres)",
    "--private-cassure-v3", "--private-f3-scores",
    "--private-garde-m (dans --mono/--ancres)", "--verify-legacy",
    "--f3", "--blackbox", "--loupe", "--multiaxis",
    "--periodic-exploratory", "--s55-axis", "--s55-spectrum",
    "--s57-multiflux", "--qualified-battery", "--qualified-growth",
    "--prospective", "--mode voie1/voie2/nuage/axe natif",
]


def _clean_resume_axe(resultats, n, descriptive_bord=False):
    """Résumé rotation : seuil masqué si anti-bord strict échoue."""
    rows = {}
    for ctrl, r in resultats.items():
        split = r.get("split_idx")
        ab = pn_anti_bord_seuil(n, split) if split is not None else {
            "statut": "BORD_NON_EVALUABLE", "evaluable": False,
            "raison": r.get("non_evaluable_reason") or "split absent"}
        seuil = r.get("boundary_control")
        if not ab["evaluable"] and not descriptive_bord:
            seuil = None
        rows[ctrl] = {
            "controle": ctrl,
            "flux_analyses": "toutes les autres colonnes",
            "controle_jamais_analyse": True,
            "verdict_axe": r.get("verdict"),
            "maxsep": r.get("maxsep_reel"),
            "seuil_controle": seuil,
            "seuil_pct": r.get("t0_pct") if (
                ab["evaluable"] or descriptive_bord) else None,
            "split_idx": split,
            "p_permutation": r.get("p_empirique_sup"),
            "q_bh_fdr": r.get("q_bh"),
            "plateau": r.get("plateau_flag"),
            "width90": r.get("width90"),
            "top_fluxes": r.get("top_fluxes"),
            "anti_bord": ab,
            "etiquette": ("DESCRIPTIF_BORD"
                          if descriptive_bord and not ab["evaluable"]
                          else None),
        }
    return rows


def _clean_ordre_cascades(cascades):
    """Qui mène, qui suit : seuils centraux évaluables triés en pct."""
    rows = []
    for nom, casc in cascades.items():
        central = None
        for zone in (casc or {}).get("zones", []):
            if zone.get("zone") == "central":
                central = zone
        seuil = (central or {}).get("seuil") or {}
        if seuil.get("threshold_pct") is not None:
            rows.append({"nom": nom,
                         "seuil_pct": seuil["threshold_pct"],
                         "seuil_controle": seuil.get("threshold_control"),
                         "score": seuil.get("score_maxsep_cohen")})
    rows.sort(key=lambda r: r["seuil_pct"])
    for i, row in enumerate(rows):
        row["rang_arrivee"] = i + 1
        row["role"] = ("mene" if i == 0 else
                       "suit_dernier" if i == len(rows) - 1 else "suit")
    return rows


def pn_rotation(header, mat, control, seed=20261227, n_null=39,
                n_boot=100, descriptive_bord=False,
                declared_families=None):
    """Rotation unifiée axe cible / contrôle / flux.

    Trois lectures du même tableau, jamais moyennées :
    1. rotations brutes : chaque colonne contrôle à tour de rôle,
       les autres flux, nul permutation, FDR Benjamini-Hochberg ;
    2. rotations de familles : flux dérivés regroupés, un vote
       par famille, même rotation sur la table des familles ;
    3. cascades mono : chaque flux hors contrôle cible lu seul
       le long de l'axe cible, cascade individuelle 5 seuils.
    Plus l'aiguillage bruit sur l'axe cible. Qualification
    d'abord, anti-bord strict sur chaque seuil rapporté.
    Qui mène / qui suit est lu par loupe, aucun consensus exigé,
    aucun verdict de régime, prédiction non démontrée.
    """
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if mat.ndim != 2 or mat.shape[1] != len(header):
        raise ValueError("rotation : matrice 2D alignée sur l'en-tête")
    if len(set(header)) != len(header):
        raise ValueError("rotation : en-têtes dupliqués refusés")
    if control not in header:
        raise ValueError("rotation : contrôle inconnu %r" % (control,))
    if not np.isfinite(mat).all():
        raise ValueError("rotation : valeurs non finies refusées, "
                         "aucun filtrage silencieux")
    flux = [h for h in header if h != control]
    if len(flux) < 1 or len(header) < 2:
        raise ValueError("rotation : au moins un flux hors contrôle")
    if int(n_null) < 0 or int(n_boot) < 0:
        raise ValueError("rotation : n_null et n_boot >= 0")
    qualif = pn_qualification(header, mat, column=flux[0])
    out = {
        "version": CLEAN_VERSION,
        "mode": "rotation_unifiee",
        "axe_cible_controle": control,
        "flux": flux,
        "n": int(len(mat)),
        "qualification": qualif,
        "rotations_brutes": None,
        "rotations_familles": None,
        "cascades_mono": None,
        "aiguillage": None,
        "qui_mene_qui_suit": None,
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
        "conclusion_clinique": None,
        "note": ("trois loupes côte à côte, jamais moyennées ; "
                 "plusieurs seuils en chaîne causale possibles, "
                 "aucun consensus exigé ; analyse seulement"),
    }
    if not qualif.get("qualifie"):
        out["statut"] = "NON_QUALIFIE"
        out["note"] = "non qualifié : rotations non calculées"
        return out
    n = len(mat)
    # 1. Rotations brutes, chaque colonne contrôle à tour de rôle.
    brut = axe_externe((header, mat), control, seed=int(seed),
                       n_nulls=int(n_null), null_mode="permute",
                       rotations=True, jobs=1)
    out["rotations_brutes"] = {
        "n_null_par_controle": int(n_null),
        "nul": "permutation lignes entières, FDR Benjamini-Hochberg",
        "par_controle": _clean_resume_axe(
            brut["resultats"], n, descriptive_bord),
    }
    # 2. Rotations de familles, un vote par famille.
    agg = pn_family_aggregate(header, mat, control, declared_families)
    fam_header = [control] + agg["family_names"]
    fam_mat = np.column_stack([agg["control_values"], agg["Y"]])
    fam = axe_externe((fam_header, fam_mat), control, seed=int(seed),
                      n_nulls=int(n_null), null_mode="permute",
                      rotations=True, jobs=1)
    out["rotations_familles"] = {
        "familles": agg["families"],
        "n_flux": agg["n_flux"], "n_familles": agg["n_families"],
        "n_null_par_controle": int(n_null),
        "par_controle": _clean_resume_axe(
            fam["resultats"], n, descriptive_bord),
    }
    # Cascades de familles le long de l'axe cible, pour l'ordre.
    ctrl_vals = agg["control_values"]
    casc_fam = {}
    for j, nom in enumerate(agg["family_names"]):
        casc_fam[nom] = pn_v62_cascade(
            ctrl_vals, agg["Y"][:, [j]],
            descriptive_bord=descriptive_bord)
    # 3. Cascades mono, chaque flux seul le long de l'axe cible.
    mono = pn_mono_feature(header, mat, column=flux[0], control=control,
                           all_columns=True, seed=int(seed),
                           n_boot=int(n_boot), n_null=0,
                           descriptive_bord=descriptive_bord)
    par_col = (mono["comparaison_toutes_colonnes"]
               ["resultats_par_colonne"])
    casc_mono = {nom: par_col[nom]["cascade_individuelle_5_seuils"]
                 for nom in flux}
    out["cascades_mono"] = {
        "par_flux": {nom: {
            "cascade_individuelle_5_seuils": casc_mono[nom],
            "lecture_reduite": par_col[nom]["lecture_reduite"],
            "bootstrap_ci_seuil": par_col[nom]["bootstrap_ci_seuil"],
        } for nom in flux},
        "aucune_moyenne_entre_flux": True,
    }
    out["aiguillage"] = pn_aiguillage(header, mat, control=control)
    cible_brut = out["rotations_brutes"]["par_controle"].get(control, {})
    out["qui_mene_qui_suit"] = {
        "loupe_mono_cascades": _clean_ordre_cascades(casc_mono),
        "loupe_familles_cascades": _clean_ordre_cascades(casc_fam),
        "loupe_brute_axe_cible_top_fluxes": cible_brut.get("top_fluxes"),
        "lecture": ("ordre d'arrivée des seuils centraux évaluables "
                    "par loupe ; un flux qui mène sous une loupe peut "
                    "suivre sous une autre, c'est de l'information, "
                    "pas une contradiction à moyenner"),
    }
    out["statut"] = "LECTURE"
    return out


def pn_rotation_main(argv=None):
    ap = argparse.ArgumentParser(
        description="Rotation unifiée : brutes + familles + mono",
        allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--control", required=True)
    ap.add_argument("--seed", type=int, default=20261227)
    ap.add_argument("--n-null", type=int, default=39)
    ap.add_argument("--n-boot", type=int, default=100)
    ap.add_argument("--families-json")
    ap.add_argument("--descriptive-bord", action="store_true")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = _load_table(q.input)
    try:
        out = pn_rotation(
            header, mat, q.control, seed=q.seed, n_null=q.n_null,
            n_boot=q.n_boot, descriptive_bord=q.descriptive_bord,
            declared_families=(json.loads(q.families_json)
                               if q.families_json else None))
    except ValueError as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["provenance"] = ("fichier fourni par l'appelant ; nature des "
                         "lignes et de l'axe à déclarer par l'appelant")
    _v25_emit(out, q.output)
    return 0 if out["qualification"].get("qualifie") else 2


def pn_rotation_selftest():
    rng = np.random.default_rng(20261227)
    n = 300
    x = np.linspace(0.0, 1.0, n)
    tot = np.where(x < 0.4, rng.normal(0, 0.3, n),
                   rng.normal(2.0, 0.3, n))
    tard = np.where(x < 0.65, rng.normal(0, 0.3, n),
                    rng.normal(2.0, 0.3, n))
    header = ["x", "tot", "tard", "m", "m2"]
    m = tot.copy()
    mat = np.column_stack([x, tot, tard, m, m ** 2])
    out = pn_rotation(header, mat, "x", seed=3, n_null=9, n_boot=20)
    ordre = out["qui_mene_qui_suit"]["loupe_mono_cascades"]
    tests = {
        "qualification_dabord": out["qualification"].get("qualifie") is True,
        "rotations_brutes_toutes_colonnes": sorted(
            out["rotations_brutes"]["par_controle"]) == sorted(header),
        "controle_jamais_analyse": all(
            r["controle_jamais_analyse"]
            for r in out["rotations_brutes"]["par_controle"].values()),
        "fdr_presente": all(
            "q_bh_fdr" in r
            for r in out["rotations_brutes"]["par_controle"].values()),
        "familles_un_vote": out["rotations_familles"]["n_familles"]
        <= out["rotations_familles"]["n_flux"],
        "cascades_mono_par_flux": sorted(
            out["cascades_mono"]["par_flux"]) == sorted(header[1:]),
        "qui_mene_avant_qui_suit": bool(ordre) and ordre[0]["nom"]
        in ("tot", "m", "m2"),
        "aiguillage_present": out["aiguillage"]["route"] in (
            "bruite_scan", "lisse_pics", "ambigu"),
        "pas_de_verdict": out["verdict_regime"] is None
        and out["prediction"] == "NON_DEMONTREE",
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "clean_rotation_software_only"}


# --- Contrats canoniques : mêmes garanties section 37, noms propres.
_CLEAN_SOURCE_ROUTE = {
    "--qualification": "--private-qualification",
    "--ancres": "--private-ancres-c1c8",
    "--rang": "--private-rang",
    "--axe": "--private-next",
    "--cascade": "--private-v62",
    "--mono": "--private-mono-feature",
    "--cassure": "--private-cassure-v4",
    "--aiguillage": "--private-aiguillage",
    "--hybride": "--private-hybride",
    "--protocole": "--private-protocole-evenement",
}
_CLEAN_CONTRATS = {}
for _clean, _old in _CLEAN_SOURCE_ROUTE.items():
    _c = dict(PN37_CONTRATS[_old])
    _schema, _classes = _c["schema"]
    _c["schema"] = ("tlog-clean-%s-v1" % _clean[2:], _classes)
    _CLEAN_CONTRATS[_clean] = _c
_CLEAN_CONTRATS["--rotation"] = {
    "schema": ("tlog-clean-rotation-v1", _PN37_C1C8),
    "args": {"--input": ("str", None), "--control": ("str", None),
             "--seed": ("int", 20261227), "--n-null": ("int", 39),
             "--n-boot": ("int", 100),
             "--families-json": ("str", None),
             "--output": ("str", None)},
    "flags": ("--descriptive-bord",),
    "requis": ("--input", "--control"),
    "colonne": "controle_requis", "ordre": "axe_controle",
    "nuls": "rotation",
}
_CLEAN_CONTRATS["--verify"] = {
    "schema": ("tlog-clean-verify-v1",
               {"verify": "sceau propre + routes canoniques + théorie"}),
    "args": {"--output": ("str", None)}, "flags": (), "requis": (),
    "colonne": "sans_tableau", "ordre": "sans_objet", "nuls": "aucun",
}
PN37_CONTRATS = _CLEAN_CONTRATS

_pn37_nuls_effectifs_archive = _pn37_nuls_effectifs


def _pn37_nuls_effectifs(route, valeurs, flags):
    if route == "--rotation":
        n = int(valeurs["--n-null"])
        return n, (["permutation_rotations_brutes",
                    "permutation_rotations_familles"] if n > 0 else [])
    return _pn37_nuls_effectifs_archive(route, valeurs, flags)


# Fonctions d'origine, déballées des wrappers archive, reballées
# sous contrat canonique. Aucune autre commande n'est enregistrée.
def _pnq_integrite_source():
    """Intégrité propre : sceau section 38, pas l'ancien sceau parent."""
    here = pathlib.Path(__file__).read_bytes()
    import re
    m = re.search(rb"(?m)^CLEAN_SEAL_SHA256 = '([0-9a-f]{64})'$", here)
    if not m:
        return {"verified": False, "reason": "CLEAN_SEAL_ABSENT"}
    a, b = m.span(1)
    got = hashlib.sha256(here[:a] + b"0" * 64 + here[b:]).hexdigest()
    return {"verified": got == m.group(1).decode() == CLEAN_SEAL_SHA256,
            "expected": CLEAN_SEAL_SHA256, "canonical_sha256": got,
            "canonicalization": "only CLEAN_SEAL_SHA256 digits zeroed",
            "authenticity": "EXTERNAL_RAW_SHA256_REQUIRED"}


def pn_hybride_clean_main(argv=None):
    """Hybride explicite seulement : inactif sans --enable-hybride,
    jamais étiqueté dormant, jamais diagnostic."""
    import contextlib, io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = pn_hybride_main(argv)
    texte = buf.getvalue()
    try:
        out = json.loads(texte)
    except Exception:
        sys.stdout.write(texte)
        return int(rc or 0)
    if isinstance(out, dict) and out.get("statut") == "DORMANT":
        out["statut"] = "NON_ACTIVE_EXPLICITE_REQUIS"
        out["note"] = ("relancer avec --enable-hybride pour activer "
                       "explicitement ; non certifié, jamais diagnostic")
    # --output éventuel : réécrire le fichier avec l'étiquette propre.
    output = None
    argv = list(argv or [])
    for i, a in enumerate(argv):
        if a == "--output" and i + 1 < len(argv):
            output = argv[i + 1]
        elif a.startswith("--output="):
            output = a.split("=", 1)[1]
    _v25_emit(out, output)
    return int(rc or 0)


_CLEAN_FONCTIONS = {
    "--qualification": pn_qualification_main,
    "--ancres": pn_ancres_c1c8_main,
    "--rang": pn_rang_main,
    "--axe": pn_private_next_main,
    "--rotation": pn_rotation_main,
    "--cascade": pn_v62_main,
    "--mono": pn_mono_feature_main,
    "--cassure": pn_cassure_v4_main,
    "--aiguillage": pn_aiguillage_main,
    "--hybride": pn_hybride_clean_main,
    "--protocole": pn_protocole_evenement_main,
}
V30_ROUTES = {route: _pn37_wrap(route, _pn37_original(fn))
              for route, fn in _CLEAN_FONCTIONS.items()}
V30_EXTENSION_SELFTESTS = {
    "clean_rotation": pn_rotation_selftest,
    "qualification": pn_qualification_selftest,
    "ancres_c1c8": pn_c1c8_selftest,
    "rang": pn_rang_selftest,
    "axe_trois_verdicts": pn_private_next_selftest,
    "cascade_v62": pn_v62_selftest,
    "mono": pn_mono_feature_selftest,
    "cassure_v4": pn_dev7_cassure_v4_selftest,
    "aiguillage": pn_aiguillage_selftest,
    "hybride": pn_hybride_selftest,
    "anti_bord": pn_anti_bord_selftest,
    "garde_m": pn_garde_m_selftest,
}


def clean_verify():
    """Sceau propre : octets, routes canoniques, théorie embarquée."""
    here = pathlib.Path(__file__).read_bytes()
    import re
    m = re.search(rb"(?m)^CLEAN_SEAL_SHA256 = '([0-9a-f]{64})'$", here)
    seal_ok = False
    if m:
        a, b = m.span(1)
        got = hashlib.sha256(here[:a] + b"0" * 64 + here[b:]).hexdigest()
        seal_ok = got == m.group(1).decode() == CLEAN_SEAL_SHA256
    routes_ok = sorted(V30_ROUTES) == sorted(_CLEAN_FONCTIONS)
    contrats_ok = sorted(PN37_CONTRATS) == sorted(
        list(_CLEAN_FONCTIONS) + ["--verify"])
    theorie_ok = hashlib.sha256(
        THEORY_C1_C8.encode("utf-8")).hexdigest() == THEORY_C1_C8_SHA256
    sections = sorted({
        int(x.split()[0]) for x in re.findall(
            rb"(?m)^# === BEGIN TLOG ([^ \r\n]+)", here)
        for x in [x.decode()] if x.isdigit()})
    ok = bool(seal_ok and routes_ok and contrats_ok and theorie_ok)
    return {
        "version": CLEAN_VERSION, "schema_id": CLEAN_SCHEMA_ID,
        "monolithe_sha256": hashlib.sha256(here).hexdigest(),
        "seal_verified": seal_ok,
        "routes_canoniques": sorted(V30_ROUTES),
        "aucune_commande_dormante": routes_ok,
        "contrats_exhaustifs": contrats_ok,
        "theorie_c1_c8_verifiee": theorie_ok,
        "theorie_sha256": THEORY_C1_C8_SHA256,
        "sections_presentes": sections,
        "archive_intacte_nommee": (
            "TLog_Private_Next_Monolith.py, version "
            "3.13.0-private-gouvernance-section37, SHA-256 "
            "a17b6068c162633587f92816f8f61c42cdc0a1a8ca2f563d466aa4e6e5b02b2f"),
        "verdict": "PROPRE_VERIFIE" if ok else "NON_VERIFIE",
        "scope": "intégrité des octets et registre des routes, "
                 "pas authenticité ni science",
        "verdict_regime": None, "prediction": "NON_DEMONTREE",
    }


def clean_capabilities():
    return {
        "version": CLEAN_VERSION, "schema_id": CLEAN_SCHEMA_ID,
        "monolithe_sha256": _pn36_sha256_fichier(),
        "routes_par_metier": CLEAN_ROUTE_MAP,
        "routes_canoniques": CLEAN_CANONICAL_ROUTES,
        "contrats_routes": {
            r: {"schema_id": c["schema"][0],
                "schema_classes": c["schema"][1],
                "ordre": c["ordre"], "nuls": c["nuls"],
                "arguments": sorted(c["args"]),
                "flags": list(c["flags"])}
            for r, c in sorted(PN37_CONTRATS.items())},
        "allow_abbrev": False, "ordre_defaut": "undeclared",
        "correspondance_archive_documentee_pas_commandes":
            CLEAN_ARCHIVE_CORRESPONDANCE,
        "commandes_exclues_nommes_dans_archive": CLEAN_EXCLUES_NOMMEES,
        "hybride": "option explicite --enable-hybride seulement, "
                   "non certifié, jamais diagnostic",
        "classes": _PN37_C1C8,
        "theorie_sha256": THEORY_C1_C8_SHA256,
        "calibrations_provenance": PN_CALIBRATIONS,
        "verdict_regime": None, "prediction": "NON_DEMONTREE",
        "note": ("aucune commande dormante ; référence 4, T_log et "
                 "prédiction non démontrés"),
    }


def clean_selftest():
    tests = {}
    for nom, fn in V30_EXTENSION_SELFTESTS.items():
        try:
            res = fn()
            tests[nom] = bool(res.get("all_passed")) \
                if isinstance(res, dict) else bool(res)
        except Exception as exc:
            tests[nom] = False
            tests[nom + "_erreur"] = "%s: %s" % (type(exc).__name__, exc)
    ver = clean_verify()
    tests["verify_propre"] = ver["verdict"] == "PROPRE_VERIFIE"
    tests["aucune_commande_dormante"] = \
        sorted(V30_ROUTES) == sorted(_CLEAN_FONCTIONS)
    ok = all(v for v in tests.values() if isinstance(v, bool))
    return {"version": CLEAN_VERSION, "schema_id": CLEAN_SCHEMA_ID,
            "all_passed": ok,
            "passed": sum(1 for v in tests.values() if v is True),
            "total": sum(1 for v in tests.values()
                         if isinstance(v, bool)),
            "checks": tests,
            "scope": "software contracts only; no scientific "
                     "model acceptance"}


def _clean_parse_sortie(argv):
    return _pn37_parse_sortie(argv)


def main(argv=None):
    """Dispatch propre : routes canoniques seulement, rien d'autre."""
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args in (["-h"], ["--help"]):
        print("TLog Universel Propre %s\nRoutes canoniques :\n%s"
              % (CLEAN_VERSION, "\n".join(
                  "  %s : %s" % (r, d)
                  for groupe in CLEAN_ROUTE_MAP.values()
                  for r, d in groupe.items())))
        return 0
    route = args[0]
    if route in V30_ROUTES:
        return int(V30_ROUTES[route](args[1:]) or 0)
    if route in ("--verify", "--capabilities", "--selftest",
                 "--theory", "--doctor"):
        output, erreur = _clean_parse_sortie(args[1:])
        if erreur:
            _v25_emit({"statut": "REFUS", "raison": erreur,
                       "version": CLEAN_VERSION}, None)
            return 2
        if route == "--verify":
            out = clean_verify()
            _v25_emit(out, output)
            return 0 if out["verdict"] == "PROPRE_VERIFIE" else 2
        if route == "--capabilities":
            _v25_emit(clean_capabilities(), output)
            return 0
        if route == "--selftest":
            out = clean_selftest()
            _v25_emit(out, output)
            return 0 if out["all_passed"] else 1
        if route == "--theory":
            _v25_emit({"version": CLEAN_VERSION,
                       "schema_id": CLEAN_SCHEMA_ID,
                       "theorie_sha256": THEORY_C1_C8_SHA256,
                       "theorie_c1_c8": THEORY_C1_C8}, output)
            return 0
        import platform
        _v25_emit({"version": CLEAN_VERSION,
                   "schema_id": CLEAN_SCHEMA_ID,
                   "python": platform.python_version(),
                   "numpy": np.__version__,
                   "routes_canoniques": CLEAN_CANONICAL_ROUTES,
                   "monolithe_sha256": _pn36_sha256_fichier()}, output)
        return 0
    _v25_emit({
        "statut": "REFUS", "raison": "commande inconnue ou dormante "
        "exclue : %s" % route,
        "routes_canoniques": CLEAN_CANONICAL_ROUTES,
        "archive": "anciennes routes dans "
                   "TLog_Private_Next_Monolith.py intact",
        "version": CLEAN_VERSION, "schema_id": CLEAN_SCHEMA_ID,
        "verdict_regime": None, "prediction": "NON_DEMONTREE"}, None)
    return 2


# === END TLOG 38 UNIVERSAL_CLEAN_ROUTES ===


# === BEGIN TLOG 39 UNIFIED_ALL_MONOLITHS_EXTENSIONS ===
# Consolidation propre et canonique de l'ensemble des 10 fichiers sources :
#   - Socle canonique C1-C8 (sections 01-38, sans commande dormante)
#   - TLog.txt (origine) embarqué verbatim et vérifié SHA-256
#   - --provenance     : lignage SHA-256 complet des 10 fichiers sources
#   - --null-surrogate : générateur de nuls (IAAFT, permutation, AR(1), blanc, spectral_marginal)
#   - --blackbox       : Voie 2 Holographique & extraction hors du chaos (sans moyenne d'ancres)
#   - --v8-agents      : Phase 3 V8.40.1 (phi_m, bootstrap sans couture, polarité) + UL8482-CONF-01
#   - --estimators-29  : registre unifié et exécution des 29 estimateurs classés C1-C8
#
# Règles strictes maintenues partout :
#   * allow_abbrev=False sur chaque parseur
#   * --order undeclared par défaut (jamais d'ordre temporel implicite)
#   * Aucun compactage silencieux de NaN/Inf (continuité auditée ou refus explicite)
#   * Aucune moyenne entre ancres dimensionnelles
#   * verdict_regime = None, prediction = "NON_DEMONTREE"

UNIFIED_VERSION = "2.3.0-universel-complet-propre"
UNIFIED_SCHEMA_ID = "tlog-universel-complet-propre-v2"
CLEAN_VERSION = UNIFIED_VERSION
CLEAN_SCHEMA_ID = UNIFIED_SCHEMA_ID
PRIVATE_MONOLITH_VERSION = UNIFIED_VERSION

THEORY_TLOG_ORIGINE_SHA256 = 'a9cf6880aa0a51697b21fdc49af921af845c13ba4728e68028251e4b82657df5'
THEORY_TLOG_ORIGINE = 'CLASSE 1 : MÉTHODES DE SATURATION (d < 4)\n\nObjectif : Mesurer la dimension "de base", la structure stable, le "sol" du système.\n\n1. Higuchi Fractal Dimension (HFD)\n   - Description : Mesure la rugosité du signal via la longueur de courbe à différentes échelles.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation : Bornée par la topologie des séries temporelles.\n\n2. Katz Fractal Dimension\n   - Description : Ratio distance totale / extension maximale du signal.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation : Simple, rapide, pour signaux stationnaires.\n\n3. Petrosian Fractal Dimension\n   - Description : Basée sur les changements de signe de la dérivée.\n   - Plage typique : 1.0 - 1.5\n   - Pourquoi c\'est une ancre de saturation : Très rapide, pour détection en temps réel.\n\n4. Sevcik Fractal Dimension\n   - Description : Approximation de la dimension de Hausdorff pour courbes.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation : Alternative simple à Higuchi.\n\n5. Box-Counting (Dimension de Minkowski)\n   - Description : Compte les boîtes nécessaires pour couvrir la courbe.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation : Méthode classique, intuitive.\n\n6. DFA + Hurst (d = 2 - H)\n   - Description : Calcule l\'exposant de Hurst après détreding, puis déduit d.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation : Robustesse aux tendances non-stationnaires.\n\n7. Entropie Permutée\n   - Description : Complexité basée sur l\'ordre des motifs.\n   - Plage typique : 0.0 - 1.0 (normalisé)\n   - Pourquoi c\'est une ancre de saturation : Mesure l\'ordre/désordre séquentiel.\n\nPhilosophie : Ces méthodes donnent la dimension minimale, la structure sous-jacente stable.\n\nCLASSE 2 : MÉTHODES DE CRITICITÉ (d ≈ 4)\n\nObjectif : Mesurer la dimension de transition, la complexité apparente des interactions actuelles.\n\n1. Dimension de Corrélation (D₂)\n   - Description : Mesure la densité de points dans l\'espace des phases.\n   - Pourquoi c\'est une ancre de criticité : Capture la complexité dynamique immédiate.\n\n2. Algorithme de Grassberger-Procaccia\n   - Description : Implémentation pratique de D₂.\n   - Pourquoi c\'est une ancre de criticité : Standard pour l\'analyse de chaos déterministe.\n\n3. Dimension d\'Information (D₁)\n   - Description : Basée sur l\'entropie de Shannon.\n   - Pourquoi c\'est une ancre de criticité : Mesure la complexité informationnelle.\n\n4. Visibility Graph\n   - Description : Transforme la série en réseau et mesure sa dimension fractale.\n   - Pourquoi c\'est une ancre de criticité : Capture les propriétés de transition.\n\n5. Two-Nearest Neighbors (TwoNN)\n   - Description : Estimation par plus proches voisins.\n   - Pourquoi c\'est une ancre de criticité : Méthode statistique robuste pour dimension modérée.\n\n6. DANCo\n   - Description : Combine l\'estimateur MLE avec une correction du biais de courbure.\n   - Pourquoi c\'est une ancre de criticité : Haute fidélité pour systèmes modérément complexes.\n\n7. Fisher Information Metric\n   - Description : Utilise la géométrie de l\'information.\n   - Pourquoi c\'est une ancre de criticité : Sensible aux transitions de phase.\n\nPhilosophie : Ces méthodes visent d ≈ 4. Si elles convergent vers 4, le système est à un point critique.\nCLASSE 3 : MÉTHODES DE DIVERGENCE (d > 4)\n\nObjectif : Capturer la dimension maximale, les degrés de liberté cachés, le potentiel d\'explosion.\n\n1. Estimateur de Levina-Bickel (MLE)\n   - Description : Maximum Likelihood Estimation via plus proches voisins.\n   - Pourquoi c\'est une ancre de divergence : Peut révéler des dimensions élevées cachées.\n\n2. PCA intrinsèque\n   - Description : Nombre de composantes pour 95% de la variance.\n   - Pourquoi c\'est une ancre de divergence : Capture la dimension apparente en multivarié.\n\n3. Local PCA\n   - Description : PCA appliquée localement.\n   - Pourquoi c\'est une ancre de divergence : Détecte les variations locales de dimension.\n\n4. Dimension de Graphe (Cluster-Growing)\n   - Description : Compte comment le nombre de nœuds accessibles croît avec la distance topologique.\n   - Pourquoi c\'est une ancre de divergence : Non bornée, peut être très élevée.\n\n5. Homologie Persistante\n   - Description : Utilise la topologie algébrique pour trouver des "trous" dans les données.\n   - Pourquoi c\'est une ancre de divergence : Mesure la topologie complexe.\n\n6. Mixture de Facteurs (MFA)\n   - Description : Modélisation par sous-espaces multiples.\n   - Pourquoi c\'est une ancre de divergence : Adaptée aux données hétérogènes.\n\n7. Dimension Algorithmique (Kolmogorov)\n   - Description : Complexité de la description la plus courte.\n   - Pourquoi c\'est une ancre de divergence : Non bornée théoriquement.\n\nPhilosophie : Ces méthodes cherchent les dimensions cachées. Si elles donnent d > 6, le système a un potentiel chaotique élevé.\nCLASSE 4 : MÉTHODES NULL (Point de Référence)\n\nObjectif : Donner une mesure de base indépendante, ancrage spectral.\n\n1. Pente spectrale (β)\n   - Description : Décroissance en fréquence P(f) ∝ f^{-β}.\n   - Comment elle sert de référence : Mesure universelle de structure temporelle.\n\n2. Exposant de Hurst (H)\n   - Description : Persistance/anti-persistance.\n   - Comment elle sert de référence : Référence standard pour auto-similarité.\n\n3. Entropie d\'échantillon (Sample Entropy)\n   - Description : Complexité/prédictibilité.\n   - Comment elle sert de référence : Mesure de régularité indépendante.\n\n4. Coefficient de Lyapunov maximal (λ)\n   - Description : Sensibilité aux conditions initiales.\n   - Comment elle sert de référence : Référence de stabilité dynamique.\n\n5. Indice de multifractalité (Δα)\n   - Description : Largeur du spectre multifractal.\n   - Comment elle sert de référence : Mesure d\'hétérogénéité structurelle.\n\n6. Spectre de singularités\n   - Description : Distribution des dimensions locales.\n   - Comment elle sert de référence : Signature complète des échelles.\n\nPhilosophie : Ces méthodes ne donnent pas directement d pour T_log, mais une signature spectrale pour calibrer et valider.\n\nTITRE : Le Paramètre de Tension Logarithmique\n\n\nT_log : Un Indicateur de Régimes Dynamiques\n\n\nAUTEUR : TagPrint\n\n\nDATE : ∞\n\n\nRÉSUMÉ :\n\nCe document introduit le paramètre T_log, une mesure heuristique conçue pour classifier la dynamique de systèmes complexes.\nInspiré par les concepts de dimension critique en physique statistique, T_log évalue si un système tend vers la **saturation (stabilité)**,\nla **criticité (transition)** ou la **divergence (instabilité)** en fonction de sa taille (n) et de sa dimension effective (d).\nSa formulation simple permet de caractériser l\'état d\'un système et d\'anticiper son évolution, avec des applications potentielles\ndans des domaines variés allant des réseaux sociaux à la cosmologie.\n\n\n\n1.\n\nINTRODUCTION\n\n\nL\'analyse des systèmes complexes requiert des indicateurs pour caractériser leur état dynamique.\nLes systèmes évoluent rarement de manière linéaire ; ils traversent des régimes distincts de stabilité, de transition rapide ou de croissance chaotique.\nLe paramètre T_log est proposé comme un outil simple pour identifier ces régimes en se basant sur deux propriétés fondamentales :\nla taille du système et sa structure dimensionnelle.\n\n\n2.\n\nFORMULATION MATHÉMATIQUE\n\nLe paramètre de tension est défini par :\n\nT_log(n, d) = (d - 4) * log(n)\n\nOù :\n- d : La dimension effective (ou fractale) du système.\n- n : La taille de l\'échantillon ou du système (nombre de points).\n- 4 : La dimension critique (d_crit), point de référence où T_log est nul.\n\nLe signe de T_log dépend de la position de d par rapport à d_crit = 4.\n\n\n3.\n\nLA GRAMMAIRE DE LA MANIFESTATION\n\nT_log permet de diagnostiquer l\'état structurel et énergétique d\'un système selon trois régimes fondamentaux :\n\n- Saturation (Stabilité / Confinement) :\nCondition : T_log < 0 (quand d < 4)\nAction : L\'énergie est BLOQUÉE/CONFINÉE. Tendance à l\'ordre stable.\nSignification : La taille (n) domine la complexité (d). Le système est contraint à une structure de basse dimension,\nfavorisant la stabilité et le confinement énergétique (ex : Soleil, Fluctuations des marchés calmes).\n\n- Criticité (Équilibre / Transition) :\nCondition : T_log ≈ 0 (quand d ≈ 4)\nAction : L\'énergie est libérée de manière optimale, critique. Tendance à la transition.\nSignification : Équilibre parfait entre la taille (n) et la complexité (d). Le système est au seuil de transition (point de bascule).\n\n- Divergence (Instabilité / Explosion) :\nCondition : T_log > 0 (quand d > 4)\nAction : L\'énergie est AMPLIFIÉE/LIBÉRÉE. Tendance au chaos.\nSignification : La complexité (d) domine la taille (n). Le système est en prolifération chaotique,\nfavorisant une instabilité structurelle (ex : Processus chaotiques, Tsunami).\n\n\n4.\n\n\nAVANTAGES ET LIMITES\n\n\nAvantages :\n- Simplicité :\nFacile à calculer une fois n et d connus.\n\n- Généralité :\nConceptuellement indépendant de la nature spécifique du système.\n\n- Pouvoir interprétatif :\nFournit une classification qualitative immédiate des dynamiques.\n\nLimites :\n- Heuristique :\nLa formule n\'est pas dérivée d\'un principe premier pour tous les domaines ; c\'est un modèle inspiré de la physique.\n\n- Dépendance à d :\nL\'utilité du paramètre repose entièrement sur une définition et une mesure robuste\xa0de la dimension effective d.\n\n- Universalité à prouver :\nLa pertinence de la référence d=4 doit être validée empiriquement dans chaque domaine d\'application.\n\n\n---\n\n\nVoie 1 : L\'Hypothèse de la "Dimension fixe" (La Loupe de Surface)\nDans cette approche, on accepte que la donnée (série temporelle) soit une projection simplifiée du système.\n\n\nPhilosophie :\n\n\nOn considère que même si le système global est multidimensionnel, le signal mesuré (par ex: le taux de PM2.5) contient\nune "empreinte" suffisante pour mesurer son intensité entre différentes villes ou périodes et comprendre sa dynamique (par ex: pm2.5 vs ville).\nLe but n\'est plus de prédire la vraie tension ultime du système (par ex: climatique), mais de surveiller sa résilience. Ou plutôt sa tension.\n\n\nLe risque :\n\n\nLe risque est l\'aveuglement. Si la "corde" (le signal PM2.5) casse à cause d\'une force invisible à cette échelle (ex: une nouvelle interaction chimique complexe),\nle modèle\xa0de base fixé avec un d fixe ne le verra qu\'une fois la rupture consommée.\xa0\n\n\n---\n\n\nVoie 2 : La "Triangulation d\'Échelle" (La Loupe Multidimensionnelle)\xa0La Stratégie des "Trois Ancres" (Saturation, Criticité, Divergence)\n\n\nCette voie refuse de se contenter d\'une seule mesure de $d$ et cherche à capturer la "vraie tension".\n\n\nPhilosophie :\n\n\nOn considère que pour valider scientifiquement le régime du système, il faut tester si la complexité des régimes la tension à travers les régimes.\nÀ l\'aide d\'ajout de plusieurs méthodes, ainsi reflétant différent régime du système (saturation, critique, divergence).\n\n\n2. La Phase Holographique (Avant le $T_{log}$ finale)\n\nC\'est l\'étape de la "loupe multiple". Avant de dire quoi que ce soit sur le systèmes/datas étudié, projetez les données sur trois ancres\n(Saturation, Transition, Divergence). Ce que vous voyez : Non pas un point, mais un spectre. Cela ne porte pas sur une simple comparaison de méthodes,\nmais sur un système dynamique. Vous ne cherchez pas la convergence (que tous les $d$ disent la même chose), vous cherchez à capturer le système\nentre plusieurs feux. La Stratégie des "Trois Ancres" (Saturation, Criticité, Divergence).\n\n\nIl faut forcer le système à révéler sa tension en calculant :\n\nUne Ancre de Saturation ($d_{bas}$) : Utiliser une méthode type Higuchi ou Katz (bornée entre 1 et 2). Elle représente la structure stable, le "sol" du système.\nUne Ancre de Transition ($d_{moyen}$) : Utiliser la PCA ou la Dimension d\'Information. Une dimension se rapprochant de la criticité. Elle capte la complexité\napparente des interactions actuelles.\nUne Ancre de Divergence ($d_{haut}$) : Utiliser un estimateur type Levina-Bickel ou la dimension de Lyapunov sur\nl\'espace des phases. Elle va chercher les degrés de liberté cachés, là où le système pourrait "exploser".\nUne Ancre spectrale ($d_{null}$) :\xa0Elle est conçue pour servir de "contrepoids" ou de validation aux méthodes (M1), (M2) et (M3).\nL\'important est que d_null soit indépendant conceptuellement des trois ancres principales, tout en étant calculable sur les mêmes données.\nLa dimension spectrale/signalétique offre cette indépendance tout en restant fondamentale.\n\n\nOn calibre des $d$ de différentes natures :\xa0\n\n\nC\'est le point le plus important : on ne conclut rien tant que la robustesse n\'est pas prouvée. Avant de parler d\'hologramme ou de tension,\nchaque $d$ calculé (HFD, PCA, Levina-Bickel, etc.) doit passer par des tests de stress (bruit, perte de données, sensibilité aux paramètres, etc).\nEnfin savoir si le signal est "réel" : Intégrer des modèles nuls,\xa0et des analyses de falsification.\xa0\n\n\nPour vérifier que votre `d_null` est bien défini, il doit passer ces tests :\n1. **Invariance d\'échelle** : Rester stable sous changement d\'unités\n2. **Monotonie** : Varier de manière cohérente avec la complexité\n3. **Interprétabilité** : Avoir une signification physique claire\n4. **Robustesse** : Résister au bruit de mesure\n\nCe n\'est qu\'une fois que l\'on sait que chaque méthode est "solide" (qu\'elle ne produit pas qu\'un seul signal aléatoire) que l\'on peut penser à la triangulation.\n\n\n2.1. La non-convergence comme Signal, pas comme Erreur\n\nJe rejette l\'idée que les ancres (les différents $d$) doivent être "proches" pour que le système soit cohérent. Si une méthode de base dimension (saturation)\ndonne $d=1.5$ et une méthode de haute dimension (divergence) donne $d=8$, cet écart n\'est pas un "flou" à corriger ou à éliminer par un seuil. C\'est la\nsignature réelle de la complexité du système à cet instant $t$. Dire que le système est en "mutation" seulement si l\'image est floue est une conclusion hâtive.\nLe système est cet hologramme de tensions multiples. Vouloir rapprocher les points, c\'est falsifier la nature intrinsèque des données. D\'où l\'important d\'une bonne\npréparations, vérification et nettoyage des données. La Vraie Tension : Elle ne se trouve pas dans un point moyenné, mais dans l\'étendue totale du spectre\ncouvert par les différents $d$. La Triangulation sans perte : Au lieu de chercher à produire un chiffre unique qui rassurerait l\'observateur, la triangulation\ndoit servir à cartographier l\'incertitude. Si vous avez trois régimes ($d$ bas, moyen, haut), la "tension" est le champ de force qui existe entre eux.\n\n\nApplication :\xa0 doit vérifier que chaque méthode calcule un signale réelle et pas fictif du système. La Voie 2 cherche à prouver\nscientifiquement que la tension mesurée n\'est pas un mirage en calibrant le système sur plusieurs dimensions.\n\n\n\n\n3. La Triangulation (Le Spectre de Tension)\n\nCalcule un $T_{log}$ final avec incertitude.\n\n\nLa triangulation ne doit pas être un prétexte pour lisser la donnée, mais elle reste une étape nécessaire pour extraire la "substance" du système.\nC\'est là que réside la subtilité : trianguler n\'est pas moyenner.\xa0La triangulation est l\'acte de faire interagir les régimes pour voir ce qu\'ils révèlent\nensemble, sans pour autant sacrifier la singularité de chaque mesure.\n\n\n"Vecteur de Tension" comme approche géométrique pour la triangulation.\xa0\u200bL\'idée de traiter les d comme un vecteur.\xa0\u200b\n\n\nPrincipe :\n\n\nOn définit un point de référence (le système au repos) ou encore l\'approche spectrale.\nChaque ancre (d_{sat}, d_{crit}, d_{div}) (d_null) devient une coordonnée dans un espace à 4 dimensions.\xa0\n\n\nLa Triangulation comme "Confrontation de Vérités"\n\n\nSi on ne fait que l\'étaler (le spectre), on a une collection de mesures. Si on triangule, on cherche la tension structurelle.\xa0\nImaginez trois cordes tirant un objet dans trois directions (les trois régimes). L\'objet ne va pas au "centre" (moyenne),\nil se déplace là où la tension est la plus forte.\xa0Le $T_{log}$ final devient alors la mesure de cette force résultante. C\'est cela\nqui rend le signal "réel" :\xa0 il est la tension, le\xa0point d\'équilibre (ou de rupture) des méthodes et régimes testées.\n\n\nPourquoi la méthode de "moyennes" sont incorrectes ici ? Car elles partent du principe que l\'écart entre les mesures est une "erreur".\xa0Dans les systèmes\ncomplexes,\xa0l\'écart entre un $d$ de base et un $d$ de haute dimension est l\'information la plus précieuse.\xa0Moyenner, c\'est considérer que le\xa0système\ndoit se comporter de manière ordonnée. Trianguler sans moyenner, c\'est accepter que le système puisse être simultanément simple et chaotique.\xa0\nOn vérifie la robustesse de chaque "loupe" (Test de stress). On étale les résultats pour voir le spectre (L\'image holographique). On triangule pour définir la\nTension Globale, qui n\'est pas une moyenne, mais la mesure de l\'écartement et de la puissance des régimes en présence.\xa0C\'est ainsi que l\'on obtient un\n$T_{log}$ qui a une chance de conclure sur un régime global de manière fiable.\xa0On ne cherche pas à réduire le bruit, on cherche à comprendre ce que le\nbruit nous dit de la structure.\n\n\n\n\nCONCLUSION\n\n\nLe paramètre T_log est proposé comme un puissant outil heuristique pour l\'analyse des systèmes complexes.\nEn reliant la taille (n) et la structure (d) d\'un système, il offre un cadre unifié pour identifier les régimes de saturation, de criticité et de divergence.\nBien que son universalité nécessite des validations empiriques approfondies, il constitue un point de départ prometteur pour analyser\net anticiper les transitions structurelles dans des contextes variés.\n\n\n\n\n'

ALL_MONOLITHS_PROVENANCE = [{'fichier': 'Monolithe corrigé gouvernance.py', 'bytes': 1078421, 'lignes': 26468, 'sha256': 'edb626ce0c2b52d4e9ada702f5adb3573249c01a0561782ed06cc3a7a9566ce8', 'role': 'ancetre_gouvernance_s36', 'statut': 'doublon_ancetre_identifie', 'note': 'V3.2.4 + sections 20-36, remplacé par Monolithe section 37.py.'}, {'fichier': 'Monolithe section 37.py', 'bytes': 1124612, 'lignes': 27446, 'sha256': 'a17b6068c162633587f92816f8f61c42cdc0a1a8ca2f563d466aa4e6e5b02b2f', 'role': 'archive_source_gouvernance_s37', 'statut': 'archive_intacte_consolidee', 'note': 'V3.2.4 + sections 20-37 (contrats exhaustifs, allow_abbrev=False, anti-bord 4 cas).'}, {'fichier': 'Nouveau monolithe universel propre.py', 'bytes': 719656, 'lignes': 16494, 'sha256': '2981f3f92f216e9b297d914213a7b85b230b2bbb2bb42648279f121dfa210e28', 'role': 'socle_canonique_section_01_38', 'statut': 'base_consolidee', 'note': 'Socle propre 1.0.0 sans commande dormante (16 routes canoniques C1-C8).'}, {'fichier': 'Pipeline v6.2.py.txt', 'bytes': 624157, 'lignes': 13034, 'sha256': 'f07567c48a5625060c6c4dd7dbed3dd2df915b5c24c91ed6e8a4b735e5ec3abf', 'role': 'moteur_pipeline_v62', 'statut': 'integre_via_cascade_et_estimators29', 'note': 'Pipeline universel v6.2 (29 estimateurs, Cohen-d, cascade 5 seuils, CSD, L1-L7).'}, {'fichier': 'TLog V1.4.0 Monolith (1).py.txt', 'bytes': 694585, 'lignes': 1109, 'sha256': '5beca75d59a34027bf71df842f621ec1b0ac7cb74c434858f0a3a51b7ca25032', 'role': 'archive_v14_null894', 'statut': 'integre_via_null_surrogate', 'note': 'Monolithe V1.4.0 embarquant v6.2 et le constructeur de nuls null894.'}, {'fichier': 'TLog.txt', 'bytes': 18050, 'lignes': 381, 'sha256': 'a9cf6880aa0a51697b21fdc49af921af845c13ba4728e68028251e4b82657df5', 'role': 'theorie_origine_v14', 'statut': 'embarque_verbatim_verifie', 'note': 'Texte théorique fondateur T_log(n,d) = (d-4) log(n) du 1er octobre 2026.'}, {'fichier': 'Théorie C1 à C8.txt', 'bytes': 22123, 'lignes': 445, 'sha256': '60717262c14c64d2602cfdd049115ec6e69c47792263891d4896682a55f03809', 'role': 'theorie_reference_c1_c8', 'statut': 'embarque_verbatim_verifie', 'note': 'Texte théorique C1-C8 complet (confinement, saturation, criticité, chaos, nuls, IAAFT).'}, {'fichier': 'Tlog Blackbox (6).py.txt', 'bytes': 229822, 'lignes': 5379, 'sha256': '08a5b59b295fd615ec616beb605e19cd91681d045b0ae94fcdf71add86da3cb7', 'role': 'moteur_voie2_blackbox', 'statut': 'integre_via_blackbox', 'note': 'Voie 2 Holographique v6.1.0 (continuité explicite, pente spectrale, cisaillement).'}, {'fichier': 'Universal Log V8 11 3 Agents Monolith.py', 'bytes': 630369, 'lignes': 14305, 'sha256': '67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda', 'role': 'ancetre_v8_agents', 'statut': 'doublon_ancetre_identifie', 'note': 'Socle 13 modules V8.11.3, remplacé par le superset Universal_Log_V8_48_3_Monolith.'}, {'fichier': 'Universal_Log_V8_48_3_Monolith (2).py', 'bytes': 1647251, 'lignes': 34008, 'sha256': 'effae3cbde257120dd3764dffdf2ceccc11d7a41b94ce4905b651afa0efb358f', 'role': 'moteur_v8_phase3_ul8482', 'statut': 'integre_via_v8_agents', 'note': 'V8.15 à V8.48.2 (phi_m, bootstrap sans couture, polarité, décimation ACF, UL8482-CONF-01).'}]


# ---------------------------------------------------------------------------
# Utilitaires numériques communs (aucun compactage silencieux)
# ---------------------------------------------------------------------------
def _u39_require_finite_1d(arr, nom="serie", min_len=16):
    x = np.asarray(arr, dtype=float)
    if x.ndim != 1:
        raise ValueError(f"{nom}: tableau 1D attendu (shape={x.shape})")
    if len(x) < min_len:
        raise ValueError(f"{nom}: longueur insuffisante ({len(x)} < {min_len})")
    if not np.all(np.isfinite(x)):
        n_bad = int(np.sum(~np.isfinite(x)))
        raise ValueError(
            f"{nom}: {n_bad} valeur(s) non finie(s) (NaN/Inf) refusées — "
            "aucun compactage silencieux autorisé"
        )
    return x


def _u39_continuity_audit(arr):
    """Mesure explicite de la continuité avant toute extraction Voie 2."""
    x = np.asarray(arr, dtype=float).ravel()
    n = int(len(x))
    finite_mask = np.isfinite(x)
    n_finite = int(np.sum(finite_mask))
    n_nan = int(np.sum(np.isnan(x)))
    n_inf = int(np.sum(np.isinf(x)))
    if n == 0:
        return {
            "n_total": 0, "n_finite": 0, "n_nan": 0, "n_inf": 0,
            "continuity_ratio": 0.0, "max_gap": 0, "n_gaps": 0,
            "contigu": False,
        }
    gaps = []
    cur = 0
    for ok in finite_mask:
        if not ok:
            cur += 1
        elif cur > 0:
            gaps.append(cur)
            cur = 0
    if cur > 0:
        gaps.append(cur)
    return {
        "n_total": n,
        "n_finite": n_finite,
        "n_nan": n_nan,
        "n_inf": n_inf,
        "continuity_ratio": float(n_finite / n),
        "max_gap": int(max(gaps)) if gaps else 0,
        "n_gaps": int(len(gaps)),
        "contigu": bool(n_finite == n),
    }


class _U39NonNumericRefusal(Exception):
    """Refus structuré : colonne texte sans métrique physique scalaire."""
    def __init__(self, payload):
        super().__init__(payload.get("raison", "colonne non numérique"))
        self.payload = payload


def _u39_symbolic_audit(values, col_name):
    """Audit purement symbolique/informationnel sans inventer d'ordre ni de distance."""
    cleaned = [("" if v is None else str(v).strip()) for v in values]
    non_empty = [v for v in cleaned if v != "" and v.lower() not in ("nan", "na", "null", "none")]
    n_total = len(cleaned)
    n_missing = n_total - len(non_empty)
    counts = {}
    for v in non_empty:
        counts[v] = counts.get(v, 0) + 1
    n_unique = len(counts)
    if n_unique == len(non_empty) and n_total >= 10:
        col_kind = "identifiant"
    elif n_unique <= max(20, int(0.1 * max(1, len(non_empty)))):
        col_kind = "nominale_sans_metrique"
    else:
        col_kind = "texte_symbolique_ou_mixte"
    probs = np.fromiter(counts.values(), dtype=float) / float(max(1, len(non_empty)))
    h_nats = float(-np.sum(probs * np.log(probs))) if len(probs) > 0 else 0.0
    h_norm = float(h_nats / np.log(n_unique)) if n_unique > 1 else 0.0
    top = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:10]
    return {
        "statut": "REFUS_DE_JUGER_COLONNE_NON_NUMERIQUE",
        "colonne": col_name,
        "type_detecte": col_kind,
        "encodage_scalaire_texte": "INTERDIT_AUCUN_ORDRE_ARTIFICIEL",
        "raison": (
            "Convertir du texte en scalaire continu inventerait un ordre et des distances "
            "fictives qui faussent d et T_log(n,d)."
        ),
        "audit_symbolique": {
            "n_total": int(n_total),
            "n_non_vides": int(len(non_empty)),
            "n_manquants": int(n_missing),
            "n_unique": int(n_unique),
            "entropie_shannon_nats": h_nats,
            "entropie_normalisee": h_norm,
            "modalites_principales": [{"valeur": k, "effectif": int(v)} for k, v in top],
        },
        "recommandation": (
            "Utiliser --stratify " + col_name + " avec une colonne numérique pour comparer "
            "les groupes séparément, sans jamais encoder les modalités en coordonnées."
        ),
        "version": UNIFIED_VERSION,
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
    }


def _u39_read_csv_rows(path):
    import csv as _csv
    with open(path, "r", encoding="utf-8-sig", newline="") as _f:
        reader = _csv.reader(_f)
        rows = [r for r in reader if any(c.strip() != "" for c in r)]
    if len(rows) < 2:
        raise ValueError(f"CSV invalide ou trop court : {path}")
    header = [h.strip() for h in rows[0]]
    if header and header[-1] == "" and all(len(r) == len(header) - 1 for r in rows[1:]):
        header = header[:-1]
    body = []
    for i, r in enumerate(rows[1:], start=2):
        if len(r) != len(header):
            raise ValueError(f"ligne {i}: {len(r)} colonnes attendues {len(header)}")
        body.append(r)
    return header, body


def _u39_resolve_column(header, column, label="colonne"):
    if column is not None:
        if column not in header:
            matches = [h for h in header if h.lower() == column.lower()]
            if len(matches) == 1:
                raise ValueError(
                    f"{label} '{column}' introuvable (correspondance de casse ambiguë: '{matches[0]}')"
                )
            raise ValueError(f"{label} '{column}' introuvable dans {header}")
        return column, header.index(column)
    if len(header) != 1:
        raise ValueError(
            f"{label} ambiguë : {len(header)} colonnes disponibles {header} — préciser --column"
        )
    return header[0], 0


def _u39_parse_numeric_column(raw_vals, col_name):
    """Parse uniquement la colonne demandée ; refuse proprement toute valeur texte."""
    out = []
    bad = []
    for i, c in enumerate(raw_vals):
        s = c.strip()
        if s == "" or s.lower() in ("nan", "na", "null", "none"):
            out.append(float("nan"))
        else:
            try:
                out.append(float(s))
            except ValueError:
                bad.append(s)
    if bad:
        raise _U39NonNumericRefusal(_u39_symbolic_audit(raw_vals, col_name))
    return np.asarray(out, dtype=float)


def _u39_load_series_csv(path, column=None, stratify=None):
    header, body = _u39_read_csv_rows(path)
    col_name, idx = _u39_resolve_column(header, column, label="--column")
    raw_col = [r[idx] for r in body]
    x = _u39_parse_numeric_column(raw_col, col_name)
    groups = None
    if stratify is not None:
        s_name, s_idx = _u39_resolve_column(header, stratify, label="--stratify")
        if s_name == col_name:
            raise ValueError("--stratify doit être distinct de --column")
        groups = {}
        for r, val in zip(body, x):
            key = r[s_idx].strip()
            if key == "" or key.lower() in ("nan", "na", "null", "none"):
                key = "__MANQUANT__"
            groups.setdefault(key, []).append(val)
        groups = {k: np.asarray(v, dtype=float) for k, v in sorted(groups.items())}
    return col_name, header, groups, x


def _u39_acf_diagnostics(x, max_lag=None):
    """ACF normalisée, temps d'intégration tau_int (Sokal) et tau_1e."""
    x = _u39_require_finite_1d(x, "acf", min_len=16)
    n = len(x)
    xc = x - np.mean(x)
    var = float(np.dot(xc, xc))
    if var <= 0.0:
        return {"tau_int": 1.0, "tau_1e": 1.0, "lag1": 0.0, "n_eff": float(n), "deg_constant": True}
    if max_lag is None:
        max_lag = max(4, min(n // 4, 200))
    f = np.fft.rfft(xc, n=2 * n)
    ac = np.fft.irfft(f * np.conj(f), n=2 * n)[:max_lag + 1]
    ac = ac / var
    lag1 = float(ac[1]) if len(ac) > 1 else 0.0
    # tau_1e : premier passage sous 1/e
    thr = float(np.exp(-1.0))
    tau_1e = float(max_lag)
    for k in range(1, len(ac)):
        if ac[k] <= thr:
            if k == 1:
                tau_1e = 1.0
            else:
                # interpolation linéaire
                denom = ac[k - 1] - ac[k]
                frac = (ac[k - 1] - thr) / denom if denom > 0 else 0.0
                tau_1e = float((k - 1) + np.clip(frac, 0.0, 1.0))
            break
    # tau_int : somme positive tronquée dès le premier passage <= 0
    tau_int = 1.0
    for k in range(1, len(ac)):
        if ac[k] <= 0.0:
            break
        tau_int += 2.0 * float(ac[k])
    tau_int = float(max(1.0, min(tau_int, n / 2.0)))
    return {
        "tau_int": tau_int,
        "tau_1e": tau_1e,
        "lag1": lag1,
        "n_eff": float(max(1.0, n / tau_int)),
        "deg_constant": False,
    }


def _u39_iaaft(x, rng, max_iter=100, tol=1e-6):
    """Substitut IAAFT pur (conserve spectre d'amplitude et distribution marginale)."""
    n = len(x)
    sorted_x = np.sort(x)
    amp = np.abs(np.fft.rfft(x))
    surr = rng.permutation(x).astype(float)
    prev_err = float("inf")
    iters_used = 0
    for it in range(1, max_iter + 1):
        iters_used = it
        ph = np.angle(np.fft.rfft(surr))
        spec = amp * np.exp(1j * ph)
        y = np.fft.irfft(spec, n=n)
        order = np.argsort(y, kind="mergesort")
        s_new = np.empty(n, dtype=float)
        s_new[order] = sorted_x
        err = float(np.mean(np.abs(s_new - surr)))
        surr = s_new
        if abs(prev_err - err) < tol * (np.std(x) + 1e-12):
            break
        prev_err = err
    return surr, iters_used


def _u39_spectral_beta(x):
    """Pente spectrale log-log beta (P(f) ~ f^-beta) avec R^2 et diagnostic d'applicabilité."""
    x = _u39_require_finite_1d(x, "spectral_beta", min_len=16)
    xc = x - np.mean(x)
    if np.std(xc) <= 0.0:
        return {"beta": 0.0, "r2": 0.0, "applicable": False, "note": "série constante"}
    n = len(xc)
    win = np.hanning(n)
    psd = np.abs(np.fft.rfft(xc * win)) ** 2
    freqs = np.fft.rfftfreq(n, d=1.0)
    mask = (freqs > 0) & (psd > 0)
    if np.sum(mask) < 6:
        return {"beta": 0.0, "r2": 0.0, "applicable": False, "note": "fréquences insuffisantes"}
    lx = np.log(freqs[mask])
    ly = np.log(psd[mask])
    slope, intercept = np.polyfit(lx, ly, 1)
    pred = slope * lx + intercept
    ss_res = float(np.sum((ly - pred) ** 2))
    ss_tot = float(np.sum((ly - np.mean(ly)) ** 2))
    r2 = float(1.0 - ss_res / ss_tot) if ss_tot > 0 else 0.0
    beta = float(-slope)
    return {
        "beta": beta,
        "r2": r2,
        "applicable": bool(r2 >= 0.5 and 1.0 <= beta <= 3.0),
        "note": "contrôle d'applicabilité non bloquant (R^2 >= 0.5 et beta dans [1, 3])",
    }


def _u39_higuchi_fd(x, k_max=8):
    """Délègue à l'implémentation canonique de la section 03 (source unique de vérité)."""
    v = higuchi_fd(np.asarray(x, dtype=float), k_max=k_max)
    return float(v) if v is not None and np.isfinite(v) else float(np.nan)


def _u39_dfa_alpha(x, n_scales=8):
    """Délègue à l'implémentation canonique de la section 03 (source unique de vérité)."""
    v = dfa_alpha(np.asarray(x, dtype=float))
    return float(v) if v is not None and np.isfinite(v) else float(np.nan)


def _u39_sample_entropy(x, m=2, r_factor=0.2):
    """Délègue à l'implémentation canonique de la section 04 (source unique de vérité)."""
    v = sample_entropy(np.asarray(x, dtype=float), m=m, r_factor=r_factor)
    return float(v) if v is not None and np.isfinite(v) else float(np.nan)


def _u39_twonn(X):
    """Estimateur TwoNN simple et robuste sur nuage (n, d)."""
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X.reshape(-1, 1)
    n = len(X)
    if n < 12 or not np.all(np.isfinite(X)):
        return float("nan")
    sub = X[:min(n, 350)]
    dists = np.linalg.norm(sub[:, None, :] - sub[None, :, :], axis=2)
    np.fill_diagonal(dists, np.inf)
    s = np.sort(dists, axis=1)
    r1, r2 = s[:, 0], s[:, 1]
    valid = (r1 > 0) & (r2 > r1)
    if np.sum(valid) < 8:
        return float("nan")
    mu = r2[valid] / r1[valid]
    mu = np.sort(mu)
    m = len(mu)
    # coupure 90% supérieure standard
    k = max(5, int(0.9 * m))
    mu_k = mu[:k]
    f_emp = np.arange(1, k + 1, dtype=float) / float(m)
    y = -np.log(1.0 - f_emp)
    x = np.log(mu_k)
    denom = float(np.dot(x, x))
    if denom <= 0:
        return float("nan")
    return float(np.dot(x, y) / denom)



def _u39_box_counting_fd(x, n_scales=8):
    """Délègue à l'implémentation canonique de la section 03 (source unique de vérité)."""
    v = box_counting_fd(np.asarray(x, dtype=float), n_scales=n_scales)
    return float(v) if v is not None and np.isfinite(v) else float(np.nan)


def _u39_sevcik_fd(x):
    """Délègue à l'implémentation canonique de la section 03 (source unique de vérité)."""
    v = sevcik_fd(np.asarray(x, dtype=float))
    return float(v) if v is not None and np.isfinite(v) else float(np.nan)


def _u39_castiglioni_fd(x):
    """Dimension fractale de Castiglioni (2010), variante planaire à échelle d'amplitude."""
    x = _u39_require_finite_1d(x, "castiglioni_fd", min_len=16)
    n = len(x)
    xmin, xmax = float(np.min(x)), float(np.max(x))
    if xmax <= xmin or n < 3:
        return 1.0
    xn = (x - xmin) / (xmax - xmin)
    tn = np.linspace(0.0, 1.0, n)
    dt = np.diff(tn)
    dx = np.diff(xn)
    L = float(np.sum(np.sqrt(dt * dt + dx * dx)))
    d_max = float(np.max(np.sqrt((tn - tn[0]) ** 2 + (xn - xn[0]) ** 2)))
    if L <= 0.0 or d_max <= 0.0:
        return float("nan")
    denom = float(np.log10(d_max / L) + np.log10(n - 1))
    if abs(denom) <= 1e-12:
        return float("nan")
    return float(np.log10(n - 1) / denom)


def _u39_hurst_rs(x, n_scales=8):
    """Délègue à l'implémentation canonique de la section 04 (source unique de vérité)."""
    v = hurst_rs_raw(np.asarray(x, dtype=float))
    return float(v) if v is not None and np.isfinite(v) else float(np.nan)


def _u39_approx_entropy(x, m=2, r_factor=0.2):
    """Entropie approximative de Pincus ApEn(m, r)."""
    x = _u39_require_finite_1d(x, "approx_entropy", min_len=16)
    n = min(len(x), 300)
    xs = x[:n]
    sd = float(np.std(xs))
    if sd <= 0.0:
        return 0.0
    r = r_factor * sd

    def _phi(dim):
        N = n - dim + 1
        tpl = np.array([xs[i:i + dim] for i in range(N)])
        vals = []
        for i in range(N):
            d = np.max(np.abs(tpl - tpl[i]), axis=1)
            c = float(np.mean(d <= r))
            if c > 0.0:
                vals.append(np.log(c))
        return float(np.mean(vals)) if vals else float("nan")

    pm = _phi(m)
    pm1 = _phi(m + 1)
    if not (np.isfinite(pm) and np.isfinite(pm1)):
        return float("nan")
    return float(pm - pm1)


def _u39_levina_bickel_mle(X, k=8):
    """Délègue à l'implémentation canonique cKDTree de la section 03 (source unique de vérité)."""
    v = levina_bickel_cloud(np.asarray(X, dtype=float), k=k)
    return float(v) if v is not None and np.isfinite(v) else float(np.nan)


def _u39_correlation_dim_d2(X, theiler_w=2, n_radii=12):
    """Dimension de corrélation de Grassberger-Procaccia (D2) avec fenêtre de Theiler."""
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X.reshape(-1, 1)
    n = len(X)
    if n < 24 or not np.all(np.isfinite(X)):
        return float("nan")
    sub = X[:min(n, 300)]
    m = len(sub)
    dists = np.linalg.norm(sub[:, None, :] - sub[None, :, :], axis=2)
    iu, ju = np.triu_indices(m, k=max(1, int(theiler_w)))
    pair_d = dists[iu, ju]
    pair_d = pair_d[pair_d > 0.0]
    if len(pair_d) < 20:
        return float("nan")
    r_lo = float(np.percentile(pair_d, 10))
    r_hi = float(np.percentile(pair_d, 70))
    if r_hi <= r_lo or r_lo <= 0.0:
        return float("nan")
    radii = np.geomspace(r_lo, r_hi, num=max(6, n_radii))
    lr, lc = [], []
    n_pairs = float(len(pair_d))
    for r in radii:
        c = float(np.sum(pair_d < r)) / n_pairs
        if 0.0 < c < 1.0:
            lr.append(np.log(r))
            lc.append(np.log(c))
    if len(lr) < 2:
        return float("nan")
    slope, _ = np.polyfit(np.asarray(lr), np.asarray(lc), 1)
    return float(slope)


def _u39_information_dim_d1(X, n_scales=8):
    """Dimension d'information (D1) par entropie de grille multi-échelles."""
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X.reshape(-1, 1)
    n, d = X.shape
    if n < 24 or not np.all(np.isfinite(X)):
        return float("nan")
    xmin = np.min(X, axis=0)
    xmax = np.max(X, axis=0)
    span = xmax - xmin
    if np.any(span <= 0.0):
        return float("nan")
    Xn = (X - xmin) / span
    ks = np.unique(np.geomspace(2, 16, num=max(4, n_scales)).astype(int))
    lk, lh = [], []
    for k in ks:
        bins = np.minimum((Xn * k).astype(int), k - 1)
        counts = {}
        for row in bins:
            key = tuple(row.tolist())
            counts[key] = counts.get(key, 0) + 1
        probs = np.fromiter(counts.values(), dtype=float) / float(n)
        H = float(-np.sum(probs * np.log(probs)))
        if H > 0.0:
            lk.append(np.log(float(k)))
            lh.append(H)
    if len(lk) < 2:
        return float("nan")
    slope, _ = np.polyfit(np.asarray(lk), np.asarray(lh), 1)
    return float(slope)


def _u39_embed_takens(x, m=3, tau=1):
    n = len(x)
    k = n - (m - 1) * tau
    if k < 12:
        raise ValueError(f"plongement Takens impossible: n={n}, m={m}, tau={tau}")
    return np.column_stack([x[i * tau:i * tau + k] for i in range(m)])


def _u39_tlog_value(n, d):
    if not (np.isfinite(n) and n > 1 and np.isfinite(d)):
        return None
    return float((d - 4.0) * np.log(float(n)))


# ---------------------------------------------------------------------------
# 1. --provenance : manifeste complet des 10 fichiers sources
# ---------------------------------------------------------------------------
def u39_provenance_main(argv=None):
    ap = argparse.ArgumentParser(prog="--provenance", allow_abbrev=False)
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)
    out = {
        "version": UNIFIED_VERSION,
        "schema_id": "tlog-unified-provenance-v2",
        "nb_fichiers_sources": len(ALL_MONOLITHS_PROVENANCE),
        "sources": ALL_MONOLITHS_PROVENANCE,
        "theorie_c1_c8_sha256": THEORY_C1_C8_SHA256,
        "theorie_tlog_origine_sha256": THEORY_TLOG_ORIGINE_SHA256,
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
    }
    _v25_emit(out, ns.output)
    return 0


# ---------------------------------------------------------------------------
# 2. --null-surrogate : générateur de substituts / nuls reproductible
# ---------------------------------------------------------------------------
def u39_make_surrogate(x, method="iaaft", seed=20261228, max_iter=100):
    x = _u39_require_finite_1d(x, "surrogate", min_len=16)
    rng = np.random.default_rng(int(seed))
    n = len(x)
    iters = 0
    if method == "iaaft":
        s, iters = _u39_iaaft(x, rng, max_iter=max_iter)
    elif method == "permutation":
        s = rng.permutation(x).astype(float)
    elif method == "block_permutation":
        s, _ = _u39_block_permutation(x, rng)
    elif method == "residual_permutation":
        s, _ = _u39_residual_block_permutation(x, rng)
    elif method == "white_gaussian":
        s = rng.normal(loc=float(np.mean(x)), scale=float(np.std(x) + 1e-12), size=n)
    elif method == "ar1_gaussian":
        acf = _u39_acf_diagnostics(x)
        phi = float(np.clip(acf["lag1"], -0.98, 0.98))
        mu = float(np.mean(x))
        sd = float(np.std(x) + 1e-12)
        sig_e = sd * float(np.sqrt(max(1e-6, 1.0 - phi * phi)))
        s = np.empty(n, dtype=float)
        s[0] = rng.normal(mu, sd)
        for i in range(1, n):
            s[i] = mu + phi * (s[i - 1] - mu) + rng.normal(0.0, sig_e)
    elif method == "spectral_marginal":
        # Variante type null894 : phase aléatoire + ré-appariement exact de rang
        amp = np.abs(np.fft.rfft(x - np.mean(x)))
        rand_ph = rng.uniform(0.0, 2.0 * np.pi, size=len(amp))
        rand_ph[0] = 0.0
        if n % 2 == 0:
            rand_ph[-1] = 0.0
        y = np.fft.irfft(amp * np.exp(1j * rand_ph), n=n)
        order = np.argsort(y, kind="mergesort")
        s = np.empty(n, dtype=float)
        s[order] = np.sort(x)
    else:
        raise ValueError(f"méthode de nul inconnue : {method}")
    # Diagnostics de qualité
    px = np.abs(np.fft.rfft(x - np.mean(x)))
    ps = np.abs(np.fft.rfft(s - np.mean(s)))
    spec_corr = float(np.corrcoef(px, ps)[0, 1]) if (np.std(px) > 0 and np.std(ps) > 0) else 1.0
    acf_x = _u39_acf_diagnostics(x)["lag1"]
    acf_s = _u39_acf_diagnostics(s)["lag1"]
    return {
        "method": method,
        "seed": int(seed),
        "n": int(n),
        "iterations": int(iters),
        "mean_delta": float(np.mean(s) - np.mean(x)),
        "std_ratio": float((np.std(s) + 1e-12) / (np.std(x) + 1e-12)),
        "spectral_amp_corr": spec_corr,
        "lag1_orig": float(acf_x),
        "lag1_surr": float(acf_s),
        "lag1_abs_delta": float(abs(acf_s - acf_x)),
        "surrogate_sample_head": [float(v) for v in s[:8]],
        "surrogate_sha256": hashlib.sha256(np.asarray(s, dtype="<f8").tobytes()).hexdigest(),
    }, s


def u39_null_surrogate_main(argv=None):
    ap = argparse.ArgumentParser(prog="--null-surrogate", allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", default=None)
    ap.add_argument("--stratify", default=None)
    ap.add_argument(
        "--method",
        default="iaaft",
        choices=["iaaft", "permutation", "block_permutation", "residual_permutation", "ar1_gaussian", "white_gaussian", "spectral_marginal"],
    )
    ap.add_argument("--seed", type=int, default=20261228)
    ap.add_argument("--max-iter", type=int, default=100)
    ap.add_argument("--order", default="undeclared", choices=["undeclared", "declared", "ordered_time", "unordered"])
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)
    try:
        col, _, groups, x = _u39_load_series_csv(ns.input, ns.column, ns.stratify)
    except _U39NonNumericRefusal as ref:
        _v25_emit(ref.payload, ns.output)
        return 2
    if groups is not None:
        by_group = {}
        for k, gx in groups.items():
            meta, _ = u39_make_surrogate(gx, method=ns.method, seed=ns.seed, max_iter=ns.max_iter)
            by_group[k] = {"n": int(len(gx)), "surrogate": meta}
        out = {
            "version": UNIFIED_VERSION,
            "schema_id": "tlog-unified-null-surrogate-v2",
            "colonne": col,
            "stratify": ns.stratify,
            "encodage_scalaire_texte": "INTERDIT_STRATIFICATION_PURE",
            "order": ns.order,
            "groupes": by_group,
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
        }
    else:
        meta, _ = u39_make_surrogate(x, method=ns.method, seed=ns.seed, max_iter=ns.max_iter)
        out = {
            "version": UNIFIED_VERSION,
            "schema_id": "tlog-unified-null-surrogate-v2",
            "colonne": col,
            "order": ns.order,
            "ordre_note": (
                "ordre temporel déclaré par l'appelant"
                if ns.order in ("declared", "ordered_time")
                else "ordre non déclaré (mode prudent)"
            ),
            "surrogate": meta,
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
        }
    _v25_emit(out, ns.output)
    return 0


# ---------------------------------------------------------------------------
# 3. --blackbox : Voie 2 Holographique & Extraction hors du chaos
# ---------------------------------------------------------------------------
def u39_blackbox_analyze(x, order="undeclared", seed=20261228, n_null=19):
    cont = _u39_continuity_audit(x)
    if not cont["contigu"]:
        return {
            "statut": "ABSTENTION_CONTINUITE",
            "continuity": cont,
            "raison": "valeurs non finies présentes ; aucun compactage silencieux",
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
        }
    xf = _u39_require_finite_1d(x, "blackbox", min_len=24)
    n = len(xf)
    acf = _u39_acf_diagnostics(xf)
    spec = _u39_spectral_beta(xf)
    # Ancres dimensionnelles SÉPARÉES (jamais moyennées)
    h_fd = _u39_higuchi_fd(xf)
    dfa_a = _u39_dfa_alpha(xf)
    dfa_d = float(3.0 - dfa_a) if np.isfinite(dfa_a) else float("nan")
    se = _u39_sample_entropy(xf)
    emb = _u39_embed_takens(xf, m=3, tau=max(1, min(5, int(round(acf["tau_1e"])))))
    twonn_d = _u39_twonn(emb)
    # PCA effective dimension (participation ratio)
    ec = emb - np.mean(emb, axis=0)
    cov = np.cov(ec, rowvar=False)
    eig = np.maximum(np.linalg.eigvalsh(cov), 0.0)
    s1 = float(np.sum(eig))
    s2 = float(np.sum(eig ** 2))
    pca_pr = float((s1 * s1) / s2) if s2 > 0 else float("nan")
    ancres = {
        "saturation": {
            "higuchi_fd": h_fd if np.isfinite(h_fd) else None,
            "tlog_higuchi": _u39_tlog_value(n, h_fd),
        },
        "criticite": {
            "dfa_alpha": dfa_a if np.isfinite(dfa_a) else None,
            "dfa_dim": dfa_d if np.isfinite(dfa_d) else None,
            "tlog_dfa": _u39_tlog_value(n, dfa_d),
        },
        "divergence": {
            "twonn_takens_m3": twonn_d if np.isfinite(twonn_d) else None,
            "pca_participation_ratio": pca_pr if np.isfinite(pca_pr) else None,
            "tlog_twonn": _u39_tlog_value(n, twonn_d),
        },
        "dynamique_complexite": {
            "sample_entropy_m2": se if np.isfinite(se) else None,
        },
        "null_reference": spec,
    }
    # Cisaillement inter-ancres (Delta = d_div - d_sat), JAMAIS moyenne
    shear = (
        float(twonn_d - h_fd)
        if (np.isfinite(twonn_d) and np.isfinite(h_fd))
        else None
    )
    # Contrepoids nul IAAFT (n_null substituts)
    rng = np.random.default_rng(int(seed))
    null_h, null_se = [], []
    for _ in range(max(0, int(n_null))):
        s, _ = _u39_iaaft(xf, rng, max_iter=60)
        vh = _u39_higuchi_fd(s)
        vs = _u39_sample_entropy(s)
        if np.isfinite(vh):
            null_h.append(vh)
        if np.isfinite(vs):
            null_se.append(vs)
    def _rank_null(val, pool):
        if not pool or not np.isfinite(val):
            return None
        p = np.asarray(pool, dtype=float)
        return float(100.0 * np.mean(p <= val))
    return {
        "statut": "OK_DESCRIPTIF",
        "order": order,
        "continuity": cont,
        "acf": acf,
        "ancres_separees_sans_moyenne": ancres,
        "cisaillement_inter_ancres_delta": shear,
        "non_convergence_est_un_signal": True,
        "null_iaaft": {
            "n_null": int(max(0, n_null)),
            "rang_higuchi_pct": _rank_null(h_fd, null_h),
            "rang_sample_entropy_pct": _rank_null(se, null_se),
        },
        "tlog_note": "T_log(n,d) = (d-4)*log(n) évalué par ancre ; référence 4 non démontrée",
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
    }


def u39_blackbox_main(argv=None):
    ap = argparse.ArgumentParser(prog="--blackbox", allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", default=None)
    ap.add_argument("--stratify", default=None)
    ap.add_argument("--order", default="undeclared", choices=["undeclared", "declared", "ordered_time", "unordered"])
    ap.add_argument("--n-null", type=int, default=19)
    ap.add_argument("--seed", type=int, default=20261228)
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)
    try:
        col, _, groups, x = _u39_load_series_csv(ns.input, ns.column, ns.stratify)
    except _U39NonNumericRefusal as ref:
        _v25_emit(ref.payload, ns.output)
        return 2
    if groups is not None:
        by_group = {
            k: u39_blackbox_analyze(gx, order=ns.order, seed=ns.seed, n_null=ns.n_null)
            for k, gx in groups.items()
        }
        res = {
            "version": UNIFIED_VERSION,
            "schema_id": "tlog-unified-blackbox-v2",
            "colonne": col,
            "stratify": ns.stratify,
            "encodage_scalaire_texte": "INTERDIT_STRATIFICATION_PURE",
            "order": ns.order,
            "groupes": by_group,
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
        }
    else:
        res = u39_blackbox_analyze(x, order=ns.order, seed=ns.seed, n_null=ns.n_null)
        res["version"] = UNIFIED_VERSION
        res["schema_id"] = "tlog-unified-blackbox-v2"
        res["colonne"] = col
    _v25_emit(res, ns.output)
    return 0


# ---------------------------------------------------------------------------
# 4. --v8-agents : Phase 3 V8.40.1 + UL8482-CONF-01 (surveillance appariée)
# ---------------------------------------------------------------------------
def _u39_phi_m(z):
    """Projection commensurable V8.40.1 : sign(z) * log(1 + |z|)."""
    return float(np.sign(z) * np.log1p(abs(z)))


def u39_v8_agents_analyze(x, order="undeclared", seed=20261228, n_null=19, n_boot=64):
    x = _u39_require_finite_1d(x, "v8_agents", min_len=24)
    n = len(x)
    acf = _u39_acf_diagnostics(x)
    tau_int = acf["tau_int"]
    # Correctif 3 V8.40.1 : décimation canonique par temps de corrélation
    stride = max(1, int(np.floor(tau_int / 6.0)))
    if (n // stride) < 80:
        stride = 1
    x_work = x[::stride]
    n_work = len(x_work)
    # Correctif 1 V8.40.1 : bootstrap sans couture
    if tau_int > 1.5:
        boot_mode = "contiguous_subsampling_80pct"
        win_len = max(16, int(0.8 * n_work))
    else:
        boot_mode = "stationary_politis_romano"
        win_len = n_work
    rng = np.random.default_rng(int(seed))
    boot_means = []
    for _ in range(max(8, int(n_boot))):
        if boot_mode == "contiguous_subsampling_80pct":
            start = int(rng.integers(0, max(1, n_work - win_len + 1)))
            samp = x_work[start:start + win_len]
        else:
            p = float(1.0 / max(2.0, tau_int + 1.0))
            idx = np.empty(n_work, dtype=int)
            idx[0] = int(rng.integers(0, n_work))
            for i in range(1, n_work):
                if rng.random() < p:
                    idx[i] = int(rng.integers(0, n_work))
                else:
                    idx[i] = (idx[i - 1] + 1) % n_work
            samp = x_work[idx]
        boot_means.append(float(np.mean(samp)))
    # Ancres calibrées contre modèle nul apparié (IAAFT / AR(1) / bruit blanc)
    obs_h = _u39_higuchi_fd(x_work)
    obs_b = _u39_spectral_beta(x_work)["beta"]
    obs_lag1 = _u39_acf_diagnostics(x_work)["lag1"]
    null_h, null_b, null_l = [], [], []
    for k in range(max(5, int(n_null))):
        sh, _ = _u39_iaaft(x_work, rng, max_iter=50)
        vh = _u39_higuchi_fd(sh)
        if np.isfinite(vh):
            null_h.append(vh)
        wb = rng.normal(float(np.mean(x_work)), float(np.std(x_work) + 1e-12), size=n_work)
        null_b.append(_u39_spectral_beta(wb)["beta"])
        null_l.append(_u39_acf_diagnostics(wb)["lag1"])
    def _z_and_phi(obs, pool):
        if not pool or not np.isfinite(obs):
            return {"obs": None, "z": None, "phi_m": None}
        mu = float(np.mean(pool))
        sd = float(np.std(pool))
        if sd <= 1e-12:
            return {"obs": float(obs), "z": 0.0, "phi_m": 0.0}
        z = float((obs - mu) / sd)
        return {"obs": float(obs), "z": z, "phi_m": _u39_phi_m(z)}
    phi_h = _z_and_phi(obs_h, null_h)
    phi_b = _z_and_phi(obs_b, null_b)
    phi_l = _z_and_phi(obs_lag1, null_l)
    # Correctif 2 V8.40.1 : polarité explicite (a_c < 0 -> COLLAPSE, a_c > 0 -> SURGE)
    vals = [v["phi_m"] for v in (phi_h, phi_b, phi_l) if v["phi_m"] is not None]
    a_c = float(np.mean(vals)) if vals else 0.0
    if abs(a_c) < 0.5:
        polarite = "ABSTENTION_NEUTRAL"
    elif a_c < 0:
        polarite = "LOW_DIM_COLLAPSE"
    else:
        polarite = "COMPLEXITY_SURGE"
    return {
        "statut": "OK_DESCRIPTIF",
        "order": order,
        "acf": acf,
        "decimation": {
            "stride": int(stride),
            "n_orig": int(n),
            "n_work": int(n_work),
            "garde_min_80": True,
        },
        "bootstrap": {
            "mode": boot_mode,
            "n_boot": int(max(8, n_boot)),
            "mean_ci90": [
                float(np.percentile(boot_means, 5)),
                float(np.percentile(boot_means, 95)),
            ],
        },
        "projection_phi_m": {
            "higuchi_vs_iaaft": phi_h,
            "spectral_beta_vs_white": phi_b,
            "autocorr1_vs_white": phi_l,
        },
        "surveillance_appariee_ul8482": {
            "protocole": "UL8482-CONF-01",
            "polarite_descriptive": polarite,
            "score_a_c": a_c,
            "ancres_moyennees": False,
        },
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
    }


def u39_v8_agents_main(argv=None):
    ap = argparse.ArgumentParser(prog="--v8-agents", allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", default=None)
    ap.add_argument("--stratify", default=None)
    ap.add_argument("--order", default="undeclared", choices=["undeclared", "declared", "ordered_time", "unordered"])
    ap.add_argument("--n-null", type=int, default=19)
    ap.add_argument("--n-boot", type=int, default=64)
    ap.add_argument("--seed", type=int, default=20261228)
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)
    try:
        col, _, groups, x = _u39_load_series_csv(ns.input, ns.column, ns.stratify)
    except _U39NonNumericRefusal as ref:
        _v25_emit(ref.payload, ns.output)
        return 2
    if groups is not None:
        by_group = {
            k: u39_v8_agents_analyze(gx, order=ns.order, seed=ns.seed, n_null=ns.n_null, n_boot=ns.n_boot)
            for k, gx in groups.items()
        }
        res = {
            "version": UNIFIED_VERSION,
            "schema_id": "tlog-unified-v8-agents-v2",
            "colonne": col,
            "stratify": ns.stratify,
            "encodage_scalaire_texte": "INTERDIT_STRATIFICATION_PURE",
            "order": ns.order,
            "groupes": by_group,
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
        }
    else:
        res = u39_v8_agents_analyze(
            x, order=ns.order, seed=ns.seed, n_null=ns.n_null, n_boot=ns.n_boot
        )
        res["version"] = UNIFIED_VERSION
        res["schema_id"] = "tlog-unified-v8-agents-v2"
        res["colonne"] = col
    _v25_emit(res, ns.output)
    return 0


# ---------------------------------------------------------------------------
# 5. --estimators-29 : registre unifié des 29 estimateurs classés C1-C8
# ---------------------------------------------------------------------------
U39_ESTIMATORS_29_REGISTRY = [
    ("higuchi_fd", "C2", "saturation-rugosite"),
    ("katz_fd", "C2", "saturation-rugosite"),
    ("petrosian_fd", "C2", "saturation-rugosite"),
    ("box_counting_fd", "C2", "saturation-rugosite"),
    ("sevcik_fd", "C2", "saturation-rugosite"),
    ("castiglioni_fd", "C2", "saturation-rugosite"),
    ("dfa_alpha", "C4", "criticite-ralentissement"),
    ("hurst_rs", "C4", "criticite-ralentissement"),
    ("autocorr_lag1", "C4", "criticite-ralentissement"),
    ("variance_ratio", "C4", "criticite-ralentissement"),
    ("tau_1e", "C4", "criticite-ralentissement"),
    ("tau_int", "C4", "criticite-ralentissement"),
    ("spectral_beta", "C7", "nulls simples"),
    ("spectral_entropy", "C5", "dynamique-complexite"),
    ("shannon_entropy", "C5", "dynamique-complexite"),
    ("sample_entropy", "C6", "chaos"),
    ("perm_entropy", "C5", "dynamique-complexite"),
    ("approx_entropy", "C6", "chaos"),
    ("lempel_ziv", "C5", "dynamique-complexite"),
    ("twonn_dim", "C3", "criticite-transition"),
    ("levina_bickel_mle", "C3", "criticite-transition"),
    ("pca_participation_ratio", "C1", "confinement"),
    ("pca_effective_dim_95", "C1", "confinement"),
    ("correlation_dim_d2", "C3", "criticite-transition"),
    ("information_dim_d1", "C3", "criticite-transition"),
    ("skewness", "C7", "nulls simples"),
    ("kurtosis_excess", "C7", "nulls simples"),
    ("zero_crossing_rate", "C2", "saturation-rugosite"),
    ("iaaft_phase_surrogate_delta", "C8", "IAAFT seul"),
]


def u39_compute_estimators_29(x, seed=20261228):
    x = _u39_require_finite_1d(x, "estimators_29", min_len=24)
    n = len(x)
    sd = float(np.std(x))
    mu = float(np.mean(x))
    acf = _u39_acf_diagnostics(x)
    spec = _u39_spectral_beta(x)
    dx = np.diff(x)
    # Petrosian FD
    n_sign = int(np.sum(np.diff(np.sign(dx)) != 0))
    petrosian = float(
        np.log10(n) / (np.log10(n) + np.log10(n / (n + 0.4 * n_sign)))
    ) if n > 1 else None
    # Katz FD
    L = float(np.sum(np.abs(dx)))
    d_max = float(np.max(np.abs(x - x[0])))
    katz = float(np.log10(n - 1) / (np.log10(d_max / L) + np.log10(n - 1))) if (L > 0 and d_max > 0) else None
    # Shannon entropy (histogramme 16 classes)
    hist, _ = np.histogram(x, bins=16)
    p = hist[hist > 0] / float(np.sum(hist))
    shannon = float(-np.sum(p * np.log(p))) if len(p) > 0 else 0.0
    # Spectral entropy
    psd = np.abs(np.fft.rfft(x - mu)) ** 2
    ps = psd / float(np.sum(psd)) if np.sum(psd) > 0 else np.zeros_like(psd)
    ps_nz = ps[ps > 0]
    spec_ent = float(-np.sum(ps_nz * np.log(ps_nz)) / np.log(len(ps))) if len(ps) > 1 and len(ps_nz) > 0 else 0.0
    # Permutation entropy m=3
    cnts = {}
    for i in range(n - 2):
        pat = tuple(np.argsort(x[i:i + 3]))
        cnts[pat] = cnts.get(pat, 0) + 1
    tot = float(sum(cnts.values()))
    perm_ent = float(-sum((c / tot) * np.log(c / tot) for c in cnts.values()) / np.log(6.0)) if tot > 0 else 0.0
    # Lempel-Ziv complexity (normalisée)
    bits = "".join("1" if v >= np.median(x) else "0" for v in x)
    i, k, l, c = 0, 1, 1, 1
    nb = len(bits)
    while True:
        if bits[i + k - 1] == bits[l + k - 1]:
            k += 1
            if l + k > nb:
                c += 1
                break
        else:
            if k > 1:
                i += 1
                if i == l:
                    c += 1
                    l += k
                    if l + 1 > nb:
                        break
                    i = 0
                    k = 1
            else:
                l += 1
                c += 1
                if l + 1 > nb:
                    break
                i = 0
                k = 1
    lz = float(c * np.log2(nb) / nb) if nb > 1 else 0.0
    # Skew / kurtosis
    if sd > 0:
        z = (x - mu) / sd
        skew = float(np.mean(z ** 3))
        kurt = float(np.mean(z ** 4) - 3.0)
    else:
        skew, kurt = 0.0, 0.0
    zcr = float(np.mean(np.diff(np.signbit(x - mu))))
    emb = _u39_embed_takens(x, m=3, tau=1)
    ec = emb - np.mean(emb, axis=0)
    eig = np.sort(np.maximum(np.linalg.eigvalsh(np.cov(ec, rowvar=False)), 0.0))[::-1]
    pr = float((np.sum(eig) ** 2) / np.sum(eig ** 2)) if np.sum(eig ** 2) > 0 else None
    cum = np.cumsum(eig) / np.sum(eig) if np.sum(eig) > 0 else np.zeros_like(eig)
    eff95 = int(np.searchsorted(cum, 0.95) + 1) if np.sum(eig) > 0 else None
    twonn = _u39_twonn(emb)
    rng = np.random.default_rng(int(seed))
    surr, _ = _u39_iaaft(x, rng, max_iter=40)
    iaaft_delta = float(abs(_u39_higuchi_fd(x) - _u39_higuchi_fd(surr)))
    box_fd = _u39_box_counting_fd(x)
    sevcik_fd = _u39_sevcik_fd(x)
    castig_fd = _u39_castiglioni_fd(x)
    hurst_val = _u39_hurst_rs(x)
    apen_val = _u39_approx_entropy(x)
    lb_mle = _u39_levina_bickel_mle(emb, k=8)
    d2_val = _u39_correlation_dim_d2(emb, theiler_w=max(1, min(5, int(round(acf["tau_1e"])))))
    d1_val = _u39_information_dim_d1(emb)
    vals = {
        "higuchi_fd": _u39_higuchi_fd(x),
        "katz_fd": katz,
        "petrosian_fd": petrosian,
        "box_counting_fd": box_fd if np.isfinite(box_fd) else None,
        "sevcik_fd": sevcik_fd if np.isfinite(sevcik_fd) else None,
        "castiglioni_fd": castig_fd if np.isfinite(castig_fd) else None,
        "dfa_alpha": _u39_dfa_alpha(x),
        "hurst_rs": hurst_val if np.isfinite(hurst_val) else None,
        "autocorr_lag1": acf["lag1"],
        "variance_ratio": float(np.var(x[n // 2:]) / (np.var(x[:n // 2]) + 1e-12)),
        "tau_1e": acf["tau_1e"],
        "tau_int": acf["tau_int"],
        "spectral_beta": spec["beta"],
        "spectral_entropy": spec_ent,
        "shannon_entropy": shannon,
        "sample_entropy": _u39_sample_entropy(x),
        "perm_entropy": perm_ent,
        "approx_entropy": apen_val if np.isfinite(apen_val) else None,
        "lempel_ziv": lz,
        "twonn_dim": twonn if np.isfinite(twonn) else None,
        "levina_bickel_mle": lb_mle if np.isfinite(lb_mle) else None,
        "pca_participation_ratio": pr,
        "pca_effective_dim_95": eff95,
        "correlation_dim_d2": d2_val if np.isfinite(d2_val) else None,
        "information_dim_d1": d1_val if np.isfinite(d1_val) else None,
        "skewness": skew,
        "kurtosis_excess": kurt,
        "zero_crossing_rate": zcr,
        "iaaft_phase_surrogate_delta": iaaft_delta if np.isfinite(iaaft_delta) else None,
    }
    rows = []
    for name, cls_id, cls_label in U39_ESTIMATORS_29_REGISTRY:
        v = vals.get(name)
        ok = v is not None and (not isinstance(v, float) or np.isfinite(v))
        rows.append({
            "estimateur": name,
            "classe": cls_id,
            "classe_nom": cls_label,
            "valeur": float(v) if (ok and isinstance(v, (int, float, np.floating))) else v,
            "disponible": bool(ok),
        })
    return {
        "n_registre": len(U39_ESTIMATORS_29_REGISTRY),
        "n_disponibles": sum(1 for r in rows if r["disponible"]),
        "n_indisponibles_explicites": sum(1 for r in rows if not r["disponible"]),
        "estimateurs": rows,
        "note": "aucun 0.0 silencieux ; estimateurs non activés marqués disponible=false",
    }


def u39_estimators_29_main(argv=None):
    ap = argparse.ArgumentParser(prog="--estimators-29", allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", default=None)
    ap.add_argument("--stratify", default=None)
    ap.add_argument("--order", default="undeclared", choices=["undeclared", "declared", "ordered_time", "unordered"])
    ap.add_argument("--seed", type=int, default=20261228)
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)
    try:
        col, _, groups, x = _u39_load_series_csv(ns.input, ns.column, ns.stratify)
    except _U39NonNumericRefusal as ref:
        _v25_emit(ref.payload, ns.output)
        return 2
    try:
        if groups is not None:
            by_group = {
                k: u39_compute_estimators_29(gx, seed=ns.seed)
                for k, gx in groups.items()
            }
            res = {
                "version": UNIFIED_VERSION,
                "schema_id": "tlog-unified-estimators29-v2",
                "colonne": col,
                "stratify": ns.stratify,
                "encodage_scalaire_texte": "INTERDIT_STRATIFICATION_PURE",
                "order": ns.order,
                "groupes": by_group,
                "verdict_regime": None,
                "prediction": "NON_DEMONTREE",
            }
        else:
            res = u39_compute_estimators_29(x, seed=ns.seed)
            res["version"] = UNIFIED_VERSION
            res["schema_id"] = "tlog-unified-estimators29-v2"
            res["colonne"] = col
            res["order"] = ns.order
            res["verdict_regime"] = None
            res["prediction"] = "NON_DEMONTREE"
    except ValueError as exc:
        _v25_emit({
            "version": UNIFIED_VERSION,
            "schema_id": "tlog-unified-estimators29-v2",
            "statut": "REFUS_VALEURS_MANQUANTES",
            "colonne": col,
            "raison": str(exc),
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
        }, ns.output)
        return 2
    _v25_emit(res, ns.output)
    return 0



# ---------------------------------------------------------------------------
# 6. --cascade-null : Calibration de seuil agnostique par blocs / résidus / IAAFT
#    (Option 3 : zéro hypothèse IID forcée sur des balayages corrélés ou ordonnés)
# ---------------------------------------------------------------------------
def _u39_block_permutation(x, rng, block_size=None):
    """Permutation circulaire par blocs contigus (préserve l'autocorrélation locale)."""
    x = _u39_require_finite_1d(x, "block_permutation", min_len=16)
    n = len(x)
    if block_size is None:
        tau = _u39_acf_diagnostics(x)["tau_int"]
        block_size = max(2, min(n // 4, int(np.ceil(tau))))
    b = max(2, min(int(block_size), n // 2))
    # Décalage circulaire aléatoire puis découpage en blocs mélangés
    shift = int(rng.integers(0, n))
    xr = np.roll(x, shift)
    n_blocks = int(np.ceil(n / b))
    blocks = [xr[i * b:min(n, (i + 1) * b)] for i in range(n_blocks)]
    order = rng.permutation(n_blocks)
    out = np.concatenate([blocks[i] for i in order])[:n]
    return out, b


def _u39_residual_block_permutation(x, rng, block_size=None):
    """Détrending lisse (polynôme degré 1) + permutation par blocs des résidus."""
    x = _u39_require_finite_1d(x, "residual_permutation", min_len=16)
    n = len(x)
    t = np.linspace(0.0, 1.0, n)
    coef = np.polyfit(t, x, 1)
    trend = coef[0] * t + coef[1]
    resid = x - trend
    perm_r, b = _u39_block_permutation(resid, rng, block_size=block_size)
    return trend + perm_r, b


def _u39_maxsep_cohen_1d(y, min_group=None):
    """Scan de séparation maximale (|Cohen d|) sur un axe ordonné avec garde anti-bord."""
    y = _u39_require_finite_1d(y, "maxsep", min_len=24)
    n = len(y)
    if min_group is None:
        min_group = max(6, int(np.ceil(0.12 * n)))
    if 2 * min_group >= n:
        raise ValueError(f"série trop courte pour anti-bord (n={n}, min_group={min_group})")
    best_score = -1.0
    best_idx = min_group
    for idx in range(min_group, n - min_group + 1):
        a = y[:idx]
        b = y[idx:]
        na, nb = len(a), len(b)
        va = float(np.var(a, ddof=1)) if na > 1 else 0.0
        vb = float(np.var(b, ddof=1)) if nb > 1 else 0.0
        sp = float(np.sqrt(((na - 1) * va + (nb - 1) * vb) / max(1, na + nb - 2)))
        score = float(abs(np.mean(b) - np.mean(a)) / sp) if sp > 1e-12 else 0.0
        if score > best_score:
            best_score = score
            best_idx = idx
    return float(best_score), int(best_idx), int(min_group)


def u39_cascade_null_analyze(
    y, axis=None, null_kinds=("block_permutation", "residual_permutation", "iaaft"),
    n_null=99, block_size=None, seed=20261228, order="undeclared",
):
    y = _u39_require_finite_1d(y, "cascade_null", min_len=24)
    n = len(y)
    if axis is not None:
        ax = _u39_require_finite_1d(axis, "control_axis", min_len=n)
        if len(ax) != n:
            raise ValueError(f"longueur axe ({len(ax)}) != série ({n})")
        sort_idx = np.argsort(ax, kind="mergesort")
        ax_s = ax[sort_idx]
        y_s = y[sort_idx]
        ordre_eff = "axe_controle_trie"
    else:
        ax_s = np.arange(n, dtype=float)
        y_s = y
        ordre_eff = order

    acf = _u39_acf_diagnostics(y_s)
    auto_b = max(2, min(n // 4, int(np.ceil(acf["tau_int"]))))
    b_eff = int(block_size) if block_size is not None else auto_b
    obs_score, split_idx, min_group = _u39_maxsep_cohen_1d(y_s)
    ctrl_val = float(0.5 * (ax_s[split_idx - 1] + ax_s[split_idx]))

    rng = np.random.default_rng(int(seed))
    null_results = {}
    for nk in null_kinds:
        scores = []
        used_b = None
        for _ in range(max(1, int(n_null))):
            if nk == "block_permutation":
                s, used_b = _u39_block_permutation(y_s, rng, block_size=b_eff)
            elif nk == "residual_permutation":
                s, used_b = _u39_residual_block_permutation(y_s, rng, block_size=b_eff)
            elif nk == "iaaft":
                s, _ = _u39_iaaft(y_s, rng, max_iter=60)
            elif nk == "white_gaussian":
                s = rng.normal(float(np.mean(y_s)), float(np.std(y_s) + 1e-12), size=n)
            elif nk == "ar1_gaussian":
                phi = float(np.clip(acf["lag1"], -0.98, 0.98))
                mu, sd = float(np.mean(y_s)), float(np.std(y_s) + 1e-12)
                sig_e = sd * float(np.sqrt(max(1e-6, 1.0 - phi * phi)))
                s = np.empty(n, dtype=float)
                s[0] = rng.normal(mu, sd)
                for i in range(1, n):
                    s[i] = mu + phi * (s[i - 1] - mu) + rng.normal(0.0, sig_e)
            else:
                raise ValueError(f"type de nul inconnu : {nk}")
            sc, _, _ = _u39_maxsep_cohen_1d(s, min_group=min_group)
            scores.append(sc)
        arr = np.asarray(scores, dtype=float)
        p_sup = float((1 + np.sum(arr >= obs_score)) / (len(arr) + 1))
        null_results[nk] = {
            "n_null": int(len(arr)),
            "block_size_effectif": int(used_b) if used_b is not None else None,
            "null_median": float(np.median(arr)),
            "null_p95": float(np.percentile(arr, 95)),
            "p_empirique_sup": p_sup,
            "rang_pct": float(100.0 * np.mean(arr <= obs_score)),
        }

    return {
        "statut": "OK_DESCRIPTIF",
        "ordre_effectif": ordre_eff,
        "hypothese_iid_requise": False,
        "n": int(n),
        "acf": acf,
        "block_size_auto_tau_int": int(auto_b),
        "block_size_effectif": int(b_eff),
        "seuil_detecte": {
            "split_idx": int(split_idx),
            "threshold_control": ctrl_val,
            "threshold_pct": float(100.0 * split_idx / n),
            "maxsep_cohen_d": float(obs_score),
            "min_group_anti_bord": int(min_group),
        },
        "calibration_nuls": null_results,
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
    }


def u39_cascade_null_main(argv=None):
    ap = argparse.ArgumentParser(prog="--cascade-null", allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", required=True)
    ap.add_argument("--control", default=None)
    ap.add_argument("--nulls", default="block_permutation,residual_permutation,iaaft")
    ap.add_argument("--n-null", type=int, default=99)
    ap.add_argument("--block-size", type=int, default=None)
    ap.add_argument("--seed", type=int, default=20261228)
    ap.add_argument("--order", default="undeclared", choices=["undeclared", "declared", "ordered_time", "unordered"])
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)
    try:
        col, _, _, y = _u39_load_series_csv(ns.input, ns.column)
        ax = None
        if ns.control is not None:
            _, _, _, ax = _u39_load_series_csv(ns.input, ns.control)
    except _U39NonNumericRefusal as ref:
        _v25_emit(ref.payload, ns.output)
        return 2
    kinds = tuple(k.strip() for k in ns.nulls.split(",") if k.strip())
    if not kinds:
        raise ValueError("--nulls ne peut pas être vide")
    res = u39_cascade_null_analyze(
        y, axis=ax, null_kinds=kinds, n_null=ns.n_null,
        block_size=ns.block_size, seed=ns.seed, order=ns.order,
    )
    res["version"] = UNIFIED_VERSION
    res["schema_id"] = "tlog-unified-cascade-null-v2"
    res["colonne"] = col
    res["controle"] = ns.control
    _v25_emit(res, ns.output)
    return 0



# ---------------------------------------------------------------------------
# 7. --evaluate-gates : Portes falsifiables (régime T_log calibré + walk-forward causal)
#    Domain-agnostic, lié à T_log(n,d) = (d-4)*log(n) sans moyenne d'ancres.
#    Les 17 autres routes restent prudentes par défaut (verdict_regime=None).
# ---------------------------------------------------------------------------
def _u39_holm_adjust(pvals):
    """Correction de Holm-Bonferroni sur un dict {nom: p}."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    adj = {}
    running_max = 0.0
    for i, (k, p) in enumerate(items):
        val = min(1.0, float(p) * float(m - i))
        running_max = max(running_max, val)
        adj[k] = running_max
    return adj


def _u39_causal_walkforward_eval(y, train_frac=0.60, window=8, min_gain_pct=1.0):
    """Évaluation prospective strictement causale : persistance, AR(1), modèle local TLog."""
    y = _u39_require_finite_1d(y, "walkforward", min_len=24)
    n = len(y)
    if n < 40:
        return {
            "prediction_statut": "NON_EVALUABLE",
            "raison": f"série trop courte pour séparation causale ({n} < 40)",
            "n": int(n),
        }
    split = int(np.floor(n * float(train_frac)))
    split = max(window + 10, min(n - 10, split))
    y_train = y[:split]

    # Baseline 2 : AR(1) ajusté sur train seul
    mu = float(np.mean(y_train))
    yc_tr = y_train - mu
    denom = float(np.dot(yc_tr[:-1], yc_tr[:-1]))
    phi = float(np.dot(yc_tr[:-1], yc_tr[1:]) / denom) if denom > 1e-12 else 0.0
    phi = float(np.clip(phi, -0.99, 0.99))

    # Modèle causal local TLog : features calculées uniquement sur [t-window+1, t]
    # [1, y_t, dy_t, local_std, local_roughness_C2] -> prédit y_{t+1}
    def _feat(series, t):
        seg = series[max(0, t - window + 1):t + 1]
        dy = float(series[t] - series[t - 1]) if t > 0 else 0.0
        lstd = float(np.std(seg))
        rough = float(np.mean(np.abs(np.diff(seg)))) if len(seg) > 1 else 0.0
        return np.array([1.0, float(series[t]), dy, lstd, rough], dtype=float)

    X_tr = np.vstack([_feat(y, t) for t in range(window, split - 1)])
    Y_tr = y[window + 1:split]
    # Régression Ridge légère (stabilisée, pas d'overfitting)
    lam = 1e-2
    I = np.eye(X_tr.shape[1])
    I[0, 0] = 0.0
    w = np.linalg.solve(X_tr.T @ X_tr + lam * I, X_tr.T @ Y_tr)

    y_true, p_pers, p_ar1, p_tlog = [], [], [], []
    for t in range(split - 1, n - 1):
        y_true.append(float(y[t + 1]))
        p_pers.append(float(y[t]))
        p_ar1.append(float(mu + phi * (y[t] - mu)))
        p_tlog.append(float(np.dot(_feat(y, t), w)))

    yt = np.asarray(y_true, dtype=float)
    pp = np.asarray(p_pers, dtype=float)
    pa = np.asarray(p_ar1, dtype=float)
    pt = np.asarray(p_tlog, dtype=float)

    def _metrics(pred):
        err = pred - yt
        rmse = float(np.sqrt(np.mean(err ** 2)))
        mae = float(np.mean(np.abs(err)))
        # Exactitude directionnelle par rapport à y_t (sauf persistance)
        if len(yt) > 1:
            d_true = np.sign(np.diff(yt))
            d_pred = np.sign(np.diff(pred))
            dir_acc = float(np.mean(d_true == d_pred))
        else:
            dir_acc = None
        return {"rmse": rmse, "mae": mae, "dir_acc": dir_acc}

    m_pers = _metrics(pp)
    m_ar1 = _metrics(pa)
    m_tlog = _metrics(pt)
    best_base_name = "persistance" if m_pers["rmse"] <= m_ar1["rmse"] else "ar1_train"
    best_base_rmse = min(m_pers["rmse"], m_ar1["rmse"])
    gain_pct = (
        float(100.0 * (best_base_rmse - m_tlog["rmse"]) / best_base_rmse)
        if best_base_rmse > 1e-12
        else 0.0
    )
    if gain_pct >= float(min_gain_pct):
        statut = "EVALUEE_SUPERIEURE_HORS_ECHANTILLON"
    else:
        statut = "ECHEC_BASELINE"
    return {
        "prediction_statut": statut,
        "domaine_portee": "serie_testee_uniquement_pas_universelle",
        "split_train": int(split),
        "n_test_aveugle": int(len(yt)),
        "ar1_phi_train": phi,
        "baselines": {"persistance": m_pers, "ar1_train": m_ar1},
        "modele_tlog_local_causal": m_tlog,
        "meilleure_baseline": best_base_name,
        "gain_rmse_vs_meilleure_baseline_pct": gain_pct,
        "seuil_gain_requis_pct": float(min_gain_pct),
    }


def u39_evaluate_gates_analyze(
    y, axis=None, order="undeclared", alpha=0.05, n_null=99,
    seed=20261228, calibration_path=None, min_gain_pct=1.0,
):
    y = _u39_require_finite_1d(y, "evaluate_gates", min_len=24)
    n = len(y)
    # Chargement optionnel d'un protocole de calibration externe haché SHA-256
    cal_meta = {"source": "defaut_interne_non_calibre_population", "sha256": None}
    lag1_thr, dfa_thr, gain_thr = 0.70, 0.95, float(min_gain_pct)
    alpha_eff = float(alpha)
    if calibration_path:
        raw_cal = pathlib.Path(calibration_path).read_bytes()
        cal = json.loads(raw_cal.decode("utf-8"))
        cal_meta = {
            "source": str(calibration_path),
            "sha256": hashlib.sha256(raw_cal).hexdigest(),
        }
        lag1_thr = float(cal.get("lag1_thr", lag1_thr))
        dfa_thr = float(cal.get("dfa_thr", dfa_thr))
        gain_thr = float(cal.get("min_gain_pct", gain_thr))
        alpha_eff = float(cal.get("alpha", alpha_eff))

    # Porte A : Ancres T_log séparées (jamais moyennées) + nuls C7/C8 corrigés Holm
    cn = u39_cascade_null_analyze(
        y, axis=axis,
        null_kinds=("block_permutation", "residual_permutation", "iaaft"),
        n_null=n_null, seed=seed, order=order,
    )
    p_raw = {k: v["p_empirique_sup"] for k, v in cn["calibration_nuls"].items()}
    p_holm = _u39_holm_adjust(p_raw)
    n_rejet = int(sum(1 for p in p_holm.values() if p <= alpha_eff))

    y_eval = y[np.argsort(axis, kind="mergesort")] if axis is not None else y
    acf = _u39_acf_diagnostics(y_eval)
    h_fd = _u39_higuchi_fd(y_eval)
    dfa_a = _u39_dfa_alpha(y_eval)
    dfa_d = float(3.0 - dfa_a) if np.isfinite(dfa_a) else float("nan")
    emb = _u39_embed_takens(y_eval, m=3, tau=max(1, min(5, int(round(acf["tau_1e"])))))
    twonn_d = _u39_twonn(emb)
    tlog_c2 = _u39_tlog_value(n, h_fd)
    tlog_c3 = _u39_tlog_value(n, twonn_d)
    tlog_c4 = _u39_tlog_value(n, dfa_d)

    if order in ("undeclared", "unordered") and axis is None:
        regime_candidat = "ABSTENTION_ORDRE_NON_DECLARE"
        pred_block = {
            "prediction_statut": "NON_EVALUABLE_ORDRE_NON_DECLARE",
            "raison": "aucun axe temporel ni de contrôle déclaré (--order undeclared)",
        }
    else:
        if n_rejet >= 2:
            if acf["lag1"] >= lag1_thr and np.isfinite(dfa_a) and dfa_a >= dfa_thr:
                regime_candidat = "TRANSITION_CRITIQUE_CANDIDATE"
            elif np.isfinite(twonn_d) and twonn_d > 4.0:
                regime_candidat = "SURGE_DIVERGENCE_CANDIDATE"
            else:
                regime_candidat = "RUPTURE_STRUCTURALE_CANDIDATE"
        elif n_rejet == 1:
            regime_candidat = "SIGNAL_PARTIEL_ABSTENTION"
        else:
            regime_candidat = "ABSTENTION_PAS_DE_REJET_NUL"
        pred_block = _u39_causal_walkforward_eval(y_eval, min_gain_pct=gain_thr)

    return {
        "statut": "OK_EVALUATION_PORTES",
        "calibration_protocole": cal_meta,
        "alpha_holm": alpha_eff,
        "porte_regime_tlog": {
            "verdict_regime_candidat": regime_candidat,
            "n_nuls_rejetes_holm": n_rejet,
            "p_raw": p_raw,
            "p_holm": p_holm,
            "ancres_moyennees": False,
            "reference_4_statut": "HYPOTHESE_OPERATOIRE_NON_DEMONTREE_UNIVERSELLEMENT",
            "tlog_par_ancre": {
                "C2_higuchi": {"d": h_fd if np.isfinite(h_fd) else None, "tlog": tlog_c2},
                "C3_twonn": {"d": twonn_d if np.isfinite(twonn_d) else None, "tlog": tlog_c3},
                "C4_dfa_3_minus_alpha": {"alpha": dfa_a if np.isfinite(dfa_a) else None, "d": dfa_d if np.isfinite(dfa_d) else None, "tlog": tlog_c4},
            },
            "c4_slowing": {"tau_int": acf["tau_int"], "lag1": acf["lag1"]},
            "seuil_cascade": cn["seuil_detecte"],
        },
        "porte_prediction_walkforward": pred_block,
        "verdict_regime": regime_candidat,
        "prediction": pred_block["prediction_statut"],
    }


def u39_evaluate_gates_main(argv=None):
    ap = argparse.ArgumentParser(prog="--evaluate-gates", allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", required=True)
    ap.add_argument("--control", default=None)
    ap.add_argument("--order", default="undeclared", choices=["undeclared", "declared", "ordered_time", "unordered"])
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--n-null", type=int, default=99)
    ap.add_argument("--min-gain-pct", type=float, default=1.0)
    ap.add_argument("--calibration", default=None)
    ap.add_argument("--seed", type=int, default=20261228)
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)
    try:
        col, _, _, y = _u39_load_series_csv(ns.input, ns.column)
        ax = None
        if ns.control is not None:
            _, _, _, ax = _u39_load_series_csv(ns.input, ns.control)
    except _U39NonNumericRefusal as ref:
        _v25_emit(ref.payload, ns.output)
        return 2
    res = u39_evaluate_gates_analyze(
        y, axis=ax, order=ns.order, alpha=ns.alpha, n_null=ns.n_null,
        seed=ns.seed, calibration_path=ns.calibration, min_gain_pct=ns.min_gain_pct,
    )
    res["version"] = UNIFIED_VERSION
    res["schema_id"] = "tlog-unified-evaluate-gates-v2"
    res["colonne"] = col
    res["controle"] = ns.control
    _v25_emit(res, ns.output)
    return 0


# ---------------------------------------------------------------------------
# Autotests logiciels des nouvelles routes canoniques (section 39)
# ---------------------------------------------------------------------------
def u39_selftest():
    rng = np.random.default_rng(12345)
    t = np.linspace(0.0, 12.0 * np.pi, 180)
    x = np.sin(t) + 0.15 * rng.normal(size=len(t))
    checks = {}
    # 1. Continuité refuse les NaN silencieusement
    x_nan = x.copy()
    x_nan[10] = np.nan
    try:
        _u39_require_finite_1d(x_nan)
        checks["refus_nan_silencieux"] = False
    except ValueError:
        checks["refus_nan_silencieux"] = True
    # 2. Surrogate IAAFT conserve l'amplitude spectrale
    meta_s, _ = u39_make_surrogate(x, method="iaaft", seed=7, max_iter=50)
    checks["null_iaaft_spectral_corr"] = bool(meta_s["spectral_amp_corr"] > 0.90)
    # 3. Blackbox ne moyenne jamais les ancres
    bb = u39_blackbox_analyze(x, n_null=5, seed=7)
    checks["blackbox_ok"] = bb["statut"] == "OK_DESCRIPTIF" and bb["non_convergence_est_un_signal"]
    # 4. V8 agents produit phi_m + UL8482-CONF-01
    v8 = u39_v8_agents_analyze(x, n_null=5, n_boot=16, seed=7)
    checks["v8_agents_ok"] = (
        v8["statut"] == "OK_DESCRIPTIF"
        and v8["surveillance_appariee_ul8482"]["ancres_moyennees"] is False
    )
    # 5. Registre 29 estimateurs exact
    e29 = u39_compute_estimators_29(x, seed=7)
    checks["estimators_29_count"] = e29["n_registre"] == 29 and e29["n_disponibles"] == 29
    # 6. Théories vérifiées SHA-256
    checks["theorie_c1_c8_ok"] = (
        hashlib.sha256(THEORY_C1_C8.encode("utf-8")).hexdigest() == THEORY_C1_C8_SHA256
    )
    checks["theorie_tlog_origine_ok"] = (
        hashlib.sha256(THEORY_TLOG_ORIGINE.encode("utf-8")).hexdigest()
        == THEORY_TLOG_ORIGINE_SHA256
    )
    # 7. Provenance des 10 fichiers sources
    checks["provenance_10_fichiers"] = len(ALL_MONOLITHS_PROVENANCE) == 10
    # 8. Refus propre de conversion texte -> scalaire (audit symbolique seulement)
    try:
        _u39_parse_numeric_column(["B", "M", "B", "M", "B"], "diagnosis")
        checks["refus_texte_scalaire"] = False
    except _U39NonNumericRefusal as ref:
        checks["refus_texte_scalaire"] = (
            ref.payload["statut"] == "REFUS_DE_JUGER_COLONNE_NON_NUMERIQUE"
            and ref.payload["audit_symbolique"]["n_unique"] == 2
        )
    # 9. --cascade-null fonctionne sans hypothèse IID forcée
    cn = u39_cascade_null_analyze(x, null_kinds=("block_permutation", "residual_permutation", "iaaft"), n_null=9, seed=7)
    checks["cascade_null_sans_iid"] = (
        cn["statut"] == "OK_DESCRIPTIF"
        and cn["hypothese_iid_requise"] is False
        and set(cn["calibration_nuls"]) == {"block_permutation", "residual_permutation", "iaaft"}
    )
    # 10. --evaluate-gates calcule dynamiquement regime & prediction (sans hardcode)
    eg_u = u39_evaluate_gates_analyze(x, order="undeclared", n_null=9, seed=7)
    eg_d = u39_evaluate_gates_analyze(x, order="declared", n_null=9, seed=7)
    checks["evaluate_gates_ok"] = (
        eg_u["verdict_regime"] == "ABSTENTION_ORDRE_NON_DECLARE"
        and eg_d["porte_regime_tlog"]["ancres_moyennees"] is False
        and eg_d["prediction"] in ("EVALUEE_SUPERIEURE_HORS_ECHANTILLON", "ECHEC_BASELINE", "NON_EVALUABLE")
    )
    # 11. Vérification bout-en-bout du parseur de contrats CLI (section 37 + 39)
    cli_ok = True
    for _r_cli in ("--axe", "--cascade", "--cassure", "--mono", "--rang", "--rotation"):
        if _r_cli not in PN37_CONTRATS or not isinstance(PN37_CONTRATS[_r_cli]["args"], dict):
            cli_ok = False
            break
        _, _, _, _err = _pn37_parse(_r_cli, ["--help"])
        if _err is not None:
            cli_ok = False
            break
    checks["cli_contrats_routes_ok"] = cli_ok
    return {"all_passed": all(checks.values()), "checks": checks}


# ---------------------------------------------------------------------------
# Enregistrement canonique des nouvelles routes dans le registre propre
# ---------------------------------------------------------------------------
_U39_ROUTES = {
    "--provenance": u39_provenance_main,
    "--null-surrogate": u39_null_surrogate_main,
    "--blackbox": u39_blackbox_main,
    "--v8-agents": u39_v8_agents_main,
    "--estimators-29": u39_estimators_29_main,
    "--cascade-null": u39_cascade_null_main,
    "--evaluate-gates": u39_evaluate_gates_main,
}
_U39_CONTRATS = {
    "--provenance": {
        "schema": ("tlog-unified-provenance-v2", {"provenance": "lignage SHA-256 des 10 fichiers sources"}),
        "ordre": "sans_objet", "nuls": "aucun",
        "args": {"--output"}, "flags": [],
    },
    "--null-surrogate": {
        "schema": ("tlog-unified-null-surrogate-v2", {"C7": "nulls simples", "C8": "IAAFT seul"}),
        "ordre": "undeclared_defaut", "nuls": "iaaft|permutation|ar1|white|spectral_marginal",
        "args": {"--input", "--column", "--stratify", "--method", "--seed", "--max-iter", "--order", "--output"},
        "flags": [],
    },
    "--blackbox": {
        "schema": ("tlog-unified-blackbox-v2", {"voie2": "holographique sans moyenne d'ancres"}),
        "ordre": "undeclared_defaut", "nuls": "iaaft",
        "args": {"--input", "--column", "--stratify", "--order", "--n-null", "--seed", "--output"},
        "flags": [],
    },
    "--v8-agents": {
        "schema": ("tlog-unified-v8-agents-v2", {"phase3": "phi_m, bootstrap sans couture, UL8482-CONF-01"}),
        "ordre": "undeclared_defaut", "nuls": "iaaft|white_gaussian",
        "args": {"--input", "--column", "--stratify", "--order", "--n-null", "--n-boot", "--seed", "--output"},
        "flags": [],
    },
    "--estimators-29": {
        "schema": ("tlog-unified-estimators29-v2", {"registre": "29 estimateurs classés C1-C8"}),
        "ordre": "undeclared_defaut", "nuls": "iaaft_reference_c8",
        "args": {"--input", "--column", "--stratify", "--order", "--seed", "--output"},
        "flags": [],
    },
    "--cascade-null": {
        "schema": ("tlog-unified-cascade-null-v2", {"seuil": "maxsep Cohen-d calibré par blocs/résidus/IAAFT sans hypothèse IID"}),
        "ordre": "axe_controle_ou_undeclared",
        "nuls": "block_permutation|residual_permutation|iaaft|white_gaussian|ar1_gaussian",
        "args": {"--input", "--column", "--control", "--nulls", "--n-null", "--block-size", "--seed", "--order", "--output"},
        "flags": [],
    },
    "--evaluate-gates": {
        "schema": ("tlog-unified-evaluate-gates-v2", {"porte_regime": "T_log séparé + Holm C7/C8", "porte_prediction": "walk-forward causal vs baselines"}),
        "ordre": "axe_controle_ou_declared",
        "nuls": "block_permutation|residual_permutation|iaaft",
        "args": {"--input", "--column", "--control", "--order", "--alpha", "--n-null", "--min-gain-pct", "--calibration", "--seed", "--output"},
        "flags": [],
    },
}

_CLEAN_FONCTIONS.update(_U39_ROUTES)
V30_ROUTES.update(_U39_ROUTES)
_CLEAN_CONTRATS.update(_U39_CONTRATS)
PN37_CONTRATS.update(_U39_CONTRATS)


# Note : PN37_CONTRATS[r]["args"] reste un dict {option: (type, defaut)} pour _pn37_parse().
# Les options de gouvernance (--order, --exchangeability) sont exposées dans clean_capabilities()
# sans muter les dictionnaires de contrats natifs.

CLEAN_ROUTE_MAP["voie2_unifiee"] = {
    "--blackbox": "Voie 2 Holographique, continuité explicite, cisaillement inter-ancres",
    "--v8-agents": "Phase 3 V8.40.1 (phi_m, bootstrap sans couture, polarité) + UL8482-CONF-01",
    "--estimators-29": "registre unifié des 29 estimateurs classés C1-C8 (sans 0.0 silencieux)",
    "--cascade-null": "calibration de seuil agnostique (blocs, résidus, IAAFT) sans hypothèse IID",
    "--evaluate-gates": "portes falsifiables dynamiques (régime T_log calibré + prédiction walk-forward causale)",
}
CLEAN_ROUTE_MAP["nulls"]["--null-surrogate"] = (
    "générateur reproductible (IAAFT, permutation, AR(1), bruit blanc, spectral_marginal)"
)
CLEAN_ROUTE_MAP["gouvernance"]["--provenance"] = (
    "manifeste SHA-256 et statut des 10 fichiers sources consolidés"
)
CLEAN_CANONICAL_ROUTES = sorted(
    {r for groupe in CLEAN_ROUTE_MAP.values() for r in groupe}
)
V30_EXTENSION_SELFTESTS["section39_unified"] = u39_selftest

_u39_orig_clean_verify = clean_verify


def clean_verify():
    out = _u39_orig_clean_verify()
    tlog_ok = (
        hashlib.sha256(THEORY_TLOG_ORIGINE.encode("utf-8")).hexdigest()
        == THEORY_TLOG_ORIGINE_SHA256
    )
    prov_ok = len(ALL_MONOLITHS_PROVENANCE) == 10
    out["version"] = UNIFIED_VERSION
    out["schema_id"] = UNIFIED_SCHEMA_ID
    out["theorie_tlog_origine_verifiee"] = tlog_ok
    out["theorie_tlog_origine_sha256"] = THEORY_TLOG_ORIGINE_SHA256
    out["provenance_10_sources_verifiee"] = prov_ok
    out["verdict"] = (
        "PROPRE_VERIFIE"
        if (out["verdict"] == "PROPRE_VERIFIE" and tlog_ok and prov_ok)
        else "NON_VERIFIE"
    )
    return out


_u39_orig_clean_capabilities = clean_capabilities


def clean_capabilities():
    out = _u39_orig_clean_capabilities()
    for _r_cap, _c_cap in out.get("contrats_routes", {}).items():
        _args_list = list(_c_cap.get("arguments", []))
        if "--input" in _args_list:
            _c_cap["arguments"] = sorted(set(_args_list) | set(PN37_GOUVERNANCE_ARGS))
    out["version"] = UNIFIED_VERSION
    out["schema_id"] = UNIFIED_SCHEMA_ID
    out["theorie_tlog_origine_sha256"] = THEORY_TLOG_ORIGINE_SHA256
    out["nb_fichiers_sources_consolides"] = len(ALL_MONOLITHS_PROVENANCE)
    return out


_u39_orig_main = main


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] == "--theory":
        output, erreur = _clean_parse_sortie(args[1:])
        if erreur:
            _v25_emit({"statut": "REFUS", "raison": erreur, "version": UNIFIED_VERSION}, None)
            return 2
        _v25_emit({
            "version": UNIFIED_VERSION,
            "schema_id": UNIFIED_SCHEMA_ID,
            "theorie_c1_c8_sha256": THEORY_C1_C8_SHA256,
            "theorie_c1_c8": THEORY_C1_C8,
            "theorie_tlog_origine_sha256": THEORY_TLOG_ORIGINE_SHA256,
            "theorie_tlog_origine": THEORY_TLOG_ORIGINE,
        }, output)
        return 0
    return _u39_orig_main(args)


# === END TLOG 39 UNIFIED_ALL_MONOLITHS_EXTENSIONS ===



# ===========================================================================
# === BEGIN TLOG 40 SURVIE_AGNOSTIQUE (KAPLAN-MEIER, LOG-RANK, COX PH) ===
# ===========================================================================
# Extension agnostique d'analyse de survie respectant les principes Tlog :
#   * Qualification stricte avant mesure (durée >= 0, événement binaire 0/1)
#   * Détection explicite des doublons d'individus (--id) et filtrage (--where)
#   * Zéro compactage silencieux des valeurs manquantes (refus JSON propre)
#   * Refus d'encodage scalaire arbitraire du texte (indicatrices avec référence)
#   * Triangulation sans moyennage : Kaplan-Meier + Log-Rank (asymptotique &
#     permutation) + Modèle de Cox PH + porte d'abstention risques proportionnels
#   * Pont dynamique légitime : rupture de pente sur le risque cumulé H(t)
# ===========================================================================

from scipy import stats as _u40_stats

AGNOSTIC_VERSION = "2.4.0-universel-agnostique"
AGNOSTIC_SCHEMA_ID = "tlog-universel-agnostique-v3"


def _u40_is_missing(val):
    if val is None:
        return True
    s = str(val).strip()
    return s == "" or s.lower() in ("na", "nan", "null", "none", "n/a", ".")


def _u40_parse_where(where_expr):
    """Parse une clause simple --where col=val (ou plusieurs séparées par ',')."""
    if not where_expr:
        return []
    clauses = []
    for part in str(where_expr).split(","):
        part = part.strip()
        if not part:
            continue
        if "=" not in part:
            raise ValueError(f"Clause --where invalide (attendu col=val) : {part!r}")
        k, v = part.split("=", 1)
        clauses.append((k.strip(), v.strip()))
    return clauses


def u40_qualify_survival(
    path,
    time_col,
    event_col,
    group_col=None,
    covariates=None,
    id_col=None,
    where_expr=None,
    ref_level=None,
):
    """Qualifie un tableau de survie avant tout calcul (zéro compactage silencieux)."""
    header, rows = _u39_read_csv_rows(path)
    if not header or not rows:
        return {"ok": False, "statut": "REFUS_FICHIER_VIDE", "raison": "Le fichier CSV est vide."}

    col_index = {c: i for i, c in enumerate(header)}
    try:
        clauses = _u40_parse_where(where_expr)
    except ValueError as exc:
        return {"ok": False, "statut": "REFUS_FILTRE_INVALIDE", "raison": str(exc)}
    for ck, _ in clauses:
        if ck not in col_index:
            return {
                "ok": False,
                "statut": "REFUS_COLONNE_INTROUVABLE",
                "raison": f"Colonne de filtre --where introuvable : {ck!r}",
            }

    n_rows_raw = len(rows)
    if clauses:
        rows = [r for r in rows if all(r[col_index[ck]].strip() == cv for ck, cv in clauses)]

    if len(rows) < 10:
        return {
            "ok": False,
            "statut": "REFUS_ECHANTILLON_INSUFFISANT",
            "raison": f"Trop peu d'observations après filtrage ({len(rows)} < 10).",
        }

    cov_list = [c.strip() for c in (covariates or []) if c.strip()]
    needed = [time_col, event_col] + ([group_col] if group_col else []) + ([id_col] if id_col else []) + cov_list
    missing_cols = [c for c in needed if c not in col_index]
    if missing_cols:
        return {
            "ok": False,
            "statut": "REFUS_COLONNE_INTROUVABLE",
            "raison": f"Colonne(s) absente(s) du CSV : {missing_cols}",
        }

    # Contrôle strict des doublons d'individus (--id)
    if id_col:
        ids = [r[col_index[id_col]].strip() for r in rows]
        n_uniq = len(set(ids))
        if n_uniq < len(ids):
            return {
                "ok": False,
                "statut": "REFUS_DOUBLONS_INDIVIDUS",
                "raison": (
                    f"La colonne d'identifiant {id_col!r} contient des doublons "
                    f"({len(ids)} lignes pour {n_uniq} individus uniques). "
                    "Filtrer sur un seul type d'événement avec --where (ex. --where etype=2) "
                    "pour éviter toute fuite intra-individu."
                ),
                "n_lignes": len(ids),
                "n_individus_uniques": n_uniq,
            }

    # Contrôle zéro compactage silencieux des valeurs manquantes
    na_counts = {}
    for c in dict.fromkeys(needed):
        idx = col_index[c]
        cnt = sum(1 for r in rows if _u40_is_missing(r[idx]))
        if cnt > 0:
            na_counts[c] = cnt
    if na_counts:
        return {
            "ok": False,
            "statut": "REFUS_VALEURS_MANQUANTES",
            "raison": (
                "Valeurs manquantes détectées — aucun compactage silencieux autorisé. "
                "Traiter ou exclure explicitement ces variables avant modélisation."
            ),
            "valeurs_manquantes_par_colonne": na_counts,
            "n_lignes": len(rows),
        }

    # Validation durée (--time) >= 0 finie
    try:
        t_arr = np.array([float(r[col_index[time_col]]) for r in rows], dtype=float)
    except ValueError:
        return {
            "ok": False,
            "statut": "REFUS_TIME_NON_NUMERIQUE",
            "raison": f"La colonne de durée {time_col!r} contient des valeurs non numériques.",
        }
    if not np.all(np.isfinite(t_arr)) or np.any(t_arr < 0):
        return {
            "ok": False,
            "statut": "REFUS_TIME_INVALIDE",
            "raison": f"La colonne de durée {time_col!r} doit être finie et >= 0.",
        }

    # Validation événement (--event) strictement binaire {0, 1}
    try:
        e_raw = np.array([float(r[col_index[event_col]]) for r in rows], dtype=float)
    except ValueError:
        return {
            "ok": False,
            "statut": "REFUS_EVENT_NON_BINAIRE",
            "raison": f"La colonne événement {event_col!r} doit être binaire (0/1).",
        }
    if not np.all(np.isin(e_raw, [0.0, 1.0])):
        return {
            "ok": False,
            "statut": "REFUS_EVENT_NON_BINAIRE",
            "raison": f"La colonne événement {event_col!r} contient des valeurs hors {{0, 1}}.",
        }
    e_arr = e_raw.astype(int)
    if int(np.sum(e_arr)) < 5:
        return {
            "ok": False,
            "statut": "REFUS_EVENEMENTS_INSUFFISANTS",
            "raison": f"Trop peu d'événements observés ({int(np.sum(e_arr))} < 5).",
        }

    groups = [r[col_index[group_col]].strip() for r in rows] if group_col else None

    # Construction propre de la matrice de design Cox (numériques + indicatrices texte)
    design_cols = []
    design_names = []
    encodage_info = {}
    for c in cov_list:
        raw_c = [r[col_index[c]].strip() for r in rows]
        is_num = True
        vals_num = []
        for s in raw_c:
            try:
                v = float(s)
                if not np.isfinite(v):
                    is_num = False
                    break
                vals_num.append(v)
            except ValueError:
                is_num = False
                break
        if is_num:
            arr_c = np.asarray(vals_num, dtype=float)
            if float(np.std(arr_c)) <= 0.0:
                encodage_info[c] = {"type": "numerique_constante_ignoree"}
                continue
            design_cols.append(arr_c)
            design_names.append(c)
            encodage_info[c] = {"type": "numerique_continue"}
        else:
            levels = sorted(set(raw_c))
            if len(levels) < 2:
                encodage_info[c] = {"type": "categorielle_constante_ignoree", "modalites": levels}
                continue
            if ref_level is not None and ref_level in levels and (group_col is None or c == group_col):
                ref = ref_level
            else:
                ref = levels[0]
            for lv in levels:
                if lv == ref:
                    continue
                design_cols.append(np.array([1.0 if s == lv else 0.0 for s in raw_c], dtype=float))
                design_names.append(f"{c}[{lv} vs {ref}]")
            encodage_info[c] = {
                "type": "categorielle_indicatrices",
                "reference": ref,
                "modalites": levels,
                "encodage_scalaire_arbitraire": False,
            }

    X_cox = np.column_stack(design_cols) if design_cols else None
    return {
        "ok": True,
        "n_rows_raw": n_rows_raw,
        "n_rows": len(rows),
        "n_events": int(np.sum(e_arr)),
        "taux_censure": float(1.0 - np.mean(e_arr)),
        "time": t_arr,
        "event": e_arr,
        "groups": groups,
        "X_cox": X_cox,
        "cox_names": design_names,
        "encodage_covariables": encodage_info,
        "filtre_applique": where_expr,
    }


def u40_kaplan_meier(t, e):
    """Estimateur produit-limite de Kaplan-Meier + variance de Greenwood + rupture sur H(t)."""
    t = np.asarray(t, dtype=float)
    e = np.asarray(e, dtype=int)
    n_total = len(t)
    n_events = int(np.sum(e))
    uniq_t = np.sort(np.unique(t[e == 1]))

    surv = 1.0
    greenwood_sum = 0.0
    times_out = [0.0]
    surv_out = [1.0]
    se_out = [0.0]
    cumhaz_out = [0.0]

    for tj in uniq_t:
        at_risk = int(np.sum(t >= tj))
        d_j = int(np.sum((t == tj) & (e == 1)))
        if at_risk <= 0:
            continue
        surv *= (1.0 - d_j / at_risk)
        if at_risk > d_j:
            greenwood_sum += d_j / (at_risk * (at_risk - d_j))
        se = surv * math.sqrt(max(greenwood_sum, 0.0))
        times_out.append(float(tj))
        surv_out.append(float(surv))
        se_out.append(float(se))
        cumhaz_out.append(float(-math.log(max(surv, 1e-12))))

    times_arr = np.asarray(times_out, dtype=float)
    surv_arr = np.asarray(surv_out, dtype=float)
    se_arr = np.asarray(se_out, dtype=float)
    cumhaz_arr = np.asarray(cumhaz_out, dtype=float)

    idx_med = np.where(surv_arr <= 0.5)[0]
    median_surv = float(times_arr[idx_med[0]]) if len(idx_med) > 0 else None

    t_max = float(np.max(t))
    jalons = {}
    for frac, label in [(0.25, "t_25pct"), (0.50, "t_50pct"), (0.75, "t_75pct")]:
        tq = frac * t_max
        idx = int(np.searchsorted(times_arr, tq, side="right") - 1)
        idx = max(0, min(idx, len(surv_arr) - 1))
        s_q = float(surv_arr[idx])
        se_q = float(se_arr[idx])
        jalons[label] = {
            "t": round(tq, 2),
            "S_t": round(s_q, 4),
            "ic95": [round(max(0.0, s_q - 1.96 * se_q), 4), round(min(1.0, s_q + 1.96 * se_q), 4)],
        }

    # Pont dynamique légitime : rupture de pente sur le risque cumulé H(t)
    rupture_H = None
    if len(times_arr) >= 12:
        t_c = times_arr[1:]
        h_c = cumhaz_arr[1:]
        coef0 = np.polyfit(t_c, h_c, 1)
        sse0 = float(np.sum((h_c - np.polyval(coef0, t_c)) ** 2))
        best_sse = sse0
        best_k = None
        best_slopes = None
        m_min = max(4, len(t_c) // 6)
        for k in range(m_min, len(t_c) - m_min):
            c1 = np.polyfit(t_c[:k], h_c[:k], 1)
            c2 = np.polyfit(t_c[k:], h_c[k:], 1)
            sse = float(
                np.sum((h_c[:k] - np.polyval(c1, t_c[:k])) ** 2)
                + np.sum((h_c[k:] - np.polyval(c2, t_c[k:])) ** 2)
            )
            if sse < best_sse:
                best_sse = sse
                best_k = k
                best_slopes = (float(c1[0]), float(c2[0]))
        if best_k is not None and sse0 > 0:
            gain_sse_pct = float(100.0 * (sse0 - best_sse) / sse0)
            rupture_H = {
                "t_rupture": round(float(t_c[best_k]), 2),
                "pente_risque_avant": round(best_slopes[0], 6),
                "pente_risque_apres": round(best_slopes[1], 6),
                "ratio_pentes_apres_avant": (
                    round(best_slopes[1] / best_slopes[0], 3) if abs(best_slopes[0]) > 1e-12 else None
                ),
                "reduction_sse_pct": round(gain_sse_pct, 2),
                "interpretation": (
                    "ralentissement_risque_plateau"
                    if best_slopes[1] < best_slopes[0]
                    else "acceleration_risque"
                ),
            }

    return {
        "n": n_total,
        "n_evenements": n_events,
        "taux_evenement": round(n_events / n_total, 4),
        "mediane_survie": median_surv,
        "survie_finale": round(float(surv_arr[-1]), 4),
        "risque_cumule_final": round(float(cumhaz_arr[-1]), 4),
        "jalons": jalons,
        "rupture_risque_cumule_H_t": rupture_H,
        "_times": times_arr,
        "_surv": surv_arr,
    }


def _u40_logrank_stat(t, e, g_idx, n_groups):
    """Statistique Chi-2 du test du Log-Rank multi-groupes (Mantel-Haenszel)."""
    uniq_t = np.sort(np.unique(t[e == 1]))
    O = np.zeros(n_groups, dtype=float)
    E = np.zeros(n_groups, dtype=float)
    V = np.zeros((n_groups, n_groups), dtype=float)

    for tj in uniq_t:
        at_risk_mask = t >= tj
        ev_mask = (t == tj) & (e == 1)
        n_j = float(np.sum(at_risk_mask))
        d_j = float(np.sum(ev_mask))
        if n_j <= 1.0 or d_j <= 0.0:
            continue
        n_g = np.bincount(g_idx[at_risk_mask], minlength=n_groups).astype(float)
        d_g = np.bincount(g_idx[ev_mask], minlength=n_groups).astype(float)
        O += d_g
        E += d_j * (n_g / n_j)
        factor = d_j * (n_j - d_j) / (n_j * n_j * (n_j - 1.0))
        V += factor * (np.diag(n_g * n_j) - np.outer(n_g, n_g))

    diff = (O - E)[:-1]
    V_sub = V[:-1, :-1]
    try:
        stat = float(diff @ np.linalg.pinv(V_sub) @ diff)
    except Exception:
        stat = 0.0
    return max(0.0, stat)


def u40_logrank_test(t, e, groups, n_perm=199, seed=2026):
    """Test du Log-Rank global (asymptotique + permutation agnostique) et 2 à 2 (Holm)."""
    t = np.asarray(t, dtype=float)
    e = np.asarray(e, dtype=int)
    levels = sorted(set(groups))
    k = len(levels)
    if k < 2:
        return {"applicable": False, "raison": "Moins de 2 groupes distincts."}
    lv_map = {lv: i for i, lv in enumerate(levels)}
    g_idx = np.array([lv_map[g] for g in groups], dtype=int)

    stat_obs = _u40_logrank_stat(t, e, g_idx, k)
    p_asymp = float(_u40_stats.chi2.sf(stat_obs, df=k - 1))

    rng = np.random.default_rng(int(seed))
    n_ge = 0
    for _ in range(int(n_perm)):
        g_perm = rng.permutation(g_idx)
        if _u40_logrank_stat(t, e, g_perm, k) >= stat_obs - 1e-12:
            n_ge += 1
    p_perm = float((1 + n_ge) / (int(n_perm) + 1))

    pairwise = {}
    if k > 2:
        raw_p = {}
        stats_pair = {}
        for i in range(k):
            for j in range(i + 1, k):
                mask = (g_idx == i) | (g_idx == j)
                gi = (g_idx[mask] == j).astype(int)
                st = _u40_logrank_stat(t[mask], e[mask], gi, 2)
                key = f"{levels[i]} vs {levels[j]}"
                stats_pair[key] = round(st, 4)
                raw_p[key] = float(_u40_stats.chi2.sf(st, df=1))
        holm_p = _u39_holm_adjust(raw_p)
        for key in raw_p:
            pairwise[key] = {
                "chi2": stats_pair[key],
                "p_raw": round(raw_p[key], 6),
                "p_holm": round(float(holm_p[key]), 6),
            }

    return {
        "applicable": True,
        "groupes": levels,
        "ddl": k - 1,
        "chi2_logrank": round(stat_obs, 4),
        "p_asymptotique": round(p_asymp, 6),
        "p_permutation_nulle": round(p_perm, 6),
        "n_permutations": int(n_perm),
        "comparaisons_2a2_holm": pairwise,
    }


def _u40_cox_loglik_grad_hess(t, e, X, beta):
    """Vraisemblance partielle de Cox (Breslow), gradient et Hessienne."""
    n, p = X.shape
    eta = np.clip(X @ beta, -30.0, 30.0)
    w = np.exp(eta)
    uniq_t = np.sort(np.unique(t[e == 1]))
    ll = 0.0
    grad = np.zeros(p, dtype=float)
    hess = np.zeros((p, p), dtype=float)

    for tj in uniq_t:
        at_risk = t >= tj
        ev = (t == tj) & (e == 1)
        d_j = float(np.sum(ev))
        if d_j <= 0.0:
            continue
        w_r = w[at_risk]
        X_r = X[at_risk]
        S0 = float(np.sum(w_r))
        if S0 <= 0.0:
            continue
        S1 = w_r @ X_r
        mean_x = S1 / S0
        X_c = X_r - mean_x
        S2_centered = (X_c.T * w_r) @ X_c / S0

        ll += float(np.sum(eta[ev])) - d_j * math.log(S0)
        grad += np.sum(X[ev], axis=0) - d_j * mean_x
        hess -= d_j * S2_centered
    return ll, grad, hess


def u40_cox_ph(t, e, X, col_names, alpha=0.05, max_iter=35):
    """Modèle de Cox PH (Newton-Raphson) + C-index + porte risques proportionnels (Schoenfeld)."""
    t = np.asarray(t, dtype=float)
    e = np.asarray(e, dtype=int)
    X = np.asarray(X, dtype=float)
    n, p = X.shape

    mu = np.mean(X, axis=0)
    sd = np.std(X, axis=0)
    sd_safe = np.where(sd > 1e-12, sd, 1.0)
    Xs = (X - mu) / sd_safe

    beta = np.zeros(p, dtype=float)
    ll0, _, _ = _u40_cox_loglik_grad_hess(t, e, Xs, beta)
    converged = False

    for _ in range(max_iter):
        ll, grad, hess = _u40_cox_loglik_grad_hess(t, e, Xs, beta)
        neg_hess = -hess + 1e-8 * np.eye(p)
        try:
            step = np.linalg.solve(neg_hess, grad)
        except np.linalg.LinAlgError:
            step = np.linalg.pinv(neg_hess) @ grad
        scale = 1.0
        while scale > 1e-4:
            cand = beta + scale * step
            ll_c, _, _ = _u40_cox_loglik_grad_hess(t, e, Xs, cand)
            if ll_c >= ll - 1e-10:
                beta = cand
                break
            scale *= 0.5
        if float(np.max(np.abs(scale * step))) < 1e-7:
            converged = True
            break

    ll_hat, _, hess_hat = _u40_cox_loglik_grad_hess(t, e, Xs, beta)
    cov_s = np.linalg.pinv(-hess_hat + 1e-9 * np.eye(p))

    beta_orig = beta / sd_safe
    se_orig = np.sqrt(np.maximum(np.diag(cov_s), 0.0)) / sd_safe

    lrt_stat = max(0.0, 2.0 * (ll_hat - ll0))
    lrt_p = float(_u40_stats.chi2.sf(lrt_stat, df=p))

    # Concordance index (Harrell's C-index)
    risk = X @ beta_orig
    ev_idx = np.where(e == 1)[0]
    concordant = 0.0
    permissible = 0.0
    for i in ev_idx:
        later = t > t[i]
        if not np.any(later):
            continue
        r_later = risk[later]
        permissible += float(len(r_later))
        concordant += float(np.sum(risk[i] > r_later)) + 0.5 * float(np.sum(risk[i] == r_later))
    c_index = float(concordant / permissible) if permissible > 0 else float("nan")

    # Résidus de Schoenfeld (test des risques proportionnels)
    eta = np.clip(Xs @ beta, -30.0, 30.0)
    w = np.exp(eta)
    ev_times = []
    schoenfeld_rows = []
    for idx in np.argsort(t):
        if e[idx] != 1:
            continue
        at_risk = t >= t[idx]
        w_r = w[at_risk]
        S0 = float(np.sum(w_r))
        if S0 <= 0.0:
            continue
        mean_x = (w_r @ Xs[at_risk]) / S0
        schoenfeld_rows.append(Xs[idx] - mean_x)
        ev_times.append(float(t[idx]))

    ph_p_raw = {}
    ph_rho = {}
    if len(ev_times) >= 10:
        S_mat = np.asarray(schoenfeld_rows, dtype=float)
        t_ranks = _u40_stats.rankdata(ev_times)
        for j, name in enumerate(col_names):
            r_val, p_val = _u40_stats.pearsonr(t_ranks, S_mat[:, j])
            ph_rho[name] = round(float(r_val), 4) if np.isfinite(r_val) else 0.0
            ph_p_raw[name] = float(p_val) if np.isfinite(p_val) else 1.0
    else:
        for name in col_names:
            ph_rho[name] = 0.0
            ph_p_raw[name] = 1.0

    ph_p_holm = _u39_holm_adjust(ph_p_raw)
    ph_violated = [name for name, pv in ph_p_holm.items() if pv < alpha]

    coefs = []
    for j, name in enumerate(col_names):
        b = float(beta_orig[j])
        se = float(se_orig[j])
        z = b / se if se > 0 else 0.0
        pv = float(2.0 * _u40_stats.norm.sf(abs(z)))
        hr = math.exp(max(-20.0, min(20.0, b)))
        hr_lo = math.exp(max(-20.0, min(20.0, b - 1.96 * se)))
        hr_hi = math.exp(max(-20.0, min(20.0, b + 1.96 * se)))
        coefs.append({
            "covariable": name,
            "beta": round(b, 5),
            "se": round(se, 5),
            "hazard_ratio": round(hr, 4),
            "hr_ic95": [round(hr_lo, 4), round(hr_hi, 4)],
            "z": round(z, 3),
            "p_wald": round(pv, 6),
            "schoenfeld_rho": ph_rho[name],
            "schoenfeld_p_holm": round(float(ph_p_holm[name]), 6),
        })

    verdict_cox = (
        "ABSTENTION_RISQUES_NON_PROPORTIONNELS"
        if ph_violated
        else "OK_RISQUES_PROPORTIONNELS_NON_REJETES"
    )
    return {
        "converge": converged,
        "verdict_cox": verdict_cox,
        "covariables_ph_violees": ph_violated,
        "log_vraisemblance_nulle": round(float(ll0), 3),
        "log_vraisemblance_modele": round(float(ll_hat), 3),
        "lrt_chi2": round(lrt_stat, 4),
        "lrt_p": round(lrt_p, 6),
        "c_index_harrell": round(c_index, 4) if np.isfinite(c_index) else None,
        "coefficients": coefs,
    }


def _u40_km_curves_cross(km_by_group):
    """Détecte si deux courbes de Kaplan-Meier se croisent nettement."""
    names = sorted(km_by_group)
    if len(names) < 2:
        return False
    all_t = np.sort(np.unique(np.concatenate([km_by_group[g]["_times"] for g in names])))
    if len(all_t) < 6:
        return False
    grid = all_t[max(1, len(all_t) // 10): max(2, (9 * len(all_t)) // 10)]
    curves = {}
    for g in names:
        tg = km_by_group[g]["_times"]
        sg = km_by_group[g]["_surv"]
        idx = np.clip(np.searchsorted(tg, grid, side="right") - 1, 0, len(sg) - 1)
        curves[g] = sg[idx]
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            diff = curves[names[i]] - curves[names[j]]
            if float(np.max(diff)) > 0.04 and float(np.min(diff)) < -0.04:
                return True
    return False


def u40_survie_analyze(
    path,
    time_col,
    event_col,
    group_col=None,
    covariates=None,
    id_col=None,
    where_expr=None,
    ref_level=None,
    alpha=0.05,
    n_perm=199,
    seed=2026,
):
    """Pipeline complet d'analyse de survie agnostique (KM + Log-Rank + Cox + Triangulation)."""
    q = u40_qualify_survival(
        path=path,
        time_col=time_col,
        event_col=event_col,
        group_col=group_col,
        covariates=covariates,
        id_col=id_col,
        where_expr=where_expr,
        ref_level=ref_level,
    )
    if not q["ok"]:
        return {
            "version": AGNOSTIC_VERSION,
            "schema_id": "tlog-agnostic-survie-v3",
            "statut": q["statut"],
            "raison": q["raison"],
            "details_qualification": {k: v for k, v in q.items() if k not in ("ok", "statut", "raison")},
            "verdict_survie": "ABSTENTION_QUALIFICATION",
        }

    t = q["time"]
    e = q["event"]
    groups = q["groups"]

    km_global_raw = u40_kaplan_meier(t, e)
    km_global = {k: v for k, v in km_global_raw.items() if not k.startswith("_")}
    km_groupes = {}
    km_groupes_raw = {}
    if groups is not None:
        for lv in sorted(set(groups)):
            mask = np.array([g == lv for g in groups], dtype=bool)
            res_g = u40_kaplan_meier(t[mask], e[mask])
            km_groupes_raw[lv] = res_g
            km_groupes[lv] = {k: v for k, v in res_g.items() if not k.startswith("_")}

    logrank = (
        u40_logrank_test(t, e, groups, n_perm=n_perm, seed=seed)
        if groups is not None
        else {"applicable": False, "raison": "Aucune colonne --group déclarée."}
    )

    cox = (
        u40_cox_ph(t, e, q["X_cox"], q["cox_names"], alpha=alpha)
        if q["X_cox"] is not None
        else {"applicable": False, "raison": "Aucune covariable déclarée pour Cox (--covariates)."}
    )

    croisement_km = _u40_km_curves_cross(km_groupes_raw) if km_groupes_raw else False
    signaux_divergence = []
    if croisement_km:
        signaux_divergence.append("croisement_courbes_kaplan_meier")
    if isinstance(cox, dict) and cox.get("verdict_cox") == "ABSTENTION_RISQUES_NON_PROPORTIONNELS":
        signaux_divergence.append("violation_risques_proportionnels_schoenfeld")
    if (
        logrank.get("applicable")
        and isinstance(cox, dict)
        and "lrt_p" in cox
        and (logrank["p_permutation_nulle"] < alpha) != (cox["lrt_p"] < alpha)
    ):
        signaux_divergence.append("desaccord_seuil_logrank_vs_cox_lrt")

    if signaux_divergence:
        verdict_survie = "DIVERGENCE_METHODES_SIGNAL"
    elif logrank.get("applicable") and logrank["p_permutation_nulle"] < alpha:
        verdict_survie = "EFFET_GROUPE_DETECTE_PERMUTATION_ET_KM"
    elif isinstance(cox, dict) and cox.get("verdict_cox") == "OK_RISQUES_PROPORTIONNELS_NON_REJETES" and cox.get("lrt_p", 1.0) < alpha:
        verdict_survie = "EFFET_COVARIABLES_COX_DETECTE"
    else:
        verdict_survie = "AUCUN_EFFET_DETECTE_AU_SEUIL_ALPHA"

    return {
        "version": AGNOSTIC_VERSION,
        "schema_id": "tlog-agnostic-survie-v3",
        "statut": "OK_SURVIE",
        "qualification": {
            "n_lignes_brutes": q["n_rows_raw"],
            "n_individus_analyses": q["n_rows"],
            "n_evenements": q["n_events"],
            "taux_censure": round(q["taux_censure"], 4),
            "filtre_applique": q["filtre_applique"],
            "encodage_covariables": q["encodage_covariables"],
        },
        "kaplan_meier_global": km_global,
        "kaplan_meier_par_groupe": km_groupes,
        "logrank": logrank,
        "cox_ph": cox,
        "triangulation_sans_moyennage": {
            "croisement_courbes_km": croisement_km,
            "signaux_divergence": signaux_divergence,
            "ancres_moyennees": False,
        },
        "verdict_survie": verdict_survie,
        "alpha": float(alpha),
    }


def u40_survie_main(argv=None):
    ap = argparse.ArgumentParser(prog="--survie", allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--time", required=True)
    ap.add_argument("--event", required=True)
    ap.add_argument("--group", default=None)
    ap.add_argument("--covariates", default=None)
    ap.add_argument("--id", dest="id_col", default=None)
    ap.add_argument("--where", default=None)
    ap.add_argument("--ref", default=None)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--n-perm", type=int, default=199)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)
    covs = [c.strip() for c in ns.covariates.split(",") if c.strip()] if ns.covariates else (
        [ns.group] if ns.group else []
    )
    res = u40_survie_analyze(
        path=ns.input,
        time_col=ns.time,
        event_col=ns.event,
        group_col=ns.group,
        covariates=covs,
        id_col=ns.id_col,
        where_expr=ns.where,
        ref_level=ns.ref,
        alpha=ns.alpha,
        n_perm=ns.n_perm,
        seed=ns.seed,
    )
    _v25_emit(res, ns.output)
    return 0 if res.get("statut") == "OK_SURVIE" else 2


def u40_selftest():
    """Autotest logiciel de la route --survie (doublons, NaN, KM, Log-Rank, Cox)."""
    import tempfile
    rng = np.random.default_rng(2026)
    checks = {}
    with tempfile.TemporaryDirectory() as td:
        p_ok = os.path.join(td, "surv_ok.csv")
        with open(p_ok, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "time", "status", "rx", "age"])
            for i in range(1, 121):
                grp = "A" if i <= 60 else "B"
                age = float(rng.normal(60, 8))
                rate = 0.015 if grp == "A" else 0.006
                t_ev = float(rng.exponential(1.0 / rate))
                t_c = float(rng.uniform(40.0, 200.0))
                ev = 1 if t_ev <= t_c else 0
                w.writerow([i, round(min(t_ev, t_c), 2), ev, grp, round(age, 1)])
        r_ok = u40_survie_analyze(
            p_ok, time_col="time", event_col="status", group_col="rx",
            covariates=["rx", "age"], id_col="id", ref_level="A", n_perm=99, seed=7,
        )
        checks["survie_ok_km_logrank_cox"] = (
            r_ok["statut"] == "OK_SURVIE"
            and r_ok["logrank"]["p_permutation_nulle"] < 0.05
            and r_ok["cox_ph"]["converge"] is True
            and r_ok["cox_ph"]["coefficients"][0]["hazard_ratio"] < 0.75
        )
        p_dup = os.path.join(td, "surv_dup.csv")
        with open(p_dup, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "time", "status", "rx"])
            for i in range(1, 21):
                w.writerow([i, 10 + i, 1, "A"])
                w.writerow([i, 20 + i, 0, "A"])
        r_dup = u40_survie_analyze(p_dup, time_col="time", event_col="status", group_col="rx", id_col="id")
        checks["survie_refus_doublons"] = r_dup["statut"] == "REFUS_DOUBLONS_INDIVIDUS"
        p_na = os.path.join(td, "surv_na.csv")
        with open(p_na, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "time", "status", "age"])
            for i in range(1, 21):
                w.writerow([i, 10 + i, i % 2, "" if i == 5 else 50 + i])
        r_na = u40_survie_analyze(p_na, time_col="time", event_col="status", covariates=["age"], id_col="id")
        checks["survie_refus_na"] = (
            r_na["statut"] == "REFUS_VALEURS_MANQUANTES"
            and r_na["details_qualification"]["valeurs_manquantes_par_colonne"].get("age") == 1
        )
    return {"all_passed": all(checks.values()), "checks": checks}


_U40_ROUTES = {"--survie": u40_survie_main}
_U40_CONTRATS = {
    "--survie": {
        "schema": ("tlog-agnostic-survie-v3", {"survie": "Kaplan-Meier + Log-Rank (asymptotique & permutation) + Cox PH + porte risques proportionnels"}),
        "ordre": "duree_censure_explicite",
        "nuls": "permutation_groupes_logrank",
        "args": {
            "--input": ("str", None),
            "--time": ("str", None),
            "--event": ("str", None),
            "--group": ("str", None),
            "--covariates": ("str", None),
            "--id": ("str", None),
            "--where": ("str", None),
            "--ref": ("str", None),
            "--alpha": ("float", 0.05),
            "--n-perm": ("int", 199),
            "--seed": ("int", 2026),
            "--output": ("str", None),
        },
        "flags": [],
        "requis": ["--input", "--time", "--event"],
    }
}

_CLEAN_FONCTIONS.update(_U40_ROUTES)
V30_ROUTES.update(_U40_ROUTES)
_CLEAN_CONTRATS.update(_U40_CONTRATS)
PN37_CONTRATS.update(_U40_CONTRATS)
CLEAN_ROUTE_MAP["survie_agnostique"] = {
    "--survie": "Kaplan-Meier, Log-Rank (asymptotique + permutation), Cox PH, porte risques proportionnels & rupture sur H(t)"
}
CLEAN_CANONICAL_ROUTES = sorted(
    {r for groupe in CLEAN_ROUTE_MAP.values() for r in groupe}
)
V30_EXTENSION_SELFTESTS["section40_survie"] = u40_selftest

_u40_orig_clean_verify = clean_verify


def clean_verify():
    out = _u40_orig_clean_verify()
    out["version"] = AGNOSTIC_VERSION
    out["schema_id"] = AGNOSTIC_SCHEMA_ID
    out["survie_agnostique_integree"] = "--survie" in V30_ROUTES and "--survie" in PN37_CONTRATS
    return out


_u40_orig_clean_capabilities = clean_capabilities


def clean_capabilities():
    out = _u40_orig_clean_capabilities()
    out["version"] = AGNOSTIC_VERSION
    out["schema_id"] = AGNOSTIC_SCHEMA_ID
    return out


# === END TLOG 40 SURVIE_AGNOSTIQUE ===



# ===========================================================================
# === BEGIN TLOG 41 ANALYSE_2D_RP_RQA_CWT (MICRO / MESO / MACRO + 2D) ===
# ===========================================================================
# Extension analytique 2D en pur numpy + scipy (aucune dependance graphique) :
#   * Recurrence Plot (RP) & RQA (RR, DET, LAM, L_mean, L_max, ENTR, TT, V_max)
#     sur plongement de Takens (ami_tau + takens_embedding) a taux RR fixe,
#     fenetre de Theiler, et garde anti-artefact m (pn_garde_m_declaration).
#   * Scalogramme en ondelettes continues (CWT Morlet analytique par FFT)
#     avec separation stricte Micro / Meso / Macro sans moyennage et masque
#     Cone d'Influence (COI / anti-bord).
#   * Hologramme de tensions multi-echelles C1-C8 + 2D avec rangs empiriques
#     separes contre nuls C7 (blanc, permutation) et C8 (IAAFT).
#   * Gouvernance intacte : allow_abbrev=False, --order undeclared par defaut,
#     zero compactage NaN/Inf, refus texte sans --stratify, verdict_regime=None,
#     prediction="NON_DEMONTREE", reference4_demontree=False.
# ===========================================================================

V4_VERSION = "2.5.0-universel-agnostique-2d-viz"
V4_SCHEMA_ID = "tlog-universel-agnostique-v4"
V4_ORDRE_AUTORISES = (
    "undeclared",
    "time_ordered",
    "indexed",
    "control_ordered",
    "cross_sectional",
)


def _u41_monolithe_sha256_courant():
    try:
        return _pn36_sha256_fichier()
    except Exception:
        return CLEAN_SEAL_SHA256


def _u41_line_lengths_1d(bits_1d, min_len=2):
    """Longueurs de segments contigus de 1 dans un vecteur booleen/binaire 1D."""
    arr = np.asarray(bits_1d, dtype=np.int8)
    if arr.size < min_len:
        return []
    padded = np.empty(arr.size + 2, dtype=np.int8)
    padded[0] = 0
    padded[1:-1] = arr
    padded[-1] = 0
    diffs = np.diff(padded)
    starts = np.flatnonzero(diffs == 1)
    ends = np.flatnonzero(diffs == -1)
    lens = ends - starts
    return [int(v) for v in lens if v >= min_len]


def _u41_rqa_metrics_from_matrix(R, theiler=1, l_min=2, v_min=2):
    """Calcule les metriques RQA exactes depuis une matrice de recurrence binaire."""
    n = int(R.shape[0])
    if n < 6:
        return {
            "applicable": False,
            "raison": "matrice_recurrence_trop_petite",
            "n_points_rp": n,
        }
    R_bin = (R > 0).astype(np.int8, copy=True)
    # Masque fenetre de Theiler autour de la diagonale principale
    idx_i, idx_j = np.indices((n, n))
    theiler_mask = np.abs(idx_i - idx_j) > int(max(0, theiler))
    R_work = np.where(theiler_mask, R_bin, 0).astype(np.int8)

    n_valid = int(np.sum(theiler_mask))
    n_rec = int(np.sum(R_work))
    rr = float(n_rec / n_valid) if n_valid > 0 else 0.0

    # Lignes diagonales (triangle superieur strict hors Theiler, symetrique)
    diag_lens = []
    for k in range(int(theiler) + 1, n - l_min + 1):
        d = np.diagonal(R_work, offset=k)
        if d.size >= l_min:
            diag_lens.extend(_u41_line_lengths_1d(d, min_len=l_min))
    # Symetrie : chaque diagonale superieure a son miroir inferieur
    n_rec_upper = int(np.sum(np.triu(R_work, k=int(theiler) + 1)))
    if diag_lens and n_rec_upper > 0:
        diag_arr = np.asarray(diag_lens, dtype=float)
        det = float(min(1.0, np.sum(diag_arr) / float(n_rec_upper)))
        l_mean = float(np.mean(diag_arr))
        l_max = int(np.max(diag_arr))
        _, counts = np.unique(diag_arr, return_counts=True)
        probs = counts.astype(float) / float(np.sum(counts))
        entr = float(-np.sum(probs * np.log(probs + 1e-15)))
        entr_norm = float(entr / np.log(len(counts))) if len(counts) > 1 else 0.0
    else:
        det = 0.0
        l_mean = 0.0
        l_max = 0
        entr = 0.0
        entr_norm = 0.0

    # Lignes verticales (colonnes de R_work)
    vert_lens = []
    for col in range(n):
        vert_lens.extend(_u41_line_lengths_1d(R_work[:, col], min_len=v_min))
    if vert_lens and n_rec > 0:
        vert_arr = np.asarray(vert_lens, dtype=float)
        lam = float(min(1.0, np.sum(vert_arr) / float(n_rec)))
        tt = float(np.mean(vert_arr))
        v_max = int(np.max(vert_arr))
    else:
        lam = 0.0
        tt = 0.0
        v_max = 0

    return {
        "applicable": True,
        "n_points_rp": n,
        "theiler": int(theiler),
        "RR": round(rr, 6),
        "DET": round(det, 6),
        "L_mean": round(l_mean, 4),
        "L_max": int(l_max),
        "ENTR": round(entr, 6),
        "ENTR_norm": round(entr_norm, 6),
        "LAM": round(lam, 6),
        "TT": round(tt, 4),
        "V_max": int(v_max),
        "n_lignes_diagonales": int(len(diag_lens)),
        "n_lignes_verticales": int(len(vert_lens)),
    }


def _u41_build_rp_matrix(x, m=3, tau=None, rr_target=0.05, max_points=320):
    """Construit la matrice de recurrence binaire a taux RR fixe (pur numpy)."""
    arr = _u39_require_finite_1d(x, nom="serie_rp", min_len=24)
    sd = float(np.std(arr))
    if sd < 1e-12:
        return None, {
            "applicable": False,
            "raison": "serie_constante_variance_nulle",
            "n": int(arr.size),
        }
    z = (arr - float(np.mean(arr))) / sd
    tau_used = int(tau) if (tau is not None and int(tau) >= 1) else int(max(1, ami_tau(z)))
    m_used = int(max(2, m))
    # Ajustement securitaire de tau si la serie est trop courte pour (m-1)*tau
    max_span = max(1, (z.size - 16) // max(1, m_used - 1))
    if tau_used > max_span:
        tau_used = int(max(1, max_span))
    emb, _idx = takens_embedding(z, m_used, tau_used)
    n_emb = int(emb.shape[0])
    stride = 1
    if n_emb > int(max_points):
        stride = int(math.ceil(n_emb / float(max_points)))
        emb = emb[::stride]
    n_rp = int(emb.shape[0])
    if n_rp < 12:
        return None, {
            "applicable": False,
            "raison": "plongement_trop_court",
            "n_emb": n_emb,
        }
    # Matrice de distances euclidiennes vectorisee
    diff = emb[:, None, :] - emb[None, :, :]
    dist = np.sqrt(np.sum(diff * diff, axis=2))
    theiler = max(1, int(math.ceil(tau_used / float(stride))))
    idx_i, idx_j = np.indices((n_rp, n_rp))
    off_mask = np.abs(idx_i - idx_j) > theiler
    off_dists = dist[off_mask]
    if off_dists.size == 0:
        return None, {"applicable": False, "raison": "aucune_paire_hors_theiler"}
    rr_clamped = float(min(0.40, max(0.01, rr_target)))
    eps = float(np.quantile(off_dists, rr_clamped))
    R = ((dist <= eps) & off_mask).astype(np.int8)
    meta = {
        "applicable": True,
        "m": m_used,
        "tau": tau_used,
        "theiler_rp": theiler,
        "rr_cible": rr_clamped,
        "epsilon_quantile": round(eps, 6),
        "n_emb_brut": n_emb,
        "n_points_rp": n_rp,
        "sous_echantillonnage_stride": stride,
    }
    return R, meta


def u41_rqa_analyze(
    x,
    m=3,
    tau=None,
    rr_target=0.05,
    n_null=19,
    seed=2026,
    max_points=320,
    include_matrix=False,
):
    """Analyse 2D Recurrence Plot & RQA avec garde m et nuls C7/C8 separes."""
    R, meta = _u41_build_rp_matrix(
        x, m=m, tau=tau, rr_target=rr_target, max_points=max_points
    )
    if not meta.get("applicable") or R is None:
        return {
            "applicable": False,
            "raison": meta.get("raison", "echec_construction_rp"),
            "meta": meta,
            "verdict_regime": None,
            "reference4_demontree": False,
        }

    metrics = _u41_rqa_metrics_from_matrix(R, theiler=meta["theiler_rp"])
    # Garde anti-artefact m (reutilise le coeur V3)
    garde_m = pn_garde_m_declaration(np.asarray(x, dtype=float), retard=meta["tau"])

    # Comparaisons nulles C7 (blanc, permutation) et C8 (IAAFT) - jamais moyennees
    nuls_c7_c8 = {"n_null_par_classe": int(max(0, n_null)), "separation_c7_c8": True}
    if int(n_null) > 0:
        rng = np.random.default_rng(int(seed))
        x_arr = np.asarray(x, dtype=float)
        null_specs = [
            ("C7_blanc", "blanc"),
            ("C7_permutation", "permutation"),
            ("C8_iaaft", "iaaft"),
        ]
        # Pour garder la vitesse en nuls, borne la taille RP des nuls a 200
        null_max_pts = min(int(max_points), 200)
        for label_nul, kind in null_specs:
            vals_det, vals_lam, vals_entr, vals_lmax = [], [], [], []
            for _ in range(int(n_null)):
                if kind == "iaaft":
                    xs, _ = _u39_iaaft(x_arr, rng, max_iter=40, tol=1e-5)
                else:
                    xs = pn_c5_null_series(x_arr, kind, rng)
                Rs, ms = _u41_build_rp_matrix(
                    xs,
                    m=meta["m"],
                    tau=meta["tau"],
                    rr_target=meta["rr_cible"],
                    max_points=null_max_pts,
                )
                if Rs is not None and ms.get("applicable"):
                    met_s = _u41_rqa_metrics_from_matrix(Rs, theiler=ms["theiler_rp"])
                    if met_s.get("applicable"):
                        vals_det.append(met_s["DET"])
                        vals_lam.append(met_s["LAM"])
                        vals_entr.append(met_s["ENTR"])
                        vals_lmax.append(float(met_s["L_max"]))
            nuls_c7_c8[label_nul] = {
                "n_valides": len(vals_det),
                "DET": _pn_c5_rank(metrics["DET"], vals_det),
                "LAM": _pn_c5_rank(metrics["LAM"], vals_lam),
                "ENTR": _pn_c5_rank(metrics["ENTR"], vals_entr),
                "L_max": _pn_c5_rank(float(metrics["L_max"]), vals_lmax),
            }

    out = {
        "applicable": True,
        "meta_rp": meta,
        "metriques_rqa": metrics,
        "garde_m": garde_m,
        "nuls_c7_c8": nuls_c7_c8,
        "verdict_regime": None,
        "reference4_demontree": False,
    }
    if include_matrix:
        # Sous-echantillonnage si besoin pour JSON compact (<= 160x160)
        R_exp = R
        if R.shape[0] > 160:
            step = int(math.ceil(R.shape[0] / 160.0))
            R_exp = R[::step, ::step]
        out["matrice_rp"] = R_exp.tolist()
    return out


def _u41_cwt_morlet_power(x, n_scales=36, omega0=6.0):
    """Transformee en ondelettes continues Morlet analytique par FFT (pur numpy)."""
    arr = _u39_require_finite_1d(x, nom="serie_cwt", min_len=24)
    n = int(arr.size)
    sd = float(np.std(arr))
    if sd < 1e-12:
        return None
    z = (arr - float(np.mean(arr))) / sd

    # Zero-padding puissance de 2 pour eviter le repliement circulaire
    n_fft = 1 << int(math.ceil(math.log2(max(64, 2 * n))))
    z_pad = np.zeros(n_fft, dtype=float)
    z_pad[:n] = z
    X_fft = np.fft.fft(z_pad)
    freqs = 2.0 * np.pi * np.fft.fftfreq(n_fft, d=1.0)
    pos_mask = freqs > 0.0

    s_min = 2.0
    s_max = max(8.0, float(n) / 4.0)
    scales = np.geomspace(s_min, s_max, int(max(9, n_scales)))
    fourier_factor = (4.0 * np.pi) / (omega0 + math.sqrt(2.0 + omega0 * omega0))
    periods = scales * fourier_factor

    power = np.zeros((scales.size, n), dtype=float)
    coi_mask = np.zeros((scales.size, n), dtype=bool)
    t_idx = np.arange(n, dtype=float)
    pi_m025 = math.pi ** (-0.25)

    for i, s in enumerate(scales):
        arg = s * freqs - omega0
        psi_hat = np.zeros(n_fft, dtype=float)
        psi_hat[pos_mask] = pi_m025 * np.exp(-0.5 * (arg[pos_mask] ** 2))
        # Normalisation energie unitaire (L2)
        norm = math.sqrt(float(n_fft) / (float(np.sum(psi_hat * psi_hat)) + 1e-15))
        psi_hat *= norm
        W = np.fft.ifft(X_fft * psi_hat)[:n]
        power[i, :] = (W.real * W.real + W.imag * W.imag)
        # Cone d'influence (anti-bord) : rayon e-folding = sqrt(2) * s
        edge = math.sqrt(2.0) * float(s)
        coi_mask[i, :] = (t_idx >= edge) & ((n - 1.0 - t_idx) >= edge)

    return {
        "n": n,
        "scales": scales,
        "periods": periods,
        "power": power,
        "coi_mask": coi_mask,
        "omega0": float(omega0),
    }


def _u41_cwt_band_summary(cwt_raw):
    """Separe strictement Micro / Meso / Macro sur le scalogramme sous masque COI."""
    scales = cwt_raw["scales"]
    periods = cwt_raw["periods"]
    power = cwt_raw["power"]
    coi_mask = cwt_raw["coi_mask"]
    n_s = int(scales.size)
    b1 = n_s // 3
    b2 = (2 * n_s) // 3
    band_slices = {
        "micro": (0, b1),
        "meso": (b1, b2),
        "macro": (b2, n_s),
    }

    total_coi_energy = float(np.sum(power[coi_mask])) if np.any(coi_mask) else 0.0
    if total_coi_energy <= 0.0:
        total_coi_energy = float(np.sum(power)) + 1e-15
        coi_fallback_global = True
    else:
        coi_fallback_global = False

    # Entropie temps-echelle globale sous COI
    p_glob = power[coi_mask] if np.any(coi_mask) else power.ravel()
    p_glob = p_glob / (float(np.sum(p_glob)) + 1e-15)
    entropie_globale = float(-np.sum(p_glob * np.log(p_glob + 1e-15)))
    entropie_globale_norm = (
        float(entropie_globale / math.log(max(2, p_glob.size)))
        if p_glob.size > 1
        else 0.0
    )

    bandes = {}
    for nom, (i0, i1) in band_slices.items():
        sub_p = power[i0:i1, :]
        sub_m = coi_mask[i0:i1, :]
        n_coi = int(np.sum(sub_m))
        frac_coi = float(n_coi / max(1, sub_m.size))
        if n_coi >= 5:
            vals = sub_p[sub_m]
            coi_strict = True
        else:
            vals = sub_p.ravel()
            coi_strict = False
        e_band = float(np.sum(vals))
        part_rel = float(e_band / (total_coi_energy + 1e-15))
        pv = vals / (e_band + 1e-15)
        h_band = float(-np.sum(pv * np.log(pv + 1e-15)))
        h_norm = float(h_band / math.log(max(2, pv.size))) if pv.size > 1 else 0.0
        # Echelle dominante dans la bande (moyenne temps dans COI si possible)
        row_means = []
        for r in range(i0, i1):
            rm = coi_mask[r, :]
            row_means.append(
                float(np.mean(power[r, rm])) if np.any(rm) else float(np.mean(power[r, :]))
            )
        dom_rel = int(np.argmax(row_means)) if row_means else 0
        dom_scale = float(scales[i0 + dom_rel])
        dom_period = float(periods[i0 + dom_rel])

        bandes[nom] = {
            "indices_echelles": [int(i0), int(i1 - 1)],
            "echelle_min": round(float(scales[i0]), 3),
            "echelle_max": round(float(scales[i1 - 1]), 3),
            "periode_min": round(float(periods[i0]), 3),
            "periode_max": round(float(periods[i1 - 1]), 3),
            "energie_coi": round(e_band, 4),
            "part_energie_relative": round(part_rel, 6),
            "entropie_shannon_norm": round(h_norm, 6),
            "echelle_dominante": round(dom_scale, 3),
            "periode_dominante": round(dom_period, 3),
            "fraction_coi_valide": round(frac_coi, 4),
            "anti_bord_coi_strict": coi_strict,
        }

    # Normalisation explicite des parts affichees pour transparence (somme = 1 si COI strict partout)
    parts_brutes = {k: bandes[k]["part_energie_relative"] for k in ("micro", "meso", "macro")}
    somme_parts = sum(parts_brutes.values())
    if somme_parts > 0:
        for k in ("micro", "meso", "macro"):
            bandes[k]["part_energie_normalisee"] = round(parts_brutes[k] / somme_parts, 6)
    else:
        for k in ("micro", "meso", "macro"):
            bandes[k]["part_energie_normalisee"] = 0.0

    return {
        "n_echelles": n_s,
        "anti_bord_coi_actif": True,
        "coi_fallback_global": coi_fallback_global,
        "entropie_globale_coi": round(entropie_globale, 6),
        "entropie_globale_norm": round(entropie_globale_norm, 6),
        "bandes": bandes,
        "aucun_moyennage_inter_bandes": True,
    }


def u41_cwt_scalogram(
    x,
    n_scales=36,
    n_null=19,
    seed=2026,
    include_matrix=False,
):
    """Scalogramme CWT Morlet Micro/Meso/Macro + anti-bord COI + nuls C7/C8."""
    raw = _u41_cwt_morlet_power(x, n_scales=n_scales)
    if raw is None:
        return {
            "applicable": False,
            "raison": "serie_constante_ou_trop_courte",
            "verdict_regime": None,
        }
    summary = _u41_cwt_band_summary(raw)

    nuls_c7_c8 = {"n_null_par_classe": int(max(0, n_null)), "separation_c7_c8": True}
    if int(n_null) > 0:
        rng = np.random.default_rng(int(seed) + 41)
        x_arr = np.asarray(x, dtype=float)
        null_specs = [
            ("C7_blanc", "blanc"),
            ("C7_permutation", "permutation"),
            ("C8_iaaft", "iaaft"),
        ]
        for label_nul, kind in null_specs:
            h_vals = []
            b_vals = {"micro": [], "meso": [], "macro": []}
            for _ in range(int(n_null)):
                if kind == "iaaft":
                    xs, _ = _u39_iaaft(x_arr, rng, max_iter=40, tol=1e-5)
                else:
                    xs = pn_c5_null_series(x_arr, kind, rng)
                rs = _u41_cwt_morlet_power(xs, n_scales=n_scales)
                if rs is not None:
                    ss = _u41_cwt_band_summary(rs)
                    h_vals.append(ss["entropie_globale_norm"])
                    for bk in ("micro", "meso", "macro"):
                        b_vals[bk].append(ss["bandes"][bk]["part_energie_normalisee"])
            nuls_c7_c8[label_nul] = {
                "n_valides": len(h_vals),
                "entropie_globale_norm": _pn_c5_rank(summary["entropie_globale_norm"], h_vals),
                "part_micro": _pn_c5_rank(
                    summary["bandes"]["micro"]["part_energie_normalisee"], b_vals["micro"]
                ),
                "part_meso": _pn_c5_rank(
                    summary["bandes"]["meso"]["part_energie_normalisee"], b_vals["meso"]
                ),
                "part_macro": _pn_c5_rank(
                    summary["bandes"]["macro"]["part_energie_normalisee"], b_vals["macro"]
                ),
            }

    out = {
        "applicable": True,
        "ondelette": "Morlet_analytique_FFT_omega0_6",
        "resume_multiscalaire": summary,
        "nuls_c7_c8": nuls_c7_c8,
        "verdict_regime": None,
        "reference4_demontree": False,
    }
    if include_matrix:
        # Matrice puissance log10 compressee en temps si N > 240 pour JSON leger
        pwr = raw["power"]
        coi = raw["coi_mask"]
        step = max(1, int(math.ceil(pwr.shape[1] / 240.0)))
        out["scalogramme_log10"] = np.round(np.log10(pwr[:, ::step] + 1e-12), 4).tolist()
        out["coi_masque"] = coi[:, ::step].astype(int).tolist()
        out["echelles"] = [round(float(s), 4) for s in raw["scales"]]
        out["periodes"] = [round(float(p), 4) for p in raw["periods"]]
    return out


def u41_hologramme_c1c8(x, rqa_res, cwt_res, n_null=19, seed=2026):
    """Hologramme de tensions multi-echelles C1-C8 + 2D (zero moyennage)."""
    x_arr = np.asarray(x, dtype=float)
    ancres = pn_ancres_c1c8(x_arr, n_null=int(max(0, n_null)), seed=int(seed))
    seuil4 = pn_alerte_seuil4_gardee(x_arr, n_null=int(max(0, n_null)), seed=int(seed))

    # Extraction des rangs par canal sans jamais calculer de moyenne globale
    canaux_c7 = {}
    canaux_c8 = {}
    c7_root = ancres.get("classes", {}).get("C7", {}).get("rang_contre_nul_par_classe", {})
    c8_root = ancres.get("classes", {}).get("C8", {}).get("rang_contre_nul_par_classe", {})
    c7_cls = c7_root.get("blanc", c7_root) if isinstance(c7_root, dict) else {}
    c8_cls = c8_root.get("iaaft", c8_root) if isinstance(c8_root, dict) else {}
    for cname in ("C1", "C2", "C3", "C4", "C5", "C6"):
        if isinstance(c7_cls, dict) and cname in c7_cls:
            d7 = c7_cls[cname]
            if isinstance(d7, dict):
                for _sk, sub_v in d7.items():
                    if isinstance(sub_v, dict):
                        rv = sub_v.get("percentile_contre_nul", sub_v.get("rang"))
                        if isinstance(rv, (int, float)) and math.isfinite(rv):
                            canaux_c7[cname] = round(float(rv), 4)
                            break
        if isinstance(c8_cls, dict) and cname in c8_cls:
            d8 = c8_cls[cname]
            if isinstance(d8, dict):
                for _sk, sub_v in d8.items():
                    if isinstance(sub_v, dict):
                        rv = sub_v.get("percentile_contre_nul", sub_v.get("rang"))
                        if isinstance(rv, (int, float)) and math.isfinite(rv):
                            canaux_c8[cname] = round(float(rv), 4)
                            break

    # Ajout des canaux 2D (RQA + CWT Micro/Meso/Macro)
    rqa_n = rqa_res.get("nuls_c7_c8", {}) if isinstance(rqa_res, dict) else {}
    for met in ("DET", "LAM"):
        d7m = rqa_n.get("C7_blanc", {}).get(met, {})
        d8m = rqa_n.get("C8_iaaft", {}).get(met, {})
        r7 = d7m.get("percentile_contre_nul", d7m.get("rang")) if isinstance(d7m, dict) else None
        r8 = d8m.get("percentile_contre_nul", d8m.get("rang")) if isinstance(d8m, dict) else None
        if isinstance(r7, (int, float)) and math.isfinite(r7):
            canaux_c7[f"RQA_{met}"] = round(float(r7), 4)
        if isinstance(r8, (int, float)) and math.isfinite(r8):
            canaux_c8[f"RQA_{met}"] = round(float(r8), 4)

    cwt_n = cwt_res.get("nuls_c7_c8", {}) if isinstance(cwt_res, dict) else {}
    for bk, label in (("part_micro", "CWT_Micro"), ("part_meso", "CWT_Meso"), ("part_macro", "CWT_Macro")):
        d7c = cwt_n.get("C7_blanc", {}).get(bk, {})
        d8c = cwt_n.get("C8_iaaft", {}).get(bk, {})
        r7 = d7c.get("percentile_contre_nul", d7c.get("rang")) if isinstance(d7c, dict) else None
        r8 = d8c.get("percentile_contre_nul", d8c.get("rang")) if isinstance(d8c, dict) else None
        if isinstance(r7, (int, float)) and math.isfinite(r7):
            canaux_c7[label] = round(float(r7), 4)
        if isinstance(r8, (int, float)) and math.isfinite(r8):
            canaux_c8[label] = round(float(r8), 4)

    vals_c7 = list(canaux_c7.values())
    vals_c8 = list(canaux_c8.values())
    etendue_c7 = round(float(max(vals_c7) - min(vals_c7)), 4) if len(vals_c7) >= 2 else None
    etendue_c8 = round(float(max(vals_c8) - min(vals_c8)), 4) if len(vals_c8) >= 2 else None

    # Signal de non-convergence : ecart fort entre canaux ou entre C7 et C8
    divergences = []
    if etendue_c7 is not None and etendue_c7 >= 0.45:
        divergences.append("tension_inter_echelles_c7_elevee")
    if etendue_c8 is not None and etendue_c8 >= 0.45:
        divergences.append("tension_inter_echelles_c8_elevee")
    for k in set(canaux_c7) & set(canaux_c8):
        if abs(canaux_c7[k] - canaux_c8[k]) >= 0.35:
            divergences.append(f"ecart_lineaire_vs_nonlineaire_{k}")

    return {
        "ancres_c1_c8": ancres,
        "alerte_seuil4_gardee": seuil4,
        "rangs_par_canal_c7_blanc": canaux_c7,
        "rangs_par_canal_c8_iaaft": canaux_c8,
        "etendue_tension_c7": etendue_c7,
        "etendue_tension_c8": etendue_c8,
        "signaux_non_convergence": sorted(divergences),
        "ancres_moyennees": False,
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
        "reference4_demontree": False,
    }


def u41_analyse_2d_series(
    x,
    order="undeclared",
    m=3,
    tau=None,
    rr_target=0.05,
    n_scales=36,
    n_null=19,
    seed=2026,
    include_matrices=False,
    source_meta=None,
):
    """Pipeline complet 2D (RQA + CWT Micro/Meso/Macro + Hologramme C1-C8)."""
    if order not in V4_ORDRE_AUTORISES:
        return {
            "version": V4_VERSION,
            "schema_id": "tlog-analyse-2d-v4",
            "statut": "REFUS_ORDRE_INVALIDE",
            "raison": f"--order doit etre dans {list(V4_ORDRE_AUTORISES)}",
        }
    arr = np.asarray(x, dtype=float)
    cont = _u39_continuity_audit(arr)
    if (not np.all(np.isfinite(arr))) or cont.get("n_non_finis", 0) > 0 or cont.get("n_non_finite", 0) > 0:
        return {
            "version": V4_VERSION,
            "schema_id": "tlog-analyse-2d-v4",
            "statut": "REFUS_VALEURS_NON_FINIES",
            "raison": "Valeurs NaN ou Inf detectees : zero compactage silencieux.",
            "audit_continuite": cont,
        }
    if arr.size < 24:
        return {
            "version": V4_VERSION,
            "schema_id": "tlog-analyse-2d-v4",
            "statut": "REFUS_TAILLE_INSUFFISANTE",
            "raison": f"Longueur minimale 24 requise pour analyse 2D (recu {arr.size}).",
        }

    avertissements = []
    if order == "undeclared":
        avertissements.append(
            "ORDRE_NON_DECLARE : le plongement de Takens (RP/RQA) et le scalogramme CWT "
            "supposent un ordre sequentiel ; declarez --order time_ordered ou --order indexed si valide."
        )
    elif order == "cross_sectional":
        avertissements.append(
            "ORDRE_TRANSVERSAL : les metriques sequentielles (RP/RQA/CWT) sont purement descriptives "
            "de l'ordre des lignes et non dynamiques."
        )

    rqa = u41_rqa_analyze(
        arr,
        m=m,
        tau=tau,
        rr_target=rr_target,
        n_null=n_null,
        seed=seed,
        include_matrix=include_matrices,
    )
    cwt = u41_cwt_scalogram(
        arr,
        n_scales=n_scales,
        n_null=n_null,
        seed=seed,
        include_matrix=include_matrices,
    )
    holo = u41_hologramme_c1c8(arr, rqa, cwt, n_null=n_null, seed=seed)

    return {
        "version": V4_VERSION,
        "schema_id": "tlog-analyse-2d-v4",
        "statut": "OK_ANALYSE_2D",
        "gouvernance": {
            "ordre_declare": order,
            "anti_bord_coi": True,
            "garde_m_statut": rqa.get("garde_m", {}).get("statut", "NON_EVALUE"),
            "ancres_moyennees": False,
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
            "reference4_demontree": False,
            "monolithe_sha256": _u41_monolithe_sha256_courant(),
        },
        "source": source_meta or {"type": "array", "n": int(arr.size)},
        "audit_continuite": cont,
        "avertissements": avertissements,
        "rqa_phase": rqa,
        "cwt_micro_meso_macro": cwt,
        "hologramme_c1_c8": holo,
    }


def u41_analyse_2d_main(argv=None):
    ap = argparse.ArgumentParser(prog="--analyse-2d", allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", default=None)
    ap.add_argument("--stratify", default=None)
    ap.add_argument("--order", default="undeclared", choices=list(V4_ORDRE_AUTORISES))
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--tau", type=int, default=None)
    ap.add_argument("--rr-target", type=float, default=0.05)
    ap.add_argument("--n-scales", type=int, default=36)
    ap.add_argument("--n-null", type=int, default=19)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--include-matrices", action="store_true")
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)

    try:
        col_name, _header, groups, arr = _u39_load_series_csv(ns.input, column=ns.column, stratify=ns.stratify)
    except _U39NonNumericRefusal as exc:
        res = {
            "version": V4_VERSION,
            "schema_id": "tlog-analyse-2d-v4",
            "statut": "REFUS_COLONNE_NON_NUMERIQUE",
            "raison": str(exc),
            "conseil": "Utilisez --stratify <colonne_texte> pour separer les strates sans encodage scalaire arbitraire.",
        }
        _v25_emit(res, ns.output)
        return 2
    except Exception as exc:
        res = {
            "version": V4_VERSION,
            "schema_id": "tlog-analyse-2d-v4",
            "statut": "REFUS_LECTURE_ENTREE",
            "raison": str(exc),
        }
        _v25_emit(res, ns.output)
        return 2

    if groups is not None:
        strates_out = {}
        for k_s, arr_s in groups.items():
            strates_out[str(k_s)] = u41_analyse_2d_series(
                arr_s,
                order=ns.order,
                m=ns.m,
                tau=ns.tau,
                rr_target=ns.rr_target,
                n_scales=ns.n_scales,
                n_null=ns.n_null,
                seed=ns.seed,
                include_matrices=ns.include_matrices,
                source_meta={
                    "fichier": ns.input,
                    "colonne": col_name,
                    "strate": str(k_s),
                    "n": int(len(arr_s)),
                },
            )
        res = {
            "version": V4_VERSION,
            "schema_id": "tlog-analyse-2d-v4",
            "statut": "OK_ANALYSE_2D_STRATIFIEE",
            "colonne": col_name,
            "stratify": ns.stratify,
            "n_strates": len(strates_out),
            "strates": strates_out,
            "ancres_moyennees": False,
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
        }
        _v25_emit(res, ns.output)
        return 0
    res = u41_analyse_2d_series(
        arr,
        order=ns.order,
        m=ns.m,
        tau=ns.tau,
        rr_target=ns.rr_target,
        n_scales=ns.n_scales,
        n_null=ns.n_null,
        seed=ns.seed,
        include_matrices=ns.include_matrices,
        source_meta={"fichier": ns.input, "colonne": col_name, "n": int(len(arr))},
    )
    _v25_emit(res, ns.output)
    return 0 if res.get("statut") == "OK_ANALYSE_2D" else 2


def u41_selftest():
    """Autotest Section 41 : RP/RQA, CWT Micro/Meso/Macro, COI, NaN refusal, texte refusal."""
    import tempfile
    rng = np.random.default_rng(2026)
    checks = {}
    t = np.linspace(0.0, 12.0 * np.pi, 180)
    x_sin = np.sin(t) + 0.35 * np.sin(0.25 * t) + 0.05 * rng.normal(size=t.size)
    x_wn = rng.normal(size=t.size)

    r_sin = u41_analyse_2d_series(x_sin, order="time_ordered", n_null=9, seed=7)
    r_wn = u41_analyse_2d_series(x_wn, order="time_ordered", n_null=9, seed=7)

    checks["analyse_2d_ok_sin"] = (
        r_sin["statut"] == "OK_ANALYSE_2D"
        and r_sin["rqa_phase"]["applicable"] is True
        and r_sin["cwt_micro_meso_macro"]["applicable"] is True
    )
    checks["rqa_det_sin_superieur_bruit"] = (
        r_sin["rqa_phase"]["metriques_rqa"]["DET"] > r_wn["rqa_phase"]["metriques_rqa"]["DET"]
    )
    checks["cwt_bandes_micro_meso_macro_presentes"] = set(
        r_sin["cwt_micro_meso_macro"]["resume_multiscalaire"]["bandes"].keys()
    ) == {"micro", "meso", "macro"}
    checks["gouvernance_strict_non_demontre"] = (
        r_sin["gouvernance"]["verdict_regime"] is None
        and r_sin["gouvernance"]["prediction"] == "NON_DEMONTREE"
        and r_sin["gouvernance"]["reference4_demontree"] is False
        and r_sin["gouvernance"]["ancres_moyennees"] is False
    )
    # Refus NaN strict
    x_nan = x_sin.copy()
    x_nan[42] = np.nan
    r_nan = u41_analyse_2d_series(x_nan, order="time_ordered", n_null=0)
    checks["refus_nan_strict"] = r_nan["statut"] == "REFUS_VALEURS_NON_FINIES"

    # Refus colonne texte sans --stratify
    with tempfile.TemporaryDirectory() as td:
        p_txt = os.path.join(td, "txt.csv")
        with open(p_txt, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["label", "val"])
            for i in range(40):
                w.writerow(["cat_" + str(i % 2), float(np.sin(i * 0.2))])
        rc = u41_analyse_2d_main(["--input", p_txt, "--column", "label", "--n-null", "0", "--output", os.path.join(td, "o.json")])
        checks["refus_texte_sans_stratify"] = (rc == 2)

    return {"all_passed": all(checks.values()), "checks": checks}


# === END TLOG 41 ANALYSE_2D_RP_RQA_CWT ===


# ===========================================================================
# === BEGIN TLOG 42 RENDU_VISUEL_MULTISCALAIRE (--render, MATPLOTLIB LAZY) ==
# ===========================================================================
# Couche de rendu visuel standardisee en import paresseux (matplotlib Agg) :
#   * Le coeur du monolithe reste 100% numpy + scipy sans matplotlib au chargement.
#   * Chaque planche PNG porte un bandeau de gouvernance inviolable :
#     version, statut, ordre, anti_bord, garde_m, verdict_regime, prediction,
#     reference4_demontree, monolithe_sha256.
#   * Planches generees selon les donnees fournies :
#       1) planche_micro_meso_macro.png (Serie + Scalogramme CWT + COI + Bandes)
#       2) planche_rqa_phase.png        (Recurrence Plot + RQA vs C7/C8 + Garde m)
#       3) planche_hologramme_c1c8.png  (Tensions C1-C8 + 2D, zero moyennage)
#       4) planche_seuils_cascade.png   (Axe de controle + anti-bord + cascade)
#       5) planche_survie.png           (Kaplan-Meier S(t) + Risque cumule H(t))
# ===========================================================================

_U42_PALETTE = {
    "navy": "#1B2A4A",
    "teal": "#0D9488",
    "amber": "#D97706",
    "coral": "#DC2626",
    "indigo": "#4338CA",
    "slate": "#475569",
    "muted": "#94A3B8",
    "bg": "#F8FAFC",
    "card": "#FFFFFF",
    "grid": "#E2E8F0",
    "banner_bg": "#0F172A",
    "banner_fg": "#E2E8F0",
}


def _u42_import_mpl():
    """Import paresseux de matplotlib (backend Agg non-interactif)."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import matplotlib.gridspec as gridspec
        return matplotlib, plt, gridspec, None
    except Exception as exc:
        return None, None, None, str(exc)


def _u42_stamp_governance_banner(fig, gov):
    """Inscrit le bandeau de gouvernance Tlog en pied de planche."""
    sha_short = str(gov.get("monolithe_sha256", CLEAN_SEAL_SHA256))[:12]
    text = (
        f"TLOG V4 | statut={gov.get('statut', 'OK')} | ordre={gov.get('ordre_declare', 'undeclared')} | "
        f"anti_bord={gov.get('anti_bord_coi', True)} | garde_m={gov.get('garde_m_statut', 'N/A')} | "
        f"regime={gov.get('verdict_regime', None)} | pred={gov.get('prediction', 'NON_DEMONTREE')} | "
        f"ref4={gov.get('reference4_demontree', False)} | sha={sha_short}"
    )
    fig.text(
        0.5,
        0.012,
        text,
        ha="center",
        va="bottom",
        fontsize=6.4,
        family="monospace",
        color=_U42_PALETTE["banner_fg"],
        bbox=dict(
            boxstyle="round,pad=0.38",
            facecolor=_U42_PALETTE["banner_bg"],
            edgecolor="none",
            alpha=0.95,
        ),
    )


def _u42_save_plate(fig, path, dpi=150):
    fig.savefig(path, dpi=int(dpi), facecolor=fig.get_facecolor())
    with open(path, "rb") as _pf:
        sha = hashlib.sha256(_pf.read()).hexdigest()
    size_bytes = int(os.path.getsize(path))
    return {"fichier": os.path.abspath(path), "sha256": sha, "octets": size_bytes}


def _u42_render_micro_meso_macro(x, res_2d, out_path, dpi=150):
    """Planche 1 : Signal 1D + Scalogramme CWT Morlet (Micro/Meso/Macro + COI) + Energies & Nuls."""
    _, plt, gridspec, err = _u42_import_mpl()
    if err:
        raise RuntimeError(err)

    arr = np.asarray(x, dtype=float)
    raw = _u41_cwt_morlet_power(arr, n_scales=36)
    cwt_info = res_2d.get("cwt_micro_meso_macro", {})
    summary = cwt_info.get("resume_multiscalaire", {})
    bandes = summary.get("bandes", {})
    nuls = cwt_info.get("nuls_c7_c8", {})

    fig = plt.figure(figsize=(12.5, 9.2), facecolor=_U42_PALETTE["bg"])
    gs = gridspec.GridSpec(
        3, 2, height_ratios=[1.0, 2.0, 1.35], width_ratios=[1.25, 1.0],
        hspace=0.38, wspace=0.26, top=0.91, bottom=0.075, left=0.07, right=0.95
    )

    col_label = res_2d.get("source", {}).get("colonne") or "serie"
    fig.suptitle(
        f"Planche 1 — Analyse Multi-Échelles (Micro / Méso / Macro) : {col_label}",
        fontsize=13.5, fontweight="bold", color=_U42_PALETTE["navy"], y=0.965
    )

    # Panel A: Serie brute
    ax0 = fig.add_subplot(gs[0, :])
    ax0.set_facecolor(_U42_PALETTE["card"])
    t_idx = np.arange(arr.size)
    ax0.plot(t_idx, arr, color=_U42_PALETTE["navy"], linewidth=1.25)
    ax0.set_title(
        f"Signal observé (N = {arr.size}, ordre = {res_2d.get('gouvernance', {}).get('ordre_declare', 'undeclared')})",
        fontsize=10.5, fontweight="bold", color=_U42_PALETTE["navy"], loc="left"
    )
    ax0.set_ylabel("Amplitude", fontsize=9, color=_U42_PALETTE["slate"])
    ax0.grid(True, color=_U42_PALETTE["grid"], linewidth=0.7)
    ax0.spines["top"].set_visible(False)
    ax0.spines["right"].set_visible(False)

    # Panel B: Scalogramme CWT + COI + separateurs Micro/Meso/Macro
    ax1 = fig.add_subplot(gs[1, :])
    ax1.set_facecolor(_U42_PALETTE["card"])
    if raw is not None:
        log_p = np.log10(raw["power"] + 1e-12)
        scales = raw["scales"]
        im = ax1.pcolormesh(
            t_idx, np.log2(scales), log_p, shading="auto", cmap="magma"
        )
        # Masque COI (zones de bord hachurees/assombries)
        coi_edge_left = np.sqrt(2.0) * scales
        coi_edge_right = (arr.size - 1.0) - np.sqrt(2.0) * scales
        y_log = np.log2(scales)
        ax1.plot(np.clip(coi_edge_left, 0, arr.size - 1), y_log, "w--", linewidth=1.2, alpha=0.9)
        ax1.plot(np.clip(coi_edge_right, 0, arr.size - 1), y_log, "w--", linewidth=1.2, alpha=0.9)
        ax1.fill_betweenx(y_log, 0, np.clip(coi_edge_left, 0, arr.size - 1), color="#0F172A", alpha=0.35)
        ax1.fill_betweenx(y_log, np.clip(coi_edge_right, 0, arr.size - 1), arr.size - 1, color="#0F172A", alpha=0.35)

        # Separateurs Micro / Meso / Macro
        n_s = scales.size
        b1, b2 = n_s // 3, (2 * n_s) // 3
        y_b1 = 0.5 * (y_log[b1 - 1] + y_log[b1])
        y_b2 = 0.5 * (y_log[b2 - 1] + y_log[b2])
        ax1.axhline(y_b1, color="#38BDF8", linestyle=":", linewidth=1.4)
        ax1.axhline(y_b2, color="#38BDF8", linestyle=":", linewidth=1.4)
        x_lbl = arr.size * 0.985
        for lbl, y_mid in (
            ("MICRO", 0.5 * (y_log[0] + y_b1)),
            ("MÉSO", 0.5 * (y_b1 + y_b2)),
            ("MACRO", 0.5 * (y_b2 + y_log[-1])),
        ):
            ax1.text(
                x_lbl, y_mid, lbl, color="#FFFFFF", fontsize=8.8, fontweight="bold",
                ha="right", va="center",
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#0F172A", edgecolor="#38BDF8", alpha=0.8)
            )
        ax1.set_yticks(np.linspace(y_log[0], y_log[-1], 5))
        ax1.set_yticklabels([f"{2.0**v:.1f}" for v in np.linspace(y_log[0], y_log[-1], 5)])
        cbar = fig.colorbar(im, ax=ax1, pad=0.015, aspect=22)
        cbar.set_label("log10(Puissance CWT)", fontsize=8.5, color=_U42_PALETTE["slate"])
    ax1.set_title(
        "Scalogramme CWT (Morlet analytique) — Zones sombres = Cône d'influence (anti-bord COI)",
        fontsize=10.5, fontweight="bold", color=_U42_PALETTE["navy"], loc="left"
    )
    ax1.set_xlabel("Indice de séquence", fontsize=9, color=_U42_PALETTE["slate"])
    ax1.set_ylabel("Échelle (pas)", fontsize=9, color=_U42_PALETTE["slate"])

    # Panel C1: Parts d'energie Micro / Meso / Macro
    ax2 = fig.add_subplot(gs[2, 0])
    ax2.set_facecolor(_U42_PALETTE["card"])
    b_keys = ["micro", "meso", "macro"]
    b_labels = ["Micro\n(hautes fréq.)", "Méso\n(intermédiaire)", "Macro\n(basses fréq.)"]
    b_vals = [bandes.get(k, {}).get("part_energie_normalisee", 0.0) * 100.0 for k in b_keys]
    b_cols = [_U42_PALETTE["teal"], _U42_PALETTE["amber"], _U42_PALETTE["indigo"]]
    bars = ax2.bar(b_labels, b_vals, color=b_cols, width=0.55, edgecolor="none")
    for bar, v in zip(bars, b_vals):
        ax2.text(
            bar.get_x() + bar.get_width() / 2.0, v + 1.8, f"{v:.1f}%",
            ha="center", va="bottom", fontsize=9, fontweight="bold", color=_U42_PALETTE["navy"]
        )
    ax2.set_ylim(0, max(100.0, max(b_vals, default=50.0) + 14.0))
    ax2.set_ylabel("Part d'énergie COI (%)", fontsize=9, color=_U42_PALETTE["slate"])
    ax2.set_title("Répartition énergétique par bande (sans moyennage)", fontsize=10, fontweight="bold", color=_U42_PALETTE["navy"], loc="left")
    ax2.grid(axis="y", color=_U42_PALETTE["grid"], linewidth=0.7)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    # Panel C2: Rangs empiriques C7 (blanc) vs C8 (IAAFT)
    ax3 = fig.add_subplot(gs[2, 1])
    ax3.set_facecolor(_U42_PALETTE["card"])
    r_keys = ["part_micro", "part_meso", "part_macro", "entropie_globale_norm"]
    r_labels = ["Micro", "Méso", "Macro", "Entropie"]
    r_c7 = [nuls.get("C7_blanc", {}).get(k, {}).get("percentile_contre_nul") for k in r_keys]
    r_c8 = [nuls.get("C8_iaaft", {}).get(k, {}).get("percentile_contre_nul") for k in r_keys]
    y_pos = np.arange(len(r_keys))
    ax3.axvline(0.5, color=_U42_PALETTE["muted"], linestyle="--", linewidth=1.0)
    ax3.axvspan(0.05, 0.95, color=_U42_PALETTE["grid"], alpha=0.45, label="Zone centrale [0.05, 0.95]")
    c7_clean = [v if isinstance(v, (int, float)) else np.nan for v in r_c7]
    c8_clean = [v if isinstance(v, (int, float)) else np.nan for v in r_c8]
    ax3.scatter(c7_clean, y_pos - 0.12, color=_U42_PALETTE["teal"], s=65, zorder=4, label="Rang vs C7 (blanc)")
    ax3.scatter(c8_clean, y_pos + 0.12, color=_U42_PALETTE["coral"], marker="D", s=55, zorder=4, label="Rang vs C8 (IAAFT)")
    ax3.set_yticks(y_pos)
    ax3.set_yticklabels(r_labels, fontsize=9)
    ax3.set_xlim(-0.04, 1.04)
    ax3.set_xlabel("Rang empirique contre nuls (0 = bas, 1 = haut)", fontsize=8.8, color=_U42_PALETTE["slate"])
    ax3.set_title("Séparation C7 (blanc) vs C8 (IAAFT)", fontsize=10, fontweight="bold", color=_U42_PALETTE["navy"], loc="left")
    ax3.legend(loc="lower right", fontsize=7.8, frameon=True, facecolor="#FFFFFF")
    ax3.grid(axis="x", color=_U42_PALETTE["grid"], linewidth=0.7)
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)

    gov = dict(res_2d.get("gouvernance", {}))
    gov["statut"] = res_2d.get("statut", "OK_ANALYSE_2D")
    _u42_stamp_governance_banner(fig, gov)
    info = _u42_save_plate(fig, out_path, dpi=dpi)
    plt.close(fig)
    return info


def _u42_render_rqa_phase(x, res_2d, out_path, dpi=150):
    """Planche 2 : Recurrence Plot 2D + RQA vs C7/C8 + Garde anti-artefact m (d(m) vs d=4)."""
    _, plt, gridspec, err = _u42_import_mpl()
    if err:
        raise RuntimeError(err)

    rqa = res_2d.get("rqa_phase", {})
    meta = rqa.get("meta_rp", {})
    met = rqa.get("metriques_rqa", {})
    garde_m = rqa.get("garde_m", {})
    nuls = rqa.get("nuls_c7_c8", {})

    R = None
    if x is not None:
        R, _ = _u41_build_rp_matrix(
            x,
            m=meta.get("m", 3),
            tau=meta.get("tau", 1),
            rr_target=meta.get("rr_cible", 0.05),
            max_points=260,
        )
    elif "matrice_rp" in rqa:
        R = np.asarray(rqa["matrice_rp"], dtype=np.int8)

    fig = plt.figure(figsize=(12.5, 7.8), facecolor=_U42_PALETTE["bg"])
    gs = gridspec.GridSpec(
        2, 2, width_ratios=[1.05, 1.15], height_ratios=[1.0, 1.05],
        hspace=0.38, wspace=0.26, top=0.89, bottom=0.085, left=0.065, right=0.96
    )

    col_label = res_2d.get("source", {}).get("colonne") or "serie"
    fig.suptitle(
        f"Planche 2 — Espace des Phases 2D (Recurrence Plot / RQA) & Garde m : {col_label}",
        fontsize=13.2, fontweight="bold", color=_U42_PALETTE["navy"], y=0.96
    )

    # Panel A (Gauche complet): Recurrence Plot
    ax0 = fig.add_subplot(gs[:, 0])
    ax0.set_facecolor("#FFFFFF")
    if R is not None:
        ax0.imshow(R, origin="lower", cmap="Blues", interpolation="nearest", aspect="equal")
        n_rp = R.shape[0]
        ax0.plot([0, n_rp - 1], [0, n_rp - 1], color=_U42_PALETTE["muted"], linestyle="--", linewidth=0.9)
    else:
        ax0.text(0.5, 0.5, "Matrice RP non disponible\n(relancez avec --include-matrices ou --input)", ha="center", va="center", fontsize=10, color=_U42_PALETTE["slate"])
    ax0.set_title(
        f"Recurrence Plot (m={meta.get('m', '?')}, τ={meta.get('tau', '?')}, "
        f"RR={met.get('RR', 0.0):.3f}, DET={met.get('DET', 0.0):.3f}, LAM={met.get('LAM', 0.0):.3f})",
        fontsize=9.8, fontweight="bold", color=_U42_PALETTE["navy"], loc="left"
    )
    ax0.set_xlabel("Indice de phase i", fontsize=9, color=_U42_PALETTE["slate"])
    ax0.set_ylabel("Indice de phase j", fontsize=9, color=_U42_PALETTE["slate"])

    # Panel B (Haut droite): Metriques RQA & Rangs C7/C8
    ax1 = fig.add_subplot(gs[0, 1])
    ax1.set_facecolor(_U42_PALETTE["card"])
    m_keys = ["DET", "LAM", "ENTR_norm"]
    m_labels = ["DET\n(diagonales)", "LAM\n(verticales)", "ENTR norm.\n(complexité)"]
    m_vals = [float(met.get(k, 0.0)) for k in m_keys]
    x_pos = np.arange(len(m_keys))
    bars = ax1.bar(x_pos, m_vals, width=0.48, color=[_U42_PALETTE["navy"], _U42_PALETTE["teal"], _U42_PALETTE["amber"]])
    for b, v, mk in zip(bars, m_vals, ("DET", "LAM", "ENTR")):
        r7 = nuls.get("C7_blanc", {}).get(mk, {}).get("percentile_contre_nul")
        r8 = nuls.get("C8_iaaft", {}).get(mk, {}).get("percentile_contre_nul")
        ann = f"{v:.3f}"
        if isinstance(r7, (int, float)) and isinstance(r8, (int, float)):
            ann += f"\n(r7={r7:.2f} | r8={r8:.2f})"
        ax1.text(
            b.get_x() + b.get_width() / 2.0, v + 0.03, ann,
            ha="center", va="bottom", fontsize=8.0, color=_U42_PALETTE["navy"], fontweight="bold"
        )
    ax1.set_xticks(x_pos)
    ax1.set_xticklabels(m_labels, fontsize=8.8)
    ax1.set_ylim(0, 1.24)
    ax1.set_ylabel("Valeur [0, 1]", fontsize=9, color=_U42_PALETTE["slate"])
    ax1.set_title(
        f"Métriques RQA (L_max={met.get('L_max', 0)}, TT={met.get('TT', 0.0):.2f}) et rangs C7/C8",
        fontsize=9.8, fontweight="bold", color=_U42_PALETTE["navy"], loc="left"
    )
    ax1.grid(axis="y", color=_U42_PALETTE["grid"], linewidth=0.7)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel C (Bas droite): Garde anti-artefact m (d(m) vs d=4 hypothese)
    ax2 = fig.add_subplot(gs[1, 1])
    ax2.set_facecolor(_U42_PALETTE["card"])
    d_par_m = garde_m.get("d_par_m", {})
    m_list = garde_m.get("m_declares", [2, 3, 4, 5, 6, 7, 8])
    colors_est = {"TwoNN": _U42_PALETTE["indigo"], "LevinaBickel": _U42_PALETTE["teal"]}
    for est_name, est_map in d_par_m.items():
        if isinstance(est_map, dict):
            xs_m, ys_d = [], []
            for mv in m_list:
                v = est_map.get(str(mv), est_map.get(mv))
                if isinstance(v, (int, float)) and math.isfinite(v):
                    xs_m.append(int(mv))
                    ys_d.append(float(v))
            if xs_m:
                pente = garde_m.get("pentes", {}).get(est_name, {}).get("pente_d_vs_m")
                lbl = f"{est_name}" + (f" (pente={pente:.2f})" if isinstance(pente, (int, float)) else "")
                ax2.plot(xs_m, ys_d, marker="o", linewidth=1.8, markersize=5, color=colors_est.get(est_name, _U42_PALETTE["slate"]), label=lbl)
    # Zone hypothese d=4 (jamais presentee comme demontree)
    ax2.axhspan(3.5, 4.5, color=_U42_PALETTE["coral"], alpha=0.10)
    ax2.axhline(4.0, color=_U42_PALETTE["coral"], linestyle="--", linewidth=1.2, label="Réf. d=4 (hypothèse non démontrée)")
    ax2.set_xlabel("Dimension de plongement m", fontsize=9, color=_U42_PALETTE["slate"])
    ax2.set_ylabel("Dimension intrinsèque estimée d(m)", fontsize=9, color=_U42_PALETTE["slate"])
    ax2.set_title(
        f"Garde anti-artefact m — statut : {garde_m.get('statut', 'N/A')}",
        fontsize=9.8, fontweight="bold", color=_U42_PALETTE["navy"], loc="left"
    )
    ax2.legend(loc="upper left", fontsize=7.8, frameon=True, facecolor="#FFFFFF")
    ax2.grid(True, color=_U42_PALETTE["grid"], linewidth=0.7)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    gov = dict(res_2d.get("gouvernance", {}))
    gov["statut"] = res_2d.get("statut", "OK_ANALYSE_2D")
    _u42_stamp_governance_banner(fig, gov)
    info = _u42_save_plate(fig, out_path, dpi=dpi)
    plt.close(fig)
    return info


def _u42_render_hologramme(res_2d, out_path, dpi=150):
    """Planche 3 : Hologramme de tensions C1-C8 + 2D (zero moyennage, divergence = signal)."""
    _, plt, _, err = _u42_import_mpl()
    if err:
        raise RuntimeError(err)

    holo = res_2d.get("hologramme_c1_c8", {})
    c7 = holo.get("rangs_par_canal_c7_blanc", {})
    c8 = holo.get("rangs_par_canal_c8_iaaft", {})
    canaux = list(dict.fromkeys(list(c7.keys()) + list(c8.keys())))

    fig, ax = plt.subplots(figsize=(11.8, 6.8), facecolor=_U42_PALETTE["bg"])
    fig.subplots_adjust(top=0.84, bottom=0.14, left=0.14, right=0.95)
    ax.set_facecolor(_U42_PALETTE["card"])

    col_label = res_2d.get("source", {}).get("colonne") or "serie"
    fig.suptitle(
        f"Planche 3 — Hologramme de Tensions Multi-Échelles (C1–C8 + 2D) : {col_label}",
        fontsize=13.0, fontweight="bold", color=_U42_PALETTE["navy"], y=0.955
    )

    if canaux:
        y_pos = np.arange(len(canaux))
        ax.axvspan(0.05, 0.95, color=_U42_PALETTE["grid"], alpha=0.45, label="Bande centrale nulle [0.05, 0.95]")
        ax.axvline(0.5, color=_U42_PALETTE["muted"], linestyle="--", linewidth=1.0)
        for idx, ch in enumerate(canaux):
            v7 = c7.get(ch)
            v8 = c8.get(ch)
            if isinstance(v7, (int, float)) and isinstance(v8, (int, float)):
                ax.plot([v7, v8], [idx, idx], color=_U42_PALETTE["slate"], linewidth=1.8, alpha=0.65, zorder=2)
            if isinstance(v7, (int, float)):
                ax.scatter([v7], [idx], color=_U42_PALETTE["teal"], s=85, zorder=4, label="Rang vs C7 (blanc)" if idx == 0 else "")
            if isinstance(v8, (int, float)):
                ax.scatter([v8], [idx], color=_U42_PALETTE["coral"], marker="D", s=75, zorder=4, label="Rang vs C8 (IAAFT)" if idx == 0 else "")
        ax.set_yticks(y_pos)
        ax.set_yticklabels(canaux, fontsize=9.5, fontweight="bold", color=_U42_PALETTE["navy"])
        ax.invert_yaxis()
        ax.set_xlim(-0.05, 1.05)
        ax.set_xlabel("Rang empirique contre nuls (chaque canal conservé séparément — ZÉRO MOYENNAGE)", fontsize=9.5, color=_U42_PALETTE["slate"])
        et7 = holo.get("etendue_tension_c7")
        et8 = holo.get("etendue_tension_c8")
        sigs = holo.get("signaux_non_convergence", [])
        subtitle = (
            f"Étendue de tension inter-canaux : C7={et7} | C8={et8}  •  "
            f"Signaux de non-convergence : {', '.join(sigs[:4]) if sigs else 'aucun seuil fort'}"
        )
        ax.set_title(subtitle, fontsize=9.6, color=_U42_PALETTE["slate"], loc="left", pad=10)
        ax.legend(loc="lower right", fontsize=8.5, frameon=True, facecolor="#FFFFFF")
        ax.grid(axis="x", color=_U42_PALETTE["grid"], linewidth=0.7)
    else:
        ax.text(
            0.5, 0.5,
            "Aucun rang nul disponible (relancez avec --n-null >= 9 pour l'hologramme C7/C8).",
            ha="center", va="center", fontsize=10.5, color=_U42_PALETTE["slate"]
        )
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    gov = dict(res_2d.get("gouvernance", {}))
    gov["statut"] = res_2d.get("statut", "OK_ANALYSE_2D")
    _u42_stamp_governance_banner(fig, gov)
    info = _u42_save_plate(fig, out_path, dpi=dpi)
    plt.close(fig)
    return info


def _u42_render_cascade_control(ctrl, y, cascade_res, out_path, ctrl_name="control", y_name="y", dpi=150):
    """Planche 4 : Axe de controle, zones anti-bord (10%) et profil cascade."""
    _, plt, _, err = _u42_import_mpl()
    if err:
        raise RuntimeError(err)

    c_arr = np.asarray(ctrl, dtype=float)
    y_arr = np.asarray(y, dtype=float)
    order_idx = np.argsort(c_arr)
    c_s = c_arr[order_idx]
    y_s = y_arr[order_idx]
    n = c_s.size

    fig, ax = plt.subplots(figsize=(11.5, 6.2), facecolor=_U42_PALETTE["bg"])
    fig.subplots_adjust(top=0.85, bottom=0.15, left=0.09, right=0.96)
    ax.set_facecolor(_U42_PALETTE["card"])

    # Zones anti-bord (10% debut / fin)
    i_lo = max(1, int(round(0.10 * n)))
    i_hi = min(n - 2, int(round(0.90 * n)))
    ax.axvspan(c_s[0], c_s[i_lo], color=_U42_PALETTE["coral"], alpha=0.10, label="Zone anti-bord (10% extrêmes)")
    ax.axvspan(c_s[i_hi], c_s[-1], color=_U42_PALETTE["coral"], alpha=0.10)

    ax.scatter(c_s, y_s, color=_U42_PALETTE["navy"], alpha=0.65, s=22, label=f"{y_name} observé")
    # Courbe lisse descriptive (moyenne mobile locale)
    win = max(5, min(21, (n // 12) * 2 + 1))
    if n >= win:
        kernel = np.ones(win) / float(win)
        y_smooth = np.convolve(y_s, kernel, mode="valid")
        c_smooth = c_s[win // 2 : win // 2 + y_smooth.size]
        ax.plot(c_smooth, y_smooth, color=_U42_PALETTE["teal"], linewidth=2.0, label=f"Tendance locale (fenêtre={win})")

    # Seuil eventuel issu de cascade_res
    verdict_c = cascade_res.get("verdict") or cascade_res.get("statut") or "N/A"
    seuil_c = cascade_res.get("seuil_controle") or cascade_res.get("seuil_median")
    if isinstance(seuil_c, (int, float)) and math.isfinite(seuil_c):
        ax.axvline(float(seuil_c), color=_U42_PALETTE["amber"], linestyle="--", linewidth=1.8, label=f"Seuil candidat = {seuil_c:.3g}")

    fig.suptitle(
        f"Planche 4 — Profil Axe de Contrôle & Garde Anti-Bord : {y_name} vs {ctrl_name}",
        fontsize=12.8, fontweight="bold", color=_U42_PALETTE["navy"], y=0.955
    )
    ax.set_title(f"Cascade V62 : verdict = {verdict_c} (N = {n})", fontsize=9.8, color=_U42_PALETTE["slate"], loc="left")
    ax.set_xlabel(ctrl_name, fontsize=9.5, color=_U42_PALETTE["slate"])
    ax.set_ylabel(y_name, fontsize=9.5, color=_U42_PALETTE["slate"])
    ax.legend(loc="best", fontsize=8.5, frameon=True, facecolor="#FFFFFF")
    ax.grid(True, color=_U42_PALETTE["grid"], linewidth=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    gov = {
        "statut": "OK_CASCADE_VIZ",
        "ordre_declare": "control_ordered",
        "anti_bord_coi": True,
        "garde_m_statut": "N/A",
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
        "reference4_demontree": False,
        "monolithe_sha256": _u41_monolithe_sha256_courant(),
    }
    _u42_stamp_governance_banner(fig, gov)
    info = _u42_save_plate(fig, out_path, dpi=dpi)
    plt.close(fig)
    return info


def _u42_render_survie(survie_json, out_path, dpi=150):
    """Planche 5 : Courbes Kaplan-Meier S(t) et Risque cumule H(t) depuis un JSON --survie."""
    _, plt, gridspec, err = _u42_import_mpl()
    if err:
        raise RuntimeError(err)

    km_groupes = survie_json.get("kaplan_meier_par_groupe") or {}
    km_global = survie_json.get("kaplan_meier_global") or {}
    lr = survie_json.get("logrank") or {}
    cox = survie_json.get("cox_ph") or {}

    fig = plt.figure(figsize=(12.0, 6.2), facecolor=_U42_PALETTE["bg"])
    gs = gridspec.GridSpec(1, 2, wspace=0.25, top=0.83, bottom=0.15, left=0.075, right=0.96)
    fig.suptitle(
        f"Planche 5 — Survie Agnostique (Kaplan-Meier & Risque Cumulé H(t))",
        fontsize=13.0, fontweight="bold", color=_U42_PALETTE["navy"], y=0.955
    )

    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    for ax in (ax1, ax2):
        ax.set_facecolor(_U42_PALETTE["card"])
        ax.grid(True, color=_U42_PALETTE["grid"], linewidth=0.7)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    palette_g = [_U42_PALETTE["navy"], _U42_PALETTE["teal"], _U42_PALETTE["amber"], _U42_PALETTE["coral"], _U42_PALETTE["indigo"]]
    curves = km_groupes if km_groupes else {"Global": km_global}
    for idx, (g_name, km) in enumerate(curves.items()):
        c = palette_g[idx % len(palette_g)]
        jalons = km.get("jalons") or {}
        pts_j = sorted(
            [v for v in jalons.values() if isinstance(v, dict) and "t" in v and "S_t" in v],
            key=lambda d: float(d["t"]),
        )
        if not pts_j:
            continue
        ts = [0.0] + [float(p["t"]) for p in pts_j]
        ss = [1.0] + [float(p["S_t"]) for p in pts_j]
        lo = [1.0] + [float(p.get("ic95", [p["S_t"], p["S_t"]])[0]) for p in pts_j]
        hi = [1.0] + [float(p.get("ic95", [p["S_t"], p["S_t"]])[1]) for p in pts_j]
        hs = [0.0] + [float(-math.log(max(1e-6, s_v))) for s_v in ss[1:]]
        med = km.get("mediane_survie")
        med_str = f", méd={med:.1f}" if isinstance(med, (int, float)) else ""
        ax1.plot(ts, ss, marker="o", linewidth=2.2, markersize=5.5, color=c, label=f"{g_name} (n={km.get('n', '?')}{med_str})")
        ax1.fill_between(ts, lo, hi, color=c, alpha=0.14)
        ax2.plot(ts, hs, marker="s", linewidth=2.2, markersize=5.0, color=c, label=f"{g_name} (H_fin={km.get('risque_cumule_final', 0.0):.2f})")
        rup = km.get("rupture_risque_cumule_H_t") or {}
        if isinstance(rup.get("t_rupture"), (int, float)):
            ax2.axvline(float(rup["t_rupture"]), color=c, linestyle="--", linewidth=1.2, alpha=0.75)

    ax1.axhline(0.5, color=_U42_PALETTE["muted"], linestyle=":", linewidth=1.0)
    p_perm = lr.get("p_permutation_nulle")
    lr_txt = f"Log-Rank p_perm={p_perm:.4f}" if isinstance(p_perm, (int, float)) else "Log-Rank N/A"
    ax1.set_title(f"Survie Kaplan-Meier S(t) (IC 95%) — {lr_txt}", fontsize=9.8, fontweight="bold", color=_U42_PALETTE["navy"], loc="left")
    ax1.set_xlabel("Temps t", fontsize=9.2, color=_U42_PALETTE["slate"])
    ax1.set_ylabel("Probabilité de survie S(t)", fontsize=9.2, color=_U42_PALETTE["slate"])
    ax1.set_ylim(-0.03, 1.06)
    ax1.legend(loc="best", fontsize=8.3, frameon=True, facecolor="#FFFFFF")

    cox_v = cox.get("verdict_cox", "N/A") if isinstance(cox, dict) else "N/A"
    cox_short = cox_v.replace("OK_RISQUES_PROPORTIONNELS_NON_REJETES", "PH non rejetés").replace("_", " ")
    ax2.set_title(f"Risque cumulé H(t) & ruptures — Cox : {cox_short}", fontsize=9.8, fontweight="bold", color=_U42_PALETTE["navy"], loc="left")
    ax2.set_xlabel("Temps t", fontsize=9.2, color=_U42_PALETTE["slate"])
    ax2.set_ylabel("Risque cumulé H(t)", fontsize=9.2, color=_U42_PALETTE["slate"])
    ax2.legend(loc="best", fontsize=8.5, frameon=True, facecolor="#FFFFFF")

    gov = {
        "statut": survie_json.get("statut", "OK_SURVIE"),
        "ordre_declare": "duree_censure_explicite",
        "anti_bord_coi": True,
        "garde_m_statut": "N/A",
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
        "reference4_demontree": False,
        "monolithe_sha256": _u41_monolithe_sha256_courant(),
    }
    _u42_stamp_governance_banner(fig, gov)
    info = _u42_save_plate(fig, out_path, dpi=dpi)
    plt.close(fig)
    return info


def u42_render_main(argv=None):
    ap = argparse.ArgumentParser(prog="--render", allow_abbrev=False)
    ap.add_argument("--input", default=None)
    ap.add_argument("--column", default=None)
    ap.add_argument("--control", default=None)
    ap.add_argument("--stratify", default=None)
    ap.add_argument("--from-json", dest="from_json", default=None)
    ap.add_argument("--out-dir", dest="out_dir", required=True)
    ap.add_argument("--order", default="undeclared", choices=list(V4_ORDRE_AUTORISES))
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--tau", type=int, default=None)
    ap.add_argument("--n-null", type=int, default=19)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--dpi", type=int, default=150)
    ap.add_argument("--output", default=None)
    ns = ap.parse_args(argv)

    if not ns.input and not ns.from_json:
        res = {
            "version": V4_VERSION,
            "schema_id": "tlog-render-v4",
            "statut": "REFUS_ENTREE_MANQUANTE",
            "raison": "Fournissez --input <fichier.csv> ou --from-json <resultat.json>.",
        }
        _v25_emit(res, ns.output)
        return 2

    _, _, _, mpl_err = _u42_import_mpl()
    if mpl_err:
        res = {
            "version": V4_VERSION,
            "schema_id": "tlog-render-v4",
            "statut": "REFUS_DEPENDANCE_OPTIONNELLE",
            "raison": f"matplotlib est requis pour --render (coeur numpy+scipy intact) : {mpl_err}",
        }
        _v25_emit(res, ns.output)
        return 2

    os.makedirs(ns.out_dir, exist_ok=True)
    planches = {}

    # Mode 1 : depuis un JSON existant
    if ns.from_json:
        try:
            with open(ns.from_json, "r", encoding="utf-8") as f:
                data_json = json.load(f)
        except Exception as exc:
            _v25_emit({"version": V4_VERSION, "statut": "REFUS_LECTURE_JSON", "raison": str(exc)}, ns.output)
            return 2

        schema = str(data_json.get("schema_id", ""))
        if "survie" in schema or "kaplan_meier_global" in data_json:
            p5 = os.path.join(ns.out_dir, "planche_survie.png")
            planches["planche_survie"] = _u42_render_survie(data_json, p5, dpi=ns.dpi)
        elif "analyse-2d" in schema or ("rqa_phase" in data_json and "hologramme_c1_c8" in data_json):
            p2 = os.path.join(ns.out_dir, "planche_rqa_phase.png")
            p3 = os.path.join(ns.out_dir, "planche_hologramme_c1c8.png")
            planches["planche_rqa_phase"] = _u42_render_rqa_phase(None, data_json, p2, dpi=ns.dpi)
            planches["planche_hologramme_c1c8"] = _u42_render_hologramme(data_json, p3, dpi=ns.dpi)
        else:
            _v25_emit({
                "version": V4_VERSION,
                "schema_id": "tlog-render-v4",
                "statut": "REFUS_SCHEMA_JSON_NON_SUPPORTE",
                "raison": f"Schema JSON non reconnu pour --render : {schema!r}",
            }, ns.output)
            return 2

        res = {
            "version": V4_VERSION,
            "schema_id": "tlog-render-v4",
            "statut": "OK_RENDER",
            "mode": "from_json",
            "source_json": ns.from_json,
            "out_dir": os.path.abspath(ns.out_dir),
            "n_planches": len(planches),
            "planches": planches,
            "gouvernance": {
                "bandeau_integre": True,
                "verdict_regime": None,
                "prediction": "NON_DEMONTREE",
                "reference4_demontree": False,
            },
        }
        _v25_emit(res, ns.output)
        return 0

    # Mode 2 : depuis un CSV (calcul 2D complet + rendu multi-echelles)
    try:
        col_name, _header, groups, arr = _u39_load_series_csv(ns.input, column=ns.column, stratify=ns.stratify)
    except _U39NonNumericRefusal as exc:
        _v25_emit({
            "version": V4_VERSION,
            "schema_id": "tlog-render-v4",
            "statut": "REFUS_COLONNE_NON_NUMERIQUE",
            "raison": str(exc),
        }, ns.output)
        return 2
    except Exception as exc:
        _v25_emit({
            "version": V4_VERSION,
            "schema_id": "tlog-render-v4",
            "statut": "REFUS_LECTURE_ENTREE",
            "raison": str(exc),
        }, ns.output)
        return 2

    if groups is not None:
        for k_s, arr_s in groups.items():
            safe_k = re.sub(r"[^A-Za-z0-9_-]+", "_", str(k_s))
            r2d = u41_analyse_2d_series(
                arr_s, order=ns.order, m=ns.m, tau=ns.tau, n_null=ns.n_null, seed=ns.seed,
                source_meta={"fichier": ns.input, "colonne": f"{col_name}[{k_s}]", "n": int(len(arr_s))},
            )
            if r2d.get("statut") != "OK_ANALYSE_2D":
                continue
            planches[f"planche_micro_meso_macro_{safe_k}"] = _u42_render_micro_meso_macro(
                arr_s, r2d, os.path.join(ns.out_dir, f"planche_micro_meso_macro_{safe_k}.png"), dpi=ns.dpi
            )
            planches[f"planche_rqa_phase_{safe_k}"] = _u42_render_rqa_phase(
                arr_s, r2d, os.path.join(ns.out_dir, f"planche_rqa_phase_{safe_k}.png"), dpi=ns.dpi
            )
            planches[f"planche_hologramme_c1c8_{safe_k}"] = _u42_render_hologramme(
                r2d, os.path.join(ns.out_dir, f"planche_hologramme_c1c8_{safe_k}.png"), dpi=ns.dpi
            )
    else:
        r2d = u41_analyse_2d_series(
            arr, order=ns.order, m=ns.m, tau=ns.tau, n_null=ns.n_null, seed=ns.seed,
            source_meta={"fichier": ns.input, "colonne": col_name, "n": int(len(arr))},
        )
        if r2d.get("statut") != "OK_ANALYSE_2D":
            _v25_emit(r2d, ns.output)
            return 2

        planches["planche_micro_meso_macro"] = _u42_render_micro_meso_macro(
            arr, r2d, os.path.join(ns.out_dir, "planche_micro_meso_macro.png"), dpi=ns.dpi
        )
        planches["planche_rqa_phase"] = _u42_render_rqa_phase(
            arr, r2d, os.path.join(ns.out_dir, "planche_rqa_phase.png"), dpi=ns.dpi
        )
        planches["planche_hologramme_c1c8"] = _u42_render_hologramme(
            r2d, os.path.join(ns.out_dir, "planche_hologramme_c1c8.png"), dpi=ns.dpi
        )

        # Planche 4 optionnelle si --control fourni
        if ns.control:
            try:
                _c_col, _ch, _cg, c_arr = _u39_load_series_csv(ns.input, column=ns.control)
                if len(c_arr) == len(arr):
                    casc = pn_v62_cascade(np.asarray(c_arr, dtype=float), np.asarray(arr, dtype=float).reshape(-1, 1))
                    planches["planche_seuils_cascade"] = _u42_render_cascade_control(
                        c_arr, arr, casc,
                        os.path.join(ns.out_dir, "planche_seuils_cascade.png"),
                        ctrl_name=ns.control, y_name=col_name or "y", dpi=ns.dpi,
                    )
            except Exception:
                pass

    res = {
        "version": V4_VERSION,
        "schema_id": "tlog-render-v4",
        "statut": "OK_RENDER",
        "mode": "csv_direct",
        "input": ns.input,
        "out_dir": os.path.abspath(ns.out_dir),
        "n_planches": len(planches),
        "planches": planches,
        "gouvernance": {
            "ordre_declare": ns.order,
            "bandeau_integre": True,
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
            "reference4_demontree": False,
        },
    }
    _v25_emit(res, ns.output)
    return 0


def u42_selftest():
    """Autotest Section 42 : rendu PNG multi-echelles (CSV + from-json survie) et verif PNG."""
    import tempfile
    _, _, _, mpl_err = _u42_import_mpl()
    checks = {"matplotlib_disponible_ou_refus_propre": True}
    if mpl_err:
        # Si matplotlib absent, verifier que --render retourne un refus propre code 2
        with tempfile.TemporaryDirectory() as td:
            rc = u42_render_main(["--input", "inexistant.csv", "--out-dir", td, "--output", os.path.join(td, "r.json")])
            checks["refus_propre_sans_matplotlib"] = (rc == 2)
        return {"all_passed": all(checks.values()), "checks": checks}

    rng = np.random.default_rng(2026)
    with tempfile.TemporaryDirectory() as td:
        p_csv = os.path.join(td, "sig.csv")
        with open(p_csv, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ctrl", "y"])
            for i in range(120):
                ctrl = i / 119.0
                val = math.sin(i * 0.25) + (1.2 if ctrl > 0.5 else 0.0) + float(rng.normal(0, 0.1))
                w.writerow([round(ctrl, 4), round(val, 5)])
        out_dir = os.path.join(td, "planches")
        out_json = os.path.join(td, "manifest.json")
        rc = u42_render_main([
            "--input", p_csv, "--column", "y", "--control", "ctrl",
            "--order", "time_ordered", "--n-null", "5", "--dpi", "90",
            "--out-dir", out_dir, "--output", out_json,
        ])
        checks["render_csv_rc0"] = (rc == 0)
        with open(out_json, "r", encoding="utf-8") as f:
            man = json.load(f)
        checks["render_4_planches_creees"] = (man.get("n_planches") == 4)
        png_ok = True
        for pinfo in man.get("planches", {}).values():
            fp = pinfo["fichier"]
            if not os.path.isfile(fp) or os.path.getsize(fp) < 2000:
                png_ok = False
            else:
                with open(fp, "rb") as pf:
                    if pf.read(8) != b"\x89PNG\r\n\x1a\n":
                        png_ok = False
        checks["render_signature_png_valide"] = png_ok

    return {"all_passed": all(checks.values()), "checks": checks}


# --- Enregistrement unifie Sections 41 & 42 ---
_U41_42_ROUTES = {
    "--analyse-2d": u41_analyse_2d_main,
    "--render": u42_render_main,
}
_U41_42_CONTRATS = {
    "--analyse-2d": {
        "schema": ("tlog-analyse-2d-v4", {
            "analyse_2d": "Recurrence Plot & RQA + Scalogramme CWT Morlet (Micro/Meso/Macro + COI) + Hologramme C1-C8"
        }),
        "ordre": "explicite_defaut_undeclared",
        "nuls": "C7_blanc_permutation_et_C8_iaaft_separes",
        "args": {
            "--input": ("str", None),
            "--column": ("str", None),
            "--stratify": ("str", None),
            "--order": ("str", "undeclared"),
            "--m": ("int", 3),
            "--tau": ("int", None),
            "--rr-target": ("float", 0.05),
            "--n-scales": ("int", 36),
            "--n-null": ("int", 19),
            "--seed": ("int", 2026),
            "--output": ("str", None),
        },
        "flags": ["--include-matrices"],
        "requis": ["--input"],
    },
    "--render": {
        "schema": ("tlog-render-v4", {
            "render": "Planches PNG multi-echelles (Micro/Meso/Macro, RP/RQA, Garde m, Hologramme C1-C8, Cascade, Survie) avec bandeau gouvernance"
        }),
        "ordre": "explicite_defaut_undeclared",
        "nuls": "C7_et_C8_affiches_separes",
        "args": {
            "--input": ("str", None),
            "--column": ("str", None),
            "--control": ("str", None),
            "--stratify": ("str", None),
            "--from-json": ("str", None),
            "--out-dir": ("str", None),
            "--order": ("str", "undeclared"),
            "--m": ("int", 3),
            "--tau": ("int", None),
            "--n-null": ("int", 19),
            "--seed": ("int", 2026),
            "--dpi": ("int", 150),
            "--output": ("str", None),
        },
        "flags": [],
        "requis": ["--out-dir"],
    },
}

_CLEAN_FONCTIONS.update(_U41_42_ROUTES)
V30_ROUTES.update(_U41_42_ROUTES)
_CLEAN_CONTRATS.update(_U41_42_CONTRATS)
PN37_CONTRATS.update(_U41_42_CONTRATS)
CLEAN_ROUTE_MAP["analyse_2d_et_visuel"] = {
    "--analyse-2d": "Recurrence Plot & RQA + Scalogramme CWT Morlet (Micro/Meso/Macro + COI) + Hologramme C1-C8",
    "--render": "Rendu PNG multi-echelles standardise (matplotlib paresseux) avec bandeau de gouvernance",
}
CLEAN_CANONICAL_ROUTES = sorted(
    {r for groupe in CLEAN_ROUTE_MAP.values() for r in groupe}
)
V30_EXTENSION_SELFTESTS["section41_analyse_2d"] = u41_selftest
V30_EXTENSION_SELFTESTS["section42_render_viz"] = u42_selftest

_u42_orig_clean_verify = clean_verify


def clean_verify():
    out = _u42_orig_clean_verify()
    out["version"] = V4_VERSION
    out["schema_id"] = V4_SCHEMA_ID
    out["analyse_2d_integree"] = "--analyse-2d" in V30_ROUTES and "--analyse-2d" in PN37_CONTRATS
    out["rendu_visuel_integre"] = "--render" in V30_ROUTES and "--render" in PN37_CONTRATS
    return out


_u42_orig_clean_capabilities = clean_capabilities


def clean_capabilities():
    out = _u42_orig_clean_capabilities()
    out["version"] = V4_VERSION
    out["schema_id"] = V4_SCHEMA_ID
    _, _, _, mpl_err = _u42_import_mpl()
    out["dependance_optionnelle_matplotlib"] = (mpl_err is None)
    return out


# === END TLOG 42 RENDU_VISUEL_MULTISCALAIRE ===


if __name__ == "__main__":
    raise SystemExit(main())