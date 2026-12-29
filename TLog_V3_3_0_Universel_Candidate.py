#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TLog V3.3.0-candidate-s83 — outil universel moderne, statique et autonome.
Auteur de la théorie : TagPrint / Zackary Drasse-Ménard.
Qualification observation et support en section 02A, CLI native stricte par défaut;
Gardes natives de support TwoNN et Levina–Bickel; contrats typés.
S60-T : ancien moteur v6.2 archivé séparément, aucun chargement historique.
Voie 3 S45 intégrée statiquement (sémantique distincte), registre et formule théorique communs.
S47 : qualification du conflit de voisinage quasi-équidistant Levina–Bickel (natif et F3).
S51 : qualification exacte des entropies de la grille D1 native, métadonnées uniquement.
S55-A : scellement canonique intégral et deux routes descriptives optionnelles.
La V4.4.2 est une inspiration non fusionnée; C1–C4, F1/F2/F3 intacts.
S57 : qualification technique opt-in du support, de la croissance locale et des 29 champs.
S61 : calcul de séparation par moments centraux, contrat prospectif explicite et variantes Theiler opt-in.
S62 : support Theiler F3 D2 en slots originaux après sous-échantillonnage; séparation métrologique opt-in.
S80 : nuage F3 non ordonné opt-in ; cloud externe holographique refusé explicitement.
S81 : ergonomie CLI, erreurs de lecture explicites, guide intégré.
S83 : prétraitement affine qualifié et calibration scalaire conditionnelle, tous deux optionnels.
Leur utilisation n’est ni une décision physique ni une modification automatique de T_log.
Aucun résultat de campagne embarqué. Candidature logicielle, non-validation physique.

MODE D'EMPLOI — fichier unique, Python 3.10+ ; NumPy et SciPy requis.
  python <ce_fichier.py> --help-all       Inventaire et premiers pas.
  python <ce_fichier.py> --doctor         Environnement déclaré.
  python <ce_fichier.py> --verify         Scellement, textes, registre.
  python <ce_fichier.py> --input donnees.csv --column x --axis-kind index --qualify
  Les routes F3 ou optionnelles (ex. --f3, --loupe) se placent en premier ;
  utiliser leur propre --help. Déclarer l'axe, l'ordre et les unités physiques :
  une ligne CSV ne constitue pas une mesure de temps vérifiée.

CARTE DU CODE (repères BEGIN TLOG / END TLOG) :
  01 théorie originale, formule et contrats ; 02/02A numérique et ingestion ;
  03 registre des 29 champs ; 04 nuls et incertitude ; 05–06 voies natives/axes ;
  07A outils expérimentaux ; 08 tests/CLI ; 09 F3, sémantique distincte ;
  10 interface et routes ; 11–13 multi-axes, loupe, périodicité exploratoire ;
  14–15 extensions ; 16–17 support et métrologie ; 18–19 causalité des calculs
  de préfixe et qualification numérique (pas d'inférence causale) ;
  20 géométrie F3 non ordonnée, opt-in ; 21 prétraitement qualifié ;
  22 calibration conditionnelle du flot ; 23 table d’interfaces unique.
  Les deux nouvelles fonctions publiques sont detrend_series et calibrate_scalar_flow.
  --detrend --help ; --calibrate-flow --help. Aucun chaînage automatique :
  la calibration exige le couplage brut positif, jamais un résidu ou T_log.
  Les valeurs F1/F2/F3 ne sont pas
  interchangeables. Les classes expérimentales élargies restent hors moteur.
  Candidat technique distinct : aucune promotion ni étude physique implicite.
"""
from __future__ import annotations

_TLOG_SECTION_SHA256 = {
    '01 THEORIE_ET_CONTRATS': 'd2843b1a6688477b5cdff2d859d83a1a2874fbd5adaba9abe5fd798904606b92',
    '02 NUMERIQUE_ET_PRETRAITEMENT': 'ad72777730386c785e20d1a4ad5a2ce5898ee4a648aad92fdd698456eaf306a3',
    '02A QUALIFICATION_OBSERVATION_SUPPORT': '9ee0ed728bc60f4fe01c15dd4ee2ae95c8fd5cd8754905988a286513119e0bda',
    '03 REGISTRE_ESTIMATEURS': '085e3d90aa703809eb45434cc9c4fe65c155f939756edb6e33ddb9d9051f99e0',
    '04 NULS_INCERTITUDE_C4': '1812a3fa34c56fd804217554c4a6bdaaba090328f0cdabd37ac91921b53e195c',
    '05 TRIANGULATION_VOIES': '8c7d2cd087799adb62a2c521d65f7c584997b5a18ebc338f0b87d0dfb309113a',
    '06 AXES_MULTI_FLUX': '2b6bebfe4b09c57e557533f2f40b58cfb09b432b6f4571b42de55ca3bc92d83f',
    '07A EXTENSIONS_EXPERIMENTALES': 'f5dcd454efeb73e1c7f0261117741751511a76e7376daa9df3b31a0ef5711004',
    '08 TESTS_LOGICIELS_ET_INTERFACE': '0d09dd09c9a8726ef35dc200c3eed5a9d170d594c770ad2062f80e7726e285b8',
    '09 VOIE_3_BLACKBOX_QUALIFIEE': '08f0381a72f14dbc7aa57a339dd9a727e0a117301e21edb7b8a9b75ffb963de4',
    '10 INTERFACE_UNIFIEE': 'c74d6856eff63994b3c495bf0c72ec4509ac200e7912ba0d6ae108edc6b4e2b7',
    '11 MULTI_AXES_CONTROLES': 'eb14246328eb59aef670661d5310b61757bd4156f31c767048c615b98ad8c124',
    '12 LOUPE_MULTISCALAIRE': '1ee9438ea09c22636e8e099fa694fcf85b1f0bd6c6b23dcff350e6923df8ea34',
    '13 NUL_PERIODIQUE_EXPLORATOIRE': 'd200116bfd9dc4c4fed73de240e3f4b8209c0aa3c96e16eddd94b30b92273359',
    '14 INTERFACE_EXTENSIONS_V30': '829cd8b6e3e85e13cd875206ad57814682e659688e35b51434124b27ac12d763',
    '15 S55_QUALIFICATION_EXPLORATOIRE': 'df2dbef62a58d7cc0a3eb59e19ed21827269f29fceafb4bd09a69b6afa8794d6',
    '16 S57_QUALIFICATION_METROLOGIQUE': '71ffc5fb95fa2030f392c23b9e4010a7a9320bd480130bd6b28067cf805eb61f',
    '17 S57_SUPPORT_MULTI_FLUX': 'f44e1556399e68e56f44952eaf48f7f0a92251ac308c25c0cc82d5c659b65fb1',
    '18 S61_CONTRATS_PROSPECTIFS': '3364d9394343708a9351fef1e9a021a6850e12a8ed4813a76e1705603dd8ecd0',
    '19 S62_CONTRATS_METROLOGIQUES': 'd51ed768ae99343a639e4a493943306b1ff667e368391e9494ba63efc775ddea',
    '20 S80_NUAGE_NON_ORDONNE': 'aa0451f5a8e368e6ee74a88e2f12d4d3cd8cf7fad7c36386550b2e799ddfff49',
    '21 PRETRAITEMENT_QUALIFIE': '092605bf8893bd2bed6b947c281500356bdfa4c03029010683b7a12ae4304341',
    '22 CALIBRATION_CONDITIONNELLE_DU_FLOT': '672f30dbf505a2055818e4325f29aa3ec11712ae2c0d9d67ca6ef1822c47ff45',
    '23 TABLE_UNIQUE_DES_INTERFACES': '69bff1d69078c70df0f835682605b522ef16a910b40e88a50f65f08c92500f8e',
}
_TLOG_ARCHIVED_LEGACY_SLICE_SHA256 = (
    '9ebde60aecd44472eea59863052e5b3495519516d7e859d53ca6dbe7e121d5f3'
)
_TLOG_REGISTRY_SHA256 = (
    'a7883ac114aa59b8f3256b2f4598ab0e1abae945109bb774a9b911a64e64fcd2'
)
# fmt: off
_TLOG_SOURCE_SEAL_SHA256 = 'c2da648792747c63294e474bb65f72b0d5fd72518c1a12e52363998fb59bcaad'
# fmt: on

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


VERSION = "3.3.0-candidate-s83"
S83_PARENT_SHA256 = "c4e57f77765be01bc916511a8594363372b2fee77524cb815d8f1f5c23a5bdd7"
S81_PARENT_SHA256 = "0165f55e785885c918767c5fb1de9d397d46f2832e40a0f13d13eb947437b636"
S80_PARENT_SHA256 = "e7d5fd136e5535653d7e6acfa0aad9ca0cc4fdc6bb5b8ce5fde5d7c5fd2894fc"
S68_PARENT_SHA256 = "f89401dc3e894aa3c42a909b67e0fb75baa36d65d9d2024ffe09a8ec3fa70464"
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
    if info["status"] == "unresolved_resolution":
        raise ValueError("Résolution insuffisante : support numérique non résolu.")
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
        # Classe 3 — Divergence (sous-familles homogènes exposées séparément)
        "LevinaBickel": _safe(lambda: levina_bickel_series(x)),
        "PCAIntrinsic95": _safe(lambda: pca_intrinsic_95(x)),
        "LocalPCA": _safe(lambda: local_pca_dimension(x)),
        "GraphDimension": _safe(lambda: graph_cluster_dimension(x)),
        "MFA_Dim": _safe(lambda: mfa_dimension(x)),
        "LZ76_Witness": _safe(lambda: lz76_complexity(x)),
        # Classe 4 — Référence spectrale / dynamique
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
    raw_min = max(6, int(float(min_group_frac) * n_original))
    raw_admissible = _admissible_splits(cs, raw_min, n_original - raw_min, tie_safe=tie_safe)
    if density_correction == "uniformize" and len(raw_admissible) == 0:
        density_applied = "uniformize_not_applied_no_raw_admissible_split"
    elif density_correction == "uniformize":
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
    raw_cs = cs.copy()
    raw_n = len(raw_cs)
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
        raw_h = max(6, int(round(float(wf) * raw_n)))
        if density_correction == "uniformize" and not len(_admissible_splits(raw_cs, raw_h, raw_n - raw_h, tie_safe=tie_safe)):
            continue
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
    matrice fournie doit être la matrice brute ; score réel et scores nuls
    utilisent les matrices résidualisées par le même filtre).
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
        no_raw_global = bool(grouping and grouping.get("grouping_not_applied"))
        observed_mat = (
            flux_mat - v25_physical_smooth(flux_mat, ctrl_vec, bandwidth_frac)
            if surrogate_residualize and not no_raw_global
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
            if local_scan and no_raw_global:
                local_real = {"evaluable": False, "non_evaluable_reason": "raw_control_no_admissible_split_for_smooth_null", "max_separation": None, "scales": [], "best_overall": None}
            elif local_scan:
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


# === BEGIN TLOG 07A EXTENSIONS_EXPERIMENTALES ===
def s17_joint_table(shape, train_counts, test_counts, alpha=0.5):
    import numpy as np
    import itertools
    import math

    if len(shape) != 4 or any(
        type(k) is not int or k < 2 or k > 8 for k in shape
    ):
        raise ValueError(
            "shape doit comporter quatre cardinalités entières de 2 à 8"
        )
    cells = math.prod(shape)
    if cells > 4096:
        raise ValueError("support supérieur à 4096 cellules")
    if (
        not isinstance(alpha, (int, float))
        or isinstance(alpha, bool)
        or not math.isfinite(alpha)
        or alpha <= 0
    ):
        raise ValueError("alpha strictement positif fini requis")

    def parse(values):
        a = np.asarray(values)
        if (
            a.size != cells
            or a.dtype.kind not in "iuf"
            or not np.isfinite(a).all()
            or np.any(a < 0)
            or np.any(a != np.floor(a))
        ):
            raise ValueError(
                "comptages entiers non négatifs dans le support déclaré"
            )
        a = a.astype(float).reshape(-1)
        if not 0 < a.sum() <= 2**53 or np.any(a > 2**53):
            raise ValueError("taille totale positive représentable requise")
        return a

    t = parse(train_counts)
    v = parse(test_counts)
    N = float(t.sum())
    M = float(v.sum())
    p = (t + alpha) / (N + alpha * cells)
    states = np.array(
        list(itertools.product(*(range(k) for k in shape))), dtype=int
    )
    res = []
    for order in (1, 2, 3, 4):
        if order == 4:
            q = p.copy()
            it = 0
            err = 0.0
        else:
            constraints = []
            for subset in itertools.combinations(range(4), order):
                dims = tuple(shape[i] for i in subset)
                idx = np.ravel_multi_index(states[:, subset].T, dims)
                ncat = math.prod(dims)
                m = np.bincount(idx, weights=p, minlength=ncat)
                constraints.append((idx, ncat, m))
            q = np.full(cells, 1 / cells)
            for it in range(1, 4001):
                for idx, ncat, m in constraints:
                    current = np.bincount(idx, weights=q, minlength=ncat)
                    q *= (m / current)[idx]
                err = max(
                    float(
                        np.max(
                            abs(
                                np.bincount(idx, weights=q, minlength=ncat) - m
                            )
                        )
                    )
                    for idx, ncat, m in constraints
                )
                if err <= 1e-10:
                    break
            else:
                raise RuntimeError(
                    "IPF non convergente; aucune comparaison déclarée"
                )
        if np.any(q <= 0) or abs(float(q.sum()) - 1) > 1e-9:
            raise RuntimeError("Loi non normalisée ou cellule non positive")
        H = float(-np.sum(q * np.log2(q)))
        L = float(-np.sum(v * np.log2(q)) / M)
        res.append(
            {
                "order": order,
                "entropy_train_bits": H,
                "test_logloss_bits": L,
                "marginal_error": float(err),
                "iterations": it,
                "q": q.tolist(),
            }
        )
    gains = [
        {
            "order": k + 1,
            "connected_train_bits": res[k - 1]["entropy_train_bits"]
            - res[k]["entropy_train_bits"],
            "held_gain_bits": res[k - 1]["test_logloss_bits"]
            - res[k]["test_logloss_bits"],
        }
        for k in (1, 2, 3)
    ]
    return {
        "scope": "experimental S17; matched joint categorical counts; no physical, regime, or causal verdict",
        "shape": list(shape),
        "n_train": int(N),
        "n_test": int(M),
        "alpha_per_cell": float(alpha),
        "fits": res,
        "gains": gains,
    }


def s18_exact4(counts, alpha=0.02):
    import numpy as np
    import math
    c = np.asarray(counts)
    if (
        c.size != 16
        or c.dtype.kind not in "iuf"
        or not np.isfinite(c).all()
        or np.any(c < 0)
        or np.any(c != np.floor(c))
    ):
        raise ValueError(
            "16 comptages entiers non négatifs dans ordre binaire 0000...1111 requis"
        )
    if (
        not isinstance(alpha, (int, float))
        or isinstance(alpha, bool)
        or not math.isfinite(alpha)
        or not 0 < alpha < 1
    ):
        raise ValueError("alpha entre 0 et 1 requis")
    if np.any(c > 1000000) or sum(map(int,c.ravel())) > 1000000:
        raise ValueError("limite énumération: 1 000 000 enregistrements")
    c = c.astype(np.int64).reshape(16)
    n = int(c.sum())
    parity = np.array(
        [1 if int(j).bit_count() % 2 == 0 else -1 for j in range(16)],
        dtype=np.int64,
    )
    if n == 0:
        return {
            "status": "unavailable",
            "n": 0,
            "p": None,
            "log_p": None,
            "p_underflow": None,
            "p_numeric_status": "UNAVAILABLE_NO_OBSERVATIONS",
            "decision_numeric_status": "UNAVAILABLE_NO_OBSERVATIONS",
            "decision_boundary_sensitive": None,
            "reject": None,
            "alpha": alpha,
            "fiber_size": 0,
        }
    lo = -int(c[parity > 0].min())
    hi = int(c[parity < 0].min())
    t = np.arange(lo, hi + 1, dtype=np.int64)
    plus = [int(v) for v in c[parity > 0]]
    minus = [int(v) for v in c[parity < 0]]
    # Adjacent weights w(k+1)/w(k) are exact ratios of positive integers.
    # Locate the mode without rounded logs. The sequence is log-concave.
    def ratio(k):
        return math.prod(v-k for v in minus), math.prod(v+k+1 for v in plus)
    left, right = lo, hi
    while left < right:
        mid = (left + right)//2
        num, den = ratio(mid)
        if num > den:
            left = mid+1
        else:
            right = mid
    mode = left
    # Balanced multiplication avoids a linear chain of growing giant integers.
    def range_product(a,b):
        if b < a:
            return 1
        if b-a < 64:
            return math.prod(range(a,b+1))
        m = (a+b)//2
        return range_product(a,m)*range_product(m+1,b)
    reference = sorted(map(int,c))
    def at_most_observed(k):
        # Compare reciprocal factorial weights exactly relative to observation.
        # Sorting is purely algebraic cancellation, not a change to the fiber.
        candidate = sorted([v+k for v in plus]+[v-k for v in minus])
        if candidate == reference:
            return True
        num, den = 1, 1
        for a,b in zip(candidate,reference):
            if a > b:
                num *= range_product(b+1,a)
            elif a < b:
                den *= range_product(a+1,b)
        return num >= den
    # Lower-probability configurations form two tails (inclusive exact ties).
    if at_most_observed(mode):
        chosen = np.ones(len(t), dtype=bool)
    else:
        l,r=lo,mode
        while l<r:
            mid=(l+r)//2
            if at_most_observed(mid): l=mid+1
            else: r=mid
        lower=l
        l,r=mode,hi+1
        while l<r:
            mid=(l+r)//2
            if at_most_observed(mid): r=mid
            else: l=mid+1
        chosen=(t<lower)|(t>=l)
    # Stable mass evaluation relative to the mode; tie membership above exact.
    # Compute logs of integer ratios via sums in extended precision.
    ld=np.longdouble
    if len(t)>1:
        k=t[:-1].astype(ld)
        delta=np.zeros(len(k),dtype=ld)
        for v in minus: delta += np.log(ld(v)-k)
        for v in plus: delta -= np.log(ld(v)+k+1)
        # Integrate separately from the mode, avoiding cancellation of large logs.
        mi=mode-lo
        lw=np.zeros(len(t),dtype=ld)
        lw[:mi]=-np.cumsum(delta[:mi][::-1],dtype=ld)[::-1]
        lw[mi+1:]=np.cumsum(delta[mi:],dtype=ld)
        w=np.exp(lw)
    else:
        lw=np.zeros(1,dtype=ld)
        w=np.ones(1,dtype=ld)
    total_mass=np.sum(w,dtype=ld)
    selected=lw[chosen]
    # Recenter selected log-weights separately: their entire tail can be
    # smaller than even extended precision's smallest representable mass.
    selected_max=np.max(selected)
    log_p_ld=min(ld(0),selected_max+np.log(np.sum(np.exp(selected-selected_max),dtype=ld))-np.log(total_mass))
    log_p=float(log_p_ld)
    w /= total_mass
    p_ld=min(ld(1),np.sum(w[chosen],dtype=ld))
    p = min(1.0, float(p_ld))
    p_underflow = p == 0.0
    boundary_sensitive = p == float(alpha)
    if n <= 4096 and len(t) <= 512:
        # The bounded exact branch controls integer-rational cost. Starting
        # relative mass 1 is arbitrary and cancels in the normalized ratio.
        from fractions import Fraction
        mass = Fraction(1)
        total_exact = Fraction(0)
        selected_exact = Fraction(0)
        for k in range(lo, hi+1):
            total_exact += mass
            if chosen[k-lo]:
                selected_exact += mass
            if k < hi:
                num, den = ratio(k)
                mass *= Fraction(num, den)
        reject = selected_exact <= Fraction.from_float(float(alpha))*total_exact
        decision_status = "EXACT_RATIONAL_MASS_VS_BINARY64_ALPHA"
    elif p_underflow:
        reject = bool(log_p_ld <= np.log(ld(alpha)))
        decision_status = "APPROXIMATE_EXTENDED_LOG_MASS"
    else:
        reject = bool(p_ld <= ld(alpha))
        decision_status = "APPROXIMATE_EXTENDED_MASS"
    return {
        "status": "ok",
        "n": n,
        "p": p,
        "log_p": log_p,
        "p_underflow": p_underflow,
        "p_numeric_status": "UNDERFLOW_REPRESENTATIONAL_ZERO_NOT_EXACT_ZERO" if p_underflow else "REPRESENTED_BINARY64",
        "decision_numeric_status": decision_status,
        "decision_boundary_sensitive": bool(boundary_sensitive),
        "decision_boundary_definition": "DISPLAYED_BINARY64_P_EQUALS_BINARY64_ALPHA; large-fiber decisions use available floating precision, not exact rational mass",
        "reject": bool(reject),
        "alpha": float(alpha),
        "fiber_size": len(t),
        "t_min": lo,
        "t_max": hi,
        "observed_parity": float(c @ parity / n),
        "conditional_mean_parity": float((c @ parity + 16 * (t @ w)) / n),
        "scope": "conditioned on all three-way margins; assumes iid paired complete binary observations and fixed binning; observed statistical interaction only, not latent mechanism or physical causation",
    }


def s19_contract(records, metadata):
    import numpy as np

    m = metadata
    a = np.asarray(records, dtype=float)
    if a.ndim != 2 or a.shape[1] != 4:
        raise ValueError("four columns required")
    n = len(a)
    reasons = []
    complete = np.all(np.isfinite(a), axis=1)
    binary = bool(np.all(np.isin(a[np.isfinite(a)], [0.0, 1.0])))
    ids = m.get("unit_ids")
    aligned = m.get("alignment") == "verified"
    if ids is not None and len(ids) != n:
        raise ValueError("unit_ids length")
    if ids is not None and any(not isinstance(x, (str, int)) for x in ids):
        raise ValueError("unit ids scalar")
    independent = m.get("independent_units") == "documented"
    sampling = m.get("sampling") == "identically_distributed"
    bins = m.get("binning") == "frozen"
    semantics = m.get("semantics") == "documented"
    # An independent cluster is sampled by first record before any inspection/missingness.
    ix = np.arange(n)
    repeated = ids is not None and len(set(ids)) != n
    if (
        repeated
        and m.get("replicate_rule") == "first_predeclared"
        and independent
    ):
        seen = set()
        ix = np.asarray(
            [i for i, k in enumerate(ids) if not (k in seen or seen.add(k))],
            dtype=int,
        )
    elif repeated:
        reasons.append("REPEATED_UNITS_NO_FROZEN_RULE")
    keep = ix[complete[ix]]
    if not aligned:
        reasons.append("ALIGNMENT_UNVERIFIED")
    if not semantics:
        reasons.append("SEMANTICS_UNVERIFIED")
    if not independent or ids is None:
        reasons.append("INDEPENDENCE_UNVERIFIED")
    if not sampling:
        reasons.append("COMMON_LAW_UNVERIFIED")
    if not bins:
        reasons.append("BINS_NOT_FROZEN")
    if not binary:
        reasons.append("NON_BINARY")
    if len(keep) < 64:
        reasons.append("INSUFFICIENT_COMPLETE_UNITS")
    # Observation of complete cases is not the full pre-selection law.
    missing = bool(np.any(~complete[ix]))
    inclusion = m.get("inclusion", "unknown")
    if missing and inclusion not in (
        "mcar_documented",
        "iid_selection_documented",
    ):
        reasons.append("SELECTION_LAW_UNVERIFIED")
    obs_status = "QUALIFIED_DECLARED" if not reasons else "UNQUALIFIED"
    full_law = obs_status == "QUALIFIED_DECLARED" and (
        not missing or inclusion == "mcar_documented"
    )
    origin = "UNIDENTIFIABLE_FROM_OBSERVED_LAW"
    if (
        m.get("reference") == "independent_documented"
        and m.get("identification") == "design_justified"
        and full_law
    ):
        origin = "REFERENCE_COMPARISON_ELIGIBLE_NOT_CAUSAL_PROOF"
    counts = None
    if obs_status == "QUALIFIED_DECLARED":
        codes = (a[keep].astype(int) @ np.array([8, 4, 2, 1])).astype(int)
        counts = np.bincount(codes, minlength=16).tolist()
    return {
        "n_rows": n,
        "n_units_declared": len(set(ids)) if ids is not None else None,
        "n_selected_before_missingness": len(ix),
        "n_complete_selected": len(keep),
        "descriptive": (
            "QUALIFIED"
            if aligned and semantics and len(keep) > 0
            else "UNQUALIFIED"
        ),
        "exact_observed_law": obs_status,
        "target": "COMPLETE_CASE_LAW" if missing else "OBSERVED_LAW",
        "full_preselection_law_eligible": bool(full_law),
        "physical_origin": origin,
        "reasons": reasons,
        "selected_rows": keep.tolist(),
        "counts": counts,
    }


# Numeric/temporal support qualification, separate from statistical exact4 gate.


def s19_axis_contract(
    streams, *, axis_kind, alignment_tolerance=0.0, gap_limit=None
):
    import numpy as np

    if axis_kind not in ("time", "external_control", "spatial", "joint_shot"):
        raise ValueError("unknown axis semantics")
    if not isinstance(streams, list) or len(streams) < 2:
        raise ValueError("at least two streams")
    if not np.isfinite(alignment_tolerance) or alignment_tolerance < 0:
        raise ValueError("tolerance")
    if gap_limit is not None and (
        not np.isfinite(gap_limit) or gap_limit <= 0
    ):
        raise ValueError("gap_limit")
    details = []
    arrays = []
    reasons = []
    for s in streams:
        x = np.asarray(s["values"], dtype=float)
        t = np.asarray(s["axis"], dtype=float)
        if x.ndim != 1 or t.shape != x.shape or not np.isfinite(t).all():
            raise ValueError("invalid axis/values")
        n = len(x)
        valid = np.isfinite(x)
        dt = np.diff(t)
        if n < 2:
            ordering = "insufficient"
        elif np.all(dt > 0):
            ordering = "increasing"
        elif np.all(dt < 0):
            ordering = "decreasing"
        else:
            ordering = "nonmonotone_or_tied"
        maxgap = float(np.max(np.abs(dt))) if n >= 2 else None
        units = s.get("units")
        clock = s.get("clock_provenance")
        if not units:
            reasons.append("UNIT_UNDOCUMENTED")
        if axis_kind == "time" and ordering != "increasing":
            reasons.append("TEMPORAL_ORDER_INVALID")
        if axis_kind == "time" and not clock:
            reasons.append("CLOCK_UNDOCUMENTED")
        if (
            axis_kind == "time"
            and gap_limit is not None
            and maxgap is not None
            and maxgap > gap_limit
        ):
            reasons.append("GAP_EXCEEDS_LIMIT")
        if n < 64:
            reasons.append("SHORT_SUPPORT")
        if not valid.all():
            reasons.append("MISSING_NOT_COMPACTED")
        details.append(
            {
                "n": n,
                "n_finite": int(valid.sum()),
                "support": float(np.max(t) - np.min(t)) if n else None,
                "order": ordering,
                "max_gap": maxgap,
                "median_spacing": float(np.median(dt)) if n >= 2 else None,
                "units": units,
                "clock_provenance": clock,
                "group_provenance": s.get("group_provenance"),
                "finite_positions": np.flatnonzero(valid).tolist(),
            }
        )
        arrays.append((t, valid))
    ref = arrays[0][0]
    joint = np.ones(len(ref), dtype=bool)
    skew = []
    for t, valid in arrays:
        if t.shape != ref.shape:
            reasons.append("SUPPORT_LENGTH_MISMATCH")
            skew.append(None)
            joint = None
            continue
        delta = float(np.max(np.abs(t - ref))) if len(t) else 0.0
        skew.append(delta)
        if delta > alignment_tolerance:
            reasons.append("AXIS_MISMATCH")
        if joint is not None:
            joint &= valid
    return {
        "axis_kind": axis_kind,
        "streams": details,
        "max_skew": skew,
        "n_joint_finite": int(joint.sum()) if joint is not None else None,
        "numerical_support": "QUALIFIED" if not reasons else "UNQUALIFIED",
        "reasons": sorted(set(reasons)),
        "sorting_policy": "never reorder original samples; external-control sort copy only, retain original index",
        "statistical_independence": "NOT_ESTABLISHED_BY_SUPPORT_CHECK",
        "orientation": "PREDICTOR_TARGET_DESCRIPTIVE_NOT_CAUSAL",
    }


def _s68_numeric_csv(path, header=False):
    """Numeric CSV with explicit empty row slots. Never silently skip records."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f, strict=True))
    names = rows.pop(0) if header and rows else None
    ncols = len(names) if names is not None else next((len(r) for r in rows if r), 0)
    if not ncols or (names is not None and (not all(n.strip() for n in names) or len(set(names)) != ncols)):
        raise ValueError("En-tête/colonnes numériques valides requis")
    values=[]
    for row in rows:
        if not row or (len(row)==1 and not row[0].strip() and ncols>1):
            values.append([float("nan")]*ncols)
        elif len(row)!=ncols:
            raise ValueError("Nombre de colonnes incohérent")
        else:
            values.append([float(v) if v.strip() else float("nan") for v in row])
    return names, np.asarray(values,float).reshape(-1,ncols)


def s8_discrete(argv):
    """S8 experimental descriptive profile for unordered joint binary observations.
    No inference of T_log/dimension or entanglement from discrete outcomes.
    """
    import numpy as np, json, sys, argparse, itertools, hashlib
    from pathlib import Path

    PROTOCOL = {
        'input': 'rows of jointly acquired binary observations, explicit encoding 01 or pm1; optional nonnegative integer frequency weights, missing values NaN. Never infer order or fabricate chronology.',
        'output': 'exact empirical entropy (plug-in biased finite sample), effective collision support, pair MI and joint intersections, connected centered moments up to order five on same complete subset, Hamming distance distribution on complete rows only. Missingness can induce dependence. No inferential p-values, no calibrated class detector.',
        'limits': 'Hamming histogram exact for <=2048 occupied complete row states, otherwise not available. Max order five for p<=12; p>12 caps at pair. Minimum 24 observed draws per subset by default; data with fewer remain unavailable. Continuous d/Tlog not applicable; do not map to C1-C4.',
    }

    def entropy(p):
        return float(-np.sum(p[p > 0] * np.log(p[p > 0])))

    def binary_profile(rows, encoding, weights=None, min_joint=24):
        x = np.asarray(rows, dtype=float)
        if x.ndim != 2 or not 1 <= x.shape[1] <= 128 or len(x) == 0:
            raise ValueError('nonempty 2-D matrix, 1–128 columns')
        if encoding not in ('01', 'pm1'):
            raise ValueError('explicit encoding 01 or pm1 required')
        if np.isinf(x).any():
            raise ValueError('infinity not allowed')
        legal = [0, 1] if encoding == '01' else [-1, 1]
        if not np.isin(x[np.isfinite(x)], legal).all():
            raise ValueError('nonbinary observation')
        if not isinstance(min_joint, int) or min_joint < 1:
            raise ValueError('min_joint positive integer')
        if weights is None:
            w = np.ones(len(x), dtype=np.int64)
        else:
            w = np.asarray(weights)
            if (
                w.shape != (len(x),)
                or not np.all(np.isfinite(w))
                or np.any(w < 0)
                or not np.all(w == np.floor(w))
                or w.sum() > 2**52
            ):
                raise ValueError('integer nonnegative weights')
            w = w.astype(np.int64)
        if w.sum() <= 0:
            raise ValueError('zero total weight')
        x = x * 2 - 1 if encoding == '01' else x.copy()
        # Degeneracy expressed in labels: constant observations are valid, missing are not zeros.
        p = x.shape[1]
        out = {
            'contract': PROTOCOL,
            'encoding': encoding,
            'n_variables': p,
            'n_total': int(w.sum()),
            'missing_per_channel': [
                int(w[~np.isfinite(x[:, j])].sum()) for j in range(p)
            ],
            'dimension_physical': None,
            'T_log_physical': None,
            'continuous_status': 'NOT_APPLICABLE_CONTINUOUS_CLOUD_DIMENSION',
            'complete': {},
            'univariate': [],
            'relations': [],
        }

        def subset(v):
            mask = np.isfinite(x[:, v]).all(1) & (w > 0)
            return x[np.ix_(mask, v)], w[mask]

        z, q = subset(tuple(range(p)))
        n = int(q.sum())
        out['complete']['n'] = n
        if n >= min_joint:
            states, ix = np.unique(z, axis=0, return_inverse=True)
            ct = np.bincount(ix, weights=q)
            pr = ct / n
            out['complete'].update(
                {
                    'status': 'OK_DESCRIPTIVE',
                    'unique_states': len(states),
                    'duplicate_draws': n - len(states),
                    'entropy_nats': entropy(pr),
                    'collision_support': float(1 / (pr @ pr)),
                }
            )
            if len(states) <= 2048:
                hist = np.zeros(p + 1)
                # block computation bounds memory even at p128
                for j in range(0, len(states), 64):
                    d = np.sum(
                        states[j : j + 64, None, :] != states[None, :, :],
                        axis=2,
                    )
                    ww = pr[j : j + 64, None] * pr[None, :]
                    hist += np.bincount(
                        d.ravel(), weights=ww.ravel(), minlength=p + 1
                    )
                out['complete']['hamming_distribution'] = hist.tolist()
                out['complete']['hamming_mean'] = float(
                    hist @ np.arange(p + 1)
                )
            else:
                out['complete']['hamming_distribution'] = None
                out['complete']['hamming_status'] = 'UNAVAILABLE_SUPPORT_LIMIT'
        else:
            out['complete']['status'] = 'INSUFFICIENT_JOINT'
        for j in range(p):
            z, q = subset((j,))
            n = int(q.sum())
            out['univariate'].append(
                {
                    'column': j,
                    'n': n,
                    'prob_plus': (
                        float(q[z[:, 0] > 0].sum() / n)
                        if n >= min_joint
                        else None
                    ),
                }
            )
        for k in range(2, min(p, 5 if p <= 12 else 2) + 1):
            for u in itertools.combinations(range(p), k):
                z, q = subset(u)
                n = int(q.sum())
                r = {
                    'subset': list(u),
                    'n_joint': n,
                    'status': (
                        'INSUFFICIENT_JOINT'
                        if n < min_joint
                        else 'OK_DESCRIPTIVE'
                    ),
                    'centered_moment': None,
                    'connected_cumulant': None,
                    'mutual_information_nats': None,
                }
                if n >= min_joint:
                    pr = q / n
                    z = z - pr @ z
                    val = float(pr @ np.prod(z, axis=1))
                    kappa = val
                    if k >= 4:
                        for a in itertools.combinations(range(k), 2):
                            b = tuple(j for j in range(k) if j not in a)
                            if k == 4 and a > b:
                                continue
                            kappa -= float(
                                (pr @ np.prod(z[:, a], axis=1))
                                * (pr @ np.prod(z[:, b], axis=1))
                            )
                    r.update(centered_moment=val, connected_cumulant=kappa)
                    if k == 2:
                        a, b = subset(u)[0].T
                        ct = np.bincount(
                            (2 * (a > 0) + (b > 0)).astype(int),
                            weights=q,
                            minlength=4,
                        ).reshape(2, 2)
                        f = ct / n
                        r['mutual_information_nats'] = max(
                            0.0,
                            entropy(f.sum(0))
                            + entropy(f.sum(1))
                            - entropy(f.ravel()),
                        )
                out['relations'].append(r)
        return out

    def tests():
        # parity distribution, exact lower marginals, repeated states retained
        x = np.array(list(itertools.product([0.0, 1.0], repeat=3)))
        a = binary_profile(x, '01', np.full(8, 10), 1)
        par = x[(x.sum(1) % 2) == 0]
        b = binary_profile(par, '01', np.full(4, 20), 1)
        c = binary_profile(np.repeat(par, 20, axis=0), '01', min_joint=1)
        ck = {
            'zero_order_independent_pair_MI': all(
                z['mutual_information_nats'] == 0
                for z in a['relations']
                if len(z['subset']) == 2
            ),
            'zero_pair_MI_on_parity': all(
                z['mutual_information_nats'] == 0
                for z in b['relations']
                if len(z['subset']) == 2
            ),
            'triple_detected': abs(
                abs(b['relations'][-1]['connected_cumulant']) - 1
            )
            < 1e-12
            and abs(a['relations'][-1]['connected_cumulant']) < 1e-12,
            'counts_preserved': b['complete']['duplicate_draws'] == 76
            and a['complete']['duplicate_draws'] == 72,
            'weighted_equal_expansion': abs(
                b['complete']['entropy_nats'] - c['complete']['entropy_nats']
            )
            < 1e-12
            and np.allclose(
                b['complete']['hamming_distribution'],
                c['complete']['hamming_distribution'],
            ),
            'row_permutation_invariance': np.allclose(
                binary_profile(par[::-1], '01', np.full(4, 20), 1)['complete'][
                    'hamming_distribution'
                ],
                b['complete']['hamming_distribution'],
            ),
            'hamming_geometry_difference': not np.allclose(
                a['complete']['hamming_distribution'],
                b['complete']['hamming_distribution'],
            ),
            'hamming_mean_equal': abs(
                a['complete']['hamming_mean'] - b['complete']['hamming_mean']
            )
            < 1e-12,
            'continuous_guard': b['dimension_physical'] is None
            and b['T_log_physical'] is None,
        }
        m = x.copy()
        m[:4, 0] = np.nan
        m[4:, 1] = np.nan
        d = binary_profile(m, '01', np.full(8, 10), 1)
        ck['missing_no_disjoint_pairs'] = (
            d['relations'][0]['n_joint'] == 0
            and d['relations'][0]['connected_cumulant'] is None
            and d['complete']['status'] == 'INSUFFICIENT_JOINT'
        )
        e = binary_profile(np.zeros((24, 3)), '01')
        ck['constant_retained'] = (
            e['complete']['unique_states'] == 1
            and e['complete']['entropy_nats'] == 0
            and all(a['prob_plus'] == 0 for a in e['univariate'])
        )
        try:
            binary_profile([[0, 2]], '01')
            ck['illegal_alphabet_rejected'] = False
        except ValueError:
            ck['illegal_alphabet_rejected'] = True
        ck = {k: bool(v) for k, v in ck.items()}
        assert all(ck.values()), ck
        return {
            'checks': ck,
            'n_passed': sum(ck.values()),
            'parity': b,
            'uniform': a,
            'missing': d,
            'constant': e,
        }

    def cli(argv=None):
        ap = argparse.ArgumentParser(
            description='S8 profil discret expérimental'
        )
        ap.add_argument('csv', nargs='?')
        ap.add_argument('--encoding', choices=['01', 'pm1'])
        ap.add_argument('--min-joint', type=int, default=24)
        ap.add_argument('--output')
        ap.add_argument('--test', action='store_true')
        ap.add_argument('--header', action='store_true')
        a = ap.parse_args(argv)
        s46_protect_paths(ap, [a.csv], [a.output])
        if a.test:
            r = tests()
        else:
            if not a.csv or not a.encoding:
                ap.error('csv et --encoding requis')
            r = binary_profile(
                _s68_numeric_csv(a.csv, header=a.header)[1],
                a.encoding,
                min_joint=a.min_joint,
            )
        s = json.dumps(
            r, sort_keys=True, ensure_ascii=False, allow_nan=False, indent=2
        )
        if a.output:
            Path(a.output).write_text(s + '\n')
        else:
            print(s)
        return 0

    return cli(argv)


def s10_ablation(argv):
    from types import SimpleNamespace

    M = SimpleNamespace(
        scan_threshold_maxsep=scan_threshold_maxsep,
        clean_json=clean_json,
        v25_unique_fluxes=v25_unique_fluxes,
        _inverse_density_weights=_inverse_density_weights,
        _cohen_d_signed_at_split=_cohen_d_signed_at_split,
    )
    """S10 all directed native control/target ablations, explicitly descriptive.
Rows are paired cross-sectional observations; never independent time compression.
"""
    import os
    import numpy as np, json, pathlib, hashlib, itertools, sys, argparse, importlib.util, csv, math

    def sha(b):
        return hashlib.sha256(b).hexdigest()

    def dump(path, x):
        pathlib.Path(path).write_text(
            json.dumps(
                x, sort_keys=True, separators=(',', ':'), allow_nan=False
            )
        )

    def simple_result(
        x, j, targets, density='inverse_density', aggregation='mean'
    ):
        # x finite matrix and original column indexes. For pair guard copies of control.
        n = len(x)
        c = x[:, j]
        q = x[:, targets]
        meta = {
            'n': n,
            'control': j,
            'targets': list(targets),
            'density': density,
            'aggregation': aggregation,
        }
        if not targets or n < 12:
            return meta | {
                'status': 'INSUFFICIENT_JOINT',
                'score': None,
                'boundary': None,
            }
        if len(np.unique(c)) < 2:
            return meta | {
                'status': 'CONSTANT_CONTROL',
                'score': None,
                'boundary': None,
            }
        if len(targets) == 1 and np.array_equal(c, q[:, 0]):
            return meta | {
                'status': 'DUPLICATE_CONTROL_TARGET',
                'score': None,
                'boundary': None,
            }
        native = M.scan_threshold_maxsep(
            q,
            c,
            exhaustive=True,
            detail_top=len(targets),
            aggregation=aggregation,
            topk=3,
            density_correction=density,
            return_profile=False,
        )
        if not native['evaluable']:
            return meta | {
                'status': 'NO_ADMISSIBLE_SPLIT',
                'score': None,
                'boundary': None,
            }
        signed = [
            {
                'target': targets[int(d['flux_index'])],
                'd': (
                    float(d['d_signed']) if 'd_signed' in d else float(d['d'])
                ),
                'extra': M.clean_json(d),
            }
            for d in native['d_signed_top']
        ]
        # independently detect zero within-group variance even if native score suppresses deterministic separation
        split = native['boundary_control']
        a = c < split
        b = ~a
        degen = []
        for t in targets:
            v = x[:, t]
            if (
                np.var(v[a]) == 0
                and np.var(v[b]) == 0
                and v[a].mean() != v[b].mean()
            ):
                degen.append(t)
        return meta | {
            'status': 'OK_DESCRIPTIVE',
            'score': float(native['max_separation']),
            'boundary': float(split),
            'signed': signed,
            'admissible': native['n_admissible'],
            'duplicate_groups': native['duplicate_groups'],
            'retained': native['retained_original_flux_indices'],
            'degenerate_different_means': degen,
            'constant_targets': [t for t in targets if np.ptp(x[:, t]) == 0],
            'duplicate_control_targets': [
                t for t in targets if np.array_equal(c, x[:, t])
            ],
        }

    def transfer(x, j, targets, boundary, density, aggregation):
        meta = {'n': len(x), 'boundary': boundary}
        if boundary is None or not targets or len(x) < 12:
            return meta | {'status': 'UNAVAILABLE_BOUNDARY', 'score': None}
        c = x[:, j]
        o = np.argsort(c, kind='mergesort')
        cs = c[o]
        k = int(np.searchsorted(cs, boundary, side='left'))
        minimum = max(6, int(0.08 * len(cs)))
        if k < minimum or len(cs) - k < minimum:
            return meta | {
                'status': 'UNAVAILABLE_GROUP_SIZE',
                'score': None,
                'pre': k,
                'post': len(cs) - k,
            }
        f = x[o][:, targets]
        f, keep, dups = M.v25_unique_fluxes(f)
        w = (
            M._inverse_density_weights(cs)[0]
            if density == 'inverse_density'
            else None
        )
        d = M._cohen_d_signed_at_split(f, k, weights=w)
        v = np.abs(d)
        score = float(
            v.mean()
            if aggregation == 'mean'
            else np.sort(v)[-min(3, len(v)) :].mean()
        )
        deg = [
            targets[keep[i]]
            for i in range(f.shape[1])
            if np.var(f[:k, i]) == 0
            and np.var(f[k:, i]) == 0
            and f[:k, i].mean() != f[k:, i].mean()
        ]
        return meta | {
            'status': 'OK_DESCRIPTIVE',
            'score': score,
            'pre': k,
            'post': len(cs) - k,
            'degenerate_different_means': deg,
            'signed': [
                {'target': targets[keep[i]], 'd': float(v)}
                for i, v in enumerate(d)
            ],
        }

    def pairwise(dev, held, names):
        p = len(names)
        pairs = []
        for j in range(p):
            for t in range(p):
                if j == t:
                    continue
                masks = [np.isfinite(a[:, [j, t]]).all(1) for a in (dev, held)]
                a, b = dev[masks[0]], held[masks[1]]
                # full table other columns may contain NaN but functions read only selected columns.
                variants = []
                for den in ('inverse_density', 'none'):
                    aa = simple_result(a, j, [t], den)
                    bb = simple_result(b, j, [t], den)
                    variants.append(
                        {
                            'density': den,
                            'dev': aa,
                            'held_rescan': bb,
                            'held_fixed': transfer(
                                b, j, [t], aa['boundary'], den, 'mean'
                            ),
                        }
                    )
                pairs.append(
                    {
                        'control': j,
                        'target': t,
                        'pair_n_dev': len(a),
                        'pair_n_held': len(b),
                        'variants': variants,
                    }
                )
        return pairs

    def groups(dev, held, names):
        p = len(names)
        ma = np.isfinite(dev).all(1)
        mb = np.isfinite(held).all(1)
        a, b = dev[ma], held[mb]
        rows = []
        for j in range(p):
            others = [k for k in range(p) if k != j]
            sets = (
                [tuple(others)]
                + [tuple(k for k in others if k != t) for t in others]
                + [(t,) for t in others]
            )
            if p <= 8:
                sets += [
                    x
                    for k in range(1, len(others) + 1)
                    for x in itertools.combinations(others, k)
                ]
            sets = list(dict.fromkeys(s for s in sets if s))
            for subset in sets:
                aggs = [('inverse_density', 'mean')]
                if tuple(others) == subset:
                    aggs += [
                        ('none', 'mean'),
                        ('inverse_density', 'topk'),
                        ('none', 'topk'),
                    ]
                for den, agg in aggs:
                    aa = simple_result(a, j, list(subset), den, agg)
                    bb = simple_result(b, j, list(subset), den, agg)
                    rows.append(
                        {
                            'control': j,
                            'targets': list(subset),
                            'density': den,
                            'aggregation': agg,
                            'dev': aa,
                            'held_rescan': bb,
                            'held_fixed': transfer(
                                b, j, list(subset), aa['boundary'], den, agg
                            ),
                        }
                    )

        # Global per-control score (not independent observations) and full edge/target/control removals.
        def aggregation(mode):
            full = {
                r['control']: r[mode]['score']
                for r in rows
                if len(r['targets']) == p - 1
                and r['density'] == 'inverse_density'
                and r['aggregation'] == 'mean'
            }
            edge = {
                (
                    r['control'],
                    next(
                        k
                        for k in range(p)
                        if k != r['control'] and k not in r['targets']
                    ),
                ): r[mode]['score']
                for r in rows
                if len(r['targets']) == p - 2
                and p > 2
                and r['density'] == 'inverse_density'
                and r['aggregation'] == 'mean'
            }

            def av(v):
                a = [x for x in v if x is not None]
                return {
                    'mean': float(np.mean(a)) if a else None,
                    'n_controls': len(a),
                }

            base = av(full.values())
            out = {
                'full': base,
                'leave_control': [],
                'leave_target': [],
                'leave_edge': [],
            }
            for i in range(p):
                out['leave_control'].append(
                    {'control': i, **av(x for j, x in full.items() if j != i)}
                )
                out['leave_target'].append(
                    {
                        'target': i,
                        **av(
                            edge.get((j, i)) if j != i else x
                            for j, x in full.items()
                        ),
                    }
                )
                for t in range(p):
                    if t != i:
                        out['leave_edge'].append(
                            {
                                'control': i,
                                'target': t,
                                **av(
                                    edge.get((j, t)) if j == i else x
                                    for j, x in full.items()
                                ),
                            }
                        )
            return out

        return {
            'listwise_n_dev': len(a),
            'listwise_n_held': len(b),
            'all_subsets_exhaustive': p <= 8,
            'rows': rows,
            'global_ablations': {
                m: aggregation(m) for m in ('dev', 'held_rescan', 'held_fixed')
            },
        }

    def graph_ablations(pairs, p):
        # Every removal computed on same available pair scores, not re-scanning a multivariate panel.
        out = {}
        for stage in ('dev', 'held_rescan', 'held_fixed'):
            q = np.full((p, p), np.nan)
            for z in pairs:
                v = z['variants'][0][stage]['score']
                if v is not None:
                    q[z['control'], z['target']] = v
            mask = np.isfinite(q)
            z = np.where(mask, q, 0.0)
            total = z.sum()
            n = int(mask.sum())

            def a(s, k):
                return [float(s / k) if k else None, int(k)]

            out[stage] = {
                'full': a(total, n),
                'leave_control': [
                    a(total - z[j, :].sum(), n - int(mask[j, :].sum()))
                    for j in range(p)
                ],
                'leave_target': [
                    a(total - z[:, j].sum(), n - int(mask[:, j].sum()))
                    for j in range(p)
                ],
                'leave_edge': [
                    [i, j, *a(total - z[i, j], n - int(mask[i, j]))]
                    for i in range(p)
                    for j in range(p)
                    if i != j
                ],
            }
        return out

    def ablation(dev, held, names, group=True):
        if len(set(names)) != len(names) or len(names) < 2:
            raise ValueError('unique named columns required')
        dev = np.asarray(dev, float)
        held = np.asarray(held, float)
        assert dev.ndim == held.ndim == 2 and dev.shape[1] == held.shape[
            1
        ] == len(names)
        if np.isinf(dev).any() or np.isinf(held).any():
            raise ValueError('infinite data not allowed')
        pairs = pairwise(dev, held, names)
        return {
            'names': names,
            'n_dev': len(dev),
            'n_held': len(held),
            'pairs': pairs,
            'pair_graph_ablations': graph_ablations(pairs, len(names)),
            'groups': groups(dev, held, names) if group else None,
        }

    def read_csv(path):
        return _s68_numeric_csv(path, header=True)

    def cli(argv=None, model=None):
        nonlocal M
        if model is not None:
            M = model
        ap = argparse.ArgumentParser(
            description='Ablations S10 descriptives, toutes orientations'
        )
        ap.add_argument('dev')
        ap.add_argument('held')
        ap.add_argument('--output', required=True)
        ap.add_argument('--pair-only', action='store_true')
        a = ap.parse_args(argv)
        s46_protect_paths(ap, [a.dev, a.held], [a.output])
        if pathlib.Path(a.dev).samefile(a.held) or hashlib.sha256(pathlib.Path(a.dev).read_bytes()).digest() == hashlib.sha256(pathlib.Path(a.held).read_bytes()).digest():
            raise ValueError("DEV et HELD identiques : séparation des fichiers requise")
        n, x = read_csv(a.dev)
        m, y = read_csv(a.held)
        if n != m:
            raise ValueError("En-têtes DEV/HELD différents")
        out = ablation(x, y, n, not a.pair_only)
        out["independence"] = "NOT_ESTABLISHED_BY_DISTINCT_FILES"
        dump(a.output, out)
        return 0

    return cli(argv, M)


def s11_guard(argv):
    from types import SimpleNamespace

    """Experimental bounded effect and explicit zero-variance guard for external-axis scans.
Does not alter frozen native implementation or reinterpret a zero as no dependence.
"""
    import numpy as np
    from scipy.stats import rankdata

    def profile(control, target, min_frac=0.08, resolution=None):
        c = np.asarray(control, float)
        y = np.asarray(target, float)
        if c.ndim != 1 or y.shape != c.shape:
            raise ValueError('aligned vectors required')
        if np.isinf(c).any() or np.isinf(y).any():
            raise ValueError('infinite observation')
        mask = np.isfinite(c) & np.isfinite(y)
        ix = np.flatnonzero(mask)
        c = c[mask]
        y = y[mask]
        n = len(y)
        base = {
            'n_original': len(mask),
            'n_joint': n,
            'joint_indices': ix.tolist(),
            'status': None,
            'best': {},
            'n_splits': 0,
        }
        if n < 12:
            return base | {'status': 'INSUFFICIENT_JOINT'}
        if np.ptp(c) == 0:
            return base | {'status': 'CONSTANT_CONTROL'}
        spread = float(np.ptp(y))
        scale = max(float(np.max(abs(y))), 1e-300)
        # Numerical guard and declared instrument resolution explicitly separate.
        if spread == 0:
            return base | {'status': 'CONSTANT_TARGET'}
        if spread <= 32 * np.finfo(float).eps * scale:
            return base | {'status': 'NUMERICAL_UNRESOLVED'}
        if resolution is not None:
            if not np.isfinite(resolution) or resolution <= 0:
                raise ValueError('resolution positive')
            if spread < resolution:
                return base | {'status': 'INSTRUMENT_UNRESOLVED'}
        o = np.argsort(c, kind='mergesort')
        c = c[o]
        y = y[o]
        k = np.arange(1, n)
        ng = max(6, int(min_frac * n))
        k = k[(k >= ng) & (n - k >= ng) & (c[:-1] != c[1:])]
        if not len(k):
            return base | {'status': 'NO_ADMISSIBLE_SPLIT'}
        # Compute stable normalized moments, retain original-unit pooled sd for historical d denominator.
        center = float(y.mean())
        ys = (y - center) / spread
        cs = np.r_[0, np.cumsum(ys)]
        cq = np.r_[0, np.cumsum(ys * ys)]
        a = cs[k]
        b = cs[-1] - a
        n0 = k.astype(float)
        n1 = n - n0
        m0 = a / n0
        m1 = b / n1
        delta = m1 - m0
        v0 = np.maximum(cq[k] - a * m0, 0) / (n0 - 1)
        v1 = np.maximum(cq[-1] - cq[k] - b * m1, 0) / (n1 - 1)
        # For exact constant groups, cumulative rounding is not variance. Detect equality via min/max of prefixes/suffixes.
        flat0 = (
            np.minimum.accumulate(y)[k - 1] == np.maximum.accumulate(y)[k - 1]
        )
        flat1 = (
            np.minimum.accumulate(y[::-1])[::-1][k]
            == np.maximum.accumulate(y[::-1])[::-1][k]
        )
        v0[flat0] = 0
        v1[flat1] = 0
        sp = np.sqrt(0.5 * (v0 + v1))
        sd = float(np.std(ys, ddof=1))
        # Historical native d zero if pooled SD original unit <=1e-12. Stable arithmetic avoids cancellation on degenerate groups.
        hist = np.divide(
            delta, sp, out=np.zeros_like(delta), where=sp * spread > 1e-12
        )
        bounded = delta / sd
        ranks = rankdata(y, method='average')
        rs = np.r_[0.0, np.cumsum(ranks)]
        # U for post compared to pre, tie count half, Cliff's delta = 2U/n0n1 -1
        U = rs[-1] - rs[k] - n1 * (n1 + 1) / 2
        cliff = np.clip(2 * U / (n0 * n1) - 1, -1, 1)
        flat = flat0 & flat1 & (abs(delta) > 0)
        near = (sp / sd <= 1e-8) & (abs(delta) > 0)
        bound = (c[k - 1] + c[k]) / 2
        for name, vals in [
            ('historical_d', hist),
            ('bounded_mean', bounded),
            ('cliff', cliff),
        ]:
            j = int(np.argmax(abs(vals)))
            base['best'][name] = {
                'score': float(abs(vals[j])),
                'signed': float(vals[j]),
                'boundary': float(bound[j]),
                'split': int(k[j]),
                'mean_difference_original_units': float(delta[j] * spread),
                'pooled_sd_original_units': float(sp[j] * spread),
                'flat_different': bool(flat[j]),
                'near_degenerate': bool(near[j]),
            }
        return base | {
            'status': 'OK_DESCRIPTIVE',
            'n_splits': len(k),
            'any_flat_different': bool(flat.any()),
            'n_flat_different': int(flat.sum()),
            'any_near_degenerate': bool(near.any()),
            'n_near_degenerate': int(near.sum()),
            'definition': 'bounded_mean=(post-pre)/SD(all observed), Cliff uses pair ranks with ties, historical_d retains original-unit denominator floor; differences of means with zero group SD flagged. Scan cross-sectional sorted control, not evidence of change in time or causation.',
        }

    """Exact guard controls; accessible descriptive CLI for new aligned numeric CSV."""
    import os
    import numpy as np, json, pathlib, sys, argparse, csv, hashlib, importlib.util

    def dump(p, o):
        pathlib.Path(p).write_text(
            json.dumps(
                o, sort_keys=True, separators=(',', ':'), allow_nan=False
            )
        )

    def exact(m):
        # Equal sized two groups, exact inverse, both within-group variance zero.
        x = np.repeat([0.0, 1.0], 32)
        y = 1 - x
        out = []
        for amp in (0.001, 1.0, 1000.0):
            for offset in (0.0, 0.37, 1e6):
                v = offset + amp * y
                q = profile(x, v)
                r = m.scan_threshold_maxsep(
                    v[:, None],
                    x,
                    exhaustive=True,
                    density_correction='none',
                    detail_top=1,
                )
                out.append(
                    {
                        'gain': amp,
                        'offset': offset,
                        'guard_status': q['status'],
                        'guard': q['best'],
                        'native_maxsep': r['max_separation'],
                        'native_signed': r['d_signed_top'][0]['d_signed'],
                        'native_score_vs_abs_signed': abs(
                            r['max_separation']
                            - abs(r['d_signed_top'][0]['d_signed'])
                        ),
                    }
                )
        ck = {}
        ck['bounded_invariant_representable'] = all(
            abs(
                r['guard']['bounded_mean']['score']
                - out[0]['guard']['bounded_mean']['score']
            )
            < 1e-6
            for r in out
        )
        ck['cliff_exact'] = all(
            r['guard']['cliff']['signed'] == -1.0 for r in out
        )
        ck['zero_variance_guard'] = all(
            r['guard']['bounded_mean']['flat_different'] for r in out
        )
        ck['constant_preserved'] = (
            profile(x, np.zeros_like(x))['status'] == 'CONSTANT_TARGET'
        )
        ck['constant_control'] = (
            profile(np.zeros_like(x), y)['status'] == 'CONSTANT_CONTROL'
        )
        c = x.copy()
        v = y.copy()
        c[::5] = np.nan
        v[1::5] = np.nan
        z = profile(c, v)
        ck['paired_missing_intersection'] = (
            z['n_joint'] == int(np.isfinite(c * v).sum())
            and z['best']['cliff']['score'] == 1.0
        )
        ck['unresolved_instrument'] = (
            profile(x, y * 0.01, resolution=0.1)['status']
            == 'INSTRUMENT_UNRESOLVED'
        )
        ck['unresolved_float'] = profile(x, 1e12 + y * 1e-4)['status'] in (
            'NUMERICAL_UNRESOLVED',
            'CONSTANT_TARGET',
        )
        # Nondegenerate scale/offset invariance of bounded and rank scores.
        rng = np.random.default_rng(251231199)
        v = y + rng.normal(0, 0.2, len(y))
        a = profile(x, v)
        b = profile(x, v * 17 + 13)
        ck['nondegenerate_affine'] = (
            abs(
                a['best']['bounded_mean']['score']
                - b['best']['bounded_mean']['score']
            )
            < 1e-12
            and a['best']['cliff']['score'] == b['best']['cliff']['score']
        )
        ck = {k: bool(v) for k, v in ck.items()}
        assert all(ck.values())
        return {
            'tests': ck,
            'n_passed': sum(ck.values()),
            'exact_controls': out,
        }

    def scan_csv(path, resolution=None):
        names, x = _s68_numeric_csv(path, header=True)
        if (
            x.ndim != 2
            or len(set(names)) != len(names)
            or len(names) != x.shape[1]
            or len(names) < 2
        ):
            raise ValueError('unique named numeric columns')
        rows = []
        for i, n in enumerate(names):
            for j, t in enumerate(names):
                if i == j:
                    continue
                p = profile(x[:, i], x[:, j], resolution=resolution)
                rows.append({'control': n, 'target': t, **p})
        return {
            'scope': 'descriptive, all oriented pairs; no time/causal inference; declared global target resolution if supplied',
            'names': names,
            'n_oriented': len(rows),
            'records': rows,
        }

    def cli(argv=None, model=None):
        ap = argparse.ArgumentParser(
            description='S11 guarded external axis comparison'
        )
        ap.add_argument('csv', nargs='?')
        ap.add_argument('--output', required=True)
        ap.add_argument('--resolution', type=float)
        ap.add_argument('--test', action='store_true')
        p = ap.parse_args(argv)
        s46_protect_paths(ap, [p.csv], [p.output])
        if p.test:
            if model is None:
                raise ValueError("moteur statique requis")
            o = exact(model)
        else:
            if not p.csv:
                ap.error('csv requis')
            o = scan_csv(p.csv, p.resolution)
        dump(p.output, o)
        return 0

    return cli(
        argv, SimpleNamespace(scan_threshold_maxsep=scan_threshold_maxsep)
    )


# === END TLOG 07A EXTENSIONS_EXPERIMENTALES ===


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
        "distribution": "universal_modern_S83_candidate",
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
        "parent_sha256": S83_PARENT_SHA256,
        "s81_previous_parent_sha256": S81_PARENT_SHA256,
        "s80_previous_parent_sha256": S80_PARENT_SHA256,
        "s68_previous_parent_sha256": S68_PARENT_SHA256,
        "s62_previous_parent_sha256": S62_PARENT_SHA256,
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
        "boundary": "One formatted modern source; 07B archived, not loaded. S61 separation/prospectivity and S62 corrected F3 D2 support; opt-in qualified separation; native/F3 remain distinct; S80 unordered cloud opt-in; scientific campaigns separate.",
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
        jobs=2,
    )
    # Execution metadata is deliberately different; compare scientific fields.
    def scientific_only(o):
        o = clean_json(o)
        return {k: v for k, v in o.items() if k != "jobs"}
    h1 = hashlib.sha256(
        json.dumps(scientific_only(o1), sort_keys=True).encode()
    ).hexdigest()
    h2 = hashlib.sha256(
        json.dumps(scientific_only(o2), sort_keys=True).encode()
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
            and args[0].partition("=")[0]
            not in (
                "--selftest",
                "--self-test",
                "--seed",
                "--strict",
                "--scan-mode",
                "--surrogate-residualize",
                "--support-output",
                "--audit-output",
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

# === BEGIN TLOG 09 VOIE_3_BLACKBOX_QUALIFIEE ===
# Source: S45 Blackbox V7.1.0. Préfixes f3_ explicites, pas d'espace de noms implicite.
# Les estimateurs du moteur F3 ne sont pas présumés égaux aux variantes natives:
# supports, plongements, Theiler, plafonds, traitements d'unités et projections diffèrent.
# Les sorties de chaque moteur conservent leur provenance.
import html as html_lib
import os

f3_VERSION = "7.1.0-candidate-s45"
f3_SCHEMA = "tlog_blackbox_v7_qualified"
f3_CRITICAL_DIM = 4.0
f3_CRIT_BAND_LOW = 3.5
f3_CRIT_BAND_HIGH = 4.5
f3_EPS = 1e-12
# Tolérance de comparaison des scores standardisés NON négatifs.
# Ce n'est ni une tolérance d'unité physique ni un intervalle statistique.
f3_RANK_TOL = 1e-12
f3_RANK_POLICY = {
    "name": "CONSERVATIVE_RELATIVE_NEAR_TIES",
    "tolerance": f3_RANK_TOL,
    "scale": "max(1, observed_nonnegative_score)",
    "resolution": "1/(B+1)",
    "comparison": "surrogate >= max(0, observed - tolerance*scale)",
    "scope": "raw, maxT and global; same statistic and same panel",
}

# Interface canonique commune; ne pas dupliquer l'inventaire des champs.
f3_ESTIMATOR_CLASSES_29: Dict[str, str] = {
    name: cls for cls, names in V25_BATTERY_CLASSES.items() for name in names
}


def f3_safe_float(val: Any) -> Optional[float]:
    """Convertit un scalaire en float JSON-compatible (None si NaN/Inf)."""
    if val is None:
        return None
    try:
        f = float(val)
    except (TypeError, ValueError):
        return None
    return f if math.isfinite(f) else None


def f3_sanitize_for_json(obj: Any) -> Any:
    """Nettoie récursivement les structures NumPy / NaN / Inf pour JSON."""
    if obj is None or isinstance(obj, (bool, str, int)):
        return obj
    if isinstance(obj, float):
        return obj if math.isfinite(obj) else None
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.floating,)):
        f = float(obj)
        return f if math.isfinite(f) else None
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return f3_sanitize_for_json(obj.tolist())
    if isinstance(obj, dict):
        return {str(k): f3_sanitize_for_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [f3_sanitize_for_json(v) for v in obj]
    return str(obj)


def f3_tlog_value(n: int, d: float) -> float:
    """Calcule T_log(n, d) = (d - 4) * log(n)."""
    if n < 2 or not np.isfinite(d):
        return float("nan")
    v = tension_formula(d, n, f3_CRITICAL_DIM)
    return float(v) if v is not None else float("nan")


def f3_subsample_cloud(
    cloud: np.ndarray,
    max_points: int = 420,
) -> Tuple[np.ndarray, int]:
    n = cloud.shape[0]
    if n <= max_points:
        return cloud, 1
    stride = int(math.ceil(n / float(max_points)))
    return cloud[::stride], stride


def f3_higuchi_fd(x: np.ndarray, k_max: Optional[int] = None) -> float:
    """Estimateur de dimension fractale de Higuchi (Classe 1, borné dans [1, 2])."""
    n = len(x)
    if n < 16 or float(np.std(x)) < f3_EPS:
        return float("nan")
    if k_max is None:
        k_max = max(6, min(32, n // 8))
    k_max = min(k_max, n // 3)
    if k_max < 3:
        return float("nan")

    ks = np.arange(1, k_max + 1, dtype=np.int64)
    lk = np.empty(len(ks), dtype=np.float64)
    for idx, k in enumerate(ks):
        lm_sum = 0.0
        valid_m = 0
        for m in range(k):
            sub = x[m::k]
            if len(sub) < 2:
                continue
            norm = (n - 1.0) / (float(len(sub) - 1) * float(k))
            lm = float(np.sum(np.abs(np.diff(sub)))) * norm / float(k)
            if lm > 0.0:
                lm_sum += lm
                valid_m += 1
        lk[idx] = (lm_sum / valid_m) if valid_m > 0 else np.nan

    valid = np.isfinite(lk) & (lk > 0.0)
    if int(np.sum(valid)) < 3:
        return float("nan")
    log_inv_k = np.log(1.0 / ks[valid].astype(np.float64))
    log_lk = np.log(lk[valid])
    slope, _ = np.polyfit(log_inv_k, log_lk, 1)
    return float(np.clip(slope, 1.0, 2.0))


def f3_dfa_core(x: np.ndarray) -> Tuple[float, float]:
    """Detrended Fluctuation Analysis (ordre 1) -> (d_dfa ∈ [1, 2], alpha)."""
    n = len(x)
    if n < 32 or float(np.std(x)) < f3_EPS:
        return float("nan"), float("nan")

    y = np.cumsum(x - np.mean(x))
    min_box = 4
    max_box = max(8, n // 4)
    if max_box <= min_box:
        return float("nan"), float("nan")

    raw_scales = np.unique(
        np.floor(
            np.logspace(math.log10(min_box), math.log10(max_box), 14)
        ).astype(int)
    )
    scales = raw_scales[raw_scales >= min_box]
    if len(scales) < 4:
        return float("nan"), float("nan")

    flucts = []
    valid_scales = []
    for s in scales:
        n_seg = n // s
        if n_seg < 2:
            continue
        segs = y[: n_seg * s].reshape(n_seg, s)
        t = np.arange(s, dtype=np.float64)
        t_centered = t - 0.5 * (s - 1.0)
        denom = float(np.dot(t_centered, t_centered))
        if denom < f3_EPS:
            continue
        seg_means = np.mean(segs, axis=1, keepdims=True)
        slopes = ((segs - seg_means) @ t_centered) / denom
        trends = seg_means + slopes[:, None] * t_centered[None, :]
        rms = float(np.sqrt(np.mean((segs - trends) ** 2)))
        if rms > f3_EPS:
            valid_scales.append(float(s))
            flucts.append(rms)

    if len(valid_scales) < 4:
        return float("nan"), float("nan")

    alpha, _ = np.polyfit(np.log(valid_scales), np.log(flucts), 1)
    alpha = float(alpha)
    d_dfa = (
        float(np.clip(2.0 - alpha, 1.0, 2.0))
        if alpha <= 1.0
        else float(np.clip(3.0 - alpha, 1.0, 2.0))
    )
    return d_dfa, alpha


def f3_estimate_delay_lag(x: np.ndarray, max_lag: Optional[int] = None) -> int:
    """Estime le délai de Takens τ via le premier passage sous 1/e de l'ACF."""
    n = len(x)
    if n < 16:
        return 1
    if max_lag is None:
        max_lag = max(2, min(n // 10, 24))
    y = x - np.mean(x)
    var = float(np.dot(y, y))
    if var < f3_EPS:
        return 1
    n_fft = 1 << int(math.ceil(math.log2(2 * n)))
    f = np.fft.rfft(y, n=n_fft)
    acf = np.fft.irfft(f * np.conj(f), n=n_fft)[: max_lag + 1]
    acf /= var

    threshold = 1.0 / math.e
    for lag in range(1, max_lag + 1):
        if acf[lag] <= threshold:
            return lag
    for lag in range(2, max_lag):
        if acf[lag] < acf[lag - 1] and acf[lag] <= acf[lag + 1]:
            return lag
    return max(1, min(3, max_lag))


def f3_information_dimension_d1(cloud: np.ndarray, theiler: int = 0) -> float:
    """Dimension d'information généralisée D1."""
    D = f3_pairwise_distances_with_theiler(cloud, theiler=theiler)
    n = D.shape[0]
    if n < 16:
        return float("nan")

    finite_d = D[np.isfinite(D) & (D > f3_EPS)]
    if finite_d.size < 32:
        return float("nan")

    q_low, q_high = np.quantile(finite_d, [0.05, 0.45])
    if (
        not np.isfinite(q_low)
        or not np.isfinite(q_high)
        or q_high <= q_low * 1.05
    ):
        return float("nan")

    radii = np.geomspace(q_low, q_high, 10)
    log_r = []
    mean_log_p = []
    valid_counts_per_row = np.sum(np.isfinite(D), axis=1).astype(np.float64)
    valid_rows = valid_counts_per_row > 0
    if int(np.sum(valid_rows)) < 10:
        return float("nan")

    D_valid = D[valid_rows]
    denom_rows = valid_counts_per_row[valid_rows]
    for r in radii:
        counts = np.sum(D_valid <= r, axis=1).astype(np.float64)
        probs = counts / denom_rows
        pos = probs > 0.0
        if int(np.sum(pos)) >= max(6, int(0.5 * len(probs))):
            log_r.append(math.log(float(r)))
            mean_log_p.append(float(np.mean(np.log(probs[pos]))))

    if len(log_r) < 4:
        return float("nan")
    slope, _ = np.polyfit(log_r, mean_log_p, 1)
    return float(np.clip(slope, 0.1, float(cloud.shape[1]) * 1.5 + 2.0))


def s46_bb_pca_detail(cloud, variance_threshold=0.95):
    """PCA Blackbox standardisée (fractionnaire), et participation ratio.

    Chaque coordonnée non constante telle que représentée est standardisée
    par son propre écart-type, avec un changement d'échelle numérique sûr
    quand nécessaire. Ceci ne certifie pas la résolution instrumentale.
    """
    result = {
        "dimension_95": None,
        "participation_ratio": None,
        "status": "NON_ESTIMABLE_INPUT",
        "metric": "COLUMN_STANDARDIZED",
        "observation_resolution": "NOT_ESTABLISHED",
        "active_columns": [],
        "constant_columns": [],
        "per_column_normalization": [],
        "n_rows": None,
        "ambient_dimension": None,
    }
    try:
        X = np.asarray(cloud, dtype=float)
        threshold = float(variance_threshold)
    except (TypeError, ValueError, OverflowError):
        return result
    if not np.isfinite(threshold) or not 0 < threshold <= 1:
        result["status"] = "INVALID_VARIANCE_THRESHOLD"
        return result
    if X.ndim == 2:
        result["n_rows"], result["ambient_dimension"] = map(int, X.shape)
    if X.ndim != 2 or len(X) < 8 or X.shape[1] < 1 or not np.isfinite(X).all():
        return result
    # Represented constants only. No absolute unit-dependent std threshold
    # used to decide if a column is a physical observation versus constant.
    active = np.any(X != X[0], axis=0)
    result["active_columns"] = np.flatnonzero(active).tolist()
    result["constant_columns"] = np.flatnonzero(~active).tolist()
    if not np.any(active):
        result["status"] = "NON_ESTIMABLE_CONSTANT_REPRESENTED"
        return result
    with np.errstate(over="ignore", under="ignore", invalid="ignore"):
        delta = X - X[0:1]
        spread = np.max(np.abs(delta), axis=0)
        mag = np.max(np.abs(X), axis=0)
        safe = (spread >= 1e-3) & (spread <= 1e100) & (mag <= 1024 * spread)
    if np.all(safe[active]) and np.max(mag) <= 1e100:
        # Exactly the historical arithmetic on ordinary data.
        std = np.std(X, axis=0)
        if np.all(np.isfinite(std[active]) & (std[active] > f3_EPS)):
            Z = (X[:, active] - np.mean(X[:, active], axis=0)) / std[active]
            result["per_column_normalization"] = ["HISTORICAL_ORDINARY"] * int(
                active.sum()
            )
        else:
            Z = None
    else:
        Z = None
    if Z is None:
        zs = []
        for j in result["active_columns"]:
            col = X[:, j]
            scale = float(spread[j])
            mode = "FIRST_ROW_DIFFERENCE_COLUMN_SCALE"
            with np.errstate(over="ignore", under="ignore", invalid="ignore"):
                if np.isfinite(scale) and scale > 0:
                    q = delta[:, j] / scale
                elif np.isfinite(mag[j]) and mag[j] > 0:
                    q = col / mag[j]
                    q = q - q[0]
                    mode = "COLUMN_MAX_BEFORE_DIFFERENCE"
                else:
                    result["status"] = "NON_ESTIMABLE_COLUMN_SCALE"
                    return result
            sd = float(np.std(q))
            if not np.isfinite(sd) or sd <= 0:
                result["status"] = "NON_ESTIMABLE_COLUMN_STD"
                return result
            z = (q - np.mean(q)) / sd
            if not np.isfinite(z).all():
                result["status"] = "NON_ESTIMABLE_STANDARDIZATION"
                return result
            zs.append(z)
            result["per_column_normalization"].append(mode)
        Z = np.column_stack(zs)
    if not np.isfinite(Z).all():
        result["status"] = "NON_ESTIMABLE_STANDARDIZATION"
        return result
    if Z.shape[1] == 1:
        # Preserve historical single-active-coordinate convention.
        result.update(
            dimension_95=1.0,
            participation_ratio=1.0,
            rank_numerical=1,
            status="AVAILABLE_DESCRIPTIVE",
        )
        return result
    try:
        _, s, _ = np.linalg.svd(Z, full_matrices=False)
    except np.linalg.LinAlgError:
        result["status"] = "NON_ESTIMABLE_SVD"
        return result
    eig = s * s
    total = float(np.sum(eig))
    if not np.isfinite(total) or total <= f3_EPS:
        result["status"] = "NON_ESTIMABLE_ENERGY"
        return result
    ratios = eig / total
    cum = np.cumsum(ratios)
    idx = int(np.searchsorted(cum, threshold))
    if idx == 0:
        d95 = float(threshold / max(ratios[0], f3_EPS))
    elif idx >= len(cum):
        d95 = float(len(cum))
    else:
        prev = float(cum[idx - 1])
        step = float(ratios[idx])
        frac = (threshold - prev) / max(step, f3_EPS)
        d95 = float(idx) + float(np.clip(frac, 0.0, 1.0))
    # Same historical fractional PCA95 and PR arithmetic.
    pr = float((total * total) / max(float(np.sum(eig * eig)), f3_EPS))
    result.update(
        dimension_95=d95,
        participation_ratio=pr,
        rank_numerical=int(
            np.count_nonzero((s / s[0]) > max(Z.shape) * np.finfo(float).eps)
        ),
        status="AVAILABLE_DESCRIPTIVE",
    )
    return result


def f3_pca_intrinsic_dimension(
    cloud: np.ndarray, variance_threshold: float = 0.95
) -> Tuple[float, float]:
    """PCA Blackbox fractionnaire sur axes standardisés et Participation Ratio."""
    d = s46_bb_pca_detail(cloud, variance_threshold)
    if d["dimension_95"] is None:
        return float("nan"), float("nan")
    return float(d["dimension_95"]), float(d["participation_ratio"])


def f3_spectral_beta_null(x: np.ndarray) -> Dict[str, Any]:
    """Pente spectrale β avec contrôle non-bloquant de loi de puissance (R² >= 0.50, β ∈ [1, 3])."""
    n = len(x)
    if n < 32 or float(np.std(x)) < f3_EPS:
        return {
            "beta": None,
            "r2": None,
            "d_null": None,
            "spectral_entropy": None,
            "status": "INSUFFICIENT_DATA",
        }

    win = np.hanning(n)
    xw = (x - np.mean(x)) * win
    psd = np.abs(np.fft.rfft(xw)) ** 2
    freqs = np.fft.rfftfreq(n, d=1.0)
    mask = (freqs > 0.0) & (psd > f3_EPS)
    freqs_v = freqs[mask]
    psd_v = psd[mask]
    if len(freqs_v) < 8:
        return {
            "beta": None,
            "r2": None,
            "d_null": None,
            "spectral_entropy": None,
            "status": "INSUFFICIENT_SPECTRUM",
        }

    p_norm = psd_v / float(np.sum(psd_v))
    spec_ent = float(
        -np.sum(p_norm * np.log(p_norm + f3_EPS)) / math.log(len(p_norm))
    )

    lo = max(1, int(0.05 * len(freqs_v)))
    hi = max(lo + 5, int(0.85 * len(freqs_v)))
    lf = np.log(freqs_v[lo:hi])
    lp = np.log(psd_v[lo:hi])

    slope, intercept = np.polyfit(lf, lp, 1)
    pred = slope * lf + intercept
    ss_res = float(np.sum((lp - pred) ** 2))
    ss_tot = float(np.sum((lp - np.mean(lp)) ** 2))
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > f3_EPS else 0.0
    beta = float(-slope)

    if r2 >= 0.50 and 1.0 <= beta <= 3.0:
        d_null = float(np.clip((5.0 - beta) / 2.0, 1.0, 2.0))
        status = "APPLICABLE"
    else:
        d_null = None
        status = "NON_APPLICABLE_NON_POWERLAW"

    return {
        "beta": beta,
        "r2": r2,
        "d_null": d_null,
        "spectral_entropy": spec_ent,
        "status": status,
    }


def f3_sample_entropy(
    x: np.ndarray, m: int = 2, r_factor: float = 0.2, max_n: int = 320
) -> float:
    """Sample Entropy vectorisée (distance de Chebyshev)."""
    n = len(x)
    if n < 24:
        return float("nan")
    std = float(np.std(x))
    if std < f3_EPS:
        return 0.0

    y = x[:: int(math.ceil(n / float(max_n)))] if n > max_n else x
    ny = len(y)
    if ny < m + 4:
        return float("nan")

    r = r_factor * float(np.std(y))
    if r <= f3_EPS:
        return 0.0

    def _count_matches(dim: int) -> int:
        k = ny - dim
        if k < 2:
            return 0
        idx = np.arange(k)[:, None] + np.arange(dim)[None, :]
        templates = y[idx]
        diff = np.abs(templates[:, None, :] - templates[None, :, :])
        dist = np.max(diff, axis=2)
        return int(np.sum(np.triu(dist <= r, k=1)))

    b_count = _count_matches(m)
    a_count = _count_matches(m + 1)
    if b_count == 0:
        return float("nan")
    if a_count == 0:
        return float(-math.log(0.5 / float(b_count)))
    return float(-math.log(float(a_count) / float(b_count)))


def f3_iaaft_surrogate(
    x: np.ndarray,
    rng: np.random.Generator,
    max_iter: int = 25,
) -> np.ndarray:
    """Iterative Amplitude Adjusted Fourier Transform (Schreiber & Schmitz, 1996)."""
    n = len(x)
    sorted_x = np.sort(x)
    target_amp = np.abs(np.fft.rfft(x))
    surr = rng.permutation(x)

    for _ in range(max_iter):
        fft_s = np.fft.rfft(surr)
        phases = np.angle(fft_s)
        spec_matched = np.fft.irfft(target_amp * np.exp(1j * phases), n=n)
        ranks = np.argsort(np.argsort(spec_matched))
        new_surr = sorted_x[ranks]
        if np.allclose(new_surr, surr, rtol=1e-5, atol=1e-8):
            surr = new_surr
            break
        surr = new_surr
    return surr


def f3_katz_fd(x: np.ndarray) -> float:
    n = len(x)
    if n < 10:
        return float("nan")
    z = f3_zscore_1d(x)
    L = float(np.sum(np.hypot(1.0, np.diff(z))))
    d = float(
        np.max(np.hypot(np.arange(1, n, dtype=np.float64), z[1:] - z[0]))
    )
    a = L / (n - 1)
    if L <= f3_EPS or d <= f3_EPS or a <= f3_EPS:
        return float("nan")
    denom = math.log10(d / a)
    if abs(denom) < 1e-12:
        return float("nan")
    return float(math.log10(n - 1) / (math.log10(n - 1) + math.log10(d / L)))


def f3_petrosian_fd(x: np.ndarray) -> float:
    n = len(x)
    if n < 10:
        return float("nan")
    dx = np.diff(x)
    sgn = np.sign(dx)
    sgn = sgn[sgn != 0]
    if len(sgn) < 2:
        return 1.0
    n_delta = int(np.sum(sgn[1:] != sgn[:-1]))
    denom = math.log10(n) + math.log10(n / (n + 0.4 * n_delta))
    return float(math.log10(n) / denom) if abs(denom) > 1e-12 else float("nan")


def f3_sevcik_fd(x: np.ndarray, *, _standardized: bool = False) -> float:
    # L'API directe qualifie et standardise; la batterie transmet son z historique.
    if not _standardized:
        x = f3_zscore_1d(x)
        if not np.isfinite(x).all():
            return float("nan")
    n = len(x)
    if n < 10:
        return float("nan")
    xmin, xmax = float(np.min(x)), float(np.max(x))
    if xmax - xmin <= 1e-12:
        return 1.0
    yn = (x - xmin) / (xmax - xmin)
    dx = 1.0 / (n - 1)
    L = float(np.sum(np.hypot(dx, np.diff(yn))))
    if L <= f3_EPS:
        return float("nan")
    return float(1.0 + math.log(L) / math.log(2.0 * (n - 1)))


def f3_box_counting_fd(x: np.ndarray, *, _standardized: bool = False) -> float:
    # L'API directe qualifie et standardise; la batterie transmet son z historique.
    if not _standardized:
        x = f3_zscore_1d(x)
        if not np.isfinite(x).all():
            return float("nan")
    n = len(x)
    if n < 20:
        return float("nan")
    xmin, xmax = float(np.min(x)), float(np.max(x))
    if xmax - xmin <= 1e-12:
        return 1.0
    yn = (x - xmin) / (xmax - xmin)
    tn = np.linspace(0.0, 1.0, n)
    grids = np.unique(np.geomspace(4, max(8, min(64, n // 4)), 8).astype(int))
    lx, ly = [], []
    for g in grids:
        ix = np.clip((tn * g).astype(int), 0, g - 1)
        iy = np.clip((yn * g).astype(int), 0, g - 1)
        cnt = len(set(zip(ix.tolist(), iy.tolist())))
        if cnt > 0:
            lx.append(math.log(g))
            ly.append(math.log(cnt))
    if len(lx) < 3:
        return float("nan")
    return float(np.polyfit(lx, ly, 1)[0])


def f3_permutation_entropy(
    x: np.ndarray, order: int = 3, delay: int = 1
) -> float:
    n = len(x)
    if n < order * delay + 5:
        return float("nan")
    counts: Dict[Tuple[int, ...], int] = {}
    m_tot = n - (order - 1) * delay
    for i in range(m_tot):
        pat = tuple(
            np.argsort([x[i + j * delay] for j in range(order)]).tolist()
        )
        counts[pat] = counts.get(pat, 0) + 1
    p = np.array(list(counts.values()), dtype=np.float64) / m_tot
    h = -float(np.sum(p * np.log(p + 1e-15)))
    return float(np.clip(h / math.log(math.factorial(order)), 0.0, 1.0))


def f3_correlation_d2_fast(cloud: np.ndarray, theiler: int = 2) -> float:
    """Finite-scale F3 slope, corrected original-slot Theiler after cap."""
    v=s62_f3_d2_detail(cloud,theiler=theiler)["value"]
    return float("nan") if v is None else v


def f3_visibility_graph_dim(x: np.ndarray) -> float:
    n = len(x)
    if n < 20:
        return float("nan")
    if n > 180:
        idx = np.linspace(0, n - 1, 180).astype(int)
        v = x[idx]
    else:
        v = x
    m = len(v)
    deg = np.zeros(m, dtype=int)
    for i in range(m - 1):
        max_slope = -1e30
        for j in range(i + 1, m):
            sl = (v[j] - v[i]) / (j - i)
            if sl > max_slope:
                max_slope = sl
                deg[i] += 1
                deg[j] += 1
    pos = deg[deg > 0]
    u = np.unique(pos)
    if len(u) < 3:
        return float("nan")
    ccdf = np.array([float(np.mean(pos >= k)) for k in u])
    slope = -float(
        np.polyfit(np.log(u.astype(np.float64)), np.log(ccdf + 1e-12), 1)[0]
    )
    return float(np.clip(slope, 0.5, 10.0))


def f3_fisher_info(x: np.ndarray) -> float:
    if len(x) < 20:
        return float("nan")
    z = f3_zscore_1d(x)
    hist, _ = np.histogram(z, bins=16)
    s = float(np.sum(hist))
    if s <= 0:
        return float("nan")
    p = hist.astype(np.float64) / s
    return float(4.0 * np.sum(np.diff(np.sqrt(p)) ** 2))


def f3_local_pca_dim(cloud: np.ndarray, k: int = 20) -> float:
    n = len(cloud)
    if n < max(35, k + 2):
        return float("nan")
    centers = np.linspace(0, n - 1, min(24, n)).astype(int)
    dims = []
    for c_idx in centers:
        dists = np.linalg.norm(cloud - cloud[c_idx], axis=1)
        nb = np.argsort(dists)[: min(k, n)]
        loc = cloud[nb] - np.mean(cloud[nb], axis=0)
        sv = np.linalg.svd(loc, compute_uv=False)
        en = sv * sv
        tot = float(np.sum(en))
        if tot > 1e-12:
            cum = np.cumsum(en) / tot
            dims.append(float(int(np.searchsorted(cum, 0.95)) + 1))
    return float(np.median(dims)) if dims else float("nan")


def f3_graph_cluster_dim(cloud: np.ndarray) -> float:
    n = len(cloud)
    if n < 30:
        return float("nan")
    sub, _ = f3_subsample_cloud(cloud, max_points=min(140, n))
    m = len(sub)
    diff = sub[:, None, :] - sub[None, :, :]
    D = np.linalg.norm(diff, axis=2)
    np.fill_diagonal(D, np.inf)
    k_nb = min(8, m - 1)
    rad = 1.6 * float(np.median(np.partition(D, k_nb, axis=1)[:, :k_nb]))
    if not np.isfinite(rad) or rad <= 1e-12:
        return float("nan")
    adj = [np.where(D[i] <= rad)[0].tolist() for i in range(m)]
    sources = np.linspace(0, m - 1, min(8, m)).astype(int)
    slopes = []
    for src_node in sources:
        visited = {int(src_node)}
        frontier = {int(src_node)}
        hs, sizes = [], []
        for h in range(1, 6):
            nxt = set()
            for u in frontier:
                for nb in adj[u]:
                    if nb not in visited:
                        nxt.add(nb)
            visited |= nxt
            frontier = nxt
            if len(visited) > 1:
                hs.append(math.log(h))
                sizes.append(math.log(len(visited)))
            if not frontier:
                break
        if len(hs) >= 3:
            slopes.append(float(np.polyfit(hs, sizes, 1)[0]))
    return float(np.median(slopes)) if slopes else float("nan")


def f3_mfa_dim(cloud: np.ndarray) -> float:
    n = len(cloud)
    if n < 45:
        return float("nan")
    zc = cloud - np.mean(cloud, axis=0)
    u, _, _ = np.linalg.svd(zc, full_matrices=False)
    pc1 = u[:, 0]
    qs = np.quantile(pc1, [0.0, 1.0 / 3.0, 2.0 / 3.0, 1.0])
    dims = []
    for g in range(3):
        if g < 2:
            mask = (pc1 >= qs[g]) & (pc1 < qs[g + 1])
        else:
            mask = (pc1 >= qs[g]) & (pc1 <= qs[g + 1])
        if int(np.sum(mask)) >= 10:
            sub = cloud[mask] - np.mean(cloud[mask], axis=0)
            sv = np.linalg.svd(sub, compute_uv=False)
            en = sv * sv
            tot = float(np.sum(en))
            if tot > 1e-12:
                dims.append(
                    float(int(np.searchsorted(np.cumsum(en) / tot, 0.95)) + 1)
                )
    return float(np.median(dims)) if dims else float("nan")


def f3_lz76_complexity(x: np.ndarray) -> float:
    n = len(x)
    if n < 16:
        return float("nan")
    med = float(np.median(x))
    s = "".join("1" if v >= med else "0" for v in x)
    i, k, l, c = 0, 1, 1, 1
    k_max = 1
    while True:
        if i + k >= n or l + k >= n:
            c += 1
            break
        if s[i + k] == s[l + k]:
            k += 1
            if l + k >= n:
                c += 1
                break
        else:
            if k > k_max:
                k_max = k
            i += 1
            if i == l:
                c += 1
                l += k_max
                if l + 1 >= n:
                    break
                i, k, k_max = 0, 1, 1
            else:
                k = 1
    return float(c * math.log2(n) / n)


def f3_hurst_rs_raw(x: np.ndarray, *, _standardized: bool = False) -> float:
    # L'API directe qualifie et standardise; la batterie transmet son z historique.
    if not _standardized:
        x = f3_zscore_1d(x)
        if not np.isfinite(x).all():
            return float("nan")
    n = len(x)
    if n < 40:
        return float("nan")
    ws = np.unique(np.geomspace(8, max(16, n // 2), 9).astype(int))
    lw, lrs = [], []
    for w in ws:
        n_seg = n // w
        if n_seg < 2:
            continue
        vals = []
        for s in range(n_seg):
            seg = x[s * w : (s + 1) * w]
            sd = float(np.std(seg))
            if sd > 1e-12:
                cum = np.cumsum(seg - float(np.mean(seg)))
                vals.append((float(np.max(cum)) - float(np.min(cum))) / sd)
        if vals:
            lw.append(math.log(w))
            lrs.append(math.log(float(np.mean(vals))))
    if len(lw) < 3:
        return float("nan")
    return float(np.polyfit(lw, lrs, 1)[0])


def f3_max_lyapunov_rosenstein(
    x: np.ndarray, m: int = 5, tau: Optional[int] = None
) -> float:
    """Primitive historique de pente locale, non-certifiée comme Lyapunov physique.
    Voir s57_qualified_growth pour le contrat de support/résolution."""
    n = len(x)
    if n < 70:
        return float("nan")
    z = f3_zscore_1d(x)
    t_lag = (
        tau
        if tau is not None
        else max(1, min(f3_estimate_delay_lag(z, max_lag=12), 10))
    )
    emb, _, _ = f3_takens_embed(z, m=m, tau=t_lag)
    v = len(emb)
    theiler = max(1, int(round(t_lag * m * 0.618)))
    limit = min(v - 12, 240)
    if limit <= theiler + 10:
        return float("nan")
    sub = emb[:limit]
    diff = sub[:, None, :] - sub[None, :, :]
    D = np.linalg.norm(diff, axis=2)
    idx_arr = np.arange(limit)
    D[np.abs(idx_arr[:, None] - idx_arr[None, :]) <= theiler] = np.inf
    nn = np.argmin(D, axis=1)
    nn_d = D[idx_arr, nn]
    valid = np.isfinite(nn_d) & (nn_d > 1e-10)
    if int(np.sum(valid)) < 15:
        return float("nan")
    src_i = idx_arr[valid]
    nbr_i = nn[valid]
    max_step = min(12, v - 1 - int(max(np.max(src_i), np.max(nbr_i))))
    if max_step < 4:
        return float("nan")
    steps, ldivs = [], []
    for k in range(1, max_step + 1):
        dk = np.linalg.norm(emb[src_i + k] - emb[nbr_i + k], axis=1)
        pos = dk[dk > 1e-10]
        if len(pos) >= 10:
            steps.append(float(k))
            ldivs.append(float(np.mean(np.log(pos))))
    if len(steps) < 4:
        return float("nan")
    return float(np.polyfit(steps, ldivs, 1)[0])


def f3_multifractal_mdfa(
    x: np.ndarray, *, _standardized: bool = False
) -> Tuple[float, float]:
    # L'API directe qualifie et standardise; la batterie transmet son z historique.
    if not _standardized:
        x = f3_zscore_1d(x)
        if not np.isfinite(x).all():
            return float("nan"), float("nan")
    n = len(x)
    if n < 64:
        return float("nan"), float("nan")
    y = np.cumsum(x - float(np.mean(x)))
    ws = np.unique(np.geomspace(8, max(16, n // 4), 8).astype(int))
    qs = [-3.0, -2.0, -1.0, 1.0, 2.0, 3.0]
    hq_list, q_ok = [], []
    for q in qs:
        lw, lfq = [], []
        for w in ws:
            ns = n // w
            if ns < 2:
                continue
            t_loc = np.arange(w, dtype=np.float64)
            vars_s = []
            for s in range(ns):
                seg = y[s * w : (s + 1) * w]
                coef = np.polyfit(t_loc, seg, 1)
                v_err = float(
                    np.mean((seg - (coef[0] * t_loc + coef[1])) ** 2)
                )
                if v_err > 1e-12:
                    vars_s.append(v_err)
            if len(vars_s) >= 2:
                arr = np.array(vars_s, dtype=np.float64)
                fq = float(np.mean(arr ** (q / 2.0)) ** (1.0 / q))
                if np.isfinite(fq) and fq > 1e-12:
                    lw.append(math.log(w))
                    lfq.append(math.log(fq))
        if len(lw) >= 3:
            hq_list.append(float(np.polyfit(lw, lfq, 1)[0]))
            q_ok.append(q)
    if len(q_ok) < 4:
        return float("nan"), float("nan")
    q_arr = np.array(q_ok, dtype=np.float64)
    hq_arr = np.array(hq_list, dtype=np.float64)
    tau_q = q_arr * hq_arr - 1.0
    alpha = np.gradient(tau_q, q_arr)
    f_alpha = q_arr * alpha - tau_q
    delta_alpha = float(max(0.0, float(np.max(alpha) - np.min(alpha))))
    f_max = float(np.max(f_alpha))
    return delta_alpha, f_max


def f3_generate_henon(
    n: int = 400, a: float = 1.4, b: float = 0.3
) -> np.ndarray:
    x, y = 0.1, 0.1
    out = np.empty(n + 200, dtype=np.float64)
    for i in range(n + 200):
        x_next = 1.0 - a * x * x + y
        y_next = b * x
        x, y = x_next, y_next
        out[i] = x
    return out[200:]


def f3_generate_lorenz(n: int = 450, dt: float = 0.025) -> np.ndarray:
    """Attracteur chaotique continu de Lorenz (RK4, renvoie la matrice (n, 3))."""
    sigma, rho, beta = 10.0, 28.0, 8.0 / 3.0
    state = np.array([1.0, 1.0, 1.0], dtype=np.float64)
    burn = 600
    out = np.empty((n + burn, 3), dtype=np.float64)

    def deriv(s: np.ndarray) -> np.ndarray:
        return np.array(
            [
                sigma * (s[1] - s[0]),
                s[0] * (rho - s[2]) - s[1],
                s[0] * s[1] - beta * s[2],
            ]
        )

    for i in range(n + burn):
        k1 = deriv(state)
        k2 = deriv(state + 0.5 * dt * k1)
        k3 = deriv(state + 0.5 * dt * k2)
        k4 = deriv(state + dt * k3)
        state = state + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        out[i] = state
    return out[burn:]


def f3_generate_ar1(
    n: int = 360, phi: float = 0.88, seed: int = 99
) -> np.ndarray:
    rng = np.random.default_rng(seed)
    eps = rng.normal(0.0, 1.0, size=n + 100)
    x = np.zeros(n + 100, dtype=np.float64)
    for i in range(1, n + 100):
        x[i] = phi * x[i - 1] + eps[i]
    return x[100:]


# === V7: explicit observation and numerical contracts ===
def f3_input(x, min_len=1):
    a = np.asarray(x, dtype=float)
    if a.ndim != 1:
        return a, "INVALID_SHAPE"
    if len(a) < min_len:
        return a, "INSUFFICIENT_LENGTH"
    if not np.isfinite(a).all():
        return a, "GAP_OR_NONFINITE"
    lo, hi = float(a.min()), float(a.max())
    if lo < 0 < hi and hi > np.finfo(float).max + lo:
        return a, "NONREPRESENTABLE_SPAN"
    scale = max(abs(lo), abs(hi))
    if scale == 0 or (hi / scale - lo / scale) <= 64 * np.finfo(float).eps:
        return a, "UNRESOLVED_VARIATION"
    return a, "OK"


def f3_zscore_1d(x):
    a, status = f3_input(x)
    if status != "OK":
        return np.full(a.shape, np.nan)
    b = a / np.max(np.abs(a))
    b -= np.mean(b)
    return b / np.std(b)


def f3_dfa_hurst_and_dimension(x):
    z = f3_zscore_1d(x)
    if not np.isfinite(z).all():
        return np.nan, np.nan
    _, alpha = f3_dfa_core(z)
    # Invalid scaling exponent does not yield a clipped apparent dimension.
    h = alpha if 0 < alpha < 1 else alpha - 1 if 1 < alpha < 2 else np.nan
    return 2 - h, alpha


def f3_takens_embed(x, m=8, tau=None):
    z = f3_zscore_1d(x)
    n = len(z)
    t = (
        f3_estimate_delay_lag(z)
        if tau is None and np.isfinite(z).all()
        else int(tau or 1)
    )
    m = int(m)
    if m < 2 or t < 1:
        raise ValueError("m>=2, tau>=1 requis")
    while m > 2 and n - (m - 1) * t < 28:
        if t > 1:
            t = max(1, t // 2)
        else:
            m -= 1
    pts = n - (m - 1) * t
    if pts < 12 or not np.isfinite(z).all():
        return np.empty((0, m)), m, t
    return z[np.arange(pts)[:, None] + np.arange(m)[None, :] * t], m, t


def f3_pairwise_distances_with_theiler(cloud, theiler=0, max_points=420):
    a = np.asarray(cloud, dtype=float)
    if a.ndim != 2 or len(a) < 6 or not np.isfinite(a).all():
        return np.empty((0, 0))
    sub, stride = f3_subsample_cloud(a, max_points)
    cols = [f3_zscore_1d(sub[:, i]) for i in range(sub.shape[1])]
    cols = [v for v in cols if np.isfinite(v).all()]
    if not cols:
        return np.empty((0, 0))
    d = np.zeros((len(sub), len(sub)))
    for col in cols:
        d += (col[:, None] - col[None, :]) ** 2
    d = np.sqrt(d)
    k = np.arange(len(sub))
    d[np.abs(k[:, None] - k[None, :]) * stride <= theiler] = np.inf
    return d


def f3_twonn_dimension(cloud, theiler=2, *, max_points=420):
    D = f3_pairwise_distances_with_theiler(cloud, theiler, max_points=max_points)
    if len(D) < 8:
        return np.nan
    r = np.sort(D, axis=1)[:, :2]
    ok = np.isfinite(r).all(axis=1) & (r[:, 0] > 0) & (r[:, 1] > r[:, 0])
    v = np.log(r[ok, 1]) - np.log(r[ok, 0])
    if (
        len(v) < max(8, math.ceil(len(D) / 2))
        or np.median(v) * np.asarray(cloud).shape[1] < 0.05
    ):
        return np.nan
    v = np.sort(v)
    rank = (np.arange(len(v)) + 0.5) / len(v)
    keep = (rank >= 0.1) & (rank <= 0.9)
    y = -np.log1p(-rank[keep])
    x = v[keep]
    return float(x @ y / (x @ x)) if np.dot(x, x) > 0 else np.nan


# Replace the whole original f3_levina_bickel_mle with these two definitions.
# The legacy scalar interface keeps its NaN convention.
def s47_f3_levina_bickel_detail(cloud, k=10, theiler=2, *, max_points=420):
    """Même estimateur F3/colonnes standardisées, abstention explicite si conflit heuristique. Ne mesure pas une stabilité physique."""
    D = f3_pairwise_distances_with_theiler(cloud, theiler, max_points=max_points)
    result = {
        "value": None,
        "raw_dimension_before_model_guard": None,
        "status": "NON_ESTIMABLE_INPUT",
        "metric": "COLUMN_STANDARDIZED",
        "model_validation": "NOT_ESTABLISHED",
        "theiler": theiler,
        "k": k,
        "points_after_subsampling": len(D),
        "positive_neighborhoods": 0,
        "eligible_neighborhoods": 0,
    }
    if k < 3 or len(D) <= k:
        return result
    d = np.sort(D, axis=1)[:, :k]
    ok = np.isfinite(d).all(axis=1) & (d[:, 0] > 0)
    d = d[ok]
    result["eligible_neighborhoods"] = len(d)
    logs = np.log(d[:, -1, None]) - np.log(d[:, :-1])
    sums = np.sum(logs, axis=1)
    sums = sums[sums > 64 * np.finfo(float).eps * k]
    result["positive_neighborhoods"] = len(sums)
    if len(sums) < max(8, math.ceil(len(D) / 2)):
        result["status"] = "NON_ESTIMABLE_INSUFFICIENT_POSITIVE_NEIGHBORHOODS"
        return result
    raw = float((k - 1) / np.mean(sums))
    m = int(np.asarray(cloud).shape[1])
    med = float(np.median(sums))
    result["raw_dimension_before_model_guard"] = (
        raw if math.isfinite(raw) else None
    )
    result["ambient_dimension"] = m
    result["median_sum_log_ratios"] = med
    result["model_conflict_reference"] = (k - 1) / (4.0 * m)
    if not math.isfinite(raw) or raw <= 0:
        result["status"] = "NON_ESTIMABLE_NONFINITE"
        return result
    if raw > 4.0 * m and med < result["model_conflict_reference"]:
        result["status"] = "NON_ESTIMABLE_NEAR_EQUIDISTANT_AMBIENT_CONFLICT"
        return result
    result["value"] = raw
    result["status"] = "AVAILABLE_DESCRIPTIVE"
    return result


def f3_levina_bickel_mle(cloud, k=10, theiler=2):
    detail = s47_f3_levina_bickel_detail(cloud, k, theiler)
    return float("nan") if detail["value"] is None else detail["value"]


def f3_compute_29_estimators(x, m_embed=6, tau_override=None):
    a, status = f3_input(x, 40)
    if status != "OK":
        return {k: None for k in f3_ESTIMATOR_CLASSES_29}
    z = f3_zscore_1d(a)
    tau = (
        int(tau_override)
        if tau_override is not None
        else max(1, min(f3_estimate_delay_lag(z, 12), 10))
    )
    c2, _, t2 = f3_takens_embed(z, max(2, min(m_embed, 6)), tau)
    c3, _, t3 = f3_takens_embed(z, max(2, min(m_embed, 8)), tau)
    th = max(1, min(6, t2))
    th3 = max(1, min(6, t3))
    d, alpha = f3_dfa_hurst_and_dimension(z)
    beta = f3_spectral_beta_null(z)
    b = beta.get("beta")
    r = beta.get("r2")
    brute = (5 - b) / 2 if b is not None and np.isfinite(b) else np.nan
    qualified = b is not None and r is not None and 1 <= b <= 3 and r >= 0.5
    da, fmax = f3_multifractal_mdfa(z, _standardized=True)
    vals = [
        f3_higuchi_fd(z),
        f3_katz_fd(z),
        f3_petrosian_fd(z),
        f3_sevcik_fd(z, _standardized=True),
        f3_box_counting_fd(z, _standardized=True),
        d,
        f3_permutation_entropy(z),
        f3_correlation_d2_fast(c2, theiler=th),
        f3_information_dimension_d1(c2, theiler=th),
        f3_twonn_dimension(c2, th),
        f3_visibility_graph_dim(z),
        f3_fisher_info(z),
        f3_levina_bickel_mle(
            c3, k=min(10, max(4, len(c3) // 10)), theiler=th3
        ),
        f3_pca_intrinsic_dimension(c3)[0],
        f3_local_pca_dim(c3),
        f3_graph_cluster_dim(c2),
        f3_mfa_dim(c2),
        f3_lz76_complexity(z),
        b,
        r,
        brute if qualified else np.nan,
        brute,
        "powerlaw_fbm" if qualified else "nonqualified_spectrum",
        2 - d,
        f3_hurst_rs_raw(z, _standardized=True),
        f3_sample_entropy(z, max_n=min(320, len(z))),
        f3_max_lyapunov_rosenstein(z, m=min(5, c3.shape[1]), tau=t3),
        da,
        fmax,
    ]
    assert len(vals) == len(f3_ESTIMATOR_CLASSES_29) == 29
    return {
        k: v if isinstance(v, str) else f3_safe_float(v)
        for k, v in zip(f3_ESTIMATOR_CLASSES_29, vals)
    }


f3_DIM_FIELDS = {
    "Higuchi",
    "Katz",
    "Petrosian",
    "Sevcik",
    "BoxCounting",
    "DFA_Dim",
    "CorrelationD2",
    "InformationD1",
    "TwoNN",
    "VisibilityGraph",
    "LevinaBickel",
    "PCAIntrinsic95",
    "LocalPCA",
    "GraphDimension",
    "MFA_Dim",
    "SpectralDimension",
}
f3_DEPENDENCIES = {
    "Hurst": "2-DFA_Dim (scaling convention only)",
    "SpectralDimensionBruteInfo": "(5-SpectralBeta)/2",
    "SpectralDimension": "SpectralDimensionBruteInfo iff qualified spectral fit",
    "SpectralRegime": "SpectralBeta and SpectralR2",
    "SingularityFmax": "shared multifractal fit with MultifractalDeltaAlpha",
}


def f3_compute_29_typed(x, m_embed=6, tau_override=None):
    a, status = f3_input(x, 40)
    values = f3_compute_29_estimators(a, m_embed, tau_override)
    support = {
        "n_brut": int(len(a)),
        "m_requested": int(m_embed),
        "tau_requested": tau_override,
    }
    if status == "OK":
        z = f3_zscore_1d(a)
        t = (
            int(tau_override)
            if tau_override is not None
            else min(10, f3_estimate_delay_lag(z, 12))
        )
        for cls, m in (("C2", min(6, m_embed)), ("C3", min(8, m_embed))):
            c, me, te = f3_takens_embed(z, max(2, m), t)
            support[cls] = {
                "m": me,
                "tau": te,
                "n_vectors": len(c),
                "theiler": max(1, min(6, te)),
            }
        support["dfa_alpha"] = f3_dfa_hurst_and_dimension(z)[1]
        support["C3"]["levina_bickel_detail"] = s47_f3_levina_bickel_detail(
            c, k=min(10, max(4, len(c) // 10)), theiler=max(1, min(6, te))
        )
    fields = {
        k: {
            "value": v,
            "class": f3_ESTIMATOR_CLASSES_29[k],
            "quantity": "dimension-proxy" if k in f3_DIM_FIELDS else "witness",
            "status": (
                "ESTIMATE_NOT_VALIDATED"
                if v is not None
                else status if status != "OK" else "NON_ESTIMABLE"
            ),
            "dependency": f3_DEPENDENCIES.get(k),
        }
        for k, v in values.items()
    }
    if status == "OK":
        fields["LevinaBickel"]["qualification"] = support["C3"][
            "levina_bickel_detail"
        ]["status"]
    return f3_sanitize_for_json(
        {"status": status, "support": support, "fields": fields}
    )


def f3_pregate_null_regime(x):
    z = f3_zscore_1d(x)
    n = len(z)
    if not np.isfinite(z).all():
        return {"gate": "UNQUALIFIED", "n_eff": None, "tau_int": None}
    rho = float(np.dot(z[:-1], z[1:]) / np.dot(z, z))
    acf = np.correlate(z, z, "full")[n - 1 :] / np.dot(z, z)
    cut = np.where(acf[1:] <= 0)[0]
    k = min(n // 4, int(cut[0]) if len(cut) else n // 4)
    ti = max(1.0, float(1 + 2 * np.sum(acf[1 : 1 + k])))
    p = np.abs(np.fft.rfft(z)) ** 2
    p[0] = 0
    frac = float(np.sum(np.sort(p)[-3:]) / p.sum())
    gate = (
        "PERIODIC_CANDIDATE"
        if frac > 0.92
        else (
            "INTEGRATED_CANDIDATE"
            if rho > 0.97
            else "AR_CANDIDATE" if abs(rho) > 0.4 else "GENERIC"
        )
    )
    return {
        "gate": gate,
        "n_eff": float(n / ti),
        "tau_int": ti,
        "rho1": rho,
        "dominant_fraction": frac,
        "interpretation": "descriptive model selection, never stability",
    }


def f3_adaptive_null_surrogate(x, gate, rng, max_iter=25):
    g = gate["gate"]
    if g == "PERIODIC_CANDIDATE":
        return np.roll(x, int(rng.integers(0, len(x))))
    if g == "INTEGRATED_CANDIDATE":
        d = f3_iaaft_surrogate(np.diff(x), rng, max_iter)
        return np.r_[x[0], x[0] + np.cumsum(d)]
    if g == "AR_CANDIDATE":
        rho = gate["rho1"]
        if abs(rho) >= 1:
            return np.full(len(x), np.nan)
        e = x[1:] - rho * x[:-1]
        a = np.empty(len(x))
        a[0] = x[int(rng.integers(len(x)))]
        for i in range(1, len(x)):
            a[i] = rho * a[i - 1] + e[int(rng.integers(len(e)))]
        return a
    return f3_iaaft_surrogate(x, rng, max_iter)


def f3_shape4(x, m=5, tau=None):
    z = f3_zscore_1d(x)
    if not np.isfinite(z).all():
        return {
            k: np.nan for k in ("Higuchi", "TwoNN", "LevinaBickel", "SampleEn")
        }
    c, _, t = f3_takens_embed(z, m, tau)
    return {
        "Higuchi": f3_higuchi_fd(z),
        "TwoNN": f3_twonn_dimension(c, max(1, t)),
        "LevinaBickel": f3_levina_bickel_mle(
            c, k=min(8, max(4, len(c) // 10)), theiler=max(1, t)
        ),
        "SampleEn": f3_sample_entropy(z, max_n=min(200, len(z))),
    }


def f3_detection_scores(x):
    z = f3_zscore_1d(x)
    n = len(z)
    names = ("level", "variance", "dynamic", "anchor_shear")
    if not np.isfinite(z).all() or n < 96:
        return {k: np.nan for k in names}
    cuts = range(max(48, n // 4), min(n - 47, 3 * n // 4 + 1), max(1, n // 16))
    records = []
    for c in cuts:
        a, b = z[:c], z[c:]
        r = lambda q: (
            float(
                np.dot(q[:-1] - q.mean(), q[1:] - q.mean())
                / np.sum((q - q.mean()) ** 2)
            )
            if np.std(q) > 0
            else np.nan
        )
        if min(np.std(a), np.std(b)) <= 64 * np.finfo(float).eps:
            v = np.nan
        else:
            v = abs(math.log(np.std(a) / np.std(b)))
        a4, b4 = f3_shape4(a), f3_shape4(b)
        shear = abs(
            (a4["LevinaBickel"] - a4["Higuchi"])
            - (b4["LevinaBickel"] - b4["Higuchi"])
        )
        records.append([abs(a.mean() - b.mean()), v, abs(r(a) - r(b)), shear])
    mat = np.array(records)
    return {
        k: float(np.max(mat[:, i])) if np.isfinite(mat[:, i]).all() else np.nan
        for i, k in enumerate(names)
    }


# === V7: joint calibration; all tested dimensions share a draw ===
def f3_feature_row(x, m):
    raw = f3_compute_29_estimators(x, m)
    row = {
        "field:" + k: float(v) if isinstance(v, (float, int)) else np.nan
        for k, v in raw.items()
        if k != "SpectralRegime"
    }
    for w in sorted(set([max(48, len(x) // 5), max(80, len(x) // 2), len(x)])):
        for k, v in f3_shape4(x[-w:]).items():
            row[f"card:{w}:{k}"] = v
    row.update({"scan:" + k: v for k, v in f3_detection_scores(x).items()})
    return row


def f3_rank(scores, target=None):
    """Rang conservateur sur les scores adimensionnels, sans extrapolation.

    target omis : score observé scores[0]. Pour maxT local, scores est la
    distribution des maxima et target est le score observé de la statistique.
    L'observé compte toujours une fois. Egalité exacte ou numérique incluse.
    Le seuil monotone assure p_maxT >= p_raw pour le même panel.
    """
    a = np.asarray(scores, dtype=float)
    if a.ndim != 1 or len(a) == 0 or not np.isfinite(a).all() or np.any(a < 0):
        raise ValueError("scores non négatifs, finis, vecteur non vide requis")
    t = float(a[0]) if target is None else float(target)
    if not np.isfinite(t) or t < 0:
        raise ValueError("score observé non négatif fini requis")
    threshold = max(0.0, t - f3_RANK_TOL * max(1.0, t))
    return float((1 + np.count_nonzero(a[1:] >= threshold)) / len(a))


def f3_fit_joint(rows):
    names = list(rows[0])
    mat = np.array([[r[k] for k in names] for r in rows])
    valid = np.isfinite(mat).all(axis=0)
    # Scale invariant, no floor. Exclude exactly constant statistics.
    for j in np.flatnonzero(valid):
        if np.max(mat[:, j]) == np.min(mat[:, j]):
            valid[j] = False
    zz = {}
    centers = {}
    for j in np.flatnonzero(valid):
        col = mat[:, j]
        scale = np.max(np.abs(col))
        v = col / scale
        sd = np.std(v)
        if sd <= 64 * np.finfo(float).eps:
            continue
        c = np.median(v)
        zz[names[j]] = (v - c) / sd
        centers[names[j]] = float(c * scale)
    independent_fields = [
        k
        for k in zz
        if k.startswith("field:") and k[6:] not in f3_DEPENDENCIES
    ]
    stats = dict(zz)
    for j, k in enumerate(independent_fields):
        for h in independent_fields[j + 1 :]:
            stats[f"pair:{k[6:]}:{h[6:]}"] = zz[k] - zz[h]
    cls = {}
    for c in ("C1", "C2", "C3", "C4"):
        keys = [
            k
            for k in independent_fields
            if f3_ESTIMATOR_CLASSES_29[k[6:]] == c
        ]
        if keys:
            cls[c] = np.mean([zz[k] for k in keys], axis=0)
    for j, c in enumerate(cls):
        for h in list(cls)[j + 1 :]:
            stats[f"class:{c}:{h}"] = cls[c] - cls[h]
    scores = {
        k: abs(v - np.median(v))
        for k, v in stats.items()
        if np.ptp(v) > 64 * np.finfo(float).eps
    }
    if not scores:
        return {}, None, centers
    maximum = np.max(list(scores.values()), axis=0)
    out = {}
    for k, s in scores.items():
        out[k] = {
            "p_raw": f3_rank(s),
            "p_maxT": f3_rank(maximum, target=s[0]),
            "signed_z": float(stats[k][0]),
            "null_reference_symmetric": centers.get(k),
        }
    return out, f3_rank(maximum), centers


def f3_joint(x, n_null, m_embed, alpha, seed):
    a, status = f3_input(x, 96)
    if status != "OK":
        return {
            "status": status,
            "models": {},
            "fields": {},
            "pairs": [],
            "classes": [],
            "cells": [],
        }
    if n_null < 0 or not 0 < alpha < 1:
        raise ValueError("n_null>=0, 0<alpha<1")
    z = f3_zscore_1d(a)
    gate = f3_pregate_null_regime(z)
    rng = np.random.default_rng(seed)
    observed = f3_feature_row(z, m_embed)
    models = {}
    for model in ("permutation", "iaaft", "adaptive"):
        rows = [observed]
        errors = []
        amp = abs(np.fft.rfft(z))
        for _ in range(n_null):
            if model == "permutation":
                s = rng.permutation(z)
            elif model == "iaaft":
                s = f3_iaaft_surrogate(z, rng, 40)
                errors.append(
                    float(
                        np.linalg.norm(abs(np.fft.rfft(s)) - amp)
                        / np.linalg.norm(amp)
                    )
                )
            else:
                s = f3_adaptive_null_surrogate(z, gate, rng)
            rows.append(f3_feature_row(s, m_embed))
        if n_null == 0:
            res, p = {}, None
        else:
            res, p, _ = f3_fit_joint(rows)
        status = (
            "NO_NULL_DRAWS"
            if n_null == 0
            else (
                "UNQUALIFIED_SPECTRAL_NULL"
                if errors and max(errors) > 0.25
                else (
                    "INSUFFICIENT_P_RESOLUTION"
                    if 1 / (n_null + 1) > alpha
                    else (
                        "NO_ESTIMABLE_STATISTIC"
                        if p is None
                        else "QUALIFIED_CONDITIONAL"
                    )
                )
            )
        )
        models[model] = {
            "status": status,
            "p_global": p,
            "n_null": n_null,
            "p_min": 1 / (n_null + 1),
            "spectral_error_max": max(errors) if errors else None,
            "tests": res,
        }

    def combine(key):
        tests = {model: m["tests"].get(key) for model, m in models.items()}
        ok = all(
            models[m]["status"] == "QUALIFIED_CONDITIONAL" and t is not None
            for m, t in tests.items()
        )
        p = max(t["p_maxT"] for t in tests.values()) if ok else None
        return {
            "p_robust_maxT": p,
            "reject": bool(p is not None and p <= alpha),
            "models": tests,
            "status": (
                "CONDITIONAL_REJECTION"
                if p is not None and p <= alpha
                else "CONDITIONAL_NONREJECTION" if ok else "UNQUALIFIED"
            ),
        }

    keys = set(observed)
    for m in models.values():
        keys.update(m["tests"])
    fields = {
        k[6:]: {"value": observed[k], **combine(k)}
        for k in observed
        if k.startswith("field:")
    }
    fields["SpectralRegime"] = {
        "value": f3_compute_29_estimators(z, m_embed)["SpectralRegime"],
        "status": "CATEGORICAL_DESCRIPTIVE",
    }
    pairs = []
    classes = []
    # All numerical orientations remain visible, including unqualified/derived pairs.
    fn = [k for k in f3_ESTIMATOR_CLASSES_29 if k != "SpectralRegime"]
    for j, i in enumerate(fn):
        for h in fn[j + 1 :]:
            keys.add(f"pair:{i}:{h}")
    for k in sorted(keys):
        if k.startswith(("pair:", "class:")):
            _, i, j = k.split(":")
            v = combine(k)
            pairs_or_cls = classes if k.startswith("class:") else pairs
            pairs_or_cls.append(
                {
                    "control": i,
                    "target": j,
                    "test_key": k,
                    "raw_difference_descriptive_only": (
                        None
                        if k.startswith("class:")
                        or not np.isfinite(observed.get("field:" + i, np.nan))
                        or not np.isfinite(observed.get("field:" + j, np.nan))
                        else observed["field:" + i] - observed["field:" + j]
                    ),
                    **v,
                }
            )
            inverse = {
                **v,
                "models": {
                    m: None if t is None else {**t, "signed_z": -t["signed_z"]}
                    for m, t in v["models"].items()
                },
            }
            pairs_or_cls.append(
                {
                    "control": j,
                    "target": i,
                    "test_key": k,
                    "inverse": True,
                    "raw_difference_descriptive_only": (
                        None
                        if pairs_or_cls[-1]["raw_difference_descriptive_only"]
                        is None
                        else -pairs_or_cls[-1][
                            "raw_difference_descriptive_only"
                        ]
                    ),
                    **inverse,
                }
            )
    cells = []
    for k, v in observed.items():
        if not k.startswith("card:"):
            continue
        _, w, e = k.split(":")
        w = int(w)
        ne = f3_pregate_null_regime(z[-w:])["n_eff"]
        c = {
            "w": w,
            "n_brut": w,
            "n_eff": ne,
            "n_embedding_vectors": len(f3_takens_embed(z[-w:], 5)[0]),
            "weight": None,
            "estimator": e,
            "d_obs": v,
            "dc_theory": 4.0 if e in f3_DIM_FIELDS else None,
        }
        c["tlog_hyp_d4_n_eff"] = (
            (v - 4) * math.log(ne)
            if e in f3_DIM_FIELDS and ne and np.isfinite(v)
            else None
        )
        cells.append({**c, **combine(k)})
    model_p = [m["p_global"] for m in models.values()]
    ok = all(m["status"] == "QUALIFIED_CONDITIONAL" for m in models.values())
    p = max(model_p) if ok else None
    scans = {
        k[5:]: {"score": observed[k], **combine(k)}
        for k in observed
        if k.startswith("scan:")
    }
    # Compact model summaries; rows and scores available via individual records.
    for m in models.values():
        m["n_statistics"] = len(m.pop("tests"))
    return f3_sanitize_for_json(
        {
            "status": (
                "CONDITIONAL_REJECTION"
                if p is not None and p <= alpha
                else (
                    "CONDITIONAL_NONREJECTION"
                    if ok
                    else "UNQUALIFIED_NULL_FAMILY"
                )
            ),
            "p_global_robust": p,
            "n_null": n_null,
            "models": models,
            "fields": fields,
            "pairs": pairs,
            "classes": classes,
            "cells": cells,
            "scans": scans,
            "pregate": gate,
            "rank_policy": dict(f3_RANK_POLICY),
            "disclaimer": "approximate nulls; conditional result, not physical phase or stability",
        }
    )


def f3_calibrated_29_matrix(x, n_surrogates=20, m_embed=6, alpha=0.05, seed=0):
    return f3_joint(x, n_surrogates, m_embed, alpha, seed)


def f3_map_tdcnw_card(x, n_null=20, alpha=0.05, seed=0):
    v = f3_joint(x, n_null, 6, alpha, seed)
    return {
        "status": v["status"],
        "cells": v["cells"],
        "models": v["models"],
        "n_cells_tested": len(v["cells"]),
        "p_global_robust": v.get("p_global_robust"),
    }


def f3_diagnose_mtw_sensitivity(
    x, seed=0, m_grid=(3, 6, 8, 12), tau_grid=(1, 2, 4), **kwargs
):
    a, st = f3_input(x, 96)
    if st != "OK":
        return {"status": st, "cells": []}
    cells = []
    for w in sorted(set([max(48, len(a) // 5), max(80, len(a) // 2), len(a)])):
        for m in m_grid:
            for t in tau_grid:
                _, m_eff, t_eff = f3_takens_embed(a[-w:], m, t)
                for k, v in f3_shape4(a[-w:], m, t).items():
                    cells.append(
                        {
                            "w": w,
                            "n": w,
                            "m_requested": m,
                            "m_effective": m_eff,
                            "tau_requested": t,
                            "tau_effective": t_eff,
                            "estimator": k,
                            "value": v,
                            "qualification": "DESCRIPTIVE_ONLY",
                        }
                    )
    return f3_sanitize_for_json(
        {"status": "DESCRIPTIVE_INSTRUMENT_SENSITIVITY", "cells": cells}
    )


def f3_compute_holographic_state(x, cloud=None):
    """Historical series-only anchors; an external cloud is not interchangeable."""
    if cloud is not None:
        raise ValueError("External cloud not supported for series anchors; use s80_f3_cloud_detail with explicit unordered declaration")
    v = f3_compute_29_estimators(x)
    d = [v.get(k) for k in ("Higuchi", "TwoNN", "LevinaBickel")]
    return {
        "state": "DESCRIPTIVE_ONLY",
        "anchors": {"d_sat": d[0], "d_crit": d[1], "d_div": d[2]},
        "tlog_historical": [
            (a - 4) * math.log(len(x)) if a is not None else None for a in d
        ],
        "qualification": "NO_PHYSICAL_REGIME_ASSIGNED",
    }


# === strictly chronological exploratory scores ===
def f3_causal_early_warning(
    x,
    control=None,
    cloud=None,
    window=None,
    step=None,
    z_thresh=3.0,
    baseline_windows=8,
):
    x = np.asarray(x, dtype=float)
    w = 64 if window is None else int(window)
    st = 8 if step is None else int(step)
    if x.ndim != 1 or w < 32 or st < 1 or baseline_windows < 4:
        raise ValueError("invalid causal configuration")
    ctrl = (
        np.arange(len(x))
        if control is None
        else np.asarray(control, dtype=float)
    )
    if ctrl.shape != x.shape:
        return {"status": "INVALID_CONTROL", "trajectory": []}
    if cloud is not None:
        cloud = np.asarray(cloud, dtype=float)
        if cloud.ndim != 2 or len(cloud) != len(x):
            return {"status": "INVALID_CLOUD", "trajectory": []}
    invalid = np.flatnonzero(
        ~np.isfinite(x) | ~np.isfinite(ctrl) | np.r_[False, np.diff(ctrl) <= 0]
    )
    if cloud is not None:
        invalid = np.union1d(
            invalid, np.flatnonzero(~np.isfinite(cloud).all(axis=1))
        )
    stop = int(invalid[0]) if len(invalid) else len(x)
    ends = list(range(w, stop + 1, st))
    traj = []
    ret = {
        "status": "INSUFFICIENT_LENGTH",
        "verdict": "NO_QUALIFIED_ALERT",
        "trajectory": traj,
        "t_surface_alert": None,
        "t_holographic_alert": None,
        "valid_prefix": stop,
        "window": w,
        "step": st,
    }
    if len(ends) < baseline_windows:
        return ret
    reference, quality = f3_input(x[:w], 32)
    if quality != "OK":
        ret["status"] = "UNQUALIFIED_INITIAL_REFERENCE"
        return ret
    scale = np.max(np.abs(reference))
    base = reference / scale
    center = base.mean()
    s = base.std()
    for end in ends:
        seg = x[end - w : end]
        z = f3_zscore_1d(seg)
        if np.isfinite(z).all():
            sat = f3_higuchi_fd(z)
            c, _, tau = (
                f3_takens_embed(z, 4, min(4, f3_estimate_delay_lag(z, 6)))
                if cloud is None
                else (cloud[end - w : end], cloud.shape[1], 1)
            )
            div = f3_levina_bickel_mle(
                c, k=min(8, max(3, len(c) // 10)), theiler=max(2, tau * 2)
            )
        else:
            sat = div = np.nan
        with np.errstate(over="ignore", invalid="ignore"):
            v = (seg / scale - center) / s
            mean, std = (
                (float(np.mean(v)), float(np.std(v)))
                if np.isfinite(v).all()
                else (np.nan, np.nan)
            )
        traj.append(
            {
                "end_index": end - 1,
                "control": ctrl[end - 1],
                "mean": mean,
                "std": std,
                "d_sat": sat,
                "d_div": div,
                "shear": div - sat,
            }
        )

    def rz(key):
        a = np.array([r[key] for r in traj])
        b = a[:baseline_windows]
        if not np.isfinite(b).all():
            return np.full(len(a), np.nan)
        med = np.median(b)
        sd = max(np.median(abs(b - med)) * 1.4826, np.std(b) * 0.75)
        return (
            abs(a - med) / sd
            if sd > 64 * np.finfo(float).eps
            else np.full(len(a), np.nan)
        )

    surf = np.fmax(rz("mean"), rz("std"))
    deep = np.fmax(rz("shear"), rz("d_div"))
    for i, r in enumerate(traj):
        r["z_surface"] = surf[i] if i >= baseline_windows else None
        r["z_holographic"] = deep[i] if i >= baseline_windows else None
    for key, score in (("surface", surf), ("holographic", deep)):
        for i in range(baseline_windows, len(ends) - 1):
            if score[i] > z_thresh and score[i + 1] > z_thresh:
                ret[f"t_{key}_onset"] = ends[i] - 1
                ret[f"t_{key}_alert"] = ends[i + 1] - 1
                break
    ret["status"] = (
        "DESCRIPTIVE_PREFIX_SCORES_TRUNCATED"
        if stop < len(x)
        else "DESCRIPTIVE_PREFIX_SCORES"
    )
    ret["verdict"] = (
        "EXPLORATORY_ALERT_NOT_CALIBRATED"
        if ret["t_surface_alert"] is not None
        or ret["t_holographic_alert"] is not None
        else "NO_EXPLORATORY_ALERT_NOT_STABILITY"
    )
    if (
        ret["t_surface_alert"] is not None
        and ret["t_holographic_alert"] is not None
    ):
        ret["lead_steps"] = ret["t_surface_alert"] - ret["t_holographic_alert"]
    return f3_sanitize_for_json(ret)


def f3_analyze(
    data,
    control=None,
    col_names=None,
    fast=False,
    seed=0,
    sep_threshold=2.0,
    null_alpha=0.05,
    n_null=None,
):
    if sep_threshold != 2.0:
        raise ValueError(
            "sep_threshold is an inactive historical F3 option; only the default 2.0 is accepted"
        )
    a = np.asarray(data, dtype=float)
    if a.ndim == 1:
        a = a[:, None]
    if a.ndim != 2 or a.shape[1] == 0:
        raise ValueError("data must have shape (n,) or (n,channels)")
    if control is not None and np.asarray(control).shape != (len(a),):
        raise ValueError("control length mismatch")
    names = (
        [str(v) for v in col_names]
        if col_names is not None
        else [f"series_{i}" for i in range(a.shape[1])]
    )
    if len(names) != a.shape[1] or len(set(names)) != len(names):
        raise ValueError("invalid names")
    B = int(n_null) if n_null is not None else 5 if fast else 39
    channels = {}
    for i, name in enumerate(names):
        x = a[:, i]
        typed = f3_compute_29_typed(x)
        mat = f3_joint(x, B, 6, null_alpha, seed + i)
        p = mat.get("p_global_robust")
        p_adj = min(1.0, p * a.shape[1]) if p is not None else None
        channels[name] = {
            "typed": typed,
            "calibrated_29_matrix": mat,
            "diagnose_mtw_sensitivity": f3_diagnose_mtw_sensitivity(x),
            "map_tdcnw_card": {
                "cells": mat["cells"],
                "status": mat["status"],
                "models": mat["models"],
            },
            "holographic_state": f3_compute_holographic_state(x),
            "causal_early_warning": f3_causal_early_warning(
                x, control=control
            ),
            "p_channels_bonferroni": p_adj,
            "conditional_rejection_global": bool(
                p_adj is not None and p_adj <= null_alpha
            ),
        }
    for channel in channels.values():
        mat = channel["calibrated_29_matrix"]
        for records in (
            list(mat["fields"].values()),
            mat["pairs"],
            mat["classes"],
            mat["cells"],
            list(mat.get("scans", {}).values()),
        ):
            for record in records:
                p = record.get("p_robust_maxT")
                record["p_global_channels_bonferroni"] = (
                    min(1.0, p * a.shape[1]) if p is not None else None
                )
                record["reject_global_channels"] = bool(
                    p is not None and p * a.shape[1] <= null_alpha
                )
    first = channels[names[0]]
    return {
        "schema": f3_SCHEMA,
        "version": f3_VERSION,
        "status": "EXPLORATORY_ONLY",
        "channels": channels,
        **first,
        "verdict": {
            "holographic_state": "DESCRIPTIVE_ONLY",
            "transition_verdict": "NO_PHYSICAL_REGIME_ASSIGNED",
            "summary_fr": "Non-rejet et absence de qualification ne signifient pas stabilité.",
        },
        "inactive_historical_engines": [
            "openworld_novelty",
            "cross_system_contagion",
            "ghost_predictability",
            "variable_attribution",
            "multiscale_pyramid",
            "map_universality",
            "information_chaos_decomposition",
        ],
        "limitations": "No cross-channel causal inference; nulls conditional/approximate; historical engines retained only in archived sources.",
    }


def f3_load_csv_file(path, control=None, targets=None):
    from decimal import Decimal, InvalidOperation

    with open(path, newline="", encoding="utf-8-sig") as f:
        r = list(csv.reader(f, strict=True))
    if (
        not r
        or not r[0]
        or any(not k.strip() for k in r[0])
        or len(set(k.strip() for k in r[0])) != len(r[0])
    ):
        raise ValueError("invalid/ambiguous header")
    header = r[0]
    if targets is not None and (
        not targets
        or len(set(targets)) != len(targets)
        or any(k not in header for k in targets)
    ):
        raise ValueError("distinct existing targets required")
    if control is not None and control not in header:
        raise ValueError("control not present")
    indices = (
        [header.index(k) for k in targets]
        if targets
        else [i for i, n in enumerate(header) if n != control]
    )
    if not indices or control in [header[i] for i in indices]:
        raise ValueError("invalid target/control")
    rows = []
    for row in r[1:]:
        if not row:
            row = [""] * len(header)
        if len(row) != len(header):
            raise ValueError("ragged CSV row")
        rows.append(row)
    if not rows:
        raise ValueError("empty CSV")

    def cell(row, i):
        if not row[i].strip():
            return np.nan
        try:
            return float(row[i])
        except ValueError:
            raise ValueError("non-numeric cell")

    a = np.array(
        [[cell(row, i) for i in indices] for row in rows], dtype=float
    )
    c = None
    if control is not None:
        ci = header.index(control)
        c = np.array([cell(row, ci) for row in rows], dtype=float)
        exact = {}
        for row, v in zip(rows, c):
            if np.isfinite(v):
                try:
                    d = Decimal(row[ci].strip())
                except InvalidOperation:
                    raise ValueError("invalid numeric control")
                if not d.is_finite():
                    raise ValueError("invalid numeric control")
                if v in exact and exact[v] != d:
                    raise ValueError(
                        "distinct control coordinates collapse in float64; use precise relative coordinates or native strict timestamp route"
                    )
                exact[v] = d
    return a, c, [header[i] for i in indices]


def f3_run_selftest(verbose=True):
    rng = np.random.default_rng(43)
    x = rng.normal(size=256)
    checks = {
        "registry": len(f3_compute_29_estimators(x)) == 29,
        "gap": all(
            v is None
            for v in f3_compute_29_estimators(np.r_[x, np.nan]).values()
        ),
        "constant": all(
            v is None for v in f3_compute_29_estimators(np.ones(128)).values()
        ),
        "resolution": not np.isfinite(
            f3_twonn_dimension(np.arange(128.0)[:, None], theiler=0)
        ),
        "units": np.allclose(f3_zscore_1d(x), f3_zscore_1d(x * 1e-9)),
        "dfa_order": np.isclose(
            f3_compute_29_estimators(x)["DFA_Dim"],
            f3_dfa_hurst_and_dimension(x)[0],
        ),
    }
    a = f3_causal_early_warning(x)
    b = f3_causal_early_warning(np.r_[x, rng.normal(size=128)])
    checks["prefix"] = (
        a["trajectory"] == b["trajectory"][: len(a["trajectory"])]
    )
    m = f3_calibrated_29_matrix(x, n_surrogates=2)
    checks["p_resolution"] = all(
        v["status"] == "INSUFFICIENT_P_RESOLUTION"
        for v in m["models"].values()
    )
    checks["matrix"] = len(m["fields"]) == 29 and len(m["cells"]) > 0
    for k, v in checks.items():
        if verbose:
            print(f"{k}: {'PASS' if v else 'FAIL'}", file=sys.stderr)
    return all(checks.values())


def f3_main(argv=None):
    p = argparse.ArgumentParser(
        description=f"TLog V{VERSION} — voie F3 (base Blackbox 7.1 S45, PCA S46, garde LB S47)"
    )
    p.add_argument("input", nargs="?")
    p.add_argument("--control")
    p.add_argument("--targets")
    p.add_argument("--fast", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--n-null", type=int)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--report")
    p.add_argument("--demo", action="store_true")
    p.add_argument("--selftest", action="store_true")
    p.add_argument(
        "--compare", nargs="+", help="historical option, expressly refused"
    )
    p.add_argument(
        "--clusters",
        type=int,
        default=None,
        help="historical option, expressly refused",
    )
    p.add_argument("--version", action="version", version=f3_VERSION)
    q = p.parse_args(argv)
    s46_protect_paths(p, [q.input], [q.report])
    if q.compare:
        p.error(
            "--compare historique non porté: distances/clusters d’universalité non validés; utiliser les sources archivées"
        )
    if q.clusters is not None:
        p.error(
            "--clusters historique non porté; aucun regroupement non qualifié n’est exécuté"
        )
    if q.input and q.report:
        input_path = pathlib.Path(q.input)
        report_path = pathlib.Path(q.report)
        try:
            same_resource = input_path.resolve() == report_path.resolve()
            if (
                not same_resource
                and input_path.exists()
                and report_path.exists()
            ):
                same_resource = os.path.samefile(input_path, report_path)
        except (OSError, RuntimeError) as exc:
            p.error(f"Input/report identity could not be qualified: {exc}")
        if same_resource:
            p.error(
                "Input and report must be distinct files (including hard links)"
            )
    if q.selftest:
        passed = bool(f3_run_selftest())
        _v25_emit(
            {
                "version": VERSION,
                "backend_version": f3_VERSION,
                "all_passed": passed,
                "total": 9,
            }
        )
        return 0 if passed else 1
    if q.demo:
        a = f3_generate_henon(256)
        c = None
        names = ["henon_demo"]
    elif q.input:
        try:
            a, c, names = f3_load_csv_file(
                q.input, q.control, q.targets.split(",") if q.targets else None
            )
        except (OSError, ValueError, TypeError, csv.Error) as exc:
            p.error(f"Lecture CSV F3 impossible : {exc}")
    else:
        p.error("input or --demo required")
    res = f3_sanitize_for_json(
        f3_analyze(a, c, names, fast=q.fast, n_null=q.n_null, seed=q.seed)
    )
    payload = json.dumps(res, ensure_ascii=False, allow_nan=False, indent=2)
    if q.report:
        pathlib.Path(q.report).write_text(
            f"<html><meta charset='utf-8'><title>TLog {VERSION} (F3)</title><pre>"
            + html_lib.escape(payload)
            + "</pre></html>",
            encoding="utf-8",
        )
    print(
        payload
        if q.json
        else json.dumps(
            {
                "version": f3_VERSION,
                "status": res["status"],
                "verdict": res["verdict"],
            },
            ensure_ascii=False,
        )
    )
    return 0


# === END TLOG 09 VOIE_3_BLACKBOX_QUALIFIEE ===

# === BEGIN TLOG 10 INTERFACE_UNIFIEE ===
# Routes use callable(list[str]) -> int. The complete, static registration
# table is defined once after all function definitions, in section 23.


def v30_capabilities() -> Dict[str, Any]:
    """Inventory the supported entrypoints and explicit scientific exclusions."""
    return {
        "distribution": VERSION,
        "engines": {
            "native": {
                "origin": "S45 native V2.6.1 + correction PCA95 S46 + garde de qualification LB S47",
                "entrypoints": [
                    "--mode voie1",
                    "--mode voie2",
                    "--mode nuage",
                    "--mode axe",
                ],
                "functions": [
                    "voie1",
                    "voie2_series",
                    "voie2_cloud",
                    "axe_externe",
                    "estimator_battery",
                ],
                "meaning": "historical theory/qualification and native measurement engine; physical regime not established",
            },
            "f3": {
                "origin": f3_VERSION,
                "technical_patch": "S46 PCA95 fractionnaire/PR + garde de qualification LB S47, colonnes standardisées",
                "entrypoints": ["--f3", "--blackbox"],
                "functions": [
                    "f3_compute_29_estimators",
                    "f3_compute_29_typed",
                    "f3_calibrated_29_matrix",
                    "f3_map_tdcnw_card",
                    "f3_diagnose_mtw_sensitivity",
                    "f3_compute_holographic_state",
                    "f3_causal_early_warning",
                    "f3_analyze",
                ],
                "meaning": "exploratory descriptive scores, marginal model-null rejection and prefix warning; no causal or physical verdict",
                "preserved_contracts": [
                    "gap/constant/nonrepresentable input refusals",
                    "finite Monte Carlo p-resolution",
                    "near-tie conservative ranks",
                    "prefix invariance",
                    "within-panel maxT and cross-channel Bonferroni",
                ],
            },
        },
        "archived_engine": {
            "status": "NOT_EMBEDDED",
            "retired_cli": ["--pipeline", "--input-policy legacy"],
            "migration": "Exact archived V3.2.1, not loaded by this file",
        },
        "shared": {
            "registry": "V25_BATTERY_CLASSES / V25_BATTERY_NAMES",
            "formula": "tension_formula(d, n, ref=4.0)",
            "theory": "THEORY_ORIGINAL and THEORY_V24, exact source bytes",
            "measurement_semantics": "Native and F3 fields use the same inventory but not identical implementation, support, or qualifications. Cross-engine numeric agreement is not assumed.",
        },
        "optional_native_tools": [
            "--joint4",
            "--exact4",
            "--observation-contract",
            "--axis-contract",
            "--s17-joint",
            "--s18-exact4",
            "--s19-contract",
            "--s19-axis",
            "--s8-discrete",
            "--s10-ablation",
            "--s11-guard",
        ],
        "historical_blackbox_engines_not_ported": {
            "openworld_novelty": "outlier novelty is not evidence of new physics",
            "cross_system_contagion": "cross-channel lag does not identify causation",
            "ghost_predictability": "incremental predictive features require independent held-out tests",
            "variable_attribution": "historical module not in qualified V7.1",
            "multiscale_pyramid": "historical module not in qualified V7.1; new loupe is separate if available",
            "map_universality": "historical compare/clustering did not establish universality; --compare refused",
            "information_chaos_decomposition": "historical assignment not a validated chaos measure",
        },
        "s55_exploratory": {
            "entrypoints": ["--s55-spectrum", "--s55-axis"],
            "meaning": "descriptive native cloud lenses, tie-safe split association with explicit IID only; no regime/causal adoption",
        },
        "s57_qualification": {
            "entrypoints": [
                k
                for k in sorted(V30_ROUTES)
                if k.startswith("--qualified-") or k == "--s57-multiflux"
            ],
            "meaning": "Opt-in measurement and support qualification; no new physical detector",
        },
        "s61_contract": {
            "prospective": "Explicit exclusive source-slot cutoff before any numeric conversion or preprocessing; retrospective mode remains separate.",
            "theiler": "Optional explicit sample or declared-time exclusion; isolated exploratory field variants, never injected into historical aggregate verdicts.",
            "separation": "Mergeable central moments; unchanged historical floor and zero-sentinel aggregation policy, explicit numerical status and observed/null provenance.",
            "physical_qualification": "NOT_ESTABLISHED",
            "causal_qualification": "NOT_ESTABLISHED",
        },
        "s80_unordered_geometry": {
            "entrypoints": ["--s80-f3-cloud"],
            "functions": ["s80_f3_cloud_detail"],
            "meaning": "Explicit unordered, canonical multiset, no temporal exclusion; descriptive only; S68 chronological F3 preserved",
        },
        "controlled_preprocessing": {
            "entrypoints": ["--detrend"],
            "functions": ["detrend_series", "detrend_request"],
            "meaning": "explicit optional affine trend/residual with original slots, past-only or retrospective; no physical diagnosis",
            "nulls": "user-supplied transforms only; no calibrated p-value",
        },
        "conditional_flow_calibration": {
            "entrypoints": ["--calibrate-flow"],
            "functions": ["calibrate_scalar_flow"],
            "meaning": "positive measured coupling and independently declared D anchors; train-only fit plus held-out declared criteria; not a universal law",
            "physical_qualification": "NOT_ESTABLISHED",
            "automatic_chaining": False,
        },
        "registered_routes": sorted(V30_ROUTES),
        "registered_extension_tests": sorted(V30_EXTENSION_SELFTESTS),
        "scientific_campaigns": "separate archives only; no campaign payload or results integrated",
    }


def v30_doctor() -> Dict[str, Any]:
    d = v25_doctor()
    d["distribution"] = VERSION
    d["f3_engine"] = f3_VERSION
    d["f3_required"] = ["numpy"]
    d["capabilities"] = v30_capabilities()
    d["portable_scope"] = (
        "Python 3.10+, NumPy and SciPy required; Historical extras absent. No network or installation automatic."
    )
    return d


def v30_selftest(all_native: bool = False) -> Dict[str, Any]:
    """Run software contracts; never convert successful tests into physics validation."""
    report: Dict[str, Any] = {
        "distribution": VERSION,
        "f3_source_version": f3_VERSION,
    }
    if all_native:
        report["native"] = self_test()
    report["fast"] = v25_selftest_fast()
    report["f3"] = {"all_passed": bool(f3_run_selftest(verbose=True))}
    report["f3"]["total"] = 9
    report["shared_formula_registry"] = bool(
        f3_ESTIMATOR_CLASSES_29
        == {n: c for c, ns in V25_BATTERY_CLASSES.items() for n in ns}
        and f3_tlog_value(100, 3.0) == tension_formula(3.0, 100)
        and np.isnan(f3_tlog_value(1, 3.0))
        and tension_formula(3.0, 1) is None
    )
    extensions = {}
    for name, fn in V30_EXTENSION_SELFTESTS.items():
        try:
            result = fn()
            good = (
                bool(result.get("all_passed", False))
                if isinstance(result, dict)
                else bool(result)
            )
            extensions[name] = {"all_passed": good, "result": result}
        except Exception as exc:
            extensions[name] = {
                "all_passed": False,
                "error": f"{type(exc).__name__}: {exc}",
            }
    report["extensions"] = extensions
    report["all_passed"] = bool(
        report.get("native", {}).get("all_passed", True)
        and report["fast"]["all_passed"]
        and report["f3"]["all_passed"]
        and report["shared_formula_registry"]
        and all(e["all_passed"] for e in extensions.values())
    )
    report["interpretation"] = (
        "software contracts only; no scientific model acceptance"
    )
    return report


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] in V30_ROUTES:
        return int(V30_ROUTES[args[0]](args[1:]))
    if (
        args
        and args[0] == "--mode"
        and len(args) > 1
        and args[1] in ("voie3", "f3")
    ):
        raise SystemExit(
            "Voie 3 : utiliser --f3 <CSV> [--control COL --targets COL,...]; --f3 --help"
        )
    if not args or args in (["-h"], ["--help"]):
        print(
            f"TLog V{VERSION} : --help-all ; --f3 --help ; --capabilities ; routes : "
            + ", ".join(sorted(V30_ROUTES))
        )
        return v25_main_core(["--help"])
    modes = (
        "--capabilities",
        "--doctor",
        "--help-all",
        "--selftest-unified",
        "--selftest-all",
    )
    if args[0] in modes:
        ap = argparse.ArgumentParser(
            description=f"TLog V{VERSION} : inventaire et tests unifiés"
        )
        group = ap.add_mutually_exclusive_group(required=True)
        for opt in modes:
            group.add_argument(opt, action="store_true")
        ap.add_argument("--output")
        q = ap.parse_args(args)
        rc = 0
        if q.capabilities:
            o = v30_capabilities()
        elif q.doctor:
            o = v30_doctor()
        elif q.help_all:
            o = (
                f"TLog {VERSION}\n"
                "F1/F2 : --help ; --mode voie1|voie2|axe|nuage ; --input ...\n"
                "F3 : --f3 --help ; --blackbox --help (alias)\n"
                "Historique : --pipeline retiré; utiliser V3.2.1 archivée\n"
                "Contrats/outils : --joint4, --exact4, --observation-contract, --axis-contract ; "
                "--s8-discrete, --s10-ablation, --s11-guard\n"
                "Routes actives : " + ", ".join(sorted(V30_ROUTES)) + "\n"
                "--verify ; --theory-original ; --theory ; --capabilities ; --doctor\n"
                "--selftest-fast (natif) ; --selftest-unified (natif rapide + F3 + extensions) ; "
                "--selftest-all (natif complet + rapide + F3 + extensions).\n"
                "\nPremiers pas (remplacer NOM par le nom de votre colonne) :\n"
                "1. --doctor : environnement, NumPy et SciPy requis.\n"
                "2. --verify : intégrité du fichier, pas validation de la théorie.\n"
                "3. --input donnees.csv --column NOM --axis-kind index --qualify : vérifier les données.\n"
                "4. --qualified-battery --input donnees.csv --column NOM --order unordered : métadonnées des champs sans interprétation temporelle.\n"
                "5. --s80-f3-cloud --input nuage.csv --columns x,y --order unordered : géométrie directe non ordonnée.\n"
                "6. --loupe --help ; --multiaxis --help : analyses descriptives et options explicites.\n"
                "Déclarez les axes physiques et leurs unités ; les indices ne sont pas des secondes.\n"
                "7. --detrend --help : option brute/tendance/résidu (affine, support commun explicite).\n"
                "   --detrend --input request.json (schéma tlog-detrend-v1).\n"
                "8. --calibrate-flow --input calibration.json (schéma tlog-flow-calibration-v1).\n"
                "   Requires raw positive scalar coupling and external D anchors; no automatic chaining.\n"
                "Les sorties ne certifient ni régime, ni causalité. Les scores F1/F2/F3 ne sont pas interchangeables.\n"
            ).encode("utf-8")
        else:
            o = v30_selftest(all_native=q.selftest_all)
            rc = int(not o["all_passed"])
        _v25_emit(o, q.output)
        return rc
    return v30_native_main(args)


# === END TLOG 10 INTERFACE_UNIFIEE ===

# Sections de calcul statiques : toutes les interfaces sont enregistrées en section 23.

# === BEGIN TLOG 11 MULTI_AXES_CONTROLES ===
# === S46 MULTI-AXES: progression descriptive, qualified randomization ===
# This source fragment is embedded as readable code in the monolith.
# No file import, no dynamic execution, no hidden model or experiment.
import math as s46_ma_math
import itertools as s46_ma_itertools
import numpy as s46_ma_np


def s46_ma_finite(x):
    """JSON scalar, never replace a missing estimate by zero."""
    if x is None:
        return None
    try:
        v = float(x)
    except (TypeError, ValueError, OverflowError):
        return None
    return v if s46_ma_math.isfinite(v) else None


def s46_ma_labels(values, n, label):
    """Stable integer codes for declared units/contexts; refuse absent labels.

    Codes, not user-provided participant identifiers, enter the report.
    """
    if values is None:
        return None
    a = s46_ma_np.asarray(values, dtype=object)
    if a.shape != (n,):
        raise ValueError(f"{label}: vecteur de {n} étiquettes attendu")
    keys = []
    for v in a:
        if isinstance(v, (bool, s46_ma_np.bool_)):
            keys.append(("bool", str(bool(v))))
        elif isinstance(v, (int, s46_ma_np.integer)):
            keys.append(("number", int(v)))
        elif isinstance(v, (float, s46_ma_np.floating)):
            if not s46_ma_math.isfinite(float(v)):
                raise ValueError(f"{label}: étiquette non finie")
            keys.append(("number", float(v)))
        elif isinstance(v, str):
            if not v.strip():
                raise ValueError(f"{label}: étiquette vide")
            keys.append(("text", v))
        else:
            raise ValueError(
                f"{label}: étiquette absente ou type non pris en charge"
            )
    registry = {key: i for i, key in enumerate(sorted(set(keys)))}
    return s46_ma_np.array([registry[k] for k in keys], dtype=int)


def s46_ma_normalize(x):
    """Affine normalization without an absolute epsilon or fictitious variance.

    First center in original units if finite; only then rescale. If a finite
    pair has an overflowing difference, rescale before subtraction and label
    the fallback. A constant/missing series has no standardized estimate.
    """
    x = s46_ma_np.asarray(x, dtype=float)
    if x.ndim != 1 or not x.size:
        return None, "NON_ESTIMABLE_EMPTY"
    if not s46_ma_np.isfinite(x).all():
        return None, "NON_ESTIMABLE_MISSING"
    if x.min() == x.max():
        return None, "NON_ESTIMABLE_CONSTANT"
    lo, hi = float(x.min()), float(x.max())
    # Midpoint via arithmetic on halves only; no overflow at MAX.
    center = lo * 0.5 + hi * 0.5
    with s46_ma_np.errstate(over="ignore", invalid="ignore", under="ignore"):
        a = x - center
        status = "AVAILABLE_CENTERED"
        if not s46_ma_np.isfinite(a).all():
            scale = float(s46_ma_np.max(s46_ma_np.abs(x)))
            if not scale:
                return None, "NON_ESTIMABLE_RESOLUTION"
            a = x / scale
            a = a - (float(a.min()) * 0.5 + float(a.max()) * 0.5)
            status = "AVAILABLE_RESCALED_FIRST"
        scale = float(s46_ma_np.max(s46_ma_np.abs(a)))
        if not s46_ma_math.isfinite(scale) or scale <= 0:
            return None, "NON_ESTIMABLE_RESOLUTION"
        b = a / scale
        # Canonical accumulation makes unordered-cloud normalization independent
        # of physical row ordering, including ties and cancellation.
        b -= float(s46_ma_np.mean(s46_ma_np.sort(b)))
        sd = float(s46_ma_np.std(s46_ma_np.sort(b)))
        if not s46_ma_math.isfinite(sd) or sd <= 0:
            return None, "NON_ESTIMABLE_RESOLUTION"
        z = b / sd
    return (
        (z, status)
        if s46_ma_np.isfinite(z).all()
        else (None, "NON_ESTIMABLE_RESOLUTION")
    )


def s46_ma_split_plan(source, min_frac=0.08, min_side=8):
    """Exact thresholds between distinct observed controls, never within ties."""
    a = s46_ma_np.asarray(source, dtype=float)
    n = len(a)
    order = s46_ma_np.argsort(a, kind="stable")
    sorted_a = a[order]
    all_splits = s46_ma_np.flatnonzero(sorted_a[1:] > sorted_a[:-1]) + 1
    lo = max(int(min_side), int(s46_ma_math.ceil(min_frac * n)))
    splits = all_splits[(all_splits >= lo) & (all_splits <= n - lo)]
    if not len(splits):
        return order, splits, sorted_a
    return order, splits, sorted_a


def _s61_ma_location_dispersion(y, splits):
    z = np.asarray(y, dtype=float)
    if z.ndim == 1:
        z = z[:, None]
    k = np.asarray(splits, dtype=int)
    n = len(z)
    t = S61MomentTree(z)
    a = t.query(np.zeros_like(k), k)
    b = t.query(k, np.full_like(k, n))
    va, oka = t._var(a)
    vb, okb = t._var(b)
    if not np.all(oka & okb):
        raise ValueError("multi-axis variance support")
    dh, dl = _s61_ddadd(b[0], b[1], -a[0], -a[1])
    w = np.sqrt(k * (n - k) / n)[:, None]
    return (dh + dl) * w, (vb - va) * w


def s46_ma_scan_values(y_ordered, splits):
    if not len(splits):
        return None
    loc, scale = _s61_ma_location_dispersion(y_ordered, splits)
    loc = loc[:, 0]
    scale = scale[:, 0]
    i = int(np.argmax(np.abs(loc)))
    j = int(np.argmax(np.abs(scale)))
    return float(loc[i]), int(splits[i]), float(scale[j]), int(splits[j])


def s46_ma_tie_canonical(y_ordered, split_all):
    """Canonical within-tie accumulation, preserving all observations."""
    a = y_ordered.copy()
    # Unique source is already in order. Sorting only multirow tied groups
    # keeps an edge's observed score independent of arbitrary within-tie order.
    for i in s46_ma_np.flatnonzero(s46_ma_np.diff(split_all) > 1):
        start, stop = int(split_all[i]), int(split_all[i + 1])
        a[start:stop] = s46_ma_np.sort(a[start:stop])
    return a


def s46_ma_effect(y, k):
    """Exact descriptive effect at chosen location cut, undefined denominator refused."""
    t = S61MomentTree(np.asarray(y, dtype=float)[:, None])
    a = t.query([0], [k])
    b = t.query([k], [len(y)])
    v1 = float(t._var(a)[0][0, 0])
    v2 = float(t._var(b)[0][0, 0])
    pooled = ((k - 1) * v1 + (len(y) - k - 1) * v2) / (len(y) - 2)
    dh, dl = _s61_ddadd(b[0], b[1], -a[0], -a[1])
    delta = float((dh + dl)[0, 0])
    status = (
        "AVAILABLE" if pooled > 0 else "NON_ESTIMABLE_ZERO_WITHIN_VARIANCE"
    )
    d = s46_ma_finite(delta / s46_ma_math.sqrt(pooled)) if pooled > 0 else None
    ratio = (
        s46_ma_finite(s46_ma_math.log(v2) - s46_ma_math.log(v1))
        if min(v1, v2) > 0
        else None
    )
    return {
        "mean_difference_standardized": delta,
        "cohen_d_signed": d,
        "cohen_d_abs": abs(d) if d is not None else None,
        "cohen_d_status": status,
        "left_variance_standardized": v1,
        "right_variance_standardized": v2,
        "log_variance_ratio": ratio,
        "log_variance_ratio_status": (
            "AVAILABLE" if ratio is not None else "NON_ESTIMABLE_ZERO_VARIANCE"
        ),
    }


def s46_ma_cut(sorted_a, k):
    return {
        "split_index": int(k),
        "split_quantile": float(k / len(sorted_a)),
        "source_left_max": float(sorted_a[k - 1]),
        "source_right_min": float(sorted_a[k]),
        "n_left": int(k),
        "n_right": int(len(sorted_a) - k),
    }


def s46_ma_bins(train, query, n_bins):
    """Fit order-statistic thresholds exclusively on training predictor data."""
    v = s46_ma_np.sort(train)
    k = s46_ma_np.ceil(s46_ma_np.arange(1, n_bins) * len(v) / n_bins).astype(
        int
    )
    # A threshold is the observed next bin boundary, not an interpolated mean.
    k = s46_ma_np.clip(k, 0, len(v) - 1)
    cuts = s46_ma_np.unique(v[k])
    cuts = cuts[cuts > v[0]]
    return (
        s46_ma_np.searchsorted(cuts, train, side="right"),
        s46_ma_np.searchsorted(cuts, query, side="right"),
    )


def s46_ma_predict_cells(train_keys, test_keys, y_train, fallback, min_count):
    """Training-only cell means; absent/sparse cells use explicit train fallback."""
    table = {}
    for key, y in zip(train_keys, y_train):
        prev_sum, prev_n = table.get(key, (0.0, 0))
        table[key] = (prev_sum + float(y), prev_n + 1)
    out = s46_ma_np.asarray(fallback, dtype=float).copy()
    covered = s46_ma_np.zeros(len(test_keys), dtype=bool)
    for i, key in enumerate(test_keys):
        total, count = table.get(key, (0.0, 0))
        if count >= min_count:
            out[i] = total / count
            covered[i] = True
    return out, covered


def s46_ma_folds(n, groups, n_folds, seed):
    """Assign rows or entire declared groups without seeing predictors/targets."""
    units = s46_ma_np.arange(n) if groups is None else groups
    unique = s46_ma_np.unique(units)
    if len(unique) < 2:
        return None, int(len(unique))
    f = min(n_folds, len(unique))
    rng = s46_ma_np.random.default_rng(seed)
    perm = rng.permutation(unique)
    assignment = {int(unit): j % f for j, unit in enumerate(perm)}
    return s46_ma_np.array(
        [assignment[int(unit)] for unit in units], int
    ), int(len(unique))


def s46_ma_skill(y, pred, baseline):
    """OOS skill relative to an OOS baseline (constant is unestimable)."""
    if (
        pred is None
        or baseline is None
        or not len(y)
        or not (
            s46_ma_np.isfinite(pred).all()
            and s46_ma_np.isfinite(baseline).all()
        )
    ):
        return None
    err0 = float(s46_ma_np.sum((y - baseline) ** 2))
    err1 = float(s46_ma_np.sum((y - pred) ** 2))
    return s46_ma_finite(1.0 - err1 / err0) if err0 > 0 else None


def s46_ma_corr(a, b):
    az, _ = s46_ma_normalize(a)
    bz, _ = s46_ma_normalize(b)
    if az is None or bz is None:
        return None
    return s46_ma_finite(float(az @ bz) / len(az))


def s46_ma_crossfit(
    source, target, fold_ids, n_bins=8, context=None, conditioner=None
):
    """Quantile-bin prediction, conditional addition/removal, OOS residuals.

    All cut points, means and sparse-cell fallbacks are computed on each fold's
    training rows only. Target units have already undergone an affine numerical
    rescaling; skill is invariant to this affine conversion. No test-target
    mean enters either model or the baseline. Baselines are train-cell means,
    never the pooled observed test mean.
    """
    n = len(source)
    out = {
        "status": "NON_ESTIMABLE_FOLDS",
        "n_rows": int(n),
        "skill": None,
        "context_baseline_skill": None,
        "context_plus_axis_skill": None,
        "conditional_incremental_skill": None,
        "context_coverage": None,
        "axis_cell_coverage": None,
        "conditional_axis_cell_coverage": None,
        "residual_dependence_max_abs_corr": None,
        "n_folds": 0,
    }
    if fold_ids is None or n < 16:
        return out
    if s46_ma_np.min(target) == s46_ma_np.max(target):
        out["status"] = "NON_ESTIMABLE_CONSTANT_TARGET"
        return out
    unique = s46_ma_np.unique(fold_ids)
    out["n_folds"] = int(len(unique))
    if len(unique) < 2:
        return out
    baseline = s46_ma_np.full(n, s46_ma_np.nan)
    axis_model = baseline.copy()
    cond_base = baseline.copy()
    cond_full = baseline.copy()
    coverage = []
    c_coverage = []
    cf_coverage = []
    for fold in unique:
        train = fold_ids != fold
        test = ~train
        if train.sum() < 8 or not test.any():
            return out
        y = target[train]
        a_tr, a_te = s46_ma_bins(source[train], source[test], n_bins)
        base = s46_ma_np.full(int(test.sum()), float(s46_ma_np.mean(y)))
        baseline[test] = base
        model, cov = s46_ma_predict_cells(
            a_tr.tolist(), a_te.tolist(), y, base, 3
        )
        axis_model[test] = model
        coverage.extend(cov.tolist())
        if context is not None or conditioner is not None:
            if conditioner is not None:
                b_tr, b_te = s46_ma_bins(
                    conditioner[train], conditioner[test], n_bins
                )
            else:
                b_tr = s46_ma_np.zeros(int(train.sum()), int)
                b_te = s46_ma_np.zeros(int(test.sum()), int)
            if context is not None:
                c_tr, c_te = context[train], context[test]
            else:
                c_tr = s46_ma_np.zeros(int(train.sum()), int)
                c_te = s46_ma_np.zeros(int(test.sum()), int)
            context_tr = list(zip(c_tr.tolist(), b_tr.tolist()))
            context_te = list(zip(c_te.tolist(), b_te.tolist()))
            # Coverage reports *every* cell without sufficient fit support;
            # do not silently use a global mean as evidence of conditional gain.
            cm, ccov = s46_ma_predict_cells(context_tr, context_te, y, base, 3)
            fm, fcov = s46_ma_predict_cells(
                list(zip(context_tr, a_tr.tolist())),
                list(zip(context_te, a_te.tolist())),
                y,
                cm,
                3,
            )
            cond_base[test] = cm
            cond_full[test] = fm
            c_coverage.extend(ccov.tolist())
            cf_coverage.extend(fcov.tolist())
    out["status"] = "AVAILABLE_OOS_DESCRIPTIVE"
    out["skill"] = s46_ma_skill(target, axis_model, baseline)
    out["axis_cell_coverage"] = float(s46_ma_np.mean(coverage))
    residual = target - axis_model
    x, _ = s46_ma_normalize(source)
    if x is not None:
        vals = [s46_ma_corr(residual, v) for v in (x, x * x, s46_ma_np.abs(x))]
        vals = [abs(v) for v in vals if v is not None]
        out["residual_dependence_max_abs_corr"] = max(vals) if vals else None
    if context is not None or conditioner is not None:
        out["context_coverage"] = float(s46_ma_np.mean(c_coverage))
        out["conditional_axis_cell_coverage"] = float(
            s46_ma_np.mean(cf_coverage)
        )
        # Incomplete conditioning support is disclosed; no model selection
        # claim based on rows that silently lost their conditioning variables.
        if all(c_coverage):
            out["context_baseline_skill"] = s46_ma_skill(
                target, cond_base, baseline
            )
            out["context_plus_axis_skill"] = s46_ma_skill(
                target, cond_full, baseline
            )
            out["conditional_incremental_skill"] = s46_ma_skill(
                target, cond_full, cond_base
            )
            out["conditional_status"] = "AVAILABLE_OOS_DESCRIPTIVE"
        else:
            out["conditional_status"] = (
                "NON_ESTIMABLE_UNSEEN_OR_SPARSE_CONTEXT"
            )
    return out


def s46_ma_permutation_qualification(exchangeability, groups, context, n_null):
    if n_null == 0:
        return "NOT_REQUESTED"
    if exchangeability == "undeclared":
        return "NON_ESTIMABLE_EXCHANGEABILITY_UNDECLARED"
    if groups is not None and len(s46_ma_np.unique(groups)) < len(groups):
        return "NON_ESTIMABLE_REPEATED_UNITS_ROW_PERMUTATION_INVALID"
    if exchangeability == "within_context":
        if context is None:
            return "NON_ESTIMABLE_CONTEXT_UNDECLARED"
        ct = s46_ma_np.unique(context, return_counts=True)[1]
        if not s46_ma_np.any(ct >= 2):
            return "NON_ESTIMABLE_NO_PERMUTABLE_CONTEXT"
    return "QUALIFIED_BY_EXPLICIT_EXCHANGEABILITY_DECLARATION"


def s46_ma_batch_null(y, splits):
    loc, scale = _s61_ma_location_dispersion(
        np.asarray(y, dtype=float).T, splits
    )
    return np.max(np.abs(loc), axis=0), np.max(np.abs(scale), axis=0)


def s46_ma_randomization(
    y, order, splits, all_boundaries, observed, context, n_null, seed
):
    """Conservative Monte Carlo tails with +1, scan repeated inside each null.

    Row permutation applies only under explicit iid declaration; with strata,
    the target is permuted independently among rows of each fixed stratum.
    Shared/repeated units are not accepted in this null. Numerical ties within
    64 eps * scale are counted as exceedances rather than broken arbitrarily.
    Chunking preserves RNG draw order and bounds the permutation matrix.
    """
    rng = s46_ma_np.random.default_rng(seed)
    a, b = abs(observed[0]), abs(observed[2])
    ge_a = ge_b = 0
    # Draw assignments from a canonical orbit representative, rather than
    # permuting an arbitrary input ordering. The observed arrangement and these
    # randomized assignments are exchangeable under the declared null.
    pool = s46_ma_np.sort(y) if context is None else None
    groups = (
        None
        if context is None
        else [
            (
                s46_ma_np.flatnonzero(context[order] == c),
                s46_ma_np.sort(y[context == c]),
            )
            for c in s46_ma_np.unique(context)
        ]
    )
    tol = 64 * s46_ma_np.finfo(float).eps
    ties = s46_ma_np.flatnonzero(s46_ma_np.diff(all_boundaries) > 1)
    width = min(128, max(1, 131072 // len(y)))
    for start in range(0, n_null, width):
        z = s46_ma_np.empty((min(width, n_null - start), len(y)), dtype=float)
        for i in range(len(z)):
            if groups is None:
                z[i] = rng.permutation(pool)
            else:
                for ids, values in groups:
                    z[i, ids] = rng.permutation(values)
        for i in ties:
            lo, hi = int(all_boundaries[i]), int(all_boundaries[i + 1])
            z[:, lo:hi] = s46_ma_np.sort(z[:, lo:hi], axis=1)
        na, nb = s46_ma_batch_null(z, splits)
        ge_a += int(
            s46_ma_np.count_nonzero(
                na
                >= a - tol * s46_ma_np.maximum(s46_ma_np.maximum(1.0, a), na)
            )
        )
        ge_b += int(
            s46_ma_np.count_nonzero(
                nb
                >= b - tol * s46_ma_np.maximum(s46_ma_np.maximum(1.0, b), nb)
            )
        )
    return (1 + ge_a) / (1 + n_null), (1 + ge_b) / (1 + n_null), ge_a, ge_b


def s46_ma_holm(records, alpha, family_size):
    """Holm step-down over all declared measured orientations and both tests.

    Invalid hypotheses remain in the planned family with implicit p=1. Derived
    directions are never promoted to tests because they reuse measured data.
    """
    ordered = sorted(records, key=lambda row: (row[1], row[0]))
    out = {}
    running = 0.0
    for rank, (identity, p) in enumerate(ordered):
        running = max(running, min(1.0, p * (family_size - rank)))
        out[identity] = {
            "p_adjusted_holm": float(running),
            "reject_holm": bool(running <= alpha),
        }
    return out


def s46_ma_profile_windows(source, n_windows, min_size=8):
    """Nonoverlapping quantile windows with whole observed tie groups."""
    order = s46_ma_np.argsort(source, kind="stable")
    a = source[order]
    n = len(a)
    boundaries = s46_ma_np.flatnonzero(a[1:] > a[:-1]) + 1
    selected = [0]
    for q in range(1, n_windows):
        candidates = boundaries[
            (boundaries >= selected[-1] + min_size)
            & (boundaries <= n - min_size)
        ]
        if not len(candidates):
            break
        k = int(
            candidates[
                s46_ma_np.argmin(s46_ma_np.abs(candidates - q * n / n_windows))
            ]
        )
        selected.append(k)
    selected.append(n)
    return [
        order[i:j]
        for i, j in zip(selected[:-1], selected[1:])
        if j - i >= min_size
    ]


def s46_ma_axis_regular(x):
    """Physical coordinate geometry, not inferred time.

    A uniform spatial/control grid qualifies local scalar curve/spectral
    descriptors in index order; duplicated or irregular controls do not.
    """
    if len(x) < 2 or not s46_ma_np.isfinite(x).all():
        return False
    if not s46_ma_np.all(x[1:] > x[:-1]):
        return False
    z, _ = s46_ma_normalize(x)
    if z is None:
        return False
    dx = s46_ma_np.diff(z)
    center = float(s46_ma_np.median(dx))
    return center > 0 and bool(
        s46_ma_np.max(s46_ma_np.abs(dx - center)) <= 1e-6 * center
    )


def s46_ma_native_anchors(cloud, ordered_target, source_axis):
    """Shared universal-core estimators, called only on qualified support.

    Do not map these numerical descriptions to physical regime labels; the
    four historical class headings identify the estimators' intended roles.
    """
    result = {}
    if cloud is not None:
        tn = two_nn_points_detail(cloud)  # shared universal geometry
        lb = levina_bickel_cloud_detail(cloud)
        # Ordinary separation from the native calibrated Voie 2: these are
        # estimates only, not a replacement for its bootstrap/nul.
        result["geometry"] = {
            "C2_TwoNN": s46_ma_finite(tn.get("value")),
            "C2_status": tn.get("status"),
            "C3_LevinaBickel": s46_ma_finite(lb.get("value")),
            "C3_status": lb.get("status"),
            "PCA95": s46_ma_finite(pca_intrinsic_95(cloud)),
            "support": int(len(cloud)),
            "coordinate_system": "globally standardized measured cloud",
        }
    if ordered_target is not None and source_axis is not None:
        if not s46_ma_axis_regular(source_axis):
            raise ValueError(
                "Native scalar anchors require a distinct regular coordinate grid"
            )
        if ordered_target.min() == ordered_target.max():
            result["scalar"] = {
                "status": "NON_ESTIMABLE_CONSTANT_TARGET",
                "C1_Higuchi": None,
                "C4_beta": None,
                "C4_spectral_r2": None,
                "C4_dimension_qualified": None,
            }
        else:
            val = higuchi_fd(ordered_target)
            spec = spectral_beta_detail(ordered_target)
            result["scalar"] = {
                "status": "AVAILABLE_DESCRIPTIVE_ONLY",
                "C1_Higuchi": s46_ma_finite(val),
                "C4_beta": s46_ma_finite(spec.get("beta")),
                "C4_spectral_r2": s46_ma_finite(spec.get("r2_loglog")),
                "C4_dimension_qualified": s46_ma_finite(
                    spec.get("spectral_dimension_physique")
                ),
                "C4_spectral_regime": spec.get("regime_spectral"),
                "support": int(len(ordered_target)),
                "source_is_not_time": True,
            }
    return result


def s46_ma_lag_profile(anchor, target):
    """Compare adjacent-window variations; no missing interpolation, no time claim.

    Returns correlations for the two orderings on exactly the same complete
    adjacent triplets. At least four triplets are needed; a constant vector
    makes correlation unestimable. These are quantile-window correlations,
    not an inferential lead test or an independent set of observations.
    """
    a = s46_ma_np.asarray(
        [s46_ma_np.nan if v is None else v for v in anchor], float
    )
    b = s46_ma_np.asarray(
        [s46_ma_np.nan if v is None else v for v in target], float
    )
    if len(a) != len(b) or len(a) < 6:
        return {
            "n_triplets": 0,
            "status": "NON_ESTIMABLE_TOO_FEW_WINDOWS",
            "forward": None,
            "reverse": None,
        }
    da = s46_ma_np.diff(a)
    db = s46_ma_np.diff(b)
    valid = (
        s46_ma_np.isfinite(da[:-1])
        & s46_ma_np.isfinite(da[1:])
        & s46_ma_np.isfinite(db[:-1])
        & s46_ma_np.isfinite(db[1:])
    )
    if int(valid.sum()) < 4:
        return {
            "n_triplets": int(valid.sum()),
            "status": "NON_ESTIMABLE_INCOMPLETE_ADJACENT_SUPPORT",
            "forward": None,
            "reverse": None,
        }
    f = s46_ma_corr(da[:-1][valid], db[1:][valid])
    r = s46_ma_corr(db[:-1][valid], da[1:][valid])
    return {
        "n_triplets": int(valid.sum()),
        "status": (
            "AVAILABLE_DESCRIPTIVE"
            if f is not None and r is not None
            else "NON_ESTIMABLE_CONSTANT_DIFFERENCES"
        ),
        "forward": f,
        "reverse": r,
        "difference": f - r if f is not None and r is not None else None,
    }


def s46_ma_stability(a, y, groups, reps, seed, min_frac):
    rng = s46_ma_np.random.default_rng(seed)
    units = s46_ma_np.arange(len(a)) if groups is None else groups
    unique = s46_ma_np.unique(units)
    selected = max(2, int(0.8 * len(unique)))
    if selected >= len(unique) or reps <= 0:
        return {
            "status": "NOT_ESTIMABLE_RESAMPLE_UNITS",
            "valid": 0,
            "requested": int(reps),
        }
    loc = []
    var = []
    sign = []
    order, splits, aa = s46_ma_split_plan(a, min_frac)
    bb = s46_ma_np.concatenate(
        ([0], s46_ma_np.flatnonzero(aa[1:] > aa[:-1]) + 1, [len(aa)])
    )
    ref = s46_ma_scan_values(s46_ma_tie_canonical(y[order], bb), splits)
    for _ in range(reps):
        idx = s46_ma_np.flatnonzero(
            s46_ma_np.isin(
                units, rng.choice(unique, size=selected, replace=False)
            )
        )
        yy, _ = s46_ma_normalize(y[idx])
        if yy is None:
            continue
        oo, ss, aa = s46_ma_split_plan(a[idx], min_frac)
        if not len(ss):
            continue
        boundaries = s46_ma_np.concatenate(
            ([0], s46_ma_np.flatnonzero(aa[1:] > aa[:-1]) + 1, [len(aa)])
        )
        vals = s46_ma_scan_values(s46_ma_tie_canonical(yy[oo], boundaries), ss)
        loc.append(abs(vals[0]))
        var.append(abs(vals[2]))
        if ref is not None and ref[0] != 0 and vals[0] != 0:
            sign.append(s46_ma_np.sign(ref[0]) == s46_ma_np.sign(vals[0]))
    if not loc:
        return {
            "status": "NON_ESTIMABLE_RESAMPLE_SUPPORT",
            "valid": 0,
            "requested": int(reps),
        }
    return {
        "status": "AVAILABLE_DESCRIPTIVE",
        "valid": len(loc),
        "requested": int(reps),
        "location_score_median": float(s46_ma_np.median(loc)),
        "variance_score_median": float(s46_ma_np.median(var)),
        "location_sign_agreement": (
            float(s46_ma_np.mean(sign)) if sign else None
        ),
        "unit": "rows" if groups is None else "declared_groups",
    }


def s46_ma_paths(edges, max_paths):
    """Bounded simple paths of descriptive supported edges, never a causal DAG."""
    adj = {}
    for e in edges:
        if e["classification"] == "ASSOCIATION_WITH_ASYMMETRIC_OOS_SKILL":
            adj.setdefault(e["source"], []).append(e["target"])
    found = []
    truncated = False

    def visit(path):
        nonlocal truncated
        if len(path) >= 3:
            if len(found) >= max_paths:
                truncated = True
                return
            found.append(list(path))
        if len(path) >= 5 or truncated:
            return
        for b in sorted(adj.get(path[-1], [])):
            if b not in path:
                visit(path + [b])
                if truncated:
                    return

    for start in sorted(adj):
        visit([start])
        if truncated:
            break
    return {
        "paths": found,
        "truncated": truncated,
        "interpretation": "Exploratory concatenations of associations; not causal, not mediation, not a DAG.",
    }


def s46_multiaxis(
    data,
    col_names,
    *,
    seed=0,
    n_null=199,
    alpha=0.05,
    exchangeability="undeclared",
    groups=None,
    environment=None,
    environment_name=None,
    include_directions=True,
    n_bins=8,
    n_folds=5,
    n_windows=8,
    min_frac=0.08,
    stability_reps=8,
    condition_screens=True,
    max_edges=4096,
    max_work=100000000,
    max_paths=50,
    anchor_fn=None,
):
    """Analyze every ordered measured pair and optional descriptive cloud axes.

    - Axes are coordinates: sorting them cannot establish temporal precedence.
    - Missing measured values: refuse all affected edges, keep other full-support
      pairs; no row/column deletion on affected estimators, no zero imputation.
    - Context is declared in advance; rows are iid or conditionally exchangeable
      only by explicit user assertion. Repeated units imply no row permutation.
    - Location and variance scan p-values enter one finite-sample Holm family.
      Crossfit/conditioning/stability/profiles are descriptive, not tests.
    - Work budget is explicit. No silent omission of orientations or screens.
    - C1/C4 scalar profiles require unique, uniformly spaced control coordinates;
      C2/C3 shared geometry descriptors have no causal/physical regime meaning.
    """
    X = s46_ma_np.asarray(data, dtype=float)
    if X.ndim != 2 or X.shape[0] < 1 or X.shape[1] < 2:
        raise ValueError(
            "Table 2D non vide, au moins deux coordonnées mesurées"
        )
    n, p = X.shape
    names = list(col_names)
    if (
        len(names) != p
        or any(not isinstance(k, str) or not k.strip() for k in names)
        or len(set(names)) != p
    ):
        raise ValueError(
            "Une étiquette de colonne unique non vide par coordonnée"
        )
    if not (
        isinstance(seed, (int, s46_ma_np.integer)) and 0 <= int(seed) < 2**64
    ):
        raise ValueError("seed doit être un entier non négatif <2^64")
    integer_args = {
        "n_null": n_null,
        "n_bins": n_bins,
        "n_folds": n_folds,
        "n_windows": n_windows,
        "stability_reps": stability_reps,
        "max_edges": max_edges,
        "max_work": max_work,
        "max_paths": max_paths,
    }
    for k, v in integer_args.items():
        if not isinstance(v, (int, s46_ma_np.integer)):
            raise ValueError(f"{k} doit être entier")
    if (
        n_null < 0
        or not 0 < alpha < 1
        or not 2 <= n_bins <= 64
        or not 2 <= n_folds <= 64
        or not 1 <= n_windows <= 64
        or not 0 < min_frac < 0.5
        or stability_reps < 0
        or max_edges < 1
        or max_work < 1
        or max_paths < 0
    ):
        raise ValueError("Paramètres statistiques ou limites invalides")
    # API serialization guard only: normalize validated NumPy scalar arguments
    # to ordinary Python scalar types without changing scan or CV calculations.
    (
        seed,
        n_null,
        n_bins,
        n_folds,
        n_windows,
        stability_reps,
        max_edges,
        max_work,
        max_paths,
    ) = (
        int(v)
        for v in (
            seed,
            n_null,
            n_bins,
            n_folds,
            n_windows,
            stability_reps,
            max_edges,
            max_work,
            max_paths,
        )
    )
    alpha, min_frac = float(alpha), float(min_frac)
    if environment_name is not None:
        if not isinstance(environment_name, str):
            raise ValueError("environment_name doit être un texte ou None")
        environment_name = str(environment_name)
    if exchangeability not in ("undeclared", "iid", "within_context"):
        raise ValueError(
            "exchangeability doit être undeclared, iid ou within_context"
        )
    if anchor_fn is None and all(
        k in globals()
        for k in (
            "two_nn_points_detail",
            "levina_bickel_cloud_detail",
            "pca_intrinsic_95",
            "higuchi_fd",
            "spectral_beta_detail",
        )
    ):
        anchor_fn = s46_ma_native_anchors
    if anchor_fn is not None and not callable(anchor_fn):
        raise ValueError("anchor_fn doit être callable")
    groups = s46_ma_labels(groups, n, "groups")
    context = s46_ma_labels(environment, n, "environment")
    fold_ids, n_units = s46_ma_folds(n, groups, n_folds, seed)
    kval = s46_ma_permutation_qualification(
        exchangeability, groups, context, n_null
    )
    can_perm = kval.startswith("QUALIFIED")
    max_m = p + (min(3, p) + 1 if include_directions else 0)
    # This is a declared accounting proxy, not a promise of wall time.
    cpu_work = n * (
        max_m
        * (max_m - 1)
        * (1 + n_folds * n_bins + stability_reps + 2 * n_windows)
        + (p * (p - 1) * n_null if can_perm else 0)
        + (
            p * (p - 1) * max(0, p - 2) * n_bins * n_folds
            if condition_screens
            else 0
        )
    )
    if max_m * (max_m - 1) > max_edges or cpu_work > max_work:
        raise ValueError(
            f"BUDGET_EXCEEDED: edges {max_m*(max_m-1)}/{max_edges}; work {cpu_work}/{max_work}. "
            "Raise a declared budget or disable optional directions/screens; no silent truncation."
        )
    values = [X[:, j] for j in range(p)]
    zs = []
    nodes = []
    for name, a in zip(names, values):
        z, status = s46_ma_normalize(a)
        zs.append(z)
        nodes.append(
            {
                "name": name,
                "kind": "measured",
                "status": status,
                "n_nonfinite": int((~s46_ma_np.isfinite(a)).sum()),
                "n_unique_finite": int(
                    len(s46_ma_np.unique(a[s46_ma_np.isfinite(a)]))
                ),
            }
        )
    active = [j for j, z in enumerate(zs) if z is not None]
    missing = any(node["n_nonfinite"] > 0 for node in nodes)
    cloud = (
        s46_ma_np.column_stack([zs[j] for j in active])
        if len(active) >= 2 and not missing
        else None
    )
    if include_directions:
        n_pc = min(3, p)
        for j in range(n_pc + 1):
            name = f"@geometry:PC{j+1}" if j < n_pc else "@geometry:radius"
            if name in names:
                raise ValueError(
                    f"Étiquette réservée en mode directions: {name}"
                )
            names.append(name)
            values.append(None)
            zs.append(None)
            nodes.append(
                {
                    "name": name,
                    "kind": "derived_geometry",
                    "status": "NON_ESTIMABLE_INCOMPLETE_OR_LOW_RANK_CLOUD",
                }
            )
        if cloud is not None:
            _, sv, basis = s46_ma_np.linalg.svd(cloud, full_matrices=False)
            tol = (
                max(cloud.shape) * s46_ma_np.finfo(float).eps * float(sv[0])
                if len(sv)
                else 0.0
            )
            for j in range(min(n_pc, len(sv))):
                # Near-tied eigen-directions are not uniquely identified.
                neighbors = [
                    abs(float(sv[j] - sv[k]))
                    for k in (j - 1, j + 1)
                    if 0 <= k < len(sv)
                ]
                if sv[j] <= tol or (
                    neighbors
                    and min(neighbors) <= max(tol, 1e-10 * float(sv[0]))
                ):
                    nodes[p + j][
                        "status"
                    ] = "NON_ESTIMABLE_RANK_OR_DEGENERATE_PCA_DIRECTION"
                    continue
                direction = basis[j].copy()
                if (
                    direction[int(s46_ma_np.argmax(s46_ma_np.abs(direction)))]
                    < 0
                ):
                    direction = -direction
                a = cloud @ direction
                z, status = s46_ma_normalize(a)
                values[p + j] = a
                zs[p + j] = z
                nodes[p + j]["status"] = status
                nodes[p + j]["loading_measured_active"] = [
                    float(v) for v in direction
                ]
                nodes[p + j]["active_columns"] = [names[k] for k in active]
            a = s46_ma_np.linalg.norm(cloud, axis=1)
            z, status = s46_ma_normalize(a)
            values[-1] = a
            zs[-1] = z
            nodes[-1]["status"] = status
    m = len(names)
    edge_list = []
    tests = []
    axis_profiles = {}
    for j in range(m):
        a = values[j]
        valid_source = zs[j] is not None
        if valid_source:
            order, splits, sorted_a = s46_ma_split_plan(a, min_frac)
            boundaries = s46_ma_np.concatenate(
                (
                    [0],
                    s46_ma_np.flatnonzero(sorted_a[1:] > sorted_a[:-1]) + 1,
                    [n],
                )
            )
            windows = s46_ma_profile_windows(a, n_windows)
        else:
            windows = []
        window_reports = []
        for wi, ix in enumerate(windows):
            entry = {
                "window": wi,
                "n": int(len(ix)),
                "source_min": float(a[ix[0]]),
                "source_max": float(a[ix[-1]]),
                "source_grid_regular": s46_ma_axis_regular(a[ix]),
                "target_profiles": {},
            }
            if anchor_fn is not None and cloud is not None:
                entry.update(anchor_fn(cloud[ix], None, None))
            else:
                entry["geometry_status"] = (
                    "NON_ESTIMABLE_CLOUD" if cloud is None else "NOT_REQUESTED"
                )
            window_reports.append(entry)
        axis_profiles[names[j]] = {
            "status": (
                "AVAILABLE_DESCRIPTIVE" if windows else nodes[j]["status"]
            ),
            "ordering": "coordinate_order_not_time",
            "windows": window_reports,
        }
        for k in range(m):
            if j == k:
                continue
            measured = j < p and k < p
            e = {
                "source": names[j],
                "target": names[k],
                "source_kind": nodes[j]["kind"],
                "target_kind": nodes[k]["kind"],
                "n_rows": int(n),
                "classification": "NON_ESTIMABLE_OR_UNAVAILABLE",
                "location": None,
                "dispersion": None,
                "crossfit": None,
                "condition_screens": [],
                "environment_profiles": [],
                "stability": None,
                "inference_status": (
                    "NOT_ESTIMABLE_SUPPORT"
                    if measured
                    else "DERIVED_GEOMETRY_NO_INFERENCE"
                ),
                "causality_status": "NOT_IDENTIFIED_FROM_OBSERVATIONS",
            }
            edge_list.append(e)
            if not valid_source or zs[k] is None:
                e["status"] = (
                    nodes[j]["status"]
                    if not valid_source
                    else nodes[k]["status"]
                )
                continue
            if not len(splits):
                e["status"] = (
                    "NON_ESTIMABLE_NO_DISTINCT_THRESHOLD_WITH_MIN_SUPPORT"
                )
                continue
            y = zs[k]
            observed_order = s46_ma_tie_canonical(y[order], boundaries)
            scores = s46_ma_scan_values(observed_order, splits)
            e["status"] = "AVAILABLE_DESCRIPTIVE"
            e["location"] = {
                **s46_ma_cut(sorted_a, scores[1]),
                "scan_score": abs(scores[0]),
                "signed_scan_score": scores[0],
                **s46_ma_effect(observed_order, scores[1]),
                "p_permutation": None,
                "p_adjusted_holm": None,
                "reject_holm": None,
            }
            e["dispersion"] = {
                **s46_ma_cut(sorted_a, scores[3]),
                "scan_score": abs(scores[2]),
                "signed_scan_score": scores[2],
                **s46_ma_effect(observed_order, scores[3]),
                "p_permutation": None,
                "p_adjusted_holm": None,
                "reject_holm": None,
            }
            for entry, ix in zip(window_reports, windows):
                w = {
                    "target_mean_standardized": float(s46_ma_np.mean(y[ix])),
                    "target_sd_standardized": float(s46_ma_np.std(y[ix])),
                    "target_min_raw": float(values[k][ix].min()),
                    "target_max_raw": float(values[k][ix].max()),
                    "target_median_rank_value_raw": float(
                        s46_ma_np.sort(values[k][ix])[len(ix) // 2]
                    ),
                    "n": int(len(ix)),
                }
                if anchor_fn is not None and entry["source_grid_regular"]:
                    w.update(anchor_fn(None, y[ix], a[ix]))
                else:
                    w["scalar_status"] = (
                        "NON_ESTIMABLE_IRREGULAR_OR_TIED_CONTROL"
                        if not entry["source_grid_regular"]
                        else "NOT_REQUESTED"
                    )
                entry["target_profiles"][names[k]] = w
            if not measured:
                e["classification"] = "GEOMETRIC_AXIS_RELATION_DESCRIPTIVE"
                # PCA/radius use the entire table; no seemingly OOS score.
                continue
            e["crossfit"] = s46_ma_crossfit(a, y, fold_ids, n_bins, context)
            if condition_screens:
                for s in range(p):
                    if s in (j, k):
                        continue
                    if zs[s] is None:
                        e["condition_screens"].append(
                            {
                                "conditioner": names[s],
                                "status": nodes[s]["status"],
                                "incremental_skill_after_conditioner": None,
                            }
                        )
                    else:
                        c = s46_ma_crossfit(
                            a, y, fold_ids, n_bins, context, values[s]
                        )
                        e["condition_screens"].append(
                            {
                                "conditioner": names[s],
                                "status": c.get(
                                    "conditional_status", c["status"]
                                ),
                                "incremental_skill_after_conditioner": c[
                                    "conditional_incremental_skill"
                                ],
                                "baseline_skill": c["context_baseline_skill"],
                                "full_skill": c["context_plus_axis_skill"],
                                "coverage": c["context_coverage"],
                                "axis_cell_coverage": c[
                                    "conditional_axis_cell_coverage"
                                ],
                            }
                        )
            if context is not None:
                for c in s46_ma_np.unique(context):
                    ix = s46_ma_np.flatnonzero(context == c)
                    cf = s46_ma_crossfit(
                        a[ix],
                        y[ix],
                        None if fold_ids is None else fold_ids[ix],
                        n_bins,
                    )
                    e["environment_profiles"].append(
                        {
                            "context_code": int(c),
                            "n": int(len(ix)),
                            "crossfit_skill": cf["skill"],
                            "status": cf["status"],
                        }
                    )
            if stability_reps:
                stseed = s46_ma_np.random.SeedSequence([int(seed), j, k, 1])
                e["stability"] = s46_ma_stability(
                    a, y, groups, stability_reps, stseed, min_frac
                )
            e["inference_status"] = kval
            if can_perm:
                p1, p2, g1, g2 = s46_ma_randomization(
                    y,
                    order,
                    splits,
                    boundaries,
                    scores,
                    context if exchangeability == "within_context" else None,
                    n_null,
                    s46_ma_np.random.SeedSequence([int(seed), j, k, 2]),
                )
                for nm, pv, g in (
                    ("location", p1, g1),
                    ("dispersion", p2, g2),
                ):
                    e[nm]["p_permutation"] = pv
                    e[nm]["null_exceedances"] = g
                    tests.append(((j, k, nm), pv))
    family_size = 2 * p * (p - 1)
    family_resolution = (1.0 / (n_null + 1)) if can_perm else None
    holm = s46_ma_holm(tests, alpha, family_size) if can_perm else {}
    lookup = {(e["source"], e["target"]): e for e in edge_list}
    for e in edge_list:
        j, k = names.index(e["source"]), names.index(e["target"])
        if (
            e["location"] is None
            or e["source_kind"] != "measured"
            or e["target_kind"] != "measured"
        ):
            continue
        for nm in ("location", "dispersion"):
            if (j, k, nm) in holm:
                e[nm].update(holm[(j, k, nm)])
        f = e["crossfit"]
        rev = lookup[(e["target"], e["source"])]["crossfit"]
        eta = f["skill"] if f is not None else None
        rev_eta = rev["skill"] if rev is not None else None
        asym = (
            eta - rev_eta if eta is not None and rev_eta is not None else None
        )
        e["oos_skill_asymmetry"] = asym
        e["reverse_crossfit_skill"] = rev_eta
        if not can_perm:
            e["classification"] = "ASSOCIATION_DESCRIPTIVE_NULL_UNQUALIFIED"
        elif family_resolution > alpha / family_size:
            e["classification"] = "INSUFFICIENT_P_RESOLUTION_GLOBAL_HOLM"
        elif not any(
            e[nm]["reject_holm"] is True for nm in ("location", "dispersion")
        ):
            e["classification"] = "NO_REJECTION_HOLM_NOT_EVIDENCE_OF_ABSENCE"
        elif eta is not None and eta > 0 and asym is not None and asym > 0.02:
            e["classification"] = "ASSOCIATION_WITH_ASYMMETRIC_OOS_SKILL"
        else:
            e["classification"] = "ASSOCIATION_HOLM"
        # Expose strictly descriptive conditional screens but do not promote a
        # mediator, collider, common cause or intervention from a single screen.
        available = [
            s
            for s in e["condition_screens"]
            if s.get("incremental_skill_after_conditioner") is not None
        ]
        e["lowest_conditional_skill_screen"] = (
            min(
                available,
                key=lambda s: s["incremental_skill_after_conditioner"],
            )
            if available
            else None
        )
    # Correlations of each qualified anchor's change with each target's change
    # over disjoint coordinate windows. Missing anchors stay missing; no
    # arbitrary norm combining incompatible dimensions, entropy or spectrum.
    if anchor_fn is not None:
        for e in edge_list:
            if e.get("status") == "AVAILABLE_DESCRIPTIVE":
                window_reports = axis_profiles[e["source"]]["windows"]
                target = [
                    w["target_profiles"]
                    .get(e["target"], {})
                    .get("target_mean_standardized")
                    for w in window_reports
                ]
                anchor_values = {
                    "C2_TwoNN": [
                        w.get("geometry", {}).get("C2_TwoNN")
                        for w in window_reports
                    ],
                    "C3_LevinaBickel": [
                        w.get("geometry", {}).get("C3_LevinaBickel")
                        for w in window_reports
                    ],
                    "C1_Higuchi": [
                        w["target_profiles"]
                        .get(e["target"], {})
                        .get("scalar", {})
                        .get("C1_Higuchi")
                        for w in window_reports
                    ],
                    "C4_dimension_qualified": [
                        w["target_profiles"]
                        .get(e["target"], {})
                        .get("scalar", {})
                        .get("C4_dimension_qualified")
                        for w in window_reports
                    ],
                }
                e["anchor_window_lag_descriptive"] = {
                    name: s46_ma_lag_profile(vals, target)
                    for name, vals in anchor_values.items()
                }
    counts = {}
    for e in edge_list:
        counts[e["classification"]] = counts.get(e["classification"], 0) + 1
    return {
        "schema": "tlog_multiaxis_s46_v1",
        "n_rows": int(n),
        "columns": names[:p],
        "declared_unit_count": n_units,
        "environment_name": environment_name,
        "declared_context_count": (
            int(len(s46_ma_np.unique(context)))
            if context is not None
            else None
        ),
        "nodes": nodes,
        "edges": edge_list,
        "axis_profiles": axis_profiles,
        "paths_descriptive": s46_ma_paths(edge_list, max_paths),
        "classification_counts": counts,
        "normalization": "Per-coordinate centered z-score after overflow-safe rescale; no imputation.",
        "scope": {
            "source_order": "declared coordinate, not time",
            "hypothesis": "max location and variance scan association; no inferential F2 or physical regime verdict",
            "exchangeability": exchangeability,
            "permutation_status": kval,
            "n_null_requested": n_null,
            "p_minimum": family_resolution,
            "family_size_planned": family_size,
            "family_size_tested": len(tests),
            "global_correction": "Holm FWER, all measured orientations x 2",
            "alpha": alpha,
            "first_holm_threshold": alpha / family_size,
            "able_to_reject_first": bool(
                family_resolution is not None
                and family_resolution <= alpha / family_size
            ),
            "cv_units": "rows" if groups is None else "groups",
            "cv_seed": int(seed),
            "cv_fold_assignment": (
                "seeded input-row positions; provide stable unique unit labels for row-order invariance"
                if groups is None
                else "seeded stable group codes (no group split)"
            ),
            "condition_screens": bool(condition_screens),
            "anchor_mode": (
                "native_callback"
                if anchor_fn is not None
                else "descriptive_no_dimensional_anchor_callback"
            ),
            "work_estimate": int(cpu_work),
            "max_work": int(max_work),
            "max_edges": int(max_edges),
        },
        "causality_policy_fr": "Aucune causalité, antériorité temporelle, nouvelle classe physique, ni confirmation externe n'est établie. Les chemins, scores conditionnels et asymétries sont descriptifs. Nul valable seulement sous hypothèse d'échangeabilité déclarée.",
    }


def s46_ma_markdown(result, top=25):
    """Human-readable summary; JSON retains every orientation and status."""
    lines = [
        "# TLog multi-axes S46 — associations descriptives",
        "",
        f"Lignes : {result['n_rows']} ; nœuds : {len(result['nodes'])} ; orientations : {len(result['edges'])}.",
        "",
        result["causality_policy_fr"],
        "",
        f"Nul : {result['scope']['permutation_status']}. Famille Holm : {result['scope']['family_size_planned']}.",
        "",
        "| Source → cible | Statut | p Holm (position) | p Holm (dispersion) | Skill hors pli |",
        "|---|---|---:|---:|---:|",
    ]

    def esc(s):
        return str(s).replace("|", "\\|").replace("\n", " ")

    def fmt(v):
        return "N/A" if v is None else f"{v:.6g}"

    def key(e):
        p = [
            e[nm]["p_adjusted_holm"]
            for nm in ("location", "dispersion")
            if e[nm] is not None and e[nm]["p_adjusted_holm"] is not None
        ]
        return (min(p) if p else 2.0, e["source"], e["target"])

    for e in sorted(result["edges"], key=key)[: max(0, int(top))]:
        l = e["location"] or {}
        d = e["dispersion"] or {}
        f = e["crossfit"] or {}
        lines.append(
            f"| {esc(e['source'])} → {esc(e['target'])} | {e['classification']} | {fmt(l.get('p_adjusted_holm'))} | {fmt(d.get('p_adjusted_holm'))} | {fmt(f.get('skill'))} |"
        )
    return "\n".join(lines) + "\n"


# === END TLOG 11 MULTI_AXES_CONTROLES ===

# === BEGIN TLOG 12 LOUPE_MULTISCALAIRE ===
# This section has no campaign inputs, network access or external script dependencies.
import itertools as s46_loupe_it
import math as s46_loupe_math
import numpy as np

S46_LOUPE_NULL_FAMILIES = ("none", "permutation", "iaaft", "cyclic")
S46_LOUPE_ANCHORS = (
    "anchor:C1_floor",
    "anchor:C1_hl",
    "anchor:C2_support_hl",
    "anchor:C2_D2",
    "anchor:C3_local",
    "anchor:C3_linear_hl",
    "anchor:C3_graph",
    "anchor:C4_spectral",
)
S46_LOUPE_DIMENSION_PROXIES = frozenset(
    (
        "Higuchi",
        "Katz",
        "Petrosian",
        "Sevcik",
        "BoxCounting",
        "DFA_Dim",
        "CorrelationD2",
        "InformationD1",
        "TwoNN",
        "LevinaBickel",
        "SpectralDimension",
        *S46_LOUPE_ANCHORS,
    )
) - {
    "anchor:C3_linear_hl",
    "anchor:C3_graph",
}  # component counts/degree proxies are not dimension d


def s46_loupe_get(core, name):
    if core is None:
        return globals()[name]
    return core[name] if isinstance(core, dict) else getattr(core, name)


def s46_loupe_num(v):
    # Bool and categorical outputs are never converted to quantitative values.
    if isinstance(v, (bool, np.bool_, str)) or v is None:
        return None
    try:
        f = float(v)
    except (ValueError, TypeError, OverflowError):
        return None
    return f if s46_loupe_math.isfinite(f) else None


def s46_loupe_validate_int(x, minimum, name, maximum=None):
    if isinstance(x, (bool, np.bool_)) or not isinstance(x, (int, np.integer)):
        raise ValueError(f"{name} doit être entier")
    if x < minimum or (maximum is not None and x > maximum):
        raise ValueError(f"{name} hors limites")
    return int(x)


def s46_loupe_labels(p, col_names):
    labels = (
        [f"flux{j}" for j in range(p)]
        if col_names is None
        else list(col_names)
    )
    if (
        len(labels) != p
        or any(not isinstance(x, str) or not x.strip() for x in labels)
        or len(set(labels)) != p
    ):
        raise ValueError(
            "Les noms de flux doivent être uniques, non vides et complets"
        )
    return labels


def s46_loupe_matrix(data):
    d = np.asarray(data, dtype=float)
    if d.ndim == 1:
        d = d[:, None]
    if d.ndim != 2 or not len(d) or not d.shape[1]:
        raise ValueError("Matrice de flux non vide requise (n,p)")
    return d


def s46_loupe_context(context, n):
    if context is None:
        return np.zeros(n, dtype=np.int64), ["ALL"]
    v = np.asarray(context, dtype=object)
    if v.ndim != 1 or len(v) != n:
        raise ValueError("Contexte doit être un vecteur de n lignes")
    labels = []
    index = {}
    codes = np.full(n, -1, dtype=np.int64)
    for i, val in enumerate(v):
        if val is None:
            continue
        if isinstance(
            val, (float, np.floating)
        ) and not s46_loupe_math.isfinite(float(val)):
            continue
        if not isinstance(
            val,
            (
                str,
                float,
                int,
                np.str_,
                np.floating,
                np.integer,
                bool,
                np.bool_,
            ),
        ):
            raise ValueError(
                "Le contexte doit contenir des catégories scalaires explicites"
            )
        if isinstance(val, str) and not val.strip():
            continue
        # Keep exact integer category keys; distinct large integers must not
        # collapse at a float64 epoch. Numeric 1 and 1.0 compare equal.
        if isinstance(val, str):
            k = ("str", str(val))
            label = k[1]
        elif isinstance(val, (int, np.integer, bool, np.bool_)):
            v = int(val)
            k = ("number", v)
            try:
                f = float(v)
                label = f if s46_loupe_math.isfinite(f) and int(f) == v else v
            except OverflowError:
                label = v
        else:
            k = ("number", float(val))
            label = k[1]
        if k not in index:
            index[k] = len(labels)
            labels.append(label)
        codes[i] = index[k]
    return codes, labels


def s46_loupe_exact_float_int(v):
    """Refuse loss of integer coordinate precision on conversion to float64."""
    try:
        f = float(v)
    except OverflowError:
        return None
    return f if s46_loupe_math.isfinite(f) and int(f) == v else None


def s46_loupe_time_axis(timestamps, n, timestamp_unit):
    """Accept exact integer epochs; subtract origin in integer arithmetic first.
    Mixed/noninteger coordinates must be representable without silent coercion.
    """
    if timestamps is None:
        if timestamp_unit is not None:
            raise ValueError("Unité temporelle sans timestamps")
        return None, None, None
    arr = np.asarray(timestamps, dtype=object)
    if arr.ndim != 1 or len(arr) != n:
        raise ValueError("timestamps explicites et alignés requis")
    if not isinstance(timestamp_unit, str) or not timestamp_unit.strip():
        raise ValueError("Déclarer timestamp_unit")
    if any(isinstance(v, (bool, np.bool_)) for v in arr):
        raise ValueError("timestamps booléens non autorisés")
    if all(isinstance(v, (int, np.integer)) for v in arr):
        exact = [int(v) for v in arr]
        if any(v <= u for u, v in zip(exact[:-1], exact[1:])):
            raise ValueError("timestamps strictement croissants requis")
        origin = exact[0]
        shifted = [s46_loupe_exact_float_int(v - origin) for v in exact]
        gaps = [
            s46_loupe_exact_float_int(v - u)
            for u, v in zip(exact[:-1], exact[1:])
        ]
        if any(v is None for v in shifted) or any(g is None for g in gaps):
            raise ValueError(
                "Portée ou pas temporel relatif entier non représentable exactement en float64; déclarer une autre unité ou réduire le support"
            )
        needed = any(s46_loupe_exact_float_int(v) is None for v in exact)
        meta = (
            {
                "integer_epoch_origin_exact": origin,
                "timestamp_unit": timestamp_unit,
                "precision_shift": "EXACT_INTEGER_ORIGIN_SUBTRACTION_BEFORE_FLOAT64",
            }
            if needed
            else None
        )
        return np.asarray(shifted, float), exact, meta
    vals = []
    for v in arr:
        if isinstance(v, (int, np.integer)):
            f = s46_loupe_exact_float_int(int(v))
            if f is None:
                raise ValueError(
                    "timestamp entier non représentable dans un axe mixte; fournir tous les timestamps en entiers exacts"
                )
        elif isinstance(v, (float, np.floating)):
            f = float(v)
            if not s46_loupe_math.isfinite(f):
                raise ValueError("timestamp non fini")
        else:
            raise ValueError("timestamps doivent être numériques")
        vals.append(f)
    t = np.asarray(vals, float)
    if not np.all(np.isfinite(t)) or not np.all(t[1:] > t[:-1]):
        raise ValueError(
            "timestamps explicites, finis, strictement croissants et alignés requis"
        )
    return t, None, None


def s46_loupe_unit_vector(x):
    # Explicit centring/relative scale without absolute amplitude floors.
    # Subtract in max-magnitude units to avoid overflow, but do not claim
    # ability to recover information already rounded during input conversion.
    a = np.asarray(x, float)
    if not len(a) or not np.all(np.isfinite(a)):
        return None
    scale = float(np.max(np.abs(a)))
    if scale <= 0:
        return None
    with np.errstate(invalid="ignore", over="ignore", under="ignore"):
        y = a / scale
        y = y - float(np.mean(y))
        sd = float(np.std(y))
        z = y / sd if sd > 0 else None
    return z if z is not None and np.all(np.isfinite(z)) else None


def s46_loupe_raw_stats(x):
    x = np.asarray(x, float)
    n = len(x)
    f = int(np.isfinite(x).sum())
    out = {
        "n": n,
        "n_finite": f,
        "n_missing_or_infinite": n - f,
        "zero_count": int(np.count_nonzero(x == 0)),
        "mean": None,
        "sd": None,
        "min": None,
        "max": None,
        "normalization": None,
    }
    if f != n or not n:
        return out
    m = float(np.max(np.abs(x)))
    y = x / m if m > 0 else x.copy()
    with np.errstate(over="ignore", invalid="ignore"):
        out.update(
            {
                "mean": s46_loupe_num(float(np.mean(y)) * m),
                "sd": s46_loupe_num(float(np.std(y)) * m),
                "min": float(np.min(x)),
                "max": float(np.max(x)),
            }
        )
    return out


def s46_loupe_fit_norm(x):
    """Fit only on the declared before-window; never on future/around data."""
    x = np.asarray(x, float)
    if not len(x) or not np.all(np.isfinite(x)):
        return None
    # centre on first observation, normalized by relative range; reject overflow.
    c = float(x[0])
    with np.errstate(over="ignore", invalid="ignore"):
        d = x - c
        s = float(np.max(np.abs(d)))
    if not s46_loupe_math.isfinite(s) or s <= 0:
        return None
    z = d / s
    mu, sd = float(np.mean(z)), float(np.std(z))
    if not s46_loupe_math.isfinite(sd) or sd <= 0:
        return None
    return {
        "origin": c,
        "relative_span": s,
        "scaled_mean_before": mu,
        "scaled_sd_before": sd,
    }


def s46_loupe_apply_norm(x, fit):
    if fit is None:
        return None
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        z = (
            (np.asarray(x, float) - fit["origin"]) / fit["relative_span"]
            - fit["scaled_mean_before"]
        ) / fit["scaled_sd_before"]
    if np.any(np.isinf(z) & np.isfinite(x)):
        return None
    # Existing nonfinite input is retained in-place and rejected by native preflight.
    return z


def s46_loupe_anchors(batt, n, core):
    a = s46_loupe_get(core, "_anchor_from_battery")(batt, n)
    return (
        dict(
            zip(
                S46_LOUPE_ANCHORS,
                (
                    a["C1_plancher"]["plancher_F"],
                    a["C1_plancher"]["hl"],
                    a["C2_soutien"]["hl"],
                    batt["CorrelationD2"],
                    a["C3"]["local_nonlineaire"]["d"],
                    a["C3"]["lineaire_global"]["hl"],
                    a["C3"]["topologique_graphe"]["d"],
                    a["C4_reference"]["d_null_spectral"],
                ),
            )
        ),
        a,
    )


def s46_loupe_row_digest(a):
    import hashlib

    a = np.ascontiguousarray(a, dtype="<f8")
    return {
        "sha256": hashlib.sha256(a.tobytes()).hexdigest(),
        "shape": list(a.shape),
        "encoding": "little-endian float64 C order",
    }


def s46_loupe_surrogate(x, rng, family, core):
    if family == "permutation":
        return rng.permutation(x), None
    if family == "cyclic":
        return np.roll(x, int(rng.integers(0, len(x)))), None
    if family == "iaaft":
        z = s46_loupe_unit_vector(x)
        if z is None:
            raise ValueError("IAAFT: support constant ou non représentable")
        y = np.asarray(s46_loupe_get(core, "iaaft")(z, rng), float)
        if len(y) != len(z) or not np.all(np.isfinite(y)):
            raise ValueError("IAAFT: résultat invalide")
        ranks = np.argsort(y, kind="stable")
        out = np.empty_like(x)
        out[ranks] = np.sort(x)
        ref = np.abs(np.fft.rfft(z))
        yo = s46_loupe_unit_vector(out)
        err = (
            None
            if yo is None
            else s46_loupe_num(
                np.linalg.norm(np.abs(np.fft.rfft(yo)) - ref)
                / max(np.linalg.norm(ref), np.finfo(float).tiny)
            )
        )
        return out, {
            "marginal_exact": bool(np.array_equal(np.sort(out), np.sort(x))),
            "spectral_relative_l2": err,
        }
    raise ValueError("Famille de nul inconnue")


def s46_loupe_calibration(
    value, train_values, test_values, inference, min_train=4
):
    """Independent MC reference draws, then held null ranks; no epsilon scale or extrapolation."""
    x = s46_loupe_num(value)
    tr = [s46_loupe_num(v) for v in train_values]
    te = [s46_loupe_num(v) for v in test_values]
    a = np.asarray([v for v in tr if v is not None], float)
    out = {
        "status": "NOT_CALIBRATED",
        "reference_mean": None,
        "reference_median": None,
        "null_sd": None,
        "z": None,
        "p_raw": None,
        "p_adjusted": None,
        "n_ref_expected": len(tr),
        "n_ref_finite": len(a),
        "n_test_expected": len(te),
        "n_test_finite": sum(v is not None for v in te),
        "test_resolution": 1 / (len(te) + 1) if te else None,
    }
    if x is None:
        out["status"] = "OBSERVED_NOT_NUMERIC_OR_UNAVAILABLE"
        return out, None, None
    if len(a) < min_train:
        out["status"] = "INSUFFICIENT_REFERENCE_DRAWS"
        return out, None, None
    # Stable mean and SD in relative units. A zero variance under the stated
    # Monte Carlo orbit means this standardized contrast is undefined.
    s = float(np.max(np.abs(a)))
    if s == 0:
        out["status"] = "NULL_ZERO_DISPERSION"
        out.update(
            {"reference_mean": 0.0, "reference_median": 0.0, "null_sd": 0.0}
        )
        return out, None, None
    y = a / s
    center, sd = float(np.mean(y)), float(np.std(y, ddof=1))
    out.update(
        {
            "reference_mean": s46_loupe_num(center * s),
            "reference_median": s46_loupe_num(float(np.median(y)) * s),
            "null_sd": s46_loupe_num(sd * s),
        }
    )
    if sd <= 0 or not np.isfinite(sd):
        out["status"] = "NULL_ZERO_DISPERSION"
        return out, None, None
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        z = s46_loupe_num((x / s - center) / sd)
        ztest = [
            None if v is None else s46_loupe_num((v / s - center) / sd)
            for v in te
        ]
    out["z"] = z
    out["status"] = "DESCRIPTIVE_CALIBRATION"
    if z is None:
        out["status"] = "NUMERIC_RANGE"
    elif (
        inference
        and len(tr) == len(a)
        and len(te)
        and all(v is not None for v in ztest)
    ):
        tol = 64 * np.finfo(float).eps * max(1.0, abs(z))
        out["p_raw"] = (1 + sum(abs(v) >= abs(z) - tol for v in ztest)) / (
            len(te) + 1
        )
        out["status"] = "QUALIFIED_EMPIRICAL_RANK_CONDITIONAL_ON_DECLARED_NULL"
    elif inference:
        out["status"] = "MISSING_NULL_SUPPORT_NO_INFERENCE"
    return out, ztest, z


def s46_loupe_holm(refs, alpha):
    """Holm across the entire prespecified family, including untestable slots as p=1."""
    m = len(refs)
    if not m:
        return {"family_size": 0, "n_testable": 0, "rejections": 0}
    p = [v.get("p_raw") for v in refs]
    order = sorted(range(m), key=lambda j: (1.0 if p[j] is None else p[j], j))
    prev = 0.0
    tested = 0
    discoveries = 0
    for rank, j in enumerate(order):
        current = min(
            1.0, max(prev, (m - rank) * (1.0 if p[j] is None else p[j]))
        )
        prev = current
        if p[j] is not None:
            tested += 1
            refs[j]["p_adjusted"] = current
            refs[j]["rejected"] = bool(current <= alpha)
            discoveries += int(current <= alpha)
        else:
            refs[j]["p_adjusted"] = None
            refs[j]["rejected"] = None
    return {
        "family_size": m,
        "n_testable": tested,
        "rejections": discoveries,
        "method": "Holm; all planned unordered tests, missing tests counted at p=1",
        "alpha": alpha,
    }


def s46_loupe_identity(values, typed):
    """Only known algebraic identities, verified on actual values; shared fitting is separate."""
    groups = {}
    for k, v in values.items():
        groups[k] = k

    def eq(k, j, lo=1.0, hi=0.0):
        a, b = s46_loupe_num(values.get(k)), s46_loupe_num(values.get(j))
        return (
            a is not None
            and b is not None
            and s46_loupe_math.isclose(
                a, lo * b + hi, rel_tol=1e-13, abs_tol=1e-14
            )
        )

    links = []
    for k, j, lo, hi in [
        ("SpectralDimensionBruteInfo", "SpectralBeta", -0.5, 2.5),
        ("SpectralDimension", "SpectralBeta", -0.5, 2.5),
        ("Hurst", "DFA_Dim", -1.0, 2.0),
    ]:
        if eq(k, j, lo, hi):
            groups[k] = j
            links.append(
                {
                    "derived": k,
                    "representative": j,
                    "slope": lo,
                    "intercept": hi,
                    "status": "ALGEBRAIC_IDENTITY_VERIFIED_AT_THIS_SUPPORT",
                }
            )
    # Hurst's R/S fallback is used only if DFA is unavailable.
    if values.get("DFA_Dim") is None and eq("Hurst", "HurstRS_Raw"):
        groups["Hurst"] = "HurstRS_Raw"
        links.append(
            {
                "derived": "Hurst",
                "representative": "HurstRS_Raw",
                "slope": 1.0,
                "intercept": 0.0,
                "status": "POSSIBLE_R_S_FALLBACK_VALUE_MATCH; NOT AUTOMATIC IDENTITY",
            }
        )
        groups["Hurst"] = (
            "Hurst"  # actual path not exported; do not drop by a match alone
        )
    shared = {}
    for k, t in typed.items():
        shared.setdefault(t["shared_source"], []).append(k)
    return groups, links, {k: v for k, v in shared.items() if len(v) > 1}


def s46_loupe_weighted_score(keys, fields, representatives, weights):
    available = [
        k
        for k in keys
        if representatives[k] == k
        and fields[k].get("z") is not None
        and weights[k] > 0.0
    ]
    denom = sum(weights[k] for k in available)
    if not available or denom == 0.0:
        return {
            "weighted_mean_abs_z": None,
            "weighted_mean_signed_z": None,
            "support": [],
            "n": 0,
            "sum_weight": 0.0,
            "status": "NO_CALIBRATED_WEIGHTED_FIELDS",
        }
    # Convex weights normalized first; summing finite weighted terms can still
    # overflow in extreme cases, so nonfinite is refused.
    w = [weights[k] / denom for k in available]
    vals = [fields[k]["z"] for k in available]
    return {
        "weighted_mean_abs_z": s46_loupe_num(
            sum(q * abs(v) for q, v in zip(w, vals))
        ),
        "weighted_mean_signed_z": s46_loupe_num(
            sum(q * v for q, v in zip(w, vals))
        ),
        "support": available,
        "n": len(available),
        "sum_weight": denom,
        "status": "DESCRIPTIVE_NOT_A_PREDICTIVE_ABLATION",
    }


def s46_loupe_ablation(fields, classes, representatives, weights):
    names = tuple(k for keys in classes.values() for k in keys)
    full = s46_loupe_weighted_score(names, fields, representatives, weights)

    def compare(before, after, operation, unit):
        a = s46_loupe_weighted_score(before, fields, representatives, weights)
        b = s46_loupe_weighted_score(after, fields, representatives, weights)
        za, zb = a["weighted_mean_abs_z"], b["weighted_mean_abs_z"]
        return {
            "unit": unit,
            "operation": operation,
            "before": a,
            "after": b,
            "delta_mean_abs_z": (
                None if za is None or zb is None else s46_loupe_num(zb - za)
            ),
            "support_changed": a["support"] != b["support"],
            "status": "DESCRIPTIVE_SUPPORT_CHANGE_NOT_INFORMATION_GAIN",
        }

    by_field = []
    for k in names:
        by_field.append(compare((), (k,), "add_from_empty", k))
        by_field.append(
            compare(
                tuple(x for x in names if x != k), names, "add_to_others", k
            )
        )
        by_field.append(
            compare(
                names, tuple(x for x in names if x != k), "remove_from_full", k
            )
        )
    by_class = []
    class_scores = []
    cs = tuple(classes)
    for mask in range(1 << len(cs)):
        before_cs = tuple(c for j, c in enumerate(cs) if mask & (1 << j))
        before = tuple(k for c in before_cs for k in classes[c])
        class_scores.append(
            {
                "classes": list(before_cs),
                "score": s46_loupe_weighted_score(
                    before, fields, representatives, weights
                ),
            }
        )
        for c in cs:
            if c not in before_cs:
                after = tuple(
                    k for k in names if k in before or k in classes[c]
                )
                by_class.append(
                    compare(
                        before,
                        after,
                        "add_class",
                        {"class": c, "base": list(before_cs)},
                    )
                )
                by_class.append(
                    compare(
                        after,
                        before,
                        "remove_class",
                        {"class": c, "base": list(before_cs)},
                    )
                )
    return {
        "scope": "Weighted mean deviations against own declared null; no predictive target, numerator and support change. Empty baseline unavailable, not zero. Algebraic duplicates excluded, correlated nonduplicates retained.",
        "full": full,
        "individual_add_remove": by_field,
        "class_subsets": class_scores,
        "class_add_remove": by_class,
    }


def s46_loupe_relation_target(label, names):
    if label is None:
        return None
    if isinstance(label, str):
        if label not in names:
            raise ValueError("Cible relationnelle non déclarée dans les flux")
        return names.index(label)
    return s46_loupe_validate_int(label, 0, "relation_target", len(names) - 1)


def s46_loupe_relations(
    data,
    *,
    col_names=None,
    target=None,
    context=None,
    max_order=4,
    n_null=0,
    exchangeable=False,
    seed=0,
    alpha=0.05,
    min_joint=20,
    max_subsets=2048,
    max_work=50_000_000,
):
    """Relations symétriques ou avec cible explicitement déclarée.

    The product moment is descriptive, not an irreducible interaction. With a
    target, residual-centering both product and target within the supplied
    context measures a conditional linear association; it cannot identify
    unmeasured confounders, causality, or a unique physical higher-order law.
    Optional permutations of target residuals within strata require declared
    within-stratum exchangeability and complete support. No temporal claim.
    """
    a = s46_loupe_matrix(data)
    n, p = a.shape
    names = s46_loupe_labels(p, col_names)
    t = s46_loupe_relation_target(target, names)
    groups, lev = s46_loupe_context(context, n)
    B = s46_loupe_validate_int(n_null, 0, "n_null", 100_000)
    K = s46_loupe_validate_int(max_order, 1, "max_order", 5)
    min_joint = s46_loupe_validate_int(min_joint, 2, "min_joint")
    max_subsets = s46_loupe_validate_int(max_subsets, 1, "max_subsets")
    max_work = s46_loupe_validate_int(max_work, 1, "max_work")
    seed = s46_loupe_validate_int(seed, 0, "seed")
    if not isinstance(exchangeable, (bool, np.bool_)):
        raise ValueError("exchangeable doit être booléen")
    if not 0 < float(alpha) < 1:
        raise ValueError("alpha doit être dans ]0,1[")
    cols = tuple(j for j in range(p) if j != t)
    start = 1 if t is not None else 2
    end = min(K, len(cols))
    count = sum(
        s46_loupe_math.comb(len(cols), k) for k in range(start, end + 1)
    )
    if count > max_subsets or count * n * max(1, B) > max_work:
        raise ValueError(
            f"Budget relations dépassé: {count} sous-ensembles, {n} lignes, {B} nuls; augmenter explicitement max_subsets/max_work ou réduire ordre"
        )
    rows = []
    refs = []
    rng = np.random.default_rng(seed)
    for k in range(start, end + 1):
        for subset in s46_loupe_it.combinations(cols, k):
            joint = subset if t is None else (*subset, t)
            mask = np.isfinite(a[:, joint]).all(axis=1) & (groups >= 0)
            ids = np.flatnonzero(mask)
            g = groups[mask]
            row = {
                "subset": [names[j] for j in subset],
                "order": k,
                "target": None if t is None else names[t],
                "n_joint": int(len(ids)),
                "n_excluded": n - int(len(ids)),
                "source_positions_sha256": s46_loupe_row_digest(ids)["sha256"],
                "group_counts": [
                    {"context": l, "n": int(np.count_nonzero(g == i))}
                    for i, l in enumerate(lev)
                ],
                "product_moment": None,
                "target_product_correlation": None,
                "conditional_product_moment": None,
                "conditional_target_product_correlation": None,
                "status": "INSUFFICIENT_JOINT_SUPPORT",
                "p_raw": None,
                "p_adjusted": None,
                "null_family": (
                    "target_residual_permutation_within_context"
                    if t is not None
                    else None
                ),
                "null_draws": 0,
                "test_resolution": (
                    1 / (B + 1) if B and t is not None else None
                ),
            }
            rows.append(row)
            if t is not None:
                refs.append(row)
            if len(ids) < min_joint:
                continue
            z = [s46_loupe_unit_vector(a[mask, j]) for j in subset]
            if any(v is None for v in z):
                row["status"] = "CONSTANT_OR_UNREPRESENTABLE_SOURCE"
                continue
            mat = np.column_stack(z)
            with np.errstate(over="ignore", invalid="ignore"):
                prod = np.prod(mat, axis=1)
            if not np.all(np.isfinite(prod)):
                row["status"] = "UNREPRESENTABLE_PRODUCT"
                continue
            row["product_moment"] = s46_loupe_num(np.mean(prod))
            y = None if t is None else s46_loupe_unit_vector(a[mask, t])
            if t is not None and y is None:
                row["status"] = "CONSTANT_OR_UNREPRESENTABLE_TARGET"
                continue
            zp = s46_loupe_unit_vector(prod)
            if y is not None and zp is not None:
                row["target_product_correlation"] = s46_loupe_num(
                    np.dot(zp, y) / len(ids)
                )
            present = np.unique(g)
            # Moment conditioned on context by centring each original variable in its stratum.
            centered = mat.copy()
            for group in present:
                ix = g == group
                centered[ix] -= np.mean(centered[ix], axis=0)
            row["conditional_product_moment"] = s46_loupe_num(
                np.mean(np.prod(centered, axis=1))
            )
            row["status"] = "OK_DESCRIPTIVE"
            if t is None:
                continue
            if any(np.count_nonzero(g == group) < 2 for group in present):
                row["status"] = "INSUFFICIENT_WITHIN_CONTEXT_SUPPORT"
                continue
            r = prod.copy()
            q = y.copy()
            for group in present:
                ix = g == group
                r[ix] -= np.mean(r[ix])
                q[ix] -= np.mean(q[ix])
            # Do not numerically amplify zero residuals after removal of groups.
            # Normalized relative support guard is tied to the scale of input, not an arbitrary physical threshold.
            if np.max(np.abs(r)) <= 64 * np.finfo(float).eps * max(
                np.max(np.abs(prod)), np.finfo(float).tiny
            ) or np.max(np.abs(q)) <= 64 * np.finfo(float).eps * max(
                np.max(np.abs(y)), np.finfo(float).tiny
            ):
                row["status"] = "CONDITIONAL_CONSTANT_OR_UNRESOLVED"
                continue
            rr = s46_loupe_unit_vector(r)
            qq = s46_loupe_unit_vector(q)
            if rr is None or qq is None:
                row["status"] = "CONDITIONAL_NUMERIC_RANGE"
                continue
            coef = s46_loupe_num(np.clip(np.dot(rr, qq) / len(ids), -1.0, 1.0))
            row["conditional_target_product_correlation"] = coef
            if B == 0:
                row["null_status"] = "NOT_REQUESTED"
                continue
            if not exchangeable:
                row["null_status"] = "ASSUMPTION_NOT_DECLARED_NO_INFERENCE"
                continue
            if len(ids) != n:
                row["null_status"] = "MISSING_SUPPORT_NO_INFERENCE"
                continue
            ixgroups = [np.flatnonzero(g == group) for group in present]
            exceed = 0
            for _ in range(B):
                perm = qq.copy()
                for ix in ixgroups:
                    perm[ix] = qq[rng.permutation(ix)]
                score = abs(float(np.dot(rr, perm) / len(ids)))
                exceed += int(score >= abs(coef) - 64 * np.finfo(float).eps)
            row.update(
                {
                    "p_raw": (exceed + 1) / (B + 1),
                    "null_draws": B,
                    "null_status": "EMPIRICAL_RANK_CONDITIONAL_ON_DECLARED_EXCHANGEABILITY",
                }
            )
    multiplicity = s46_loupe_holm(refs, float(alpha))
    # Lower-order and higher-order products have different support and algebraic
    # links: never report relative changes as independent predictive gains.
    return {
        "schema": "tlog-s46-relations-1",
        "n_rows": n,
        "columns": names,
        "target": None if t is None else names[t],
        "context_supplied": context is not None,
        "context_levels": lev,
        "exchangeability_declared": bool(exchangeable),
        "max_order_requested": K,
        "n_subsets": count,
        "nulls_requested": B,
        "seed": seed,
        "multiplicity": multiplicity,
        "relations": rows,
        "interpretation": "Joint products and correlations on explicit intersections; context-centering removes group means, not all confounders or lower-order interactions. Unknown contexts excluded and counted. No inference under missing support; no causal direction, phase or new class implied.",
    }


def s46_loupe_formula(value, field, refs, nominal, n_values, reference):
    x = s46_loupe_num(value)
    if field not in S46_LOUPE_DIMENSION_PROXIES or x is None:
        return {
            "status": "NOT_APPLICABLE_OR_UNAVAILABLE",
            "cells": [],
            "physical_dimension_certified": False,
        }
    # Reference 4 is the historical conjecture, not a cutoff validated on every domain.
    n_spec = [("n_observed_nominal", nominal)]
    n_spec.extend((f"n_declared[{i}]", v) for i, v in enumerate(n_values))
    r_spec = [
        ("theoretical_hypothesis" if r == 4.0 else "declared_sensitivity", r)
        for r in refs
    ]
    if reference is not None:
        r_spec.append(("null_center_same_field", reference))
    cells = []
    for rn, r in r_spec:
        with np.errstate(over="ignore", invalid="ignore"):
            d = s46_loupe_num(np.float64(x) - np.float64(r))
        for nn, n in n_spec:
            logn = s46_loupe_math.log(n)
            with np.errstate(over="ignore", invalid="ignore"):
                t = (
                    s46_loupe_num(np.float64(d) * logn)
                    if d is not None
                    else None
                )
            cells.append(
                {
                    "d_observation": x,
                    "reference": r,
                    "reference_kind": rn,
                    "n": n,
                    "n_kind": nn,
                    "d_minus_reference": d,
                    "t_log": t,
                    "t_log_over_log_n": d,
                    "status": (
                        "DESCRIPTIVE_IDENTITY"
                        if t is not None
                        else "NUMERIC_RANGE"
                    ),
                }
            )
    return {
        "status": "EXPLORATORY_DIMENSION_PROXY_NOT_PHYSICAL_DIMENSION",
        "cells": cells,
        "physical_dimension_certified": False,
        "note": "T_log / ln(n) = d - reference; for n>1 n never reverses sign. Declared n scenarios are not estimated independent sample sizes.",
    }


def s46_loupe_view(
    x,
    info,
    native_names,
    typed,
    classes,
    width,
    norm,
    resolution,
    core,
    null_family,
    n_null,
    inference,
    seed,
    refs,
    n_values,
    weights,
    support_detail,
    native_diagnostics,
):
    fields = {k: None for k in native_names}
    allnames = tuple(native_names) + S46_LOUPE_ANCHORS
    caltest = {}
    tests = []
    bnull = []
    quality = []
    diagnostics = {
        "four_noise_tests": None,
        "C4_gate": None,
        "status": (
            "NOT_REQUESTED" if not native_diagnostics else "NON_ESTIMABLE"
        ),
    }
    if info["status"] == "ok":
        b = s46_loupe_get(core, "estimator_battery")(x, resolution=resolution)
        if tuple(b) != tuple(native_names):
            raise RuntimeError("Registre de batterie native divergent")
        fields = b
        anc, raw_anchors = s46_loupe_anchors(b, width, core)
        support = None
        if support_detail:
            # Explicit per-estimator support, as reported by native contract.
            support = s46_loupe_get(core, "observation_support_metadata")(
                x, resolution=resolution, battery=b
            )
        if native_diagnostics:
            drng = np.random.default_rng(np.random.SeedSequence([seed, 91]))
            diagnostics["status"] = (
                "DESCRIPTIVE_NATIVE_DIAGNOSTICS_NOT_INCLUDED_IN_HOLM"
            )
            try:
                diagnostics["four_noise_tests"] = s46_loupe_get(
                    core, "four_noise_tests"
                )(x, drng)
            except (ValueError, FloatingPointError, OverflowError) as exc:
                diagnostics["four_noise_tests"] = {
                    "status": "NON_ESTIMABLE",
                    "reason": str(exc)[:240],
                }
            if width >= 40:
                # Native C4 robustness applies x*1000+500; if that representation
                # overflows, preserve the refusal. Do not perturb the input.
                with np.errstate(over="ignore", invalid="ignore"):
                    stress_representable = bool(
                        np.isfinite(x * 1000.0 + 500.0).all()
                    )
                if stress_representable:
                    try:
                        diagnostics["C4_gate"] = s46_loupe_get(
                            core, "c4_gate"
                        )(x, drng)
                    except (
                        ValueError,
                        FloatingPointError,
                        OverflowError,
                    ) as exc:
                        diagnostics["C4_gate"] = {
                            "statut": "NON_ESTIMABLE",
                            "reason": str(exc)[:240],
                        }
                else:
                    diagnostics["C4_gate"] = {
                        "statut": "NON_ESTIMABLE_NUMERIC_RANGE"
                    }
            else:
                diagnostics["C4_gate"] = {
                    "statut": "INSUFFICIENT_DATA_FOR_NATIVE_GATE"
                }
        rng = np.random.default_rng(seed)
        for _ in range(n_null):
            try:
                sx, q = s46_loupe_surrogate(x, rng, null_family, core)
                if q is not None:
                    quality.append(q)
                nb = s46_loupe_get(core, "estimator_battery")(
                    sx, resolution=resolution
                )
                na, _ = s46_loupe_anchors(nb, width, core)
                bnull.append({**nb, **na})
            except (ValueError, FloatingPointError, OverflowError) as err:
                # Preserve missing null realization; no fabricated values.
                bnull.append({k: None for k in allnames})
                quality.append(
                    {"status": "NULL_DRAW_FAILED", "reason": str(err)[:240]}
                )
    else:
        anc = {k: None for k in S46_LOUPE_ANCHORS}
        raw_anchors = None
        support = None
    allv = {**fields, **anc}
    tr_n = n_null // 2
    calib = {}
    enriched = {}
    raw_null = {k: [r.get(k) for r in bnull] for k in allnames}
    # No execution is separately classified from a real zero observation.
    for field in allnames:
        vals = raw_null[field]
        if not bnull:
            vals = [None] * n_null
        c, zt, z = s46_loupe_calibration(
            allv[field], vals[:tr_n], vals[tr_n:], inference
        )
        if not n_null:
            c["status"] = "NULL_NOT_REQUESTED"
        if info["status"] != "ok":
            c["status"] = "OBSERVATION_NOT_QUALIFIED"
        if field == "SpectralRegime":
            c["status"] = "CATEGORICAL_NO_NUMERIC_COMPARISON"
        calib[field] = c
        caltest[field] = zt
        enriched[field] = {
            "value": allv[field],
            "typed_contract": typed.get(field),
            "calibration": c,
            "formula_map": s46_loupe_formula(
                allv[field], field, refs, width, n_values, c["reference_mean"]
            ),
        }
        # Categorical field is preserved but not a planned numeric test.
        if field != "SpectralRegime":
            tests.append(c)
    reps, identities, shared = s46_loupe_identity(fields, typed)
    # Include obvious deterministic identities with anchors. All other
    # anchors are summaries of the same battery, never independent evidence.
    areps = {**reps}
    for k, j in (
        ("anchor:C2_D2", "CorrelationD2"),
        ("anchor:C3_local", "LevinaBickel"),
        ("anchor:C3_graph", "GraphDimension"),
        ("anchor:C4_spectral", "SpectralDimension"),
    ):
        areps[k] = reps.get(j, j)
    for a in S46_LOUPE_ANCHORS:
        areps.setdefault(a, a)
    contrasts = []
    forward_reverse = []
    for i, j in s46_loupe_it.combinations(allnames, 2):
        z_i = calib[i]["z"]
        z_j = calib[j]["z"]
        zi, zj = caltest[i], caltest[j]
        delta = (
            s46_loupe_num(z_i - z_j)
            if z_i is not None and z_j is not None
            else None
        )
        # Raw difference only if typed quantities and units are identical.
        ti, tj = typed.get(i), typed.get(j)
        vi, vj = s46_loupe_num(allv[i]), s46_loupe_num(allv[j])
        raw = (
            s46_loupe_num(vi - vj)
            if vi is not None
            and vj is not None
            and ti
            and tj
            and ti["unit"] == tj["unit"]
            and ti["quantity_type"] == tj["quantity_type"]
            else None
        )
        equal_group = areps[i] == areps[j]
        s = {
            "from": i,
            "to": j,
            "signed_difference_z_from_minus_to": delta,
            "raw_same_quantity_difference": raw,
            "algebraic_duplicate_or_exact_anchor_copy": equal_group,
            "p_raw": None,
            "p_adjusted": None,
            "test_resolution": 1 / (n_null - tr_n + 1) if n_null else None,
            "status": (
                "NOT_CALIBRATED"
                if delta is None
                else "DESCRIPTIVE_STANDARDIZED_CONTRAST"
            ),
        }
        if equal_group:
            s["status"] = "DETERMINISTIC_DEPENDENCE_NO_DISTINCT_EVIDENCE"
        if (
            not equal_group
            and delta is not None
            and inference
            and zi is not None
            and zj is not None
            and calib[i]["p_raw"] is not None
            and calib[j]["p_raw"] is not None
            and len(zi) > 0
            and len(zi) == len(zj)
            and all(v is not None for v in zi)
            and all(v is not None for v in zj)
        ):
            scores = [s46_loupe_num(abs(a - b)) for a, b in zip(zi, zj)]
            if all(v is not None for v in scores):
                tol = 64 * np.finfo(float).eps * max(1.0, abs(delta))
                s["p_raw"] = (
                    1 + sum(v >= abs(delta) - tol for v in scores)
                ) / (len(scores) + 1)
                s["status"] = "EMPIRICAL_RANK_CONDITIONAL_ON_DECLARED_NULL"
        r = {
            **s,
            "from": j,
            "to": i,
            "signed_difference_z_from_minus_to": (
                None if delta is None else -delta
            ),
            "raw_same_quantity_difference": None if raw is None else -raw,
        }
        contrasts.extend((s, r))
        forward_reverse.append((s, r))
        if i != "SpectralRegime" and j != "SpectralRegime":
            tests.append(s)
    abl = s46_loupe_ablation(calib, classes, reps, weights)
    return (
        {
            "status": info["status"],
            "n_raw": width,
            "n_finite": int(info["n_finite"]),
            "n_input_to_battery": width if info["status"] == "ok" else 0,
            "n_effective_independent_per_field": None,
            "observation_preflight": {
                k: v for k, v in info.items() if k != "array"
            },
            "observation_stats": s46_loupe_raw_stats(x),
            "normalization": norm,
            "fields": {k: enriched[k] for k in native_names},
            "native_anchors": raw_anchors,
            "anchor_fields": {k: enriched[k] for k in S46_LOUPE_ANCHORS},
            "native_support": support,
            "native_diagnostics": diagnostics,
            "null": {
                "family": null_family,
                "reference_draws_planned": tr_n,
                "test_draws_planned": n_null - tr_n,
                "executed": len(bnull),
                "diagnostics": quality,
                "values": raw_null,
                "inferential_null_claim": bool(inference),
                "min_attainable_p": (
                    1 / (n_null - tr_n + 1) if n_null else None
                ),
            },
            "oriented_contrasts": contrasts,
            "algebraic_identities": identities,
            "shared_primitives": shared,
            "ablation": abl,
            "field_count": len(fields),
            "available_numeric": sum(
                s46_loupe_num(v) is not None for v in fields.values()
            ),
        },
        tests,
        forward_reverse,
    )


def s46_loupe_native_ways(
    x, info, width, resolution, core, seed, controls, alpha
):
    """Optional native routes. Preserve historical native results as descriptive.
    No multiplicity or physical-regime authority is transferred from native labels.
    """
    bo, ia, pe, stress, jobs = controls
    s = int(seed % (2**31 - 1))
    out = {
        "scope": "NATIVE_OUTPUT_RETAINED_EXPLORATORY_NOT_GLOBAL_INFERENCE",
        "way1": None,
        "way2": None,
        "way1_status": "SKIPPED_INPUT_NOT_QUALIFIED",
        "way2_status": "SKIPPED_INPUT_NOT_QUALIFIED",
        "planned_per_qualified_way2": {
            "bootstrap": bo,
            "iaaft": ia,
            "permutation": pe,
            "with_stress": stress,
            "jobs": jobs,
        },
        "executed": {
            "way1_calls": 0,
            "way2_calls": 0,
            "way1_batteries": 0,
            "way2_batteries": 0,
            "bootstrap_requested_executed": 0,
            "iaaft_requested_executed": 0,
            "permutation_requested_executed": 0,
            "stress_batteries": 0,
            "internal_C4_gaussian_noise": 0,
            "internal_noise_test_iaaft": 0,
            "internal_C4_permutation": 0,
            "internal_noise_test_permutation": 0,
            "stress_randomizations": 0,
        },
        "rank_resolution_planned_lower_bound": {
            "iaaft": 1 / (ia + 1),
            "permutation": 1 / (pe + 1),
        },
        "nominal_resolution_support": bool(
            1 / (ia + 1) <= alpha and 1 / (pe + 1) <= alpha
        ),
        "effective_rank_resolution_not_exported": True,
        "note": "Native IAAFT approximate, internal p and thresholds not integrated into global Holm. Bootstrap only if plateau present; unavailable fields not imputed. Low requested B is explicitly descriptive. No physical regime inferred.",
    }
    if info["status"] != "ok":
        return out
    execs = out["executed"]
    execs["way1_calls"] = 1
    try:
        f1 = s46_loupe_get(core, "voie1")(x, seed=s, resolution=resolution)
        out["way1"] = f1
        out["way1_status"] = f1.get("status", "NATIVE_RESULT")
        execs["way1_batteries"] = int(f1.get("status") == "ok")
    except (
        ValueError,
        FloatingPointError,
        OverflowError,
        np.linalg.LinAlgError,
    ) as err:
        out["way1_status"] = "NATIVE_REFUSAL"
        out["way1_error"] = str(err)[:240]
        execs["way1_batteries"] = None  # internal progress not observed
    if width < 40:
        out["way2_status"] = "SKIPPED_NATIVE_MIN_LENGTH_40"
        return out
    # Native C4 stress multiplies the series by 1000 and adds 500; reject if
    # the documented affine fixture overflows instead of modifying observations.
    with np.errstate(over="ignore", invalid="ignore"):
        stress_test_ok = bool(np.isfinite(x * 1000.0 + 500.0).all())
    if not stress_test_ok:
        out["way2_status"] = "SKIPPED_NATIVE_C4_AFFINE_OVERFLOW"
        return out
    execs["way2_calls"] = 1
    try:
        f2 = s46_loupe_get(core, "voie2_series")(
            x,
            seed=s,
            B_boot=bo,
            B_iaaft=ia,
            B_perm=pe,
            with_stress=stress,
            jobs=jobs,
            resolution=resolution,
        )
        out["way2"] = f2
        out["way2_status"] = f2.get("status", "NATIVE_RESULT")
        if f2.get("status") == "ok":
            execs["way2_batteries"] = 1
            execs["iaaft_requested_executed"] = ia
            execs["permutation_requested_executed"] = pe
            execs["bootstrap_requested_executed"] = (
                bo if f2.get("d2", {}).get("plateau") is not None else 0
            )
            execs["stress_batteries"] = 5 if stress else 0
            execs["internal_C4_gaussian_noise"] = 5
            execs["internal_noise_test_iaaft"] = 19
            execs["internal_C4_permutation"] = 1
            execs["internal_noise_test_permutation"] = 1
            execs["stress_randomizations"] = 4 if stress else 0
            out["way2_statistical_status"] = (
                "NATIVE_DESCRIPTIVE_LOW_REQUESTED_RESOLUTION"
                if not out["nominal_resolution_support"]
                else "NATIVE_DESCRIPTIVE_NULL_EFFECTIVE_COUNTS_AND_GLOBAL_CONTROL_NOT_ESTABLISHED"
            )
    except (
        ValueError,
        FloatingPointError,
        OverflowError,
        np.linalg.LinAlgError,
    ) as err:
        out["way2_status"] = "NATIVE_REFUSAL"
        out["way2_error"] = str(err)[:240]
        for k in (
            "way2_batteries",
            "bootstrap_requested_executed",
            "iaaft_requested_executed",
            "permutation_requested_executed",
            "stress_batteries",
            "internal_C4_gaussian_noise",
            "internal_noise_test_iaaft",
            "internal_C4_permutation",
            "internal_noise_test_permutation",
            "stress_randomizations",
        ):
            execs[k] = None  # internal progress not observed
    return out


def s46_loupe(
    data,
    *,
    split,
    widths,
    col_names=None,
    timestamps=None,
    timestamp_unit=None,
    resolutions=None,
    refs=(4.0,),
    n_values=None,
    weights=None,
    null_family="none",
    n_null=0,
    exchangeable=False,
    seed=0,
    alpha=0.05,
    max_batteries=256,
    max_order=4,
    relation_target=None,
    context=None,
    core=None,
    support_detail=True,
    relation_nulls=0,
    relation_exchangeable=False,
    relation_max_subsets=2048,
    relation_max_work=50_000_000,
    native_diagnostics=True,
    max_report_cells=250_000,
    native_ways=False,
    way_B_boot=80,
    way_B_iaaft=99,
    way_B_perm=49,
    way_with_stress=True,
    way_jobs=1,
    way_require_p_resolution=False,
    max_way_mc=4000,
):
    """Retrospective equal-width before / centered / after multi-scale analysis.

    Rows remain ordered; gaps never compacted. Native estimators consume sample
    index, not physical cadence. The only common normalization is fitted on
    each before-window (same parameters applied to centered and after).
    Monte Carlo reference/test draws are separate. Only explicit exchangeable
    permutation or circular-group invariance justify empirical-rank tests;
    IAAFT is exploratory and reports marginal/spectral fidelity separately.
    This is an analysis loupe, never a validated universal regime detector.
    """
    a = s46_loupe_matrix(data)
    n, p = a.shape
    names = s46_loupe_labels(p, col_names)
    split = s46_loupe_validate_int(split, 1, "split", n - 1)
    widths = tuple(s46_loupe_validate_int(w, 20, "width") for w in widths)
    if (
        not widths
        or len(widths) != len(set(widths))
        or any(w % 2 or split - w < 0 or split + w > n for w in widths)
    ):
        raise ValueError(
            "Largeurs distinctes, paires >=20, avec avant et après entièrement observables nécessaires"
        )
    B = s46_loupe_validate_int(n_null, 0, "n_null", 100_000)
    seed = s46_loupe_validate_int(seed, 0, "seed")
    max_batteries = s46_loupe_validate_int(max_batteries, 1, "max_batteries")
    max_report_cells = s46_loupe_validate_int(
        max_report_cells, 1, "max_report_cells"
    )
    if (
        null_family not in S46_LOUPE_NULL_FAMILIES
        or (null_family == "none" and B)
        or (null_family != "none" and not B)
    ):
        raise ValueError(
            "null_family='none' exige n_null=0; autres familles exigent n_null>0"
        )
    if not isinstance(exchangeable, (bool, np.bool_)):
        raise ValueError("exchangeable doit être booléen")
    if not 0 < float(alpha) < 1:
        raise ValueError("alpha doit être dans ]0,1[")
    # Each observed view and every requested surrogate is one native battery call.
    budget = 6 * len(widths) * p * (1 + B)
    way_summary = None
    way_controls = None
    if not isinstance(native_ways, (bool, np.bool_)):
        raise ValueError("native_ways doit être booléen")
    if native_ways:
        bo = s46_loupe_validate_int(way_B_boot, 1, "way_B_boot", 100_000)
        ia = s46_loupe_validate_int(way_B_iaaft, 1, "way_B_iaaft", 100_000)
        pe = s46_loupe_validate_int(way_B_perm, 1, "way_B_perm", 100_000)
        wj = s46_loupe_validate_int(way_jobs, 1, "way_jobs", 64)
        if not isinstance(way_with_stress, (bool, np.bool_)) or not isinstance(
            way_require_p_resolution, (bool, np.bool_)
        ):
            raise ValueError("Paramètres booléens des voies natives invalides")
        max_way_mc = s46_loupe_validate_int(max_way_mc, 1, "max_way_mc")
        if way_require_p_resolution and (
            1 / (ia + 1) > float(alpha)
            or 1 / (pe + 1) > float(alpha)
            or bo < 20
        ):
            raise ValueError(
                "Résolution demandée des voies natives insuffisante: bootstrap>=20 et p_min IAAFT/permutation <= alpha requis; aucune garantie d'inférence physique"
            )
        n1 = 6 * p * len(widths)
        n2 = 6 * p * sum(w >= 40 for w in widths)
        # F1 one native battery; F2 one native battery and five extra stress batteries.
        Bextra = n1 + n2 * (1 + 5 * int(way_with_stress))
        mc_upper = n2 * (bo + ia + pe + 5 + 19 + 2 + 4 * int(way_with_stress))
        if mc_upper > max_way_mc:
            raise ValueError(
                f"Budget des voies natives dépassé: {mc_upper} tirages planifiés > {max_way_mc}"
            )
        budget += Bextra
        way_controls = (bo, ia, pe, bool(way_with_stress), wj)
        way_summary = {
            "way1_calls_upper_bound": n1,
            "way2_calls_upper_bound": n2,
            "additional_native_batteries_upper_bound": Bextra,
            "mc_draws_upper_bound": mc_upper,
            "max_way_mc": max_way_mc,
            "native_ways_scope": "historical descriptive outputs only; p and verdicts not integrated into Holm",
            "parameters": {
                "B_boot": bo,
                "B_iaaft": ia,
                "B_perm": pe,
                "with_stress": bool(way_with_stress),
                "jobs": wj,
                "require_requested_resolution": bool(way_require_p_resolution),
            },
            "executed_known": {},
            "unknown_internal_counts": [],
        }
    # Count explicit directed contrast rows before any evaluation.
    nitems = 29 + len(S46_LOUPE_ANCHORS)
    report_cells = (
        6 * p * len(widths) * nitems * (nitems - 1)
        + 6 * p * (p - 1) * len(widths) * 29
        + 12 * p * len(widths) * nitems
    )
    if report_cells > max_report_cells:
        raise ValueError(
            f"Budget de rapport dépassé: {report_cells} contrastes orientés > {max_report_cells}"
        )
    if budget > max_batteries:
        raise ValueError(
            f"budget batterie dépassé: {budget} appels planifiés > {max_batteries}; augmenter explicitement max_batteries ou réduire les largeurs, flux ou nuls"
        )
    classes = {
        c: tuple(v)
        for c, v in s46_loupe_get(core, "V25_BATTERY_CLASSES").items()
    }
    if tuple(classes) != ("C1", "C2", "C3", "C4"):
        raise RuntimeError("Registre C1–C4 natif divergent")
    field_names = tuple(k for keys in classes.values() for k in keys)
    if len(field_names) != 29 or len(set(field_names)) != 29:
        raise RuntimeError("Registre natif: 29 champs uniques requis")
    typed = {
        k: s46_loupe_get(core, "typed_field_contract")(k) for k in field_names
    }
    refs = tuple(float(v) for v in refs)
    if not refs or not all(np.isfinite(refs)) or len(refs) > 64:
        raise ValueError(
            "refs doit être une séquence finie non vide, au plus 64"
        )
    refs = tuple(dict.fromkeys((4.0, *refs)))
    nv = tuple(float(v) for v in (() if n_values is None else n_values))
    if any(not np.isfinite(v) or v <= 1 for v in nv) or len(nv) > 64:
        raise ValueError(
            "n_values: valeurs déclarées >1 et finies, au plus 64"
        )
    nv = tuple(dict.fromkeys(nv))
    weights = {} if weights is None else dict(weights)
    if set(weights) - set(field_names):
        raise ValueError("Pondération de champ non déclaré")
    weights = {k: float(weights.get(k, 1.0)) for k in field_names}
    if any(not np.isfinite(w) or w < 0 for w in weights.values()) or not any(
        w > 0 for w in weights.values()
    ):
        raise ValueError(
            "Poids non négatifs finis et au moins un non nul requis"
        )
    # Rescale to bounded relative units, keep declared weights in report.
    wmax = max(weights.values())
    w_scaled = {k: w / wmax for k, w in weights.items()}
    if resolutions is None:
        res = {k: None for k in names}
    else:
        res = dict(resolutions)
        if set(res) - set(names):
            raise ValueError("Résolution de flux non déclaré")
        res = {k: None if res.get(k) is None else float(res[k]) for k in names}
        if any(
            v is not None and (not np.isfinite(v) or v < 0)
            for v in res.values()
        ):
            raise ValueError("Résolution finie non négative requise")
    t, t_exact, t_origin = s46_loupe_time_axis(timestamps, n, timestamp_unit)
    if t_exact is not None:
        # Check all reported window durations before any expensive calculation.
        for w in widths:
            for start, end in (
                (split - w, split),
                (split - w // 2, split + w // 2),
                (split, split + w),
            ):
                if (
                    s46_loupe_exact_float_int(
                        t_exact[end - 1] - t_exact[start]
                    )
                    is None
                ):
                    raise ValueError(
                        "Durée entière de fenêtre non représentable exactement dans l'unité déclarée"
                    )
    inference = bool(exchangeable and null_family in ("permutation", "cyclic"))
    relations = None
    if p >= 2:
        relations = s46_loupe_relations(
            a,
            col_names=names,
            target=relation_target,
            context=context,
            max_order=max_order,
            n_null=relation_nulls,
            exchangeable=relation_exchangeable,
            seed=seed,
            alpha=alpha,
            max_subsets=relation_max_subsets,
            max_work=relation_max_work,
        )
    elif relation_target is not None or context is not None or relation_nulls:
        raise ValueError("Relations exigent au moins deux flux")
    results = []
    test_refs = []
    reverses = []
    rngs = np.random.SeedSequence(seed).spawn(len(widths) * p * 3)
    ri = 0
    planned_views = 6 * p * len(widths)
    executed_views = 0
    executed_nulls = 0
    for w in widths:
        intervals = (
            ("before", split - w, split),
            ("around", split - w // 2, split + w // 2),
            ("after", split, split + w),
        )
        for j, name in enumerate(names):
            pre = a[split - w : split, j]
            preinfo = s46_loupe_get(core, "prepare_series_with_continuity")(
                pre, 20, res[name]
            )
            normfit = (
                s46_loupe_fit_norm(pre) if preinfo["status"] == "ok" else None
            )
            for role, start, end in intervals:
                x = a[start:end, j]
                local_seed = int(
                    rngs[ri].generate_state(1, dtype=np.uint64)[0]
                )
                ri += 1
                row = {
                    "width_requested": w,
                    "flux": name,
                    "segment": role,
                    "index_start_inclusive": start,
                    "index_end_exclusive": end,
                    "split_index": split,
                    "overlapping_design": True,
                    "n_rows": len(x),
                    "raw_window_sha256": s46_loupe_row_digest(x),
                    "duration": None,
                    "duration_unit": timestamp_unit,
                    "cadence": None,
                }
                if t is not None:
                    if t_exact is not None:
                        exact_gaps = [
                            v - u
                            for u, v in zip(
                                t_exact[start : end - 1],
                                t_exact[start + 1 : end],
                            )
                        ]
                        gap = np.asarray(exact_gaps, float)
                        dur = s46_loupe_exact_float_int(
                            t_exact[end - 1] - t_exact[start]
                        )
                        regular = all(v == exact_gaps[0] for v in exact_gaps)
                    else:
                        with np.errstate(over="ignore", invalid="ignore"):
                            gap = np.diff(t[start:end])
                            dur = s46_loupe_num(t[end - 1] - t[start])
                        regular = bool(
                            np.all(np.isfinite(gap))
                            and np.allclose(gap, gap[0], rtol=1e-9, atol=0)
                        )
                    row["duration"] = dur
                    row["cadence"] = {
                        "min": s46_loupe_num(np.min(gap)),
                        "max": s46_loupe_num(np.max(gap)),
                        "median": s46_loupe_num(np.median(gap)),
                        "regular": bool(regular),
                        "interpretation": "timestamp[end−1] − timestamp[start]; estimators use sample index, not duration",
                    }
                raw_info = s46_loupe_get(
                    core, "prepare_series_with_continuity"
                )(x, 20, res[name])
                for key in ("raw", "before_normalized"):
                    if key == "raw":
                        xview = x
                        qi = raw_info
                        r = res[name]
                        norm = {
                            "kind": "raw_native_internal_preprocessing_applies",
                            "fit": None,
                        }
                    else:
                        xview = s46_loupe_apply_norm(x, normfit)
                        r = None
                        # Never repair invalid raw measurements through normalization.
                        if xview is None or raw_info["status"] != "ok":
                            xview = (
                                np.full_like(x, np.nan)
                                if xview is None
                                else xview
                            )
                            qi = s46_loupe_get(
                                core, "prepare_series_with_continuity"
                            )(xview, 20, None)
                            qi["status"] = (
                                "NON_ESTIMABLE_NORMALIZATION_REFERENCE"
                                if normfit is None
                                else (
                                    raw_info["status"]
                                    if raw_info["status"] != "ok"
                                    else "NON_ESTIMABLE_NORMALIZATION_RANGE"
                                )
                            )
                        else:
                            if res[name] is not None:
                                with np.errstate(
                                    over="ignore",
                                    invalid="ignore",
                                    divide="ignore",
                                ):
                                    r = s46_loupe_num(
                                        res[name]
                                        / normfit["relative_span"]
                                        / normfit["scaled_sd_before"]
                                    )
                            qi = s46_loupe_get(
                                core, "prepare_series_with_continuity"
                            )(xview, 20, r)
                            if res[name] is not None and r is None:
                                qi["status"] = (
                                    "NON_ESTIMABLE_NORMALIZED_RESOLUTION"
                                )
                        norm = {
                            "kind": "before_fitted_common_standardization",
                            "fit": normfit,
                            "fit_preflight": preinfo["status"],
                            "declared_resolution_in_view_units": r,
                        }
                    v, tr, rev = s46_loupe_view(
                        xview,
                        qi,
                        field_names,
                        typed,
                        classes,
                        w,
                        norm,
                        r,
                        core,
                        null_family,
                        B,
                        inference,
                        local_seed,
                        refs,
                        nv,
                        w_scaled,
                        support_detail,
                        native_diagnostics,
                    )
                    if way_controls is not None:
                        nw = s46_loupe_native_ways(
                            xview,
                            qi,
                            w,
                            r,
                            core,
                            local_seed,
                            way_controls,
                            float(alpha),
                        )
                        v["native_ways"] = nw
                        for label, count in nw["executed"].items():
                            if count is None:
                                way_summary["unknown_internal_counts"].append(
                                    {
                                        "flux": name,
                                        "segment": role,
                                        "width": w,
                                        "view": key,
                                        "field": label,
                                    }
                                )
                            else:
                                way_summary["executed_known"][label] = (
                                    way_summary["executed_known"].get(label, 0)
                                    + count
                                )
                    row[key] = v
                    test_refs.extend(tr)
                    reverses.extend(rev)
                    executed_views += int(qi["status"] == "ok")
                    executed_nulls += v["null"]["executed"]
                # raw vs normalized numeric entries compared, never imputed.
                changes = []
                for k in field_names:
                    x0 = s46_loupe_num(row["raw"]["fields"][k]["value"])
                    x1 = s46_loupe_num(
                        row["before_normalized"]["fields"][k]["value"]
                    )
                    changes.append(
                        {
                            "field": k,
                            "raw": x0,
                            "normalized": x1,
                            "difference_normalized_minus_raw": (
                                s46_loupe_num(x1 - x0)
                                if x0 is not None and x1 is not None
                                else None
                            ),
                        }
                    )
                row["normalization_comparison"] = changes
                results.append(row)
    # If target permutation tests are requested, use one global correction for
    # all planned loupe tests and all requested relation tests.
    joint_refs = test_refs[:]
    if (
        relations is not None
        and relation_nulls
        and relation_target is not None
    ):
        joint_refs.extend(relations["relations"])
    multiplicity = s46_loupe_holm(joint_refs, float(alpha))
    if (
        relations is not None
        and relation_nulls
        and relation_target is not None
    ):
        relations["multiplicity_global_across_loupe_and_relations"] = (
            multiplicity
        )
        relations["multiplicity_separate_pre_global"] = relations.pop(
            "multiplicity"
        )
    for f, r in reverses:
        r["p_adjusted"] = f["p_adjusted"]
        r["rejected"] = f.get("rejected")
    # Preserve pairwise oriented flux changes for the same quantity and window.
    # These differences are descriptive because marginal null draws do not
    # establish a joint null law across simultaneously observed instruments.
    flux_contrasts = []
    for w in widths:
        for role in ("before", "around", "after"):
            rr = [
                r
                for r in results
                if r["width_requested"] == w and r["segment"] == role
            ]
            for i, j in s46_loupe_it.permutations(range(p), 2):
                for view in ("raw", "before_normalized"):
                    for k in field_names:
                        x = rr[i][view]["fields"][k]
                        y = rr[j][view]["fields"][k]
                        a0, a1 = s46_loupe_num(x["value"]), s46_loupe_num(
                            y["value"]
                        )
                        z0, z1 = x["calibration"]["z"], y["calibration"]["z"]
                        flux_contrasts.append(
                            {
                                "width": w,
                                "segment": role,
                                "view": view,
                                "source": names[i],
                                "target": names[j],
                                "field": k,
                                "difference_source_minus_target": (
                                    s46_loupe_num(a0 - a1)
                                    if a0 is not None and a1 is not None
                                    else None
                                ),
                                "standardized_difference_source_minus_target": (
                                    s46_loupe_num(z0 - z1)
                                    if z0 is not None and z1 is not None
                                    else None
                                ),
                                "status": "DESCRIPTIVE_NO_JOINT_NULL_LAW_OR_CAUSAL_DIRECTION",
                            }
                        )
    transition = []
    for w in widths:
        for name in names:
            rr = {
                r["segment"]: r
                for r in results
                if r["width_requested"] == w and r["flux"] == name
            }
            for r0, r1 in s46_loupe_it.permutations(
                ("before", "around", "after"), 2
            ):
                for view in ("raw", "before_normalized"):
                    for k in (*field_names, *S46_LOUPE_ANCHORS):

                        def fetch(row, field):
                            return (
                                row[view]["fields"][field]
                                if field in field_names
                                else row[view]["anchor_fields"][field]
                            )

                        f, g = fetch(rr[r0], k), fetch(rr[r1], k)
                        x, y = s46_loupe_num(f["value"]), s46_loupe_num(
                            g["value"]
                        )
                        u, v = f["calibration"]["z"], g["calibration"]["z"]
                        transition.append(
                            {
                                "width": w,
                                "flux": name,
                                "view": view,
                                "from": r0,
                                "to": r1,
                                "field": k,
                                "delta_to_minus_from": (
                                    s46_loupe_num(y - x)
                                    if x is not None and y is not None
                                    else None
                                ),
                                "calibrated_delta_to_minus_from": (
                                    s46_loupe_num(v - u)
                                    if u is not None and v is not None
                                    else None
                                ),
                                "status": "DESCRIPTIVE_OVERLAPPING_WINDOWS_NOT_INDEPENDENT",
                            }
                        )
    out = {
        "schema": "tlog-s46-loupe-1",
        "analysis": "retrospective_equal_width",
        "n_rows": n,
        "n_fluxes": p,
        "columns": names,
        "split_index": split,
        "widths": list(widths),
        "input": s46_loupe_row_digest(s46_loupe_matrix(data)),
        "registry": classes,
        "reference_values": list(refs),
        "n_sensitivity_declared": list(nv),
        "weights_declared": weights,
        "weights_relative_to_max": w_scaled,
        "weights_scope": "explicit descriptive weights only, not physical laws or learned calibration",
        "null": {
            "family": null_family,
            "null_draws_per_view": B,
            "exchangeability_declared": bool(exchangeable),
            "inference": inference,
            "qualification": (
                "Conditional on caller-declared permutation exchangeability; temporal data rarely qualify"
                if null_family == "permutation"
                else (
                    "Conditional on caller-declared exact cyclic group invariance; mere stationarity does not imply it"
                    if null_family == "cyclic"
                    else (
                        "IAAFT approximate spectral null strictly descriptive"
                        if null_family == "iaaft"
                        else "Not requested"
                    )
                )
            ),
            "unit": "reference draws then independent held null ranks; no p-value extrapolation",
        },
        "seed": seed,
        "budget": {
            "planned_battery_calls": budget,
            "max_batteries": max_batteries,
            "observed_views_planned": planned_views,
            "observed_views_executed": executed_views,
            "null_draws_planned": planned_views * B,
            "null_draws_executed": executed_nulls,
            "oriented_contrast_rows_planned": report_cells,
            "max_report_cells": max_report_cells,
            "native_diagnostics_requested": bool(native_diagnostics),
        },
        "multiplicity": multiplicity,
        "views": results,
        "flux_contrasts": flux_contrasts,
        "segment_contrasts": transition,
        "aligned_relations": relations,
        "interpretation": "Before/around/after windows overlap; no prospective claim. The same 29 typed native fields and anchors remain distinct. Raw and projected standardization can differ. Standardized contrasts are descriptive disagreements or tests under one specific stated null; algebraic identities and opposite orientations are not independent evidence. No universal physical regime, causality, clinical decision or new class asserted.",
    }
    if way_summary is not None:
        out["budget"]["native_ways"] = way_summary
    if t_origin is not None:
        out["time_origin_contract"] = t_origin
    return out


# === END TLOG 12 LOUPE_MULTISCALAIRE ===

# === BEGIN TLOG 13 NUL_PERIODIQUE_EXPLORATOIRE ===
"""S46 — qualified retrospective periodic scan, independent of campaign fixtures.
Post-gel API validation only; scientific algorithm and thresholds unchanged.
Approximate fitted nulls, not an exact exchangeability test, not a causal warning.
Only regularly sampled, finite scalar sequences with sufficient periodic support.
"""
import math
import numbers
import numpy as np
from scipy.optimize import minimize_scalar


def s46_per_input(series, control=None):
    try:
        raw = np.asarray(series)
        if np.iscomplexobj(raw):
            return None, None, "INVALID_SERIES"
        z = np.asarray(raw, dtype=float)
    except (ValueError, TypeError, OverflowError):
        return None, None, "INVALID_SERIES"
    if z.ndim != 1 or len(z) < 96:
        return None, None, "INSUFFICIENT_SCALAR_SUPPORT"
    if not np.isfinite(z).all():
        return None, None, "NONFINITE_OR_GAP"
    with np.errstate(over="ignore", invalid="ignore"):
        span = np.ptp(z)
    if not np.isfinite(span):
        return None, None, "UNREPRESENTABLE_SPAN"
    if control is not None:
        try:
            # Subtract exact origin before float conversion for integer timestamp support.
            t = np.asarray(control)
            if t.ndim != 1 or len(t) != len(z) or np.iscomplexobj(t):
                return None, None, "INVALID_CONTROL"
            if np.issubdtype(t.dtype, np.integer) or (
                t.dtype.kind == "O"
                and all(
                    isinstance(v, numbers.Integral)
                    and not isinstance(v, (bool, np.bool_))
                    for v in t
                )
            ):
                origin = int(t[0])
                t = np.array([int(a) - origin for a in t], dtype=float)
            else:
                t = np.asarray(t, dtype=float)
                with np.errstate(over="ignore", invalid="ignore"):
                    t = t - t[0]
            with np.errstate(over="ignore", invalid="ignore"):
                delta = np.diff(t)
            if (
                not np.isfinite(t).all()
                or not np.isfinite(delta).all()
                or np.min(delta) <= 0
            ):
                return None, None, "INVALID_CONTROL"
            step = float(np.median(delta))
            if np.max(np.abs(delta - step)) > 1e-6 * abs(step):
                return None, None, "IRREGULAR_CONTROL_NOT_SUPPORTED"
        except (ValueError, TypeError, OverflowError):
            return None, None, "INVALID_CONTROL"
    else:
        step = 1.0
    scale = np.max(abs(z))
    if scale == 0:
        return None, None, "CONSTANT"
    zz = z / scale
    sd = np.std(zz)
    if not np.isfinite(sd) or sd <= 64 * np.finfo(float).eps:
        return None, None, "UNRESOLVABLE"
    return (zz - np.mean(zz)) / sd, step, "OK"


def s46_per_design(n, freqs, degree):
    t = np.arange(n, dtype=float)
    u = 2.0 * t / (n - 1) - 1.0
    cols = [np.ones(n), u]
    for f in freqs:
        c, s = np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)
        for k in range(degree + 1):
            cols.extend((c * u**k, s * u**k))
    return np.column_stack(cols)


def s46_per_basis(A):
    # All fitted models are checked for rank support before use.
    uu, ss, _ = np.linalg.svd(A, full_matrices=False)
    if len(ss) == 0 or ss[0] == 0:
        return uu[:, :0], 0
    r = int(np.sum(ss > 1e-10 * ss[0]))
    return uu[:, :r], r


def s46_per_frequency(z, exclude=()):
    n = len(z)
    t = np.arange(n, dtype=float)
    # Only meaningful frequencies with >=4 cycles and >=3 samples per cycle.
    low, high = 4 / n, 1 / 3
    fft_n = 4 * n
    freq = np.fft.rfftfreq(fft_n)
    # taper is search-only, not used to reconstruct the data or residual.
    spec = abs(np.fft.rfft((z - z.mean()) * np.hanning(n), n=fft_n)) ** 2
    ok = (freq >= low) & (freq <= high)
    for f in exclude:
        ok &= abs(freq - f) >= 2 / n
    if not np.any(ok):
        return None
    i = np.flatnonzero(ok)[np.argmax(spec[ok])]
    c = float(freq[i])
    lo, hi = max(low, c - 1 / n), min(high, c + 1 / n)
    if hi <= lo:
        return None

    def rss(f):
        if any(abs(f - prev) < 1.5 / n for prev in exclude):
            return float(np.dot(z, z)) * 10
        a = np.column_stack(
            [np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
        )
        coeff = np.linalg.lstsq(a, z, rcond=None)[0]
        r = z - a @ coeff
        return float(r @ r)

    res = minimize_scalar(
        rss,
        bounds=(lo, hi),
        method="bounded",
        options={"xatol": 1e-6 / n, "maxiter": 32},
    )
    return float(res.x) if res.success else c


def s46_per_fit(z, degree=2, max_components=2):
    n = len(z)
    f = s46_per_frequency(z)
    if f is None:
        return None
    models = []
    freqs = [f]
    for k in range(max_components):
        a = s46_per_design(n, freqs, degree)
        q, r = s46_per_basis(a)
        if r < a.shape[1]:
            break
        fit = q @ (q.T @ z)
        resid = z - fit
        rss = float(resid @ resid)
        total = float(z @ z)
        bic = (
            n * math.log(max(rss / total, np.finfo(float).tiny))
            + a.shape[1] * math.log(n)
            + len(freqs) * math.log(n)
        )
        models.append((bic, tuple(freqs), a, q, fit, resid, rss))
        f2 = s46_per_frequency(resid, exclude=freqs)
        if f2 is None:
            break
        freqs = freqs + [f2]
    if not models:
        return None
    bic, freqs, a, q, fit, resid, rss = min(models, key=lambda x: x[0])
    denom = float(z @ z)
    return {
        "freqs": freqs,
        "A": a,
        "Q": q,
        "fit": fit,
        "resid": resid,
        "r2": 1 - rss / denom,
        "rss": rss,
        "bic": bic,
        "degree": degree,
    }


def s46_per_score(z, degree=2, max_components=2):
    f = s46_per_fit(z, degree, max_components)
    if f is None:
        return None
    n = len(z)
    # Same support and candidates in observed and every null. No physical ordering claims.
    cuts = range(n // 3, 2 * n // 3 + 1, max(1, n // 24))
    scores = []
    # Step basis models changes in level, trend, phase/amplitude and smooth slope.
    test_A = s46_per_design(n, f["freqs"], min(1, degree))
    r = f["resid"]
    rss = f["rss"]
    if rss <= 64 * np.finfo(float).eps * float(z @ z):
        return {
            "score": 0.0,
            "cut": None,
            "model": f,
            "status": "NONESTIMABLE_RESIDUAL",
        }
    q = f["Q"]
    for cut in cuts:
        b = test_A * (np.arange(n) >= cut)[:, None]
        b = b - q @ (q.T @ b)
        qb, rk = s46_per_basis(b)
        if rk != b.shape[1]:
            continue
        e = qb.T @ r
        scores.append((min(1.0, max(0.0, float(e @ e) / rss)), cut))
    if not scores:
        return {
            "score": None,
            "cut": None,
            "model": f,
            "status": "RANK_DEFICIENT_SCAN",
        }
    score, cut = max(scores, key=lambda x: (x[0], -x[1]))
    return {"score": score, "cut": cut, "model": f, "status": "OK"}


def s46_per_residual_draw(fit, rng, method):
    # Both models retain the fitted phase on the exact observed grid, not an FFT
    # period extension or a rotation of the observed finite record.
    e = fit["resid"] - np.mean(fit["resid"])
    n = len(e)
    if method == "block":
        # Non-circular moving blocks, every drawn block is contiguous in time.
        block = max(4, min(12, int(round(n ** (1 / 3)))))
        starts = rng.integers(0, n - block + 1, size=int(np.ceil(n / block)))
        r = np.concatenate([e[i : i + block] for i in starts])[:n]
    elif method == "ar1":
        den = float(e[:-1] @ e[:-1])
        if den <= 0:
            return None
        rho = float(e[1:] @ e[:-1] / den)
        if not np.isfinite(rho) or abs(rho) >= 0.95:
            return None
        innovations = e[1:] - rho * e[:-1]
        innovations -= np.mean(innovations)
        # actual burn-in 128, no artificial wrap.
        r = np.empty(n + 128, dtype=float)
        r[0] = rng.choice(e)
        draws = rng.choice(innovations, size=len(r) - 1)
        for i, v in enumerate(draws, 1):
            r[i] = rho * r[i - 1] + v
        r = r[-n:]
    else:
        raise ValueError("unknown residual null method")
    return fit["fit"] + r


def s46_periodic_scan(
    series,
    control=None,
    *,
    B=99,
    alpha=0.05,
    seed=0,
    degree=2,
    max_components=2,
):
    """Qualified model-relative retrospective change test, no universal physical inference.
    Two nuisance residual surrogate models, max(p); finite Monte Carlo ranks.
    Fit/search is repeated on each surrogate. Because the fitted mean and residual
    distribution are estimated from the observed series, these p-values are
    approximate. Never use as an exact test or as an automatically confirmed event.
    degree=0/max_components=1 is a simple constant-envelope oscillator comparator.
    """

    # Post-gel API guard: accepts only discrete integer configurations.
    def _int_config(value):
        return isinstance(value, numbers.Integral) and not isinstance(
            value, (bool, np.bool_)
        )

    if (
        not _int_config(B)
        or B < 1
        or not _int_config(degree)
        or degree not in (0, 1, 2)
        or not _int_config(max_components)
        or max_components not in (1, 2)
        or not _int_config(seed)
        or seed < 0
        or not isinstance(alpha, numbers.Real)
        or isinstance(alpha, (bool, np.bool_))
        or not math.isfinite(float(alpha))
        or not 0 < alpha < 1
    ):
        raise ValueError("invalid oscillator configuration")
    B, degree, max_components, seed = (
        int(B),
        int(degree),
        int(max_components),
        int(seed),
    )
    alpha = float(alpha)
    z, step, st = s46_per_input(series, control)
    out = {
        "status": st,
        "n_null_requested": int(B),
        "alpha": float(alpha),
        "p_min": 1 / (B + 1),
        "p_robust": None,
        "alert": False,
        "time_semantics": "RETROSPECTIVE_REGULAR_SUPPORT",
        "inference": "APPROXIMATE_MODEL_RELATIVE_NOT_CAUSAL",
        "qualification": "NOT_QUALIFIED",
        "models": {},
    }
    if st != "OK":
        return out
    if 1 / (B + 1) > alpha:
        out["status"] = "INSUFFICIENT_P_RESOLUTION"
        return out
    obs = s46_per_score(z, degree, max_components)
    if obs is None:
        out["status"] = "UNQUALIFIED_OSCILLATOR_FIT"
        return out
    f = obs["model"]
    out.update(
        {
            "n": len(z),
            "control_step": step,
            "duration": (len(z) - 1) * step,
            "freq_cycles_per_sample": list(f["freqs"]),
            "freq_cycles_per_control_unit": [v / step for v in f["freqs"]],
            "r2": f["r2"],
            "score": obs["score"],
            "cut_index": obs["cut"],
            "degree": degree,
            "n_components": len(f["freqs"]),
        }
    )
    if obs["status"] != "OK":
        out["status"] = obs["status"]
        return out
    if f["r2"] < 0.35:
        out["status"] = "UNQUALIFIED_OSCILLATOR_SUPPORT"
        return out
    rng = np.random.default_rng(seed)
    for name in ("block", "ar1"):
        values = []
        rejects = 0
        for _ in range(B):
            v = s46_per_residual_draw(f, rng, name)
            if v is None:
                rejects += 1
                continue
            zz, _, ss = s46_per_input(v)
            s = (
                s46_per_score(zz, degree, max_components)
                if ss == "OK"
                else None
            )
            if s is None or s["status"] != "OK":
                rejects += 1
                continue
            values.append(float(s["score"]))
        # No silently dropping undefined surrogate statistics.
        p = (
            (1 + sum(v >= max(0.0, obs["score"] - 1e-12) for v in values))
            / (B + 1)
            if rejects == 0
            else None
        )
        out["models"][name] = {
            "p": p,
            "n_valid": len(values),
            "n_invalid": rejects,
            "scores": values,
        }
    if any(v["p"] is None for v in out["models"].values()):
        out["status"] = "UNQUALIFIED_RESIDUAL_NULL"
        return out
    p = max(v["p"] for v in out["models"].values())
    out.update(
        {
            "status": (
                "CONDITIONAL_REJECTION"
                if p <= alpha
                else "CONDITIONAL_NONREJECTION"
            ),
            "qualification": "QUALIFIED_APPROXIMATE_FIT",
            "p_robust": p,
            "alert": bool(p <= alpha),
        }
    )
    return out


# === END TLOG 13 NUL_PERIODIQUE_EXPLORATOIRE ===

# === BEGIN TLOG 14 INTERFACE_EXTENSIONS_V30 ===
"""V3.0 unification: strict CSV/NPY ingestion and new exploratory CLI routes."""
import csv as _s46_csv
import decimal as _s46_decimal
import os as _s46_os
import tempfile as _s46_tempfile


def s46_input_table(
    path,
    *,
    timestamp_column=None,
    group_column=None,
    context_column=None,
    columns=None,
):
    """Read a rectangular numeric table, preserving blank/missing rows.

    CSV uses explicit unique headers; metadata columns are never silently input
    features. NPY supports numeric, non-object arrays only. Timestamp conversion
    subtracts the precise decimal origin before float64 conversion, not after.
    """
    p = pathlib.Path(path)
    if p.suffix.lower() == ".npy":
        if any(
            v is not None
            for v in (timestamp_column, group_column, context_column)
        ):
            raise ValueError("CSV required for named metadata columns")
        data = np.load(p, allow_pickle=False)
        if data.dtype.kind not in "biuf":
            raise ValueError("Numeric dtype required")
        if data.ndim == 1:
            data = data[:, None]
        if data.ndim != 2 or data.shape[0] == 0 or data.shape[1] == 0:
            raise ValueError("A nonempty vector or 2D table is required")
        data = data.astype(np.float64)
        names = ["x%d" % (j + 1) for j in range(data.shape[1])]
        if columns is not None:
            if len(set(columns)) != len(columns) or any(
                c not in names for c in columns
            ):
                raise ValueError("Invalid selected columns")
            data = data[:, [names.index(c) for c in columns]]
            names = list(columns)
        return (
            data,
            names,
            None,
            None,
            None,
            {
                "source_format": "npy",
                "rows": int(len(data)),
                "missing_cells": int(np.count_nonzero(~np.isfinite(data))),
                "timestamp_origin": None,
            },
        )
    if p.suffix.lower() != ".csv":
        raise ValueError("CSV or NPY required")
    with p.open("r", encoding="utf-8-sig", newline="") as f:
        reader = _s46_csv.reader(f, strict=True)
        try:
            labels = [x.strip() for x in next(reader)]
        except StopIteration:
            raise ValueError("Empty CSV")
        if (
            not labels
            or any(not x for x in labels)
            or len(labels) != len(set(labels))
        ):
            raise ValueError("Unique nonempty CSV header required")
        raw = []
        for nr, row in enumerate(reader, 2):
            if not row:
                row = [""] * len(labels)
            if len(row) != len(labels):
                raise ValueError(
                    f"Row {nr}: expected {len(labels)} cells; got {len(row)}"
                )
            raw.append(row)
    if not raw:
        raise ValueError("Empty data table")
    meta = [
        c
        for c in (timestamp_column, group_column, context_column)
        if c is not None
    ]
    if len(meta) != len(set(meta)) or any(c not in labels for c in meta):
        raise ValueError("Distinct existing metadata columns required")
    names = (
        list(columns)
        if columns is not None
        else [c for c in labels if c not in meta]
    )
    if (
        not names
        or len(names) != len(set(names))
        or any(c not in labels or c in meta for c in names)
    ):
        raise ValueError("Invalid or duplicate selected data columns")
    features = np.empty((len(raw), len(names)), dtype=np.float64)
    missing_tokens = {"", "nan", "na", "n/a", "null", "none"}
    for j, c in enumerate(names):
        pos = labels.index(c)
        for i, row in enumerate(raw):
            value = row[pos].strip()
            if value.lower() in missing_tokens:
                features[i, j] = np.nan
                continue
            try:
                features[i, j] = float(value)
            except ValueError:
                raise ValueError(
                    f"Row {i+2}, column {c}: numeric or missing required"
                ) from None

    def metadata(col):
        if col is None:
            return None
        seq = [row[labels.index(col)].strip() for row in raw]
        if any(v.lower() in missing_tokens for v in seq):
            raise ValueError(f"Metadata column {col} has missing labels")
        return np.asarray(seq, dtype=str)

    groups, context = metadata(group_column), metadata(context_column)
    ts = None
    origin = None
    if timestamp_column is not None:
        tokens = metadata(timestamp_column)
        with _s46_decimal.localcontext() as ctx:
            ctx.prec = 80  # enough for high precision epoch timestamps; precision checked below
            try:
                vals = [_s46_decimal.Decimal(t) for t in tokens]
                if any(
                    not v.is_finite() or len(v.as_tuple().digits) > 60
                    for v in vals
                ):
                    raise ValueError(
                        "Invalid/nonfinite or excessively precise timestamp"
                    )
                # Fail instead of implicitly losing adjacent observations due to overflow/rounding.
                origin = str(vals[0])
                dif = [v - vals[0] for v in vals]
                ts = np.array([float(v) for v in dif], dtype=np.float64)
                if (
                    not np.all(np.isfinite(ts))
                    or any(b <= a for a, b in zip(vals[:-1], vals[1:]))
                    or np.any(np.diff(ts) <= 0)
                ):
                    raise ValueError(
                        "Timestamps must be finite and strictly increasing after conversion"
                    )
            except (_s46_decimal.InvalidOperation, OverflowError) as e:
                raise ValueError("Invalid numeric timestamps") from e
    return (
        features,
        names,
        ts,
        groups,
        context,
        {
            "source_format": "csv",
            "rows": len(raw),
            "missing_cells": int(np.count_nonzero(~np.isfinite(features))),
            "timestamp_origin": origin,
            "metadata_columns": meta,
        },
    )


def s46_write_json(result, output, input_path=None):
    """Strict JSON with atomic file replacement, never overwrite input."""
    txt = (
        json.dumps(
            clean_json(result),
            ensure_ascii=False,
            indent=2,
            allow_nan=False,
            sort_keys=True,
        )
        + "\n"
    )
    if output is None:
        print(txt, end="")
        return
    path = pathlib.Path(output)
    s46_protect_paths(None, [input_path], [path])
    if (
        input_path is not None
        and path.resolve() == pathlib.Path(input_path).resolve()
    ):
        raise ValueError("Output must be distinct from input")
    # Catch a pre-existing hard link to the input as well.
    if (
        input_path is not None
        and path.exists()
        and _s46_os.path.samefile(path, input_path)
    ):
        raise ValueError("Output must not alias the input")
    tpath = None
    try:
        with _s46_tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=".tlog-",
            delete=False,
        ) as f:
            tpath = f.name
            f.write(txt)
            f.flush()
            _s46_os.fsync(f.fileno())
        _s46_os.replace(tpath, path)
        tpath = None
    finally:
        if tpath is not None:
            try:
                _s46_os.unlink(tpath)
            except FileNotFoundError:
                pass


def s46_int_list(text):
    ans = [int(x.strip()) for x in text.split(",") if x.strip()]
    if not ans:
        raise argparse.ArgumentTypeError("nonempty integer list required")
    return ans


def s46_float_list(text):
    ans = [float(x.strip()) for x in text.split(",") if x.strip()]
    if not ans or not all(math.isfinite(x) for x in ans):
        raise argparse.ArgumentTypeError("finite float list required")
    return ans


def s46_name_list(text):
    ans = [x.strip() for x in text.split(",") if x.strip()]
    if not ans or len(set(ans)) != len(ans):
        raise argparse.ArgumentTypeError("distinct nonempty names required")
    return ans


def s46_feature_cli(argv, mode):
    ap = argparse.ArgumentParser(
        description=f"TLog V{VERSION} — "
        + (
            "multi-axes descriptifs"
            if mode == "multiaxis"
            else "loupe multiscalaire"
        )
    )
    ap.add_argument(
        "--input", required=True, help="CSV avec en-tête ou NPY numérique"
    )
    ap.add_argument(
        "--columns",
        type=s46_name_list,
        help="Colonnes numériques sélectionnées, séparées par virgules",
    )
    ap.add_argument("--output", help="JSON atomique ou sortie standard")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument(
        "--context-column",
        help="Colonne catégorielle de contexte, jamais une variable cible par défaut",
    )
    ap.add_argument("--group-column", help="Unité indépendante (CSV)")
    ap.add_argument("--n-null", "--nulls", type=int, default=None)
    if mode == "multiaxis":
        ap.add_argument(
            "--exchangeability",
            choices=("undeclared", "iid", "within_context"),
            default="undeclared",
            help="Laisser non déclaré en cas de série temporelle ou grille physique",
        )
        ap.add_argument("--no-derived", action="store_true")
        ap.add_argument("--n-folds", type=int, default=5)
        ap.add_argument("--n-windows", type=int, default=8)
        ap.add_argument("--n-bins", type=int, default=8)
        ap.add_argument("--max-edges", type=int, default=4096)
        ap.add_argument("--max-work", type=int, default=100000000)
    else:
        ap.add_argument(
            "--split",
            type=int,
            required=True,
            help="Indice 0-based de la première observation après le seuil",
        )
        ap.add_argument("--widths", type=s46_int_list, required=True)
        ap.add_argument("--timestamp-column")
        ap.add_argument(
            "--timestamp-unit",
            help="Unité explicite, p.ex. s, ms, ns (pas d'unité inférée)",
        )
        ap.add_argument(
            "--null-family",
            choices=("none", "permutation", "cyclic", "iaaft"),
            default="none",
        )
        ap.add_argument(
            "--exchangeable",
            action="store_true",
            help="Déclarer l'échangeabilité justifiée; ne pas activer par défaut",
        )
        ap.add_argument("--refs", type=s46_float_list, default=(4.0,))
        ap.add_argument("--n-values", type=s46_float_list)
        ap.add_argument(
            "--weights",
            help="JSON de pondérations explicites; aucun poids appris implicitement",
        )
        ap.add_argument(
            "--resolutions",
            help="JSON de résolutions instrumentales par colonne",
        )
        ap.add_argument("--max-batteries", type=int, default=256)
        ap.add_argument("--max-order", type=int, default=4)
        ap.add_argument(
            "--relation-target",
            help="Nom d'une colonne-cible pour le volet relationnel",
        )
        ap.add_argument(
            "--relation-null",
            type=int,
            default=0,
            help="Nuls séparés pour les relations alignées",
        )
        ap.add_argument(
            "--relation-exchangeable",
            action="store_true",
            help="Déclaration distincte pour la permutation de la cible",
        )
        ap.add_argument("--max-report-cells", type=int, default=250000)
        ap.add_argument(
            "--native-ways",
            action="store_true",
            help="Exécuter les voies F1/F2 historiques pour chaque vue valide",
        )
        ap.add_argument("--way-bootstrap", type=int, default=80)
        ap.add_argument("--way-iaaft", type=int, default=99)
        ap.add_argument("--way-perm", type=int, default=49)
        ap.add_argument("--way-no-stress", action="store_true")
        ap.add_argument("--way-jobs", type=int, default=1)
        ap.add_argument("--way-require-p-resolution", action="store_true")
        ap.add_argument("--max-way-mc", type=int, default=4000)
    args = ap.parse_args(argv)
    try:
        s46_protect_paths(ap, [args.input], [args.output])
        if (
            args.output
            and pathlib.Path(args.input).resolve()
            == pathlib.Path(args.output).resolve()
        ):
            raise ValueError("Output must be distinct from input")
        if not (math.isfinite(args.alpha) and 0 < args.alpha < 1):
            raise ValueError("alpha must be between 0 and 1")
        if args.n_null is not None and args.n_null < 0:
            raise ValueError("n-null cannot be negative")
        if mode == "loupe" and args.group_column is not None:
            raise ValueError(
                "Group-aware loupe inference is not provided by this route; use separate qualified groups"
            )
        data, names, ts, groups, context, audit = s46_input_table(
            args.input,
            timestamp_column=getattr(args, "timestamp_column", None),
            group_column=args.group_column,
            context_column=args.context_column,
            columns=args.columns,
        )
        if mode == "multiaxis":
            r = s46_multiaxis(
                data,
                names,
                seed=args.seed,
                n_null=199 if args.n_null is None else args.n_null,
                alpha=args.alpha,
                exchangeability=args.exchangeability,
                groups=groups,
                environment=context,
                environment_name=args.context_column,
                include_directions=not args.no_derived,
                n_bins=args.n_bins,
                n_folds=args.n_folds,
                n_windows=args.n_windows,
                max_edges=args.max_edges,
                max_work=args.max_work,
                anchor_fn=s46_ma_native_anchors,
            )
        else:
            if (ts is None) != (args.timestamp_unit is None):
                raise ValueError(
                    "timestamp-column and timestamp-unit must be declared together"
                )
            weights = (
                json.loads(args.weights) if args.weights is not None else None
            )
            resolutions = (
                json.loads(args.resolutions)
                if args.resolutions is not None
                else None
            )
            r = s46_loupe(
                data,
                split=args.split,
                widths=args.widths,
                col_names=names,
                timestamps=ts,
                timestamp_unit=args.timestamp_unit,
                resolutions=resolutions,
                refs=args.refs,
                n_values=args.n_values,
                weights=weights,
                null_family=args.null_family,
                n_null=0 if args.n_null is None else args.n_null,
                exchangeable=args.exchangeable,
                seed=args.seed,
                alpha=args.alpha,
                max_batteries=args.max_batteries,
                max_order=args.max_order,
                relation_target=args.relation_target,
                context=context,
                relation_nulls=args.relation_null,
                relation_exchangeable=args.relation_exchangeable,
                max_report_cells=args.max_report_cells,
                native_ways=args.native_ways,
                way_B_boot=args.way_bootstrap,
                way_B_iaaft=args.way_iaaft,
                way_B_perm=args.way_perm,
                way_with_stress=not args.way_no_stress,
                way_jobs=args.way_jobs,
                way_require_p_resolution=args.way_require_p_resolution,
                max_way_mc=args.max_way_mc,
            )
        r = {"v3_route": mode, "ingestion": audit, "result": r}
        s46_write_json(r, args.output, args.input)
        return 0
    except (
        ValueError,
        TypeError,
        OverflowError,
        RuntimeError,
        OSError,
        _s46_csv.Error,
    ) as e:
        ap.error(str(e))


"""Explicitly exploratory fitted periodic null (not the default null)."""


def s46_periodic_cli(argv):
    ap = argparse.ArgumentParser(
        description="S46: ajustement périodique exploratoire rétrospectif; calibration approximative"
    )
    ap.add_argument("--input", required=True)
    ap.add_argument("--column", required=True)
    ap.add_argument("--timestamp-column")
    ap.add_argument("--timestamp-unit")
    ap.add_argument("--output")
    ap.add_argument("--nulls", type=int, default=99)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--degree", type=int, default=2)
    ap.add_argument("--max-components", type=int, default=2)
    args = ap.parse_args(argv)
    try:
        s46_protect_paths(ap, [args.input], [args.output])
        if (args.timestamp_column is None) != (args.timestamp_unit is None):
            raise ValueError("timestamp-column and timestamp-unit together")
        data, _, ts, _, _, audit = s46_input_table(
            args.input,
            columns=[args.column],
            timestamp_column=args.timestamp_column,
        )
        result = s46_periodic_scan(
            data[:, 0],
            control=ts,
            B=args.nulls,
            alpha=args.alpha,
            seed=args.seed,
            degree=args.degree,
            max_components=args.max_components,
        )
        s46_write_json(
            {
                "v3_route": "periodic-exploratory",
                "ingestion": audit,
                "model_status": "EXPLORATORY_NOT_ADOPTED",
                "result": result,
            },
            args.output,
            args.input,
        )
        return 0
    except (ValueError, TypeError, OverflowError, RuntimeError, OSError) as e:
        ap.error(str(e))


"""Small cross-route software fixtures, not scientific validation."""


def s46_extension_selftest():
    results = {}

    def check(name, test):
        try:
            results[name] = bool(test())
        except Exception:
            results[name] = False

    def csv_test():
        with _s46_tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "test.csv"
            p.write_text(
                "t,a,b\n1700000000000000000,2,4\n1700000000000000001,,5\n",
                encoding="utf8",
            )
            x, n, t, _, _, meta = s46_input_table(p, timestamp_column="t")
            return (
                n == ["a", "b"]
                and x.shape == (2, 2)
                and np.isnan(x[1, 0])
                and np.array_equal(t, [0.0, 1.0])
                and meta["missing_cells"] == 1
            )

    def blank_test():
        with _s46_tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "test.csv"
            p.write_text("x,y\n1,2\n\n3,4\n")
            x, n, _, _, _, meta = s46_input_table(p)
            return (
                x.shape == (3, 2)
                and np.isnan(x[1]).all()
                and meta["missing_cells"] == 2
            )

    def strict_test():
        with _s46_tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "dups.csv"
            p.write_text("x,x\n1,2\n")
            try:
                s46_input_table(p)
            except ValueError:
                return True
            return False

    def output_test():
        with _s46_tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "in.csv"
            p.write_text("x\n1\n")
            before = p.read_bytes()
            try:
                s46_write_json({"x": 1}, p, p)
            except ValueError:
                return p.read_bytes() == before
            return False

    check("epoch_nanosecond_and_missing_preserved", csv_test)
    check("blank_row_not_compacted", blank_test)
    check("duplicate_names_refused", strict_test)
    check("input_not_overwritten", output_test)
    check("shared_registry_29", lambda: len(V25_BATTERY_NAMES) == 29)
    check(
        "new_routes_linked",
        lambda: "--multiaxis" in V30_ROUTES and "--loupe" in V30_ROUTES,
    )
    return {
        "tests": results,
        "passed": sum(results.values()),
        "total": len(results),
        "all_passed": all(results.values()),
    }




def s47_lb_model_guard_selftest():
    """Small independent engineering contracts, not scientific validation."""
    rng = np.random.default_rng(470077)
    q = np.eye(32) + rng.normal(0, 1e-9, (32, 32))
    p = rng.uniform(-1, 1, (160, 3))
    n = levina_bickel_cloud_detail(q)
    f = s47_f3_levina_bickel_detail(q, theiler=0)
    ordinary = levina_bickel_cloud_detail(p)
    ordinary_f = s47_f3_levina_bickel_detail(p, theiler=0)
    checks = {
        "native_near_equidistant_refusal": n.get("status")
        == "NON_ESTIMABLE_NEAR_EQUIDISTANT_AMBIENT_CONFLICT"
        and n.get("value") is None
        and n.get("raw_dimension_before_model_guard", 0) > 128,
        "f3_near_equidistant_refusal": f.get("status")
        == "NON_ESTIMABLE_NEAR_EQUIDISTANT_AMBIENT_CONFLICT"
        and f.get("value") is None
        and np.isnan(f3_levina_bickel_mle(q, theiler=0)),
        "ordinary_native_value_retained": ordinary.get("status")
        == "AVAILABLE_POINT"
        and ordinary.get("value")
        == ordinary.get("raw_dimension_before_model_guard"),
        "ordinary_f3_value_retained": ordinary_f.get("status")
        == "AVAILABLE_DESCRIPTIVE"
        and ordinary_f.get("value")
        == ordinary_f.get("raw_dimension_before_model_guard"),
        "invalid_clouds_remain_unavailable": levina_bickel_cloud_detail(
            np.ones((24, 3))
        ).get("value")
        is None
        and np.isnan(f3_levina_bickel_mle(np.ones((24, 3)), theiler=0)),
    }
    return {
        "tests": checks,
        "passed": sum(checks.values()),
        "total": len(checks),
        "all_passed": all(checks.values()),
    }




def s51_d1_grid_metadata_selftest():
    """Pure software support qualification, not physical interpretation."""
    rng = np.random.default_rng(510919)
    x = np.tile([-1.0, 1.0, 1.0, -1.0], 40)
    z = _zscore(x)
    m, t = _choose_embed_params(z, m_target=4)
    a = information_d1_grid_support(z, m, t)
    y = rng.normal(size=160)
    yz = _zscore(y)
    ym, yt = _choose_embed_params(yz, m_target=4)
    b = information_d1_grid_support(yz, ym, yt)
    short = information_d1_grid_support(
        np.array([1.0, -1.0, 1.0, -1.0, 1.0, -1.0]), 2, 1
    )
    battery = estimator_battery(x)
    meta = observation_support_metadata(x, battery=battery)
    d = meta["fields"]["InformationD1"]
    c = {
        "flat_exact": a["flat_entropy_exact"] is True
        and a["flat_grid_slope_exact"] == 0.0,
        "varying_grid": b["flat_entropy_exact"] is False,
        "short_non_estimable": short["grid_status"] == "NON_ESTIMABLE_SUPPORT",
        "value_preserved": d["value"] == battery["InformationD1"],
        "no_physical_verdict": a["physical_dimension_validated"] is False
        and b["physical_dimension_validated"] is False,
        "retained_scales": a["retained_eps_count"]
        == sum(q["retained"] for q in a["scales"]),
    }
    return {
        "tests": c,
        "passed": sum(c.values()),
        "total": len(c),
        "all_passed": all(c.values()),
    }


# === END TLOG 14 INTERFACE_EXTENSIONS_V30 ===

# === BEGIN TLOG 15 S55_QUALIFICATION_EXPLORATOIRE ===
# New, opt-in analysis layer. No physical verdict or causal inference.
# Inspiration: V4.4.2 separation of reference and measured descriptors, guided
# axes and explicit weights. No imports or execution of that source.
S55_SOURCE_PARENT_SHA256 = (
    "d147db35c3ae44609d1c4682f2b4e6dade9c9ac4eb30ce4386dd6f1b9473369f"
)
S55_INCOMING_AUDITED_SHA256 = (
    "357faf54220aa23e2df7cd39c7d0b8450417b5480a92149329f1bc4ac7e8b98e"
)
S55_GEOMETRY_FIELDS = ("TwoNN", "LevinaBickel", "PCA95")


def s55_full_file_seal(here):
    """Canonical byte hash: only this one 64-digit self-reference is neutralized.

    Detects changes outside section markers too. Integrity, not authenticity:
    a source editor can recalculate seals, so compare the complete raw source
    SHA against an independently published manifest before trusting/executing.
    """
    import re

    matches = list(
        re.finditer(
            rb"(?m)^_TLOG_SOURCE_SEAL_SHA256 = '([0-9a-f]{64})'\n", here
        )
    )
    if len(matches) != 1:
        return {"verified": False, "reason": "MISSING_OR_REPEATED_SOURCE_SEAL"}
    start, end = matches[0].span(1)
    expect = here[start:end].decode("ascii")
    got = hashlib.sha256(here[:start] + b"0" * 64 + here[end:]).hexdigest()
    return {
        "verified": got == expect == _TLOG_SOURCE_SEAL_SHA256,
        "expected": expect,
        "canonical_sha256": got,
        "canonicalization": "only _TLOG_SOURCE_SEAL_SHA256's 64 ASCII hex digits zeroed",
        "authenticity": "EXTERNAL_RAW_SHA256_REQUIRED",
    }


def s55_int(value, name, low, high):
    if (
        isinstance(value, (bool, np.bool_))
        or not isinstance(value, (int, np.integer))
        or not low <= int(value) <= high
    ):
        raise ValueError(f"{name}: integer between {low} and {high} required")
    return int(value)


def s55_finite_param(value, name, low, high):
    if isinstance(value, (bool, np.bool_)):
        raise ValueError(f"{name}: numeric parameter required")
    try:
        v = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{name}: numeric parameter required") from None
    if not math.isfinite(v) or not low <= v <= high:
        raise ValueError(
            f"{name}: finite value between {low} and {high} required"
        )
    return v


def s55_null_contract(n_null, exchangeability, seed, alpha, *, family):
    n_null = s55_int(n_null, "n_null", 0, 199)
    seed = s55_int(seed, "seed", 0, 2**63 - 1)
    alpha = s55_finite_param(
        alpha, "alpha", np.nextafter(0.0, 1.0), np.nextafter(1.0, 0.0)
    )
    if exchangeability not in ("undeclared", "iid"):
        raise ValueError("exchangeability must be undeclared or iid")
    if n_null and exchangeability != "iid":
        raise ValueError(
            "Permutation needs explicit IID exchangeability; refuse rather than assume it."
        )
    return {
        "family": family if n_null else "none",
        "n_requested": n_null,
        "seed": seed,
        "alpha": alpha,
        "exchangeability": exchangeability,
        "exchangeability_empirically_verified": False,
        "scope": "Model-relative evidence under stated assumption, not a physical regime test",
        "p_resolution": 1.0 / (n_null + 1) if n_null else None,
    }


def s55_sorted_rows(x):
    return x[np.lexsort(x.T[::-1])]


def s55_prepare_cloud(x, metric):
    """Use represented numeric values only, never jitter or fill or infer time."""
    x = np.asarray(x, dtype=np.float64)
    if x.ndim != 2 or x.shape[1] < 2:
        raise ValueError("A numeric matrix with at least 2 columns required")
    n, p = map(int, x.shape)
    if n > 2000 or p > 32:
        raise ValueError("Exploratory cloud budget: n<=2000 and p<=32")
    if metric not in ("global", "standardized"):
        raise ValueError("Invalid metric")
    info = {
        "n_rows": n,
        "n_columns": p,
        "metric": metric,
        "n_finite_rows": int(np.all(np.isfinite(x), axis=1).sum()),
        "n_retained_rows": 0,
        "jitter_added": False,
        "rows_compacted": False,
        "observation_order": "UNORDERED_CLOUD_NO_TEMPORAL_INFERENCE",
        "observation_resolution": "NOT_ESTABLISHED",
    }
    if n < 20:
        return None, {**info, "status": "NON_ESTIMABLE_TOO_FEW_ROWS"}
    if not np.isfinite(x).all():
        return None, {**info, "status": "NON_ESTIMABLE_MISSING_OR_NONFINITE"}
    # Canonical input order stabilizes all reductions including nulls.
    x = s55_sorted_rows(x)
    active = np.any(x != x[0], axis=0)
    info["active_columns"] = int(active.sum())
    if not np.any(active):
        return None, {**info, "status": "NON_ESTIMABLE_CONSTANT_REPRESENTED"}
    if metric == "standardized":
        cols = []
        for j in range(p):
            if active[j]:
                z, reason = s46_ma_normalize(x[:, j])
                if z is None:
                    return None, {**info, "status": reason, "failed_column": j}
                cols.append(z)
            else:
                cols.append(np.zeros(n))
        q = np.column_stack(cols)
        transform = "COLUMN_STANDARDIZED_CONSTANT_COLUMNS_EXACT_ZERO"
    else:
        # Same single affine transformation for all coordinates; no unit
        # weighting. Reject unrepresentable coordinate differences instead
        # of clipping or reconstructing fictitious values.
        with np.errstate(over="ignore", under="ignore", invalid="ignore"):
            centered = x - x[0:1]
            span = float(np.max(np.abs(centered)))
            if not np.isfinite(span) or span <= 0:
                return None, {
                    **info,
                    "status": "NON_ESTIMABLE_COORDINATE_SPAN",
                }
            q = centered / span
        transform = "FIRST_CANONICAL_ROW_DIFFERENCE_SINGLE_GLOBAL_SCALE"
    if not np.isfinite(q).all() or np.any(active & ~np.any(q != q[0], axis=0)):
        return None, {
            **info,
            "status": "NON_ESTIMABLE_REPRESENTED_TRANSFORM_LOSS",
        }
    q = s55_sorted_rows(q)
    # If finite arithmetic merged previously distinct rows, abstain.
    unique_raw = len(np.unique(x, axis=0))
    unique_after = len(np.unique(q, axis=0))
    info.update(
        {
            "unique_rows_raw": unique_raw,
            "unique_rows_transformed": unique_after,
            "transform": transform,
        }
    )
    if unique_after != unique_raw:
        return None, {**info, "status": "NON_ESTIMABLE_REPRESENTED_ROW_MERGE"}
    return q, {
        **info,
        "status": "QUALIFIED_REPRESENTED_COORDINATES",
        "n_retained_rows": n,
    }


def s55_geometry(q, k=10):
    """Three separate descriptive quantities, all measured on one geometry."""
    q = s55_sorted_rows(q)
    tn = two_nn_points_detail(q)
    lb = levina_bickel_cloud_detail(q, k=k)
    pca = s46_pca95_cloud_detail(q)
    # Conservative support in this new route only. Keep the historical
    # descriptor and its detail, but do not qualify a minority of rows.
    t_ok = tn.get("value") is not None and 2 * tn.get("valid_ratios", 0) > len(
        q
    )
    l_ok = lb.get("value") is not None and 2 * lb.get(
        "positive_log_neighborhoods", 0
    ) > len(q)
    return {
        "TwoNN": {
            "value": tn["value"] if t_ok else None,
            "detail": tn,
            "status": (
                tn["status"]
                if t_ok or tn.get("value") is None
                else "NON_ESTIMABLE_MINORITY_SUPPORT"
            ),
            "quantity": "LOCAL_DISTANCE_RATIO_DESCRIPTIVE",
        },
        "LevinaBickel": {
            "value": lb["value"] if l_ok else None,
            "detail": lb,
            "status": (
                lb["status"]
                if l_ok or lb.get("value") is None
                else "NON_ESTIMABLE_MINORITY_SUPPORT"
            ),
            "quantity": "LOCAL_LOG_RADIUS_DESCRIPTIVE",
        },
        "PCA95": {
            "value": pca["value"],
            "detail": pca,
            "status": pca["status"],
            "quantity": "VARIANCE_EXPLAINING_COORDINATE_COUNT_NOT_INTRINSIC_DIMENSION",
        },
    }


def s55_geometry_values(geometry):
    return {
        name: _finite(geometry[name]["value"]) for name in S55_GEOMETRY_FIELDS
    }


def s55_weights(weights):
    if weights is None:
        return None
    try:
        vals = list(weights)
    except TypeError:
        raise ValueError("w_d requires 3 explicit numeric weights") from None
    if len(vals) != 3:
        raise ValueError(
            "w_d requires 3 weights in order TwoNN,LevinaBickel,PCA95"
        )
    vals = [s55_finite_param(v, "w_d", 0.0, 1e100) for v in vals]
    total = math.fsum(vals)
    if total <= 0:
        raise ValueError("w_d must have positive total")
    return {
        "requested": dict(zip(S55_GEOMETRY_FIELDS, vals)),
        "normalized": dict(
            zip(S55_GEOMETRY_FIELDS, (v / total for v in vals))
        ),
        "interpretation": "DETERMINISTIC_EXPLORATORY_COMPOSITE_NOT_THEORETICAL_TRIANGULATION_OR_CALIBRATION",
    }


def s55_tension_spectrum(
    x,
    *,
    metric="global",
    k=10,
    d_crit_w=4.0,
    w_n=1.0,
    w_d=None,
    n_value=None,
    n_kind=None,
    n_null=0,
    exchangeability="undeclared",
    seed=0,
    alpha=0.05,
):
    """Opt-in separated lenses. C1/C4 are not inferred from arbitrary rows."""
    null = s55_null_contract(
        n_null,
        exchangeability,
        seed,
        alpha,
        family="IID_INDEPENDENT_COLUMN_PERMUTATION",
    )
    k = s55_int(k, "k", 2, 64)
    ref = s55_finite_param(d_crit_w, "d_crit_w", np.nextafter(0.0, 1.0), 1e6)
    exponent = s55_finite_param(w_n, "w_n", -4.0, 4.0)
    weights = s55_weights(w_d)
    q, info = s55_prepare_cloud(x, metric)
    if n_value is None:
        if n_kind is not None:
            raise ValueError("n_kind requires n_value")
        n_formula = info["n_rows"]
        meaning = "OBSERVED_ROW_COUNT_NOT_INDEPENDENT_SIZE"
    else:
        if n_kind not in (
            "physical_size",
            "effective_size_declared",
            "user_declared",
        ):
            raise ValueError("n_value requires explicit n_kind")
        n_formula = s55_finite_param(
            n_value, "n_value", np.nextafter(1.0, 2.0), 1e100
        )
        meaning = n_kind.upper() + "_NOT_VERIFIED"
    result = {
        "candidate": VERSION,
        "route": "s55-spectrum",
        "scope": "THREE_GEOMETRIC_DESCRIPTORS_ONLY",
        "physical_qualification": "NOT_ESTABLISHED",
        "status": info["status"],
        "observation": info,
        "null_contract": null,
        "parameters": {
            "d_crit_theory": 4.0,
            "d_crit_w": ref,
            "w_n": exponent,
            "w_d": weights,
            "n_rows": info["n_rows"],
            "n_formula": n_formula,
            "n_meaning": meaning,
            "k": k,
        },
        "geometry": None,
        "lenses": None,
        "weighted_lens": None,
        "joint_null": {
            "status": (
                "NOT_REQUESTED"
                if not n_null
                else "NON_ESTIMABLE_OBSERVED_SUPPORT"
            ),
            "draws": [],
            "p_value": None,
        },
        "excluded_claims": [
            "No fourth/fifth class inferred",
            "No stable/chaotic regime established",
            "No temporal ordering inferred",
            "No physical size estimated",
            "PCA95 is a variance count, not a local intrinsic dimension",
        ],
    }
    if q is None:
        return result
    if q.shape[0] * q.shape[1] * (n_null + 1) > 8_000_000:
        raise ValueError("Cloud null-work budget exceeded")
    g = s55_geometry(q, k=k)
    values = s55_geometry_values(g)
    result["geometry"] = g
    result["status"] = (
        "AVAILABLE_DESCRIPTIVE"
        if all(v is not None for v in values.values())
        else "PARTIAL_DESCRIPTIVE_SUPPORT"
    )
    logn = math.log(n_formula) if n_formula > 1 else None
    powered = logn**exponent if logn is not None else None

    def lens(d):
        return {
            "value": d,
            "T_log_theory": _finite(tension_formula(d, n_formula, 4.0)),
            "T_ref_exact": _finite(tension_formula(d, n_formula, ref)),
            "T_ref_powered": (
                _finite((d - ref) * powered)
                if d is not None and powered is not None
                else None
            ),
            "d_minus_ref": _finite(d - ref) if d is not None else None,
        }

    result["lenses"] = {name: lens(v) for name, v in values.items()}
    if weights is not None:
        ws = weights["normalized"]
        needed = [key for key in ws if ws[key] > 0]
        # An unavailable nonzero-weight quantity prevents the entire lens.
        weighted = (
            math.fsum(ws[key] * values[key] for key in needed)
            if all(values[key] is not None for key in needed)
            else None
        )
        result["weighted_lens"] = {
            "status": (
                "DESCRIPTIVE_ONLY"
                if weighted is not None
                else "NON_ESTIMABLE_REQUIRED_FIELD"
            ),
            **lens(weighted),
        }
    if not n_null:
        return result
    observed_spread = (
        (max(values.values()) - min(values.values()))
        if all(v is not None for v in values.values())
        else None
    )
    rng = np.random.default_rng(seed)
    draws = []
    for draw_id in range(n_null):
        # Marginal values and declared common support fixed; each draw's
        # estimate tuple stored together; never pair available-only lists.
        qn = np.column_stack(
            [rng.permutation(q[:, j]) for j in range(q.shape[1])]
        )
        gn = s55_geometry(qn, k=k)
        vv = s55_geometry_values(gn)
        spread = (
            (max(vv.values()) - min(vv.values()))
            if all(v is not None for v in vv.values())
            else None
        )
        draws.append(
            {
                "draw": draw_id,
                "geometry_values": vv,
                "spread": spread,
                "statuses": {
                    name: gn[name]["status"] for name in S55_GEOMETRY_FIELDS
                },
            }
        )
    usable = sum(row["spread"] is not None for row in draws)
    incomplete = observed_spread is None or usable != n_null
    ge = None
    pval = None
    if not incomplete:
        tol = 64 * np.finfo(float).eps
        ge = sum(
            row["spread"]
            >= observed_spread
            - tol * max(1.0, abs(observed_spread), abs(row["spread"]))
            for row in draws
        )
        pval = (1 + ge) / (n_null + 1)
    status = (
        "NON_ESTIMABLE_INCOMPLETE_JOINT_SUPPORT"
        if incomplete
        else (
            "INSUFFICIENT_P_RESOLUTION"
            if 1 / (n_null + 1) > alpha
            else "AVAILABLE_NULL_RELATIVE"
        )
    )
    result["joint_null"] = {
        "status": status,
        "statistic": "MAX_MINUS_MIN_OF_THREE_SAME_GEOMETRY_DESCRIPTORS",
        "observed_spread": observed_spread,
        "n_draws_complete": usable,
        "draws": draws,
        "count_ge": ge,
        "p_value": pval,
        "reject_at_alpha": (
            bool(pval <= alpha)
            if status == "AVAILABLE_NULL_RELATIVE"
            else None
        ),
    }
    return result


def s55_axis_pair(
    control,
    target,
    *,
    min_group_frac=0.15,
    n_null=0,
    exchangeability="undeclared",
    seed=0,
    alpha=0.05,
):
    """Tie-safe split association, not a temporal or regime change detector."""
    null = s55_null_contract(
        n_null,
        exchangeability,
        seed,
        alpha,
        family="IID_TARGET_ROW_PERMUTATION",
    )
    min_frac = s55_finite_param(min_group_frac, "min_group_frac", 0.01, 0.49)
    x = np.asarray(control, dtype=float)
    y = np.asarray(target, dtype=float)
    if x.ndim != 1 or x.shape != y.shape:
        raise ValueError("Control and target must be aligned 1D arrays")
    n = len(x)
    if n > 100000 or n * (n_null + 1) > 8_000_000:
        raise ValueError("Axis work budget exceeded")
    r = {
        "candidate": VERSION,
        "route": "s55-axis",
        "scope": "OBSERVATIONAL_SPLIT_ASSOCIATION_ONLY",
        "physical_qualification": "NOT_ESTABLISHED",
        "causality": "NOT_ESTABLISHED",
        "temporal_interpretation": "NONE",
        "null_contract": null,
        "n_rows": n,
        "rows_compacted": False,
        "min_group_frac": min_frac,
        "n_tested_boundaries": 0,
        "tests": None,
        "draws": [],
    }
    if n < 16:
        return {**r, "status": "NON_ESTIMABLE_TOO_FEW_ROWS"}
    if not np.isfinite(x).all() or not np.isfinite(y).all():
        return {**r, "status": "NON_ESTIMABLE_MISSING_OR_NONFINITE"}
    z, reason = s46_ma_normalize(y)
    if z is None:
        return {**r, "status": reason}
    order, splits, xx = s46_ma_split_plan(x, min_frac, min_side=8)
    r["n_tested_boundaries"] = len(splits)
    if not len(splits):
        return {**r, "status": "NON_ESTIMABLE_NO_DISTINCT_SUPPORTED_BOUNDARY"}
    boundaries = np.r_[0, np.flatnonzero(xx[1:] > xx[:-1]) + 1, n]
    zz = s46_ma_tie_canonical(z[order], boundaries)
    a, k, b, j = s46_ma_scan_values(zz, splits)
    obs = {"location": abs(a), "dispersion": abs(b)}
    tests = {
        "location": {
            "signed_score": a,
            "cut": s46_ma_cut(xx, k),
            "effect": s46_ma_effect(zz, k),
        },
        "dispersion": {
            "signed_score": b,
            "cut": s46_ma_cut(xx, j),
            "effect": s46_ma_effect(zz, j),
        },
    }
    ge = dict.fromkeys(tests, 0)
    tol = 64 * np.finfo(float).eps
    rng = np.random.default_rng(seed)
    for draw_id in range(n_null):
        zn = s46_ma_tie_canonical(rng.permutation(zz), boundaries)
        aa, _, bb, _ = s46_ma_scan_values(zn, splits)
        vv = {"location": abs(aa), "dispersion": abs(bb)}
        for name in tests:
            ge[name] += int(
                vv[name] >= obs[name] - tol * max(1.0, vv[name], obs[name])
            )
        r["draws"].append({"draw": draw_id, **vv})
    raw = (
        {name: (1 + ge[name]) / (n_null + 1) for name in tests}
        if n_null
        else {}
    )
    adjustments = s46_ma_holm(list(raw.items()), alpha, 2) if raw else {}
    status = (
        "DESCRIPTIVE_ONLY_NULL_NOT_REQUESTED"
        if not n_null
        else (
            "INSUFFICIENT_P_RESOLUTION_HOLM2"
            if 2 / (n_null + 1) > alpha
            else "AVAILABLE_NULL_RELATIVE"
        )
    )
    for name, t in tests.items():
        t.update(
            {
                "max_abs_score": obs[name],
                "p_value": raw.get(name),
                "count_ge": ge[name] if n_null else None,
                "p_adjusted_holm": adjustments.get(name, {}).get(
                    "p_adjusted_holm"
                ),
                "reject_holm": (
                    adjustments.get(name, {}).get("reject_holm")
                    if status == "AVAILABLE_NULL_RELATIVE"
                    else None
                ),
            }
        )
    r.update(
        {
            "status": status,
            "tests": tests,
            "family_size": 2,
            "minimum_first_holm_p": 2 / (n_null + 1) if n_null else None,
        }
    )
    return r


def s55_feature_cli(argv, mode):
    p = argparse.ArgumentParser(
        description=f"TLog {VERSION} / {mode} : opt-in descriptive science contracts",
        allow_abbrev=False,
    )
    p.add_argument(
        "--input", required=True, help="CSV explicite ou NPY numérique"
    )
    p.add_argument(
        "--output",
        help="JSON strict, remplacement atomique, distinct de toute entrée",
    )
    p.add_argument("--n-null", type=int, default=0)
    p.add_argument(
        "--exchangeability",
        choices=("undeclared", "iid"),
        default="undeclared",
    )
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--alpha", type=float, default=0.05)
    if mode == "s55-axis":
        p.add_argument("--control", required=True)
        p.add_argument("--target", required=True)
        p.add_argument("--min-group-frac", type=float, default=0.15)
    elif mode == "s55-spectrum":
        p.add_argument(
            "--columns",
            type=s46_name_list,
            required=True,
            help="Explicit numeric measured columns, exclude identifiers/categorical variables yourself",
        )
        p.add_argument(
            "--metric", choices=("global", "standardized"), default="global"
        )
        p.add_argument("--k", type=int, default=10)
        p.add_argument("--d-crit-w", type=float, default=4.0)
        p.add_argument("--w-n", type=float, default=1.0)
        p.add_argument("--w-d", type=s46_float_list)
        p.add_argument("--n-value", type=float)
        p.add_argument(
            "--n-kind",
            choices=(
                "physical_size",
                "effective_size_declared",
                "user_declared",
            ),
        )
    q = p.parse_args(argv)
    try:
        s46_protect_paths(p, [q.input], [q.output])
        selected = [q.control, q.target] if mode == "s55-axis" else q.columns
        if len(set(selected)) != len(selected):
            raise ValueError("Selected variables must be distinct")
        data, names, _, _, _, ingestion = s46_input_table(
            q.input, columns=selected
        )
        opts = {
            "n_null": q.n_null,
            "exchangeability": q.exchangeability,
            "seed": q.seed,
            "alpha": q.alpha,
        }
        if mode == "s55-axis":
            out = s55_axis_pair(
                data[:, 0], data[:, 1], min_group_frac=q.min_group_frac, **opts
            )
        else:
            out = s55_tension_spectrum(
                data,
                metric=q.metric,
                k=q.k,
                d_crit_w=q.d_crit_w,
                w_n=q.w_n,
                w_d=q.w_d,
                n_value=q.n_value,
                n_kind=q.n_kind,
                **opts,
            )
        out["selected_columns"] = names
        out["ingestion"] = ingestion
        s46_write_json(out, q.output, q.input)
        return 0
    except (
        ValueError,
        TypeError,
        RuntimeError,
        OSError,
        OverflowError,
        _s46_csv.Error,
    ) as e:
        p.error(str(e))


def s55_extension_selftest():
    """Software smoke contracts only; scientific campaigns live separately."""
    const = s55_tension_spectrum(np.zeros((100, 3)))
    cloud = s55_tension_spectrum(
        np.random.default_rng(5500).normal(size=(80, 3)),
        d_crit_w=3,
        w_n=2,
        w_d=(1, 2, 3),
    )
    axis = s55_axis_pair(np.repeat([0.0, 1.0], 20), np.tile([0.0, 1.0], 20))
    tests = {
        "no_dimension_for_constant": const["geometry"] is None,
        "parameter_propagation": cloud["parameters"]["d_crit_w"] == 3
        and cloud["parameters"]["w_n"] == 2,
        "ties_boundary_only": axis["n_tested_boundaries"] == 1,
        "no_inferred_iid_p": axis["tests"]["location"]["p_value"] is None,
        "no_physical_claim": all(
            a["physical_qualification"] == "NOT_ESTABLISHED"
            for a in (const, cloud, axis)
        ),
        "full_source_seal": s55_full_file_seal(
            pathlib.Path(__file__).read_bytes()
        )["verified"],
    }
    return {
        "tests": tests,
        "passed": sum(tests.values()),
        "total": len(tests),
        "all_passed": all(tests.values()),
    }


# === END TLOG 15 S55_QUALIFICATION_EXPLORATOIRE ===

# === BEGIN TLOG 16 S57_QUALIFICATION_METROLOGIQUE ===
# S57 : qualification technique. Les primitives historiques restent disponibles.
S57_PARENT_SHA256 = (
    "eb8ed3c75e3b2fece07d8496664777f43e527691641a96f63d765aed28b97bbf"
)


def s57_time_contract(order, dt, clock_provenance):
    if order not in ("undeclared", "ordered_time", "unordered"):
        raise ValueError("order: undeclared, ordered_time or unordered")
    if dt is not None:
        dt = s55_finite_param(
            dt, "dt", np.nextafter(0.0, 1.0), np.finfo(float).max
        )
        if (
            order != "ordered_time"
            or not isinstance(clock_provenance, str)
            or not clock_provenance.strip()
        ):
            raise ValueError(
                "dt requires ordered_time and explicit clock provenance"
            )
    return {
        "order": order,
        "dt": dt,
        "clock_provenance": clock_provenance,
        "clock_verified": False,
        "physical_qualification": "NOT_ESTABLISHED",
    }


def s57_growth_geometry(x, backend, m, tau, theiler, horizon):
    """Reconstruct historical geometry and actual local pair-distance support."""
    n = len(x)
    if backend == "native":
        z = _zscore(x)
        ma, ta = _choose_embed_params(z, m_target=5)
        m = ma if m is None else m
        tau = ta if tau is None else tau
        mat, starts = takens_embedding(z, m, tau)
        floor = 1e-12
        default_h = 15
        cap = 350
        min_vectors = 50
        factor = THEILER_FACTOR_DEFAULT
    else:
        z = f3_zscore_1d(x)
        requested_m, requested_tau = m, tau
        m = 5 if m is None else m
        tau = (
            max(1, min(f3_estimate_delay_lag(z, max_lag=12), 10))
            if tau is None
            else tau
        )
        nominal_m, nominal_tau = m, tau
        mat, actual_m, actual_tau = f3_takens_embed(z, m=m, tau=tau)
        if (requested_m is not None and actual_m != m) or (
            requested_tau is not None and actual_tau != tau
        ):

            return None, "INSUFFICIENT_SUPPORT"
        m, tau = actual_m, actual_tau
        starts = np.arange(len(mat))
        floor = 1e-10
        default_h = 12
        cap = 240
        min_vectors = 1
        factor = 0.618
        if n < 70:
            return None, "INSUFFICIENT_SUPPORT"
        if theiler is None:
            theiler = max(1, int(round(nominal_tau * nominal_m * factor)))
    horizon = default_h if horizon is None else horizon
    theiler = (
        max(1, int(round(tau * m * factor))) if theiler is None else theiler
    )
    v = len(mat)
    limit = max(0, min(v - horizon, cap))
    g = {
        "m": m,
        "tau": tau,
        "theiler": theiler,
        "horizon": horizon,
        "n_vectors": v,
        "search_candidates": limit,
        "neighbors_selected": 0,
        "n_initial_positive": 0,
        "initial_floor": floor,
        "initial_zero": 0,
        "initial_below_floor": 0,
        "initial_nonfinite": 0,
        "steps": [],
        "intersection_count": 0,
        "intersection_steps": [],
        "fixed_slope_per_step": None,
        "dynamic_slope_per_step": None,
        "support_scope": "directed pairs, not independent observations",
    }
    if backend == "f3":
        g.update(
            {
                "nominal_m_before_adjustment": nominal_m,
                "nominal_tau_before_adjustment": nominal_tau,
            }
        )
    if v < min_vectors or v - horizon <= theiler + 10 or limit <= 0:
        return g, "INSUFFICIENT_SUPPORT"
    if backend == "native":
        tree = cKDTree(mat[:limit])
        k_q = min(limit, max(20, 2 * theiler + 5))
        _, idxs = tree.query(mat[:limit], k=k_q)
        nn_idx = np.full(limit, -1, dtype=int)
        for i in range(limit):
            for j in idxs[i]:
                if abs(int(starts[j]) - int(starts[i])) > theiler:
                    nn_idx[i] = int(j)
                    break
        src = np.flatnonzero(nn_idx >= 0)
        nbr = nn_idx[src]
    else:
        if limit <= theiler + 10:
            return g, "INSUFFICIENT_SUPPORT"
        sub = mat[:limit]
        D = np.linalg.norm(sub[:, None, :] - sub[None, :, :], axis=2)
        ix = np.arange(limit)
        D[np.abs(ix[:, None] - ix[None, :]) <= theiler] = np.inf
        nn = np.argmin(D, axis=1)
        valid = np.isfinite(D[ix, nn])
        src = ix[valid]
        nbr = nn[valid]
    initial = np.linalg.norm(mat[src] - mat[nbr], axis=1)
    g["neighbors_selected"] = len(src)
    g["n_initial_positive"] = int(
        np.count_nonzero(np.isfinite(initial) & (initial > floor))
    )
    g["initial_zero"] = int(np.count_nonzero(initial == 0))
    g["initial_below_floor"] = int(
        np.count_nonzero((initial > 0) & (initial <= floor))
    )
    g["initial_nonfinite"] = int(np.count_nonzero(~np.isfinite(initial)))
    if backend == "f3":
        keep = np.isfinite(initial) & (initial > floor)
        src = src[keep]
        nbr = nbr[keep]
    g["pairs_followed"] = len(src)
    if len(src) < 15:
        return g, "INSUFFICIENT_SUPPORT"
    dist = []
    mask = []
    steps = []
    means = []
    for k in range(1, horizon + 1):
        d = np.linalg.norm(mat[src + k] - mat[nbr + k], axis=1)
        pos = np.isfinite(d) & (d > floor)
        dist.append(d)
        mask.append(pos)
        mean = (
            float(np.mean(np.log(d[pos])))
            if np.count_nonzero(pos) >= 10
            else None
        )
        g["steps"].append(
            {
                "step": k,
                "n_positive": int(np.count_nonzero(pos)),
                "n_zero": int(np.count_nonzero(d == 0)),
                "n_below_floor": int(np.count_nonzero((d > 0) & (d <= floor))),
                "n_nonfinite": int(np.count_nonzero(~np.isfinite(d))),
                "mean_log_distance": mean,
            }
        )
        if mean is not None:
            steps.append(float(k))
            means.append(mean)
    if len(steps) >= 4:
        g["dynamic_slope_per_step"] = _finite(np.polyfit(steps, means, 1)[0])
    common = np.logical_and.reduce(mask)
    g["intersection_count"] = int(np.sum(common))
    if g["intersection_count"] >= 10:
        vals = [float(np.mean(np.log(d[common]))) for d in dist]
        g["intersection_steps"] = list(range(1, horizon + 1))
        g["fixed_mean_log_distance"] = vals
        if horizon >= 4:
            g["fixed_slope_per_step"] = _finite(
                np.polyfit(g["intersection_steps"], vals, 1)[0]
            )
    g["support_changes"] = any(
        not np.array_equal(mask[0], q) for q in mask[1:]
    )
    g["dynamic_fit_steps"] = steps
    return g, (
        "AVAILABLE_LOCAL_DESCRIPTIVE"
        if g["dynamic_slope_per_step"] is not None
        else "INSUFFICIENT_SUPPORT"
    )


def s57_qualified_growth(
    x,
    *,
    backend="native",
    resolution=None,
    m=None,
    tau=None,
    theiler=None,
    horizon=None,
    order="undeclared",
    dt=None,
    clock_provenance=None,
):
    """Local separation diagnostic only; no asymptotic exponent or regime claim."""
    result = {
        "schema": "tlog-s57-growth-v1",
        "backend": backend,
        "status": "INVALID_CONTRACT",
        "value_per_step": None,
        "value_per_time": None,
        "geometry": None,
        "warnings": [],
        "physical_qualification": "NOT_ESTABLISHED",
        "interpretation": "LOCAL_LOG_SEPARATION_SLOPE_PROXY",
    }
    try:
        a = np.asarray(x, float)
        if a.ndim != 1 or backend not in ("native", "f3"):
            raise ValueError("1D input and native/f3 backend required")
        result["n_raw"] = len(a)
        result["time_contract"] = s57_time_contract(
            order, dt, clock_provenance
        )
        if resolution is not None:
            resolution = s55_finite_param(
                resolution, "resolution", 0, np.finfo(float).max
            )
        m = None if m is None else s55_int(m, "m", 2, 32)
        tau = None if tau is None else s55_int(tau, "tau", 1, max(1, len(a)))
        theiler = (
            None
            if theiler is None
            else s55_int(theiler, "theiler", 0, max(0, len(a) - 1))
        )
        horizon = (
            None
            if horizon is None
            else s55_int(horizon, "horizon", 4, max(4, min(len(a) - 1, 1000)))
        )
        if horizon is not None and horizon >= len(a):
            raise ValueError("horizon must be less than n")
    except (ValueError, TypeError, OverflowError) as e:
        return {**result, "reason": str(e)}
    info = prepare_series_with_continuity(a, 20, resolution)
    result["preflight"] = {k: v for k, v in info.items() if k != "array"}
    if info["status"] != "ok":
        return {**result, "status": "REFUSED_PREFLIGHT"}
    if backend == "f3":
        _, f3_status = f3_input(a)
        result["backend_preflight"] = f3_status
        if f3_status != "OK":
            return {**result, "status": "REFUSED_PREFLIGHT"}
    if order == "unordered":
        return {**result, "status": "REFUSED_UNORDERED"}
    if order == "undeclared":
        result["warnings"].append("ORDER_NOT_DECLARED")
    result["warnings"].append("LOCAL_FINITE_HORIZON_NOT_ASYMPTOTIC_LYAPUNOV")
    g, status = s57_growth_geometry(
        info["array"], backend, m, tau, theiler, horizon
    )
    result["geometry"] = g
    result["status"] = status
    if g is not None:
        val = g["dynamic_slope_per_step"]
        result["value_per_step"] = val
        if val == 0:
            result["status"] = "AVAILABLE_ZERO"
        if g.get("support_changes"):
            result["warnings"].append("DYNAMIC_PAIR_SUPPORT_CHANGES")
        if g["fixed_slope_per_step"] is None:
            result["warnings"].append("FIXED_INTERSECTION_INSUFFICIENT")
        if val is not None and dt is not None:
            result["value_per_time"] = _finite(val / float(dt))
            if result["value_per_time"] is None:
                result["warnings"].append(
                    "TIME_UNIT_CONVERSION_NONREPRESENTABLE"
                )
    return result


def s57_native_d2_support(a, method, value):
    import warnings

    z = _zscore(a)
    tau = ami_tau(z)
    curve = {}
    dimensions = []
    fn = _d2_slope_A2 if method == "A2" else _d2_slope_regD
    for m in range(2, 11):
        mat, starts = takens_embedding(z, m, tau)
        th = (m - 1) * tau
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            slope, count = (
                fn(mat, starts, theiler=th, cap=400)
                if len(mat) >= 24
                else (None, 0)
            )
        observed = [
            {"category": w.category.__name__, "message": str(w.message)}
            for w in caught
        ]
        curve[m] = _finite(slope)
        dimensions.append(
            {
                "m": m,
                "tau": tau,
                "theiler": th,
                "vectors_before_cap": len(mat),
                "vectors_enter_distance_stage": (
                    min(len(mat), 400) if len(mat) >= 24 else 0
                ),
                "pairs_positive_after_theiler": count,
                "slope": curve[m],
                "warnings": observed,
                "warning_observed": bool(observed),
            }
        )
    plateau, wins = find_plateau(curve, n_obs=len(a))
    detail_value = _finite(plateau[1]) if plateau is not None else None
    return {
        "replayed_curve": curve,
        "plateau": plateau,
        "eligible_plateaus": wins,
        "dimensions": dimensions,
        "plateau_status": (
            "AVAILABLE_NATIVE_PLATEAU"
            if plateau is not None
            else "NO_NATIVE_PLATEAU"
        ),
        "actual_value_match": detail_value == value,
        "warning_observed": any(q["warning_observed"] for q in dimensions),
        "warning_count": sum(len(q["warnings"]) for q in dimensions),
        "native_finite_size_bound": 2 * math.log10(len(a)),
        "support_basis": "deterministic re-evaluation of native exact helper, not runtime tracing",
    }


def s57_f3_d2_support(cloud, theiler, value):
    """Support is the exact shared calculation, not a second independent estimator."""
    out=s62_f3_d2_detail(cloud,theiler=theiler)
    out["actual_value_match"]=out["value"]==value
    return out


def s57_qualified_battery(
    x,
    *,
    backend="native",
    resolution=None,
    d2_method="A2",
    m_embed=6,
    tau_override=None,
    order="undeclared",
    dt=None,
    clock_provenance=None,
):
    """Preserve 29 values with explicit numeric, categorical and support qualification."""
    a = np.asarray(x, float)
    if a.ndim != 1 or backend not in ("native", "f3"):
        raise ValueError("1D input and native/f3 backend required")
    if d2_method not in ("A2", "D"):
        raise ValueError("D2 method A2/D required")
    if backend == "f3" and d2_method != "A2":
        raise ValueError("F3 uses its own single-slope D2, not native D")
    if backend == "native" and (m_embed != 6 or tau_override is not None):
        raise ValueError(
            "Native battery geometry fixed by historical estimators"
        )
    m_embed = s55_int(m_embed, "m_embed", 2, 8)
    tau_override = (
        None
        if tau_override is None
        else s55_int(tau_override, "tau_override", 1, max(1, len(a)))
    )
    tc = s57_time_contract(order, dt, clock_provenance)
    if resolution is not None:
        resolution = s55_finite_param(
            resolution, "resolution", 0, np.finfo(float).max
        )
    info = prepare_series_with_continuity(
        a, 20 if backend == "native" else 40, resolution
    )
    backend_status = f3_input(a, 40)[1] if backend == "f3" else None
    allowed = info["status"] == "ok" and (
        backend_status is None or backend_status == "OK"
    )
    values = {k: None for k in V25_BATTERY_NAMES}
    support = {}
    if allowed:
        if backend == "native":
            values = estimator_battery(
                a, d2_method=d2_method, resolution=resolution
            )
            meta = observation_support_metadata(
                a, resolution=resolution, d2_method=d2_method, battery=values
            )
            support = {
                k: v["known_support"] for k, v in meta["fields"].items()
            }
            support["CorrelationD2"] = s57_native_d2_support(
                a, d2_method, values["CorrelationD2"]
            )
            support["MaxLyapunov"] = s57_qualified_growth(
                a,
                backend="native",
                resolution=resolution,
                order=order,
                dt=dt,
                clock_provenance=clock_provenance,
            )
        else:
            values = f3_compute_29_estimators(a, m_embed, tau_override)
            z = f3_zscore_1d(a)
            tau = (
                int(tau_override)
                if tau_override is not None
                else max(1, min(f3_estimate_delay_lag(z, 12), 10))
            )
            c2, m2, t2 = f3_takens_embed(z, max(2, min(m_embed, 6)), tau)
            c3, m3, t3 = f3_takens_embed(z, max(2, min(m_embed, 8)), tau)
            for k in V25_BATTERY_NAMES:
                support[k] = {
                    "n_raw": len(a),
                    "internal_support": "NOT_EXPORTED",
                }
            for k in (
                "CorrelationD2",
                "InformationD1",
                "TwoNN",
                "GraphDimension",
                "MFA_Dim",
            ):
                support[k].update(
                    {
                        "m": m2,
                        "tau": t2,
                        "vectors": len(c2),
                        "theiler_argument": max(1, min(6, t2)),
                    }
                )
            for k in ("LevinaBickel", "PCAIntrinsic95", "LocalPCA"):
                support[k].update({"m": m3, "tau": t3, "vectors": len(c3)})
            support["CorrelationD2"] = s57_f3_d2_support(
                c2, max(1, min(6, t2)), values["CorrelationD2"]
            )
            support["LevinaBickel"]["qualification"] = (
                s47_f3_levina_bickel_detail(
                    c3,
                    k=min(10, max(4, len(c3) // 10)),
                    theiler=max(1, min(6, t3)),
                )
            )
            # The historical F3 battery passes normalized z, not raw a, to its primitive.
            support["MaxLyapunov"] = s57_qualified_growth(
                z,
                backend="f3",
                m=min(5, c3.shape[1]),
                tau=t3,
                order=order,
                dt=dt,
                clock_provenance=clock_provenance,
            )
            support["MaxLyapunov"][
                "normalization_input"
            ] = "historical F3 battery z"
    fields = {}
    for k in V25_BATTERY_NAMES:
        v = values.get(k)
        contract = typed_field_contract(k)
        if backend == "f3":
            # Native and F3 share names, not necessarily estimands.
            if k == "CorrelationD2":
                contract.update(
                    quantity_type="finite_scale_correlation_slope_proxy",
                    shared_source="D2_SINGLE_SCALE_SLOPE",
                )
            elif k == "InformationD1":
                contract.update(
                    quantity_type="local_log_mass_scaling_proxy",
                    shared_source="D1_NEIGHBORHOOD_MASS",
                )
            elif k == "PCAIntrinsic95":
                contract.update(
                    quantity_type="fractional_component_count_proxy_at_95pct",
                    shared_source="PCA_COLUMN_STANDARDIZED_F3",
                )
            elif k == "LocalPCA":
                contract.update(shared_source="PCA_LOCAL_CENTERED_SUBSETS_F3")
            elif k == "MFA_Dim":
                contract.update(
                    shared_source="PCA_PARTITIONED_CENTERED_SUBSETS_F3"
                )
            elif k == "VisibilityGraph":
                contract.update(
                    quantity_type="clipped_degree_tail_slope_proxy",
                    output_clip_bounds=[0.5, 10.0],
                )
            elif k == "TwoNN":
                contract.update(shared_source="LOCAL_RADIUS_C2_CLOUD_F3")
            elif k == "LevinaBickel":
                contract.update(shared_source="LOCAL_RADIUS_C3_CLOUD_F3")
            elif k in ("DFA_Dim", "Hurst"):
                relation = "Hurst = 2 − DFA_Dim; no RS fallback in F3"
                contract.update(
                    algebraic_dependence=[relation], shared_source="DFA"
                )
            elif k == "HurstRS_Raw":
                contract.update(
                    algebraic_dependence=[
                        "separate RS witness, not fallback for F3 Hurst"
                    ]
                )
        kind = "categorical" if k == "SpectralRegime" else "numeric"
        numerical = (
            v is not None and kind == "numeric" and math.isfinite(float(v))
        )
        status = (
            "REFUSED_PREFLIGHT"
            if not allowed
            else (
                "AVAILABLE_CATEGORY"
                if kind == "categorical" and v is not None
                else (
                    "AVAILABLE_ZERO"
                    if numerical and v == 0
                    else "AVAILABLE_POINT" if numerical else "NON_ESTIMABLE"
                )
            )
        )
        cls = _OBS_SUPPORT_REGISTRY[k]["class"]
        known = support.get(k)
        fields[k] = {
            "value": v,
            "class": cls,
            "status": status,
            "kind": kind,
            "unit": contract["unit"],
            "quantity_type": contract["quantity_type"],
            "typed_contract": contract,
            "known_support": known,
            "resolution": info["resolution_contract"],
            "interpretation": (
                "REFERENCE_WITNESS_NOT_INDEPENDENT_PROOF"
                if cls == "C4"
                else "DESCRIPTIVE_NOT_PHYSICAL"
            ),
            "uncertainty_status": "NOT_CALIBRATED_PER_FIELD",
            "n_eff_independent": None,
            "dispersion_status": "NOT_ASSESSED_ACROSS_REPLICATES",
            "physical_qualification": "NOT_ESTABLISHED",
            "temporal_qualification": (
                "NOT_QUALIFIED_UNORDERED_ROWS"
                if order == "unordered"
                else (
                    "NOT_QUALIFIED_UNDECLARED_ORDER"
                    if order == "undeclared"
                    else "DECLARED_ORDER_NOT_VALIDATED_CLOCK"
                )
            ),
        }
        if (
            k == "InformationD1"
            and backend == "native"
            and isinstance(known, dict)
        ):
            fields[k]["support_qualification"] = known.get(
                "grid_status", known.get("status", known.get("qualification"))
            )
        if k == "MaxLyapunov" and isinstance(known, dict):
            fields[k]["support_qualification"] = known["status"]
            fields[k]["actual_value_match"] = (
                known["value_per_step"] == v if order != "unordered" else None
            )
    return {
        "schema": "tlog-s57-battery-v1",
        "backend": backend,
        "status": "AVAILABLE_DESCRIPTIVE" if allowed else "REFUSED_PREFLIGHT",
        "n_raw": len(a),
        "time_contract": tc,
        "backend_preflight": backend_status,
        "fields": fields,
        "preflight": {k: v for k, v in info.items() if k != "array"},
        "warnings": (
            ["ORDER_NOT_DECLARED"]
            if order == "undeclared"
            else (
                ["ORDER_DEPENDENT_VALUES_NOT_TEMPORALLY_QUALIFIED"]
                if order == "unordered"
                else []
            )
        ),
        "physical_qualification": "NOT_ESTABLISHED",
        "registry_count": len(fields),
        "historical_values_preserved": allowed,
        "classes_aggregated": False,
    }


def s57_qualified_cli(argv, mode):
    p = argparse.ArgumentParser(
        description=f"TLog {VERSION}: technical qualification only",
        allow_abbrev=False,
    )
    p.add_argument("--input", required=True)
    p.add_argument("--column", required=True)
    p.add_argument("--output")
    p.add_argument("--backend", choices=("native", "f3"), default="native")
    p.add_argument("--resolution", type=float)
    p.add_argument(
        "--order",
        choices=("undeclared", "ordered_time", "unordered"),
        default="undeclared",
    )
    p.add_argument("--dt", type=float)
    p.add_argument("--clock-provenance")
    if mode == "growth":
        for name in ("m", "tau", "theiler", "horizon"):
            p.add_argument("--" + name, type=int)
    else:
        p.add_argument("--d2-method", choices=("A2", "D"), default="A2")
        p.add_argument("--m-embed", type=int, default=6)
        p.add_argument("--tau-override", type=int)
    q = p.parse_args(argv)
    opts = vars(q).copy()
    for k in ("input", "column", "output"):
        opts.pop(k)
    try:
        s46_protect_paths(p, [q.input], [q.output])
        data, names, _, _, _, ingestion = s46_input_table(
            q.input, columns=[q.column]
        )
        out = (
            s57_qualified_growth if mode == "growth" else s57_qualified_battery
        )(data[:, 0], **opts)
        out["selected_column"] = names[0]
        out["ingestion"] = ingestion
        s46_write_json(out, q.output, q.input)
        return 0
    except (
        ValueError,
        TypeError,
        RuntimeError,
        OSError,
        OverflowError,
        _s46_csv.Error,
    ) as e:
        p.error(str(e))


def s57_qualification_selftest():
    x = np.random.default_rng(570000).normal(size=140)
    a = s57_qualified_growth(x)
    b = s57_qualified_growth(x, backend="f3")
    c = s57_qualified_battery(x)
    raw = estimator_battery(x)
    checks = {
        "native_growth_parity": a["value_per_step"] == max_lyapunov(x),
        "f3_growth_parity": b["value_per_step"]
        == _finite(f3_max_lyapunov_rosenstein(x)),
        "battery_parity": all(
            v["value"] == raw[k] for k, v in c["fields"].items()
        ),
        "d2_replay_exact": c["fields"]["CorrelationD2"]["known_support"][
            "actual_value_match"
        ],
        "no_time_for_unordered": s57_qualified_growth(x, order="unordered")[
            "status"
        ]
        == "REFUSED_UNORDERED",
        "gap_refused": s57_qualified_growth(np.r_[x, np.nan])["status"]
        == "REFUSED_PREFLIGHT",
        "resolution_refused": s57_qualified_growth(x, resolution=100)["status"]
        == "REFUSED_PREFLIGHT",
        "category_has_distinct_kind": c["fields"]["SpectralRegime"]["kind"]
        == "categorical",
        "fixed_support": a["geometry"]["intersection_count"]
        <= a["geometry"]["pairs_followed"],
        "full_seal": s55_full_file_seal(pathlib.Path(__file__).read_bytes())[
            "verified"
        ],
    }
    return {
        "tests": checks,
        "passed": sum(checks.values()),
        "total": len(checks),
        "all_passed": all(checks.values()),
    }


# === END TLOG 16 S57_QUALIFICATION_METROLOGIQUE ===

# === BEGIN TLOG 17 S57_SUPPORT_MULTI_FLUX ===
# S57-D: exact support and acquisition bookkeeping; no classifier or causal inference.
import math as _s57_mf_math
import re as _s57_mf_re
from collections.abc import Mapping as _s57_mf_Mapping
from fractions import Fraction as _s57_mf_Fraction
from typing import Any as _s57_mf_Any
import numpy as _s57_mf_np

_S57_MF_TIME_SCALE = {
    k: _s57_mf_Fraction(v)
    for k, v in (
        ("ns", "1/1000000000"),
        ("us", "1/1000000"),
        ("ms", "1/1000"),
        ("s", 1),
        ("min", 60),
        ("h", 3600),
    )
}
_S57_MF_ALLOWED = frozenset(
    {
        "name",
        "group",
        "unit",
        "values",
        "n",
        "ordered",
        "timestamps",
        "timestamp_unit",
        "sample_ids",
        "acquisition_id",
        "acquired_count",
        "clock_id",
    }
)


def _s57_mf_int(value: _s57_mf_Any, name: str, minimum: int = 0) -> int:
    """Validate an integer without accepting bool or silently coercing floats."""
    if isinstance(value, (bool, _s57_mf_np.bool_)) or not isinstance(
        value, (int, _s57_mf_np.integer)
    ):
        raise ValueError(f"{name}: integer required")
    result = int(value)
    if not minimum <= result <= 2**53:
        raise ValueError(f"{name}: must be in [{minimum}, 2**53]")
    return result


def _s57_mf_text(
    value: _s57_mf_Any, name: str, optional: bool = False
) -> str | None:
    """Require explicit bounded identifiers; preserve spelling."""
    if value is None and optional:
        return None
    if not isinstance(value, str) or not value.strip() or len(value) > 4096:
        raise ValueError(f"{name}: nonempty string required")
    return value


def _s57_mf_list(value: _s57_mf_Any, name: str, limit: int) -> list:
    """Copy a one-dimensional list, tuple, or NumPy vector without flattening."""
    if isinstance(value, _s57_mf_np.ndarray):
        if value.ndim != 1:
            raise ValueError(f"{name}: one-dimensional vector required")
    elif not isinstance(value, (list, tuple)):
        raise ValueError(f"{name}: list or one-dimensional vector required")
    if len(value) > limit:
        raise ValueError(f"{name}: resource limit exceeded")
    return list(value)


def _s57_mf_value(value: _s57_mf_Any) -> int | float | None:
    """Keep finite numeric values and explicit missing rows; do not impute."""
    if value is None:
        return None
    if isinstance(value, (bool, _s57_mf_np.bool_)):
        raise ValueError("values: boolean is not a numerical observation")
    if isinstance(value, (int, _s57_mf_np.integer)):
        v = int(value)
        if abs(v).bit_length() > 1024:
            raise ValueError(
                "values: integer magnitude exceeds supported range"
            )
        return v
    if isinstance(value, (float, _s57_mf_np.floating)):
        if isinstance(value, _s57_mf_np.floating) and value.dtype.itemsize > 8:
            raise ValueError(
                "values: floating format wider than binary64 unsupported"
            )
        v = float(value)
        if _s57_mf_math.isnan(v):
            return None
        if not _s57_mf_math.isfinite(v):
            raise ValueError("values: infinite observation")
        return v
    raise ValueError("values: numeric or None required")


def _s57_mf_time(value: _s57_mf_Any, unit: str) -> _s57_mf_Fraction:
    """Convert into exact rational seconds, never converting integer ns to float."""
    if isinstance(value, (bool, _s57_mf_np.bool_)):
        raise ValueError("timestamps: bool is not a timestamp")
    if isinstance(value, (int, _s57_mf_np.integer)):
        v = int(value)
        if abs(v).bit_length() > 512:
            raise ValueError(
                "timestamps: integer magnitude exceeds supported range"
            )
        f = _s57_mf_Fraction(v)
    else:
        if isinstance(value, (float, _s57_mf_np.floating)):
            if (
                isinstance(value, _s57_mf_np.floating)
                and value.dtype.itemsize > 8
            ):
                raise ValueError(
                    "timestamps: floating format wider than binary64 unsupported"
                )
            if (
                not _s57_mf_math.isfinite(float(value))
                or abs(float(value)) > 2**53
            ):
                raise ValueError(
                    "timestamps: float range unsafe; supply exact integer or decimal string"
                )
            value = str(value)
        if (
            not isinstance(value, str)
            or len(value) > 160
            or not _s57_mf_re.fullmatch(
                r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]{1,3})?",
                value,
            )
        ):
            raise ValueError(
                "timestamps: exact decimal string or finite safe float required"
            )
        exp = _s57_mf_re.search(r"[eE]([+-]?[0-9]+)$", value)
        if exp and abs(int(exp.group(1))) > 150:
            raise ValueError("timestamps: exponent exceeds supported range")
        try:
            f = _s57_mf_Fraction(value)
        except (ValueError, ZeroDivisionError, OverflowError) as exc:
            raise ValueError("timestamps: invalid decimal") from exc
    return f * _S57_MF_TIME_SCALE[unit]


def _s57_mf_key(key: str | _s57_mf_Fraction) -> str:
    """Render a canonical key. Fractions are seconds, not binary floats."""
    return str(key)


def _s57_mf_flux(raw: _s57_mf_Mapping, limit: int) -> dict:
    """Validate one flux; retain input slots and separate keys and values."""
    if not isinstance(raw, _s57_mf_Mapping) or not set(raw).issubset(
        _S57_MF_ALLOWED
    ):
        raise ValueError("flux: unknown fields or non-mapping")
    if "name" not in raw or "values" not in raw:
        raise ValueError("flux: name and values required")
    name = _s57_mf_text(raw["name"], "name")
    vals = [
        _s57_mf_value(v) for v in _s57_mf_list(raw["values"], "values", limit)
    ]
    n = len(vals)
    if "n" in raw and _s57_mf_int(raw["n"], "n") != n:
        raise ValueError("n: inconsistent with supplied slots")
    acquired = _s57_mf_int(raw.get("acquired_count", n), "acquired_count", n)
    ordered = raw.get("ordered", False)
    if not isinstance(ordered, (bool, _s57_mf_np.bool_)):
        raise ValueError("ordered: boolean required")
    ordered = bool(ordered)
    has_t = raw.get("timestamps") is not None
    has_id = raw.get("sample_ids") is not None
    if "timestamp_unit" in raw and not has_t:
        raise ValueError("timestamp_unit: timestamps required")
    if "clock_id" in raw and raw["clock_id"] is not None and not has_t:
        raise ValueError("clock_id requires timestamps")
    clock_id = _s57_mf_text(raw.get("clock_id"), "clock_id", True)
    if has_t and has_id:
        raise ValueError("timestamps and sample_ids are mutually exclusive")
    if ordered and not has_t:
        raise ValueError(
            "ordered=True requires numeric timestamps; row index is not time"
        )
    keys = None
    time_float_count = 0
    timestamp_unit = None
    if has_t:
        timestamp_unit = raw.get("timestamp_unit")
        if (
            not isinstance(timestamp_unit, str)
            or timestamp_unit not in _S57_MF_TIME_SCALE
        ):
            raise ValueError(
                "timestamp_unit: explicit ns/us/ms/s/min/h required"
            )
        ts = _s57_mf_list(raw["timestamps"], "timestamps", limit)
        if len(ts) != n:
            raise ValueError("timestamps length mismatch")
        keys = [_s57_mf_time(t, timestamp_unit) for t in ts]
        time_float_count = sum(
            isinstance(t, (float, _s57_mf_np.floating)) for t in ts
        )
        support = "TIMESTAMP"
    elif has_id:
        seq = _s57_mf_list(raw["sample_ids"], "sample_ids", limit)
        if len(seq) != n:
            raise ValueError("sample_ids length mismatch")
        keys = [_s57_mf_text(x, "sample_id") for x in seq]
        support = "SAMPLE_ID"
    else:
        support = "UNKEYED"
    if keys is not None and len(set(keys)) != len(keys):
        raise ValueError("support: duplicate keys create ambiguous pairing")
    if ordered and any(a >= b for a, b in zip(keys, keys[1:])):
        raise ValueError(
            "timestamps: strict increasing order required when declared ordered"
        )
    return {
        "name": name,
        "group": _s57_mf_text(raw.get("group", "default"), "group"),
        "unit": _s57_mf_text(raw.get("unit"), "unit", True),
        "ordered": ordered,
        "timestamp_unit": timestamp_unit,
        "clock_id": clock_id,
        "time_float_count": int(time_float_count),
        "acquisition_id": _s57_mf_text(
            raw.get("acquisition_id"), "acquisition_id", True
        ),
        "acquired_count": acquired,
        "acquired_count_declared": "acquired_count" in raw,
        "support": support,
        "keys": keys,
        "values": vals,
    }


def _s57_mf_flux_report(f: dict) -> dict:
    """Produce per-flux support and budget metadata without dropping rows."""
    keys, vals = f["keys"], f["values"]
    n = len(vals)
    valid_indices = [i for i, v in enumerate(vals) if v is not None]
    missing_indices = [i for i, v in enumerate(vals) if v is None]
    interval = None
    cadence = None
    if keys and f["support"] == "TIMESTAMP":
        interval = {
            "min": str(min(keys)),
            "max": str(max(keys)),
            "span": str(max(keys) - min(keys)),
            "unit": "s",
            "interpretation": "extent of supplied timestamps, not certified sampling exposure",
        }
        if f["ordered"] and len(keys) > 1:
            steps = [b - a for a, b in zip(keys, keys[1:])]
            cadence = {
                "min_step": str(min(steps)),
                "max_step": str(max(steps)),
                "regular_grid": min(steps) == max(steps),
                "unit": "s",
                "interpretation": "supplied ordered slots, not independence",
            }
    return {
        "name": f["name"],
        "group": f["group"],
        "unit": f["unit"],
        "ordered_declared": f["ordered"],
        "support_type": f["support"],
        "input_timestamp_unit": f["timestamp_unit"],
        "clock_id": f["clock_id"],
        "canonical_timestamp_unit": (
            "s" if f["support"] == "TIMESTAMP" else None
        ),
        "time_float_count": f["time_float_count"],
        "time_precision_note": "Exact integer/decimal unit conversion; float input interpreted as its decimal representation, no precision guarantee.",
        "support_keys_by_input_slot": (
            [str(k) for k in keys] if keys is not None else None
        ),
        "values_by_input_slot": list(vals),
        "valid_indices": valid_indices,
        "missing_indices": missing_indices,
        "n_supplied": n,
        "n_retained_valid": len(valid_indices),
        "n_missing": len(missing_indices),
        "n_acquired_declared_or_minimum": f["acquired_count"],
        "acquired_count_declared": f["acquired_count_declared"],
        "unrepresented_acquired_count": f["acquired_count"] - n,
        "acquisition_id": f["acquisition_id"],
        "timestamp_extent": interval,
        "ordered_cadence": cadence,
    }


def _s57_mf_budget(fluxes: list[dict]) -> dict:
    """Count only declared acquisition identity, never equate it to independence."""
    ids: dict[tuple[str, str], int] = {}
    conflicts = set()
    unavailable = []
    for f in fluxes:
        if f["acquisition_id"] is None or not f["acquired_count_declared"]:
            unavailable.append(f["name"])
        if f["acquisition_id"] is not None:
            k = (f["group"], f["acquisition_id"])
            count = f["acquired_count"]
            if k in ids and ids[k] != count:
                conflicts.add(k)
            ids[k] = count
    cross_group_reuse = sorted(
        {k[1] for k in ids if len({g for g, i in ids if i == k[1]}) > 1}
    )
    unique = (
        sum(ids.values())
        if not conflicts and not unavailable and not cross_group_reuse
        else None
    )
    return {
        "nominal_acquired_sum_or_minimum": sum(
            f["acquired_count"] for f in fluxes
        ),
        "all_acquired_counts_declared": all(
            f["acquired_count_declared"] for f in fluxes
        ),
        "supplied_slots_sum": sum(len(f["values"]) for f in fluxes),
        "valid_slots_sum": sum(
            sum(v is not None for v in f["values"]) for f in fluxes
        ),
        "declared_unique_acquisition_count": unique,
        "unique_budget_status": (
            "DECLARED_ID_BASED_NOT_INDEPENDENCE"
            if unique is not None
            else "UNRESOLVED_PROVENANCE_OR_COUNTS"
        ),
        "unresolved_fluxes": sorted(unavailable),
        "conflicting_declared_acquisitions": [
            {"group": g, "acquisition_id": i} for g, i in sorted(conflicts)
        ],
        "acquisition_ids_reused_across_groups": cross_group_reuse,
        "interpretation": "Nominal sums may count repeated views. Declared acquisition ID bookkeeping is not evidence of independent information or true cost.",
    }


def _s57_mf_diffs(left: list, right: list) -> dict:
    """Compute target-minus-control differences using exact rational arithmetic."""
    if not left:
        return {
            "status": "NO_COMMON_VALID_OBSERVATIONS",
            "orientation": "target_minus_control",
        }
    diffs = sorted(
        _s57_mf_Fraction(b) - _s57_mf_Fraction(a) for a, b in zip(left, right)
    )
    n = len(diffs)
    middle = (
        diffs[n // 2] if n % 2 else (diffs[n // 2 - 1] + diffs[n // 2]) / 2
    )
    summary = (diffs[0], diffs[-1], sum(diffs) / n, middle)
    try:
        values = [float(v) for v in summary]
        finite = all(
            _s57_mf_math.isfinite(v) and (v != 0 or q == 0)
            for v, q in zip(values, summary)
        )
    except (OverflowError, ValueError):
        finite = False
    base = {
        "orientation": "target_minus_control",
        "n": n,
        "n_positive": sum(v > 0 for v in diffs),
        "n_negative": sum(v < 0 for v in diffs),
        "n_zero": sum(v == 0 for v in diffs),
    }
    if not finite:
        return {
            **base,
            "status": "NONREPRESENTABLE_BINARY64",
            "min": None,
            "max": None,
            "mean": None,
            "median": None,
        }
    return {
        **base,
        "status": "DESCRIPTIVE_ONLY",
        "min": values[0],
        "max": values[1],
        "mean": values[2],
        "median": values[3],
    }


def _s57_mf_pair(left: dict, right: dict) -> dict:
    """Compare exact keys in one declared group and retain both sides and missing status."""
    a, b = left["keys"], right["keys"]
    va, vb = left["values"], right["values"]
    same_group = left["group"] == right["group"]
    timestamp_pair = left["support"] == right["support"] == "TIMESTAMP"
    clock_unknown = (
        timestamp_pair
        and left["clock_id"] is None
        and right["clock_id"] is None
    )
    clock_mismatch = timestamp_pair and left["clock_id"] != right["clock_id"]
    declared_alias = (
        same_group
        and left["acquisition_id"] is not None
        and left["acquisition_id"] == right["acquisition_id"]
    )
    out = {
        "control": left["name"],
        "target": right["name"],
        "orientation": "descriptive_control_to_target_not_causal",
        "same_group": same_group,
        "same_declared_acquisition": declared_alias,
        "clock_qualification": (
            "CLOCK_MISMATCH_OR_INCOMPLETE"
            if clock_mismatch
            else (
                "CLOCK_UNDECLARED"
                if clock_unknown
                else (
                    "DECLARED_SAME_CLOCK_NOT_INDEPENDENTLY_VERIFIED"
                    if timestamp_pair
                    else "NOT_APPLICABLE"
                )
            )
        ),
        "observation_units_match": left["unit"] is not None
        and left["unit"] == right["unit"],
        "pair_budget": _s57_mf_budget([left, right]),
        "ordered_time_declared_on_both": bool(
            same_group and left["ordered"] and right["ordered"]
        ),
        "independent_information": "NOT_ESTABLISHED",
        "physical_qualification": "NOT_ESTABLISHED",
        "common_keys": None,
        "common_valid_keys": None,
        "control_exclusive_valid_keys": None,
        "target_exclusive_valid_keys": None,
        "common_control_missing_keys": None,
        "common_target_missing_keys": None,
        "common_both_missing_keys": None,
        "control_only_keys": None,
        "target_only_keys": None,
        "common_key_count": None,
        "common_valid_count": None,
        "support_key_unit": None,
        "pair_rows": None,
        "control_exclusive_valid_count": None,
        "target_exclusive_valid_count": None,
        "signed_difference": {
            "status": "NO_QUALIFIED_ALIGNMENT",
            "orientation": "target_minus_control",
        },
    }
    if (
        not same_group
        or a is None
        or b is None
        or left["support"] != right["support"]
        or clock_mismatch
    ):
        reason = (
            "GROUP_MISMATCH"
            if not same_group
            else (
                "UNKEYED_NO_POSITIONAL_ALIGNMENT"
                if a is None or b is None
                else (
                    "SUPPORT_TYPE_MISMATCH"
                    if left["support"] != right["support"]
                    else "CLOCK_MISMATCH_OR_INCOMPLETE"
                )
            )
        )
        same_unkeyed_sequence = (
            same_group and a is None and b is None and va == vb
        )
        out["alignment_status"] = reason
        out["observation_relation"] = (
            "DECLARED_ALIAS_UNALIGNED"
            if declared_alias
            else (
                "UNKEYED_IDENTICAL_SEQUENCE_NO_ALIGNMENT"
                if same_unkeyed_sequence
                else "UNRESOLVED_OBSERVATION_RELATION"
            )
        )
        return out
    aa, bb = {k: i for i, k in enumerate(a)}, {k: i for i, k in enumerate(b)}
    sa, sb = set(aa), set(bb)
    common = sorted(sa & sb)
    only_a, only_b = sorted(sa - sb), sorted(sb - sa)
    both, missing_a, missing_b, missing_both = [], [], [], []
    pairs = []
    for k in common:
        i, j = aa[k], bb[k]
        ok_a, ok_b = va[i] is not None, vb[j] is not None
        if ok_a and ok_b:
            both.append(k)
        if not ok_a:
            missing_a.append(k)
        if not ok_b:
            missing_b.append(k)
        if not ok_a and not ok_b:
            missing_both.append(k)
        pairs.append(
            {
                "key": str(k),
                "control_index": i,
                "target_index": j,
                "control_valid": ok_a,
                "target_valid": ok_b,
            }
        )
    both_set = set(both)
    own_a = sorted(
        k for k in sa if va[aa[k]] is not None and k not in both_set
    )
    own_b = sorted(
        k for k in sb if vb[bb[k]] is not None and k not in both_set
    )

    def render(ks: list) -> list[str]:
        return [str(k) for k in ks]

    exact_duplicate = (
        bool(both)
        and sa == sb
        and all(va[aa[k]] == vb[bb[k]] for k in common)
        and left["unit"] == right["unit"]
    )
    if exact_duplicate and clock_unknown:
        relation = "EXACT_NUMERIC_CONTENT_UNQUALIFIED_CLOCK"
    elif exact_duplicate:
        relation = (
            "EXACT_OBSERVATION_DUPLICATE"
            if out["observation_units_match"]
            else "EXACT_NUMERIC_CONTENT_UNQUALIFIED_UNIT"
        )
    elif declared_alias:
        relation = "DECLARED_ALIAS_NONIDENTICAL_CONTENT"
    elif clock_unknown:
        relation = "NUMERIC_SUPPORT_UNQUALIFIED_CLOCK"
    elif not both and not own_a and not own_b:
        relation = "NO_USABLE_OBSERVATIONS"
    elif own_a or own_b:
        relation = "DISTINCT_VALID_SUPPORT_COMPLEMENT_CANDIDATE"
    else:
        relation = "NONIDENTICAL_OBSERVATIONS_INFORMATION_UNQUALIFIED"
    out.update(
        {
            "alignment_status": (
                "EXACT_NUMERIC_KEYS_CLOCK_UNDECLARED"
                if clock_unknown
                else "EXACT_KEYS_NO_INTERPOLATION"
            ),
            "observation_relation": relation,
            "support_key_unit": (
                "s"
                if left["support"] == "TIMESTAMP"
                else "group_scoped_sample_id"
            ),
            "common_keys": render(common),
            "common_valid_keys": render(both),
            "control_only_keys": render(only_a),
            "target_only_keys": render(only_b),
            "control_exclusive_valid_keys": render(own_a),
            "target_exclusive_valid_keys": render(own_b),
            "common_control_missing_keys": render(missing_a),
            "common_target_missing_keys": render(missing_b),
            "common_both_missing_keys": render(missing_both),
            "common_key_count": len(common),
            "common_valid_count": len(both),
            "control_exclusive_valid_count": len(own_a),
            "target_exclusive_valid_count": len(own_b),
            "pair_rows": pairs,
            "support_note": "Exclusive valid includes a valid observation where the other flux has a missing slot. Key serialization does not imply temporal causality.",
        }
    )
    if clock_unknown:
        out["signed_difference"] = {
            "status": "CLOCK_UNDECLARED",
            "orientation": "target_minus_control",
        }
    elif not out["observation_units_match"]:
        reason = (
            "UNDECLARED_VALUE_UNIT"
            if left["unit"] is None or right["unit"] is None
            else "INCOMPATIBLE_VALUE_UNIT"
        )
        out["signed_difference"] = {
            "status": reason,
            "orientation": "target_minus_control",
        }
    else:
        out["signed_difference"] = _s57_mf_diffs(
            [va[aa[k]] for k in both], [vb[bb[k]] for k in both]
        )
    return out


def s57_multiflux_contract(
    fluxes: list[dict] | tuple[dict, ...],
    *,
    pairs: list[list[str]] | tuple[tuple[str, str], ...] | None = None,
    max_points: int = 100000,
    max_pairs: int = 256,
) -> dict:
    """Inspect multi-flux support without interpolation, imputation, or causal inference.

    Each mapping has a globally unique name and one-dimensional values. Optional
    group, unit, n, acquired_count, acquisition_id, ordered, and either timestamps
    with explicit timestamp_unit (ns/us/ms/s/min/h) and optional clock_id or unique sample_ids describe
    acquisition. Timestamps use exact rational seconds; floating values expose
    decimal representations only. Values are finite integers/floats or missing.
    Counts are supplied-slot based unless acquired count is declared. All inputs
    validated atomically. No row-index alignment, training, or adaptive selection. Clock identifiers
    must match for declared common time; absent clocks give unqualified numeric-key
    coincidence only, never a signed difference.
    Default pairs are every ordered pair within one group.
    """
    point_limit = _s57_mf_int(max_points, "max_points", 1)
    pair_limit = _s57_mf_int(max_pairs, "max_pairs", 1)
    if point_limit > 1000000 or pair_limit > 4096:
        raise ValueError("resource limit exceeds supported ceiling")
    raw = _s57_mf_list(fluxes, "fluxes", min(1024, point_limit))
    if not raw:
        raise ValueError("fluxes: at least one flux required")
    parsed = []
    total = 0
    for f in raw:
        item = _s57_mf_flux(f, point_limit - total)
        total += len(item["values"])
        parsed.append(item)
    index = {f["name"]: f for f in parsed}
    if len(index) != len(parsed):
        raise ValueError("flux names must be globally unique")
    if pairs is None:
        requested = []
        for a in parsed:
            for b in parsed:
                if a is not b and a["group"] == b["group"]:
                    if len(requested) >= pair_limit:
                        raise ValueError(
                            "default pair count exceeds max_pairs; request explicit subset"
                        )
                    requested.append((a["name"], b["name"]))
    else:
        requested = []
        for pair in _s57_mf_list(pairs, "pairs", pair_limit):
            if not isinstance(pair, (list, tuple)) or len(pair) != 2:
                raise ValueError("pairs: each pair must be [control,target]")
            a, b = (_s57_mf_text(v, "pair name") for v in pair)
            if a == b or a not in index or b not in index:
                raise ValueError("pairs: distinct known flux names required")
            requested.append((a, b))
        if len(set(requested)) != len(requested):
            raise ValueError("duplicate requested orientation")
    if sum(
        len(index[a]["values"]) + len(index[b]["values"]) for a, b in requested
    ) > max(2 * point_limit, 1000000):
        raise ValueError(
            "pair support output bound exceeded; request fewer pairs"
        )
    group_order = list(dict.fromkeys(f["group"] for f in parsed))
    return {
        "schema": "S57_MULTIFLUX_SUPPORT_V1",
        "status": "DESCRIPTIVE_CONTRACT_ONLY",
        "physical_qualification": "NOT_ESTABLISHED",
        "causal_qualification": "NOT_ESTABLISHED",
        "adaptive_acquisition": "NOT_PERFORMED",
        "n_fluxes": len(parsed),
        "n_groups": len(group_order),
        "n_pairs": len(requested),
        "budget": _s57_mf_budget(parsed),
        "group_budgets": {
            g: _s57_mf_budget([f for f in parsed if f["group"] == g])
            for g in group_order
        },
        "fluxes": [_s57_mf_flux_report(f) for f in parsed],
        "pairs": [_s57_mf_pair(index[a], index[b]) for a, b in requested],
    }


def s57_multiflux_selftest() -> dict:
    """Deterministic lightweight software fixtures; no scientific detector validation."""
    results: list[dict] = []

    def ck(name: str, valid: bool) -> None:
        results.append({"name": name, "passed": bool(valid)})

    def refuse(name: str, fluxes: list, **options: _s57_mf_Any) -> None:
        try:
            s57_multiflux_contract(fluxes, **options)
        except ValueError:
            ck(name, True)
        else:
            ck(name, False)

    epoch = 10**18
    a = {
        "name": "a",
        "values": [1, None, 3],
        "timestamps": [epoch, epoch + 1, epoch + 2],
        "timestamp_unit": "ns",
        "ordered": True,
        "clock_id": "clock",
        "unit": "V",
        "acquisition_id": "source",
        "acquired_count": 4,
    }
    b = {
        "name": "b",
        "values": [5, 7, None],
        "timestamps": [str(epoch + 1), str(epoch + 2), str(epoch + 3)],
        "timestamp_unit": "ns",
        "ordered": True,
        "clock_id": "clock",
        "unit": "V",
        "acquisition_id": "other",
        "acquired_count": 3,
    }
    r = s57_multiflux_contract([a, b])
    p, q = r["pairs"]
    ck(
        "exact_epoch_ns",
        r["fluxes"][0]["ordered_cadence"]["min_step"] == "1/1000000000",
    )
    ck(
        "support_exact",
        p["common_key_count"] == 2
        and p["common_valid_count"] == 1
        and p["control_exclusive_valid_count"] == 1
        and p["target_exclusive_valid_count"] == 1,
    )
    ck(
        "missing_slot_retained",
        r["fluxes"][0]["values_by_input_slot"] == [1, None, 3]
        and r["fluxes"][0]["missing_indices"] == [1],
    )
    ck(
        "orientation_reversal",
        p["signed_difference"]["mean"] == 4
        and q["signed_difference"]["mean"] == -4,
    )
    ck(
        "budget",
        r["budget"]["declared_unique_acquisition_count"] == 7
        and r["budget"]["valid_slots_sum"] == 4,
    )
    s = s57_multiflux_contract([a, {**a, "name": "c"}])
    ck(
        "duplicate",
        s["pairs"][0]["observation_relation"] == "EXACT_OBSERVATION_DUPLICATE"
        and s["budget"]["declared_unique_acquisition_count"] == 4,
    )
    ck(
        "clock_mismatch",
        s57_multiflux_contract([a, {**b, "clock_id": "other"}])["pairs"][0][
            "common_keys"
        ]
        is None,
    )
    ck(
        "unknown_clock",
        s57_multiflux_contract(
            [{**a, "clock_id": None}, {**b, "clock_id": None}]
        )["pairs"][0]["signed_difference"]["status"]
        == "CLOCK_UNDECLARED",
    )
    ck(
        "unit_mismatch",
        s57_multiflux_contract([a, {**b, "unit": "mV"}])["pairs"][0][
            "signed_difference"
        ]["status"]
        == "INCOMPATIBLE_VALUE_UNIT",
    )
    refuse("ambiguous_time", [{**a, "timestamps": [epoch, epoch, epoch + 2]}])
    refuse("bad_order", [{**a, "timestamps": [epoch + 1, epoch, epoch + 2]}])
    refuse(
        "unsafe_float",
        [
            {
                **a,
                "timestamps": [
                    float(epoch),
                    float(epoch + 1),
                    float(epoch + 2),
                ],
            }
        ],
    )
    refuse("mismatched_lengths", [{**a, "timestamps": [epoch]}])
    refuse("bool_measurement", [{**a, "values": [1, True, 3]}])
    refuse("nonfinite_infinity", [{**a, "values": [1, float("inf"), 3]}])
    u = s57_multiflux_contract(
        [{"name": "a", "values": [1, 2]}, {"name": "b", "values": [1, 2]}]
    )
    ck("no_positional_alignment", u["pairs"][0]["common_keys"] is None)
    ck(
        "no_causal_promotion",
        r["causal_qualification"] == "NOT_ESTABLISHED"
        and r["physical_qualification"] == "NOT_ESTABLISHED",
    )
    passed = sum(int(t["passed"]) for t in results)
    return {
        "name": "S57_MULTIFLUX_SUPPORT_V1",
        "passed": passed,
        "total": len(results),
        "all_passed": passed == len(results),
        "checks": results,
        "physical_qualification": "NOT_ESTABLISHED",
    }


def s57_multiflux_cli(argv):
    """Strict JSON ingestion and atomic distinct output."""
    p = argparse.ArgumentParser(
        description=f"TLog {VERSION}: multi-flux support, no inference",
        allow_abbrev=False,
    )
    p.add_argument("--input", required=True)
    p.add_argument("--output")
    q = p.parse_args(argv)
    from decimal import Decimal

    def reject_constant(s):
        raise ValueError(f"Nonstandard JSON constant: {s}")

    def no_duplicate_keys(items):
        d = {}
        for k, v in items:
            if k in d:
                raise ValueError(f"Duplicate JSON key: {k}")
            d[k] = v
        return d

    try:
        s46_protect_paths(p, [q.input], [q.output])
        path = pathlib.Path(q.input)
        if path.stat().st_size > 64 * 1024 * 1024:
            raise ValueError("JSON input exceeds 64 MiB")
        with path.open("r", encoding="utf-8") as f:
            data = json.load(
                f,
                object_pairs_hook=no_duplicate_keys,
                parse_constant=reject_constant,
                parse_float=Decimal,
            )
        if (
            not isinstance(data, dict)
            or "fluxes" not in data
            or set(data) - {"fluxes", "pairs", "max_points", "max_pairs"}
        ):
            raise ValueError(
                "Expected fluxes and optional pairs/max_points/max_pairs"
            )
        # Keep raw decimal tokens exact for timestamps, including fractional
        # seconds at large epochs. Measurements retain binary64 semantics;
        # decimal-valued integers/flags remain invalid under the API contract.
        if isinstance(data["fluxes"], list):
            for flux in data["fluxes"]:
                if not isinstance(flux, dict):
                    continue
                if isinstance(flux.get("timestamps"), list):
                    flux["timestamps"] = [
                        str(v) if isinstance(v, Decimal) else v
                        for v in flux["timestamps"]
                    ]
                if isinstance(flux.get("values"), list):
                    vals = []
                    for v in flux["values"]:
                        if isinstance(v, Decimal):
                            binary = float(v)
                            if not math.isfinite(binary) or (
                                binary == 0 and v != 0
                            ):
                                raise ValueError(
                                    "Measurement outside representable binary64 range"
                                )
                            vals.append(binary)
                        else:
                            vals.append(v)
                    flux["values"] = vals
        out = s57_multiflux_contract(**data)
        s46_write_json(out, q.output, q.input)
        return 0
    except (ValueError, TypeError, RuntimeError, OSError, OverflowError) as e:
        p.error(str(e))


# === END TLOG 17 S57_SUPPORT_MULTI_FLUX ===

# === BEGIN TLOG 18 S61_CONTRATS_PROSPECTIFS ===
# S61-B static extension — insert before module's final __main__ guard.
# No runtime imports of another monolith; all historical functions resolved in this module.
from decimal import Decimal as _s61_Decimal
from fractions import Fraction as _s61_Fraction


def _s61_fraction(v, name):
    if isinstance(v, (bool, np.bool_)) or not isinstance(
        v, (str, int, float, np.integer, np.floating, _s61_Decimal)
    ):
        raise ValueError(f"{name}: finite decimal number required")
    try:
        d = _s61_Decimal(str(v))
        if not d.is_finite():
            raise ValueError
        # Bound decimal token complexity and reject pathological exponents.
        if len(d.as_tuple().digits) > 100 or abs(d.as_tuple().exponent) > 1000:
            raise ValueError
        return _s61_Fraction(d)
    except (ValueError, ArithmeticError, OverflowError):
        raise ValueError(
            f"{name}: finite represented decimal required"
        ) from None


def _s61_select(values, cutoff, order):
    """Select before numeric conversion; suffix objects are not read or validated."""
    if not isinstance(values, (list, tuple, np.ndarray)):
        raise ValueError("values: 1D list/tuple/ndarray required")
    if isinstance(values, np.ndarray) and values.ndim != 1:
        raise ValueError("values: 1D required")
    if cutoff is not None:
        if order != "ordered_time":
            raise ValueError("cutoff requires ordered_time")
        end = s55_int(cutoff, "cutoff", 1, len(values))
        selected = values[:end]
        scope = "EXPLICIT_CUTOFF"
    else:
        end = len(values)
        selected = values
        scope = "RETROSPECTIVE_FULL_INPUT"
    if end > 1000000:
        raise ValueError("selected support exceeds 1000000 slots")
    raw = []
    for v in selected:
        if v is None:
            raw.append(float("nan"))
            continue
        if isinstance(v, (bool, np.bool_)) or not isinstance(
            v, (int, float, np.integer, np.floating, _s61_Decimal)
        ):
            raise ValueError("selected slots must be numeric or null")
        try:
            q = float(v)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("selected measurement outside binary64") from None
        if isinstance(v, _s61_Decimal) and (
            not math.isfinite(q) or (q == 0 and v != 0)
        ):
            raise ValueError("selected decimal measurement outside binary64")
        if isinstance(v, (int, np.integer)) and not math.isfinite(q):
            raise ValueError("selected integer outside binary64")
        raw.append(q)
    return np.asarray(raw, dtype=float), {
        "scope": scope,
        "start_index": 0,
        "end_index_exclusive": end,
        "n_selected_slots": end,
        "suffix_numeric_conversion": (
            "NOT_PERFORMED" if cutoff is not None else "NOT_APPLICABLE"
        ),
        "interpretation": (
            "PREPROCESSING_RESTRICTED_TO_SELECTED_PREFIX"
            if cutoff is not None
            else "RETROSPECTIVE_NO_FUTURE_EXCLUSION"
        ),
        "causal_qualification": "NOT_ESTABLISHED",
        "physical_qualification": "NOT_ESTABLISHED",
    }


def _s61_window(samples, duration, dt, order, clock):
    if samples is not None and duration is not None:
        raise ValueError("choose only one Theiler unit")
    if samples is None and duration is None:
        return {"mode": "HISTORICAL_DEFAULT_UNCHANGED", "samples": None}
    if order != "ordered_time":
        raise ValueError("explicit Theiler requires ordered_time")
    if duration is not None:
        if dt is None or not isinstance(clock, str) or not clock.strip():
            raise ValueError(
                "physical Theiler requires dt and clock provenance"
            )
        d = _s61_fraction(duration, "theiler_time")
        t = _s61_fraction(dt, "dt")
        if d < 0 or t <= 0:
            raise ValueError(
                "Theiler duration nonnegative, dt positive required"
            )
        count = int(d // t)
        return {
            "mode": "EXPLICIT_PHYSICAL_DURATION",
            "samples": count,
            "duration_exact": str(d),
            "dt_exact": str(t),
            "realized_grid_duration_exact": str(count * t),
            "unit": "same_as_declared_dt",
            "exclusion": "abs_start_index_difference_times_dt <= requested_duration",
            "clock_verified": False,
        }
    count = s55_int(samples, "theiler_samples", 0, 10**18)
    return {
        "mode": "EXPLICIT_SAMPLE_STEPS",
        "samples": count,
        "exclusion": "abs_start_index_difference <= samples",
        "clock_verified": False,
    }


def _s61_native_neighbors(c, starts, w, which):
    """S60-M isolated native radius estimator variant on declared temporal support."""
    n, m = c.shape
    out = {
        "value": None,
        "status": "NON_ESTIMABLE_SUPPORT",
        "n_vectors": n,
        "m": m,
        "theiler_samples": w,
        "eligible_neighborhoods": 0,
        "positive_neighborhoods": 0,
    }
    if n < 20 or m < 1 or not np.isfinite(c).all() or w >= n - 1:
        return out
    if n > 4096:
        out["status"] = "REFUSED_RESOURCE_BOUND"
        return out
    span = float(np.max(np.ptp(c, axis=0)))
    if not math.isfinite(span) or span <= 0:
        return out
    if span < 1e-100 or span > 1e100:
        q = (c - c[0]) / span
        floor = 64 * np.finfo(float).eps
    else:
        q = c
        floor = 64 * np.finfo(float).eps * span
    d, j = cKDTree(q).query(q, k=n)
    allowed = np.abs(starts[j] - starts[:, None]) > w
    k = 2 if which == "TwoNN" else min(10, n - 2)
    ix = np.argsort(~allowed, axis=1, kind="stable")[:, :k]
    r = np.take_along_axis(d, ix, axis=1)
    r = np.where(np.take_along_axis(allowed, ix, axis=1), r, np.inf)
    ok = np.isfinite(r).all(axis=1) & (r[:, 0] > floor)
    if which == "TwoNN":
        ok &= r[:, 1] > r[:, 0]
        out["eligible_neighborhoods"] = int(ok.sum())
        out["positive_neighborhoods"] = int(ok.sum())
        if ok.sum() < 15:
            return out
        v = np.sort(np.log(r[ok, 1] / r[ok, 0]))
        N = len(v)
        keep = max(10, int(round(0.9 * N)))
        a = v[:keep]
        den = float(np.sum(a * a))
        if den <= 1e-12:
            return out
        value = float(
            np.sum(a * (-np.log(1 - np.arange(1, keep + 1) / (N + 1)))) / den
        )
        if value > 4 * m and float(np.median(v)) < math.log(2) / (4 * m):
            out["status"] = "NON_ESTIMABLE_NEAR_REGULAR_AMBIENT_CONFLICT"
            return out
    else:
        out["eligible_neighborhoods"] = int(ok.sum())
        if ok.sum() < 10:
            return out
        logs = np.log(r[ok, -1, None] / r[ok, :-1])
        iv = np.mean(logs, axis=1)
        pos = np.isfinite(iv) & (
            iv
            > 64
            * np.finfo(float).eps
            * np.maximum(1, np.max(abs(logs), axis=1))
        )
        out["positive_neighborhoods"] = int(pos.sum())
        if pos.sum() < 5 or 2 * pos.sum() <= len(iv):
            return out
        value = float(np.median(1 / iv[pos]))
        if value > 4 * m and float(np.median(iv[pos])) < 1 / (4 * m):
            out["status"] = "NON_ESTIMABLE_NEAR_EQUIDISTANT_AMBIENT_CONFLICT"
            return out
    if math.isfinite(value) and value > 0:
        out.update(value=value, status="AVAILABLE_DESCRIPTIVE")
    return out


def _s61_sample_variant(a, backend, w):
    """Count with immutable source-slot starts, historical branch template conventions."""
    z = _zscore(a) if backend == "native" else f3_zscore_1d(a)
    if backend == "native":
        y = z[:400]
        stride = 1
        floor = 1e-12
    else:
        stride = max(1, int(math.ceil(len(z) / 320)))
        y = z[::stride]
        floor = f3_EPS
    n = len(y)
    r = 0.2 * float(np.std(y))
    out = {
        "value": None,
        "status": "NON_ESTIMABLE_SUPPORT",
        "theiler_samples": w,
        "stride_raw_slots": stride,
        "n_retained": n,
        "max_retained_index": (n - 1) * stride if n else None,
        "radius": _finite(r),
        "counts": {},
    }
    if n < (12 if backend == "native" else 24):
        return out
    if not math.isfinite(r) or r <= floor:
        out["status"] = "REFUSED_UNRESOLVED_RADIUS"
        return out
    for dim in (2, 3):
        N = n - dim + (1 if backend == "native" else 0)
        if N < 2:
            return out
        v = np.column_stack([y[i : i + N] for i in range(dim)])
        pairs = cKDTree(v).query_pairs(r, p=np.inf, output_type="ndarray")
        count = (
            int(np.sum((pairs[:, 1] - pairs[:, 0]) * stride > w))
            if len(pairs)
            else 0
        )
        q = w // stride
        eligible = (N - q - 1) * (N - q) // 2 if N > q + 1 else 0
        out["counts"][str(dim)] = {
            "matches": count,
            "eligible_pairs": eligible,
            "n_templates": N,
        }
    B = out["counts"]["2"]["matches"]
    A = out["counts"]["3"]["matches"]
    if (
        not B
        or (not A and backend == "native")
        or out["counts"]["3"]["eligible_pairs"] == 0
    ):
        return out
    out.update(
        value=_finite(-math.log((A if A else 0.5) / B)),
        status="AVAILABLE_DESCRIPTIVE",
        zero_match_fallback=bool(A == 0),
    )
    return out


def _s61_variants(
    a, backend, w, resolution, m_embed, tau_override, order, dt, clock
):
    if w >= len(a) - 1:
        return {
            k: {
                "value": None,
                "status": "NON_ESTIMABLE_EMPTY_TEMPORAL_SUPPORT",
                "theiler_samples": w,
            }
            for k in ("TwoNN", "LevinaBickel", "SampleEn", "MaxLyapunov")
        }
    z = _zscore(a) if backend == "native" else f3_zscore_1d(a)
    result = {}
    if backend == "native":
        for key, target in (("TwoNN", 6), ("LevinaBickel", 8)):
            mm, tt = _choose_embed_params(z, m_target=target)
            c, starts = takens_embedding(z, mm, tt)
            v = _s61_native_neighbors(c, starts, w, key)
            v["tau"] = tt
            result[key] = v
        growth = s57_qualified_growth(
            a,
            backend="native",
            resolution=resolution,
            theiler=w,
            order=order,
            dt=dt,
            clock_provenance=clock,
        )
    else:
        tau = (
            int(tau_override)
            if tau_override is not None
            else max(1, min(f3_estimate_delay_lag(z, 12), 10))
        )
        c2, m2, t2 = f3_takens_embed(z, max(2, min(m_embed, 6)), tau)
        c3, m3, t3 = f3_takens_embed(z, max(2, min(m_embed, 8)), tau)
        _, stride2 = f3_subsample_cloud(c2, 420)
        _, stride3 = f3_subsample_cloud(c3, 420)
        t = _finite(f3_twonn_dimension(c2, w))
        result["TwoNN"] = {
            "value": t,
            "status": (
                "AVAILABLE_DESCRIPTIVE"
                if t is not None
                else "NON_ESTIMABLE_SUPPORT"
            ),
            "m": m2,
            "tau": t2,
            "n_vectors": len(c2),
            "stride_raw_slots": stride2,
            "theiler_samples": w,
        }
        d = s47_f3_levina_bickel_detail(
            c3, k=min(10, max(4, len(c3) // 10)), theiler=w
        )
        result["LevinaBickel"] = {
            **d,
            "m": m3,
            "tau": t3,
            "n_vectors": len(c3),
            "stride_raw_slots": stride3,
            "theiler_samples": w,
        }
        growth = s57_qualified_growth(
            z,
            backend="f3",
            m=min(5, c3.shape[1]),
            tau=t3,
            theiler=w,
            order=order,
            dt=dt,
            clock_provenance=clock,
        )
    result["SampleEn"] = _s61_sample_variant(a, backend, w)
    result["MaxLyapunov"] = {
        **growth,
        "value": growth["value_per_step"],
        "theiler_samples": w,
    }
    return result


def s61_prospective_analyze(
    values,
    *,
    cutoff=None,
    route="battery",
    backend=None,
    order="undeclared",
    dt=None,
    clock_provenance=None,
    resolution=None,
    theiler_samples=None,
    theiler_time=None,
    m_embed=6,
    tau_override=None,
    d2_method="A2",
    seed=0,
    B_boot=80,
    B_iaaft=99,
    B_perm=49,
    with_stress=True,
    fast=False,
    n_null=None,
):
    """Explicit prefix-local preparation; separate historical and experimental Theiler outputs.
    Cutoff is a count of supplied slots, not a timestamp or evidence of physical causality.
    """
    if route not in ("battery", "growth", "F1", "F2", "F3"):
        raise ValueError("invalid route")
    if backend is None:
        backend = "f3" if route == "F3" else "native"
    if backend not in ("native", "f3"):
        raise ValueError("invalid backend")
    if (route in ("F1", "F2") and backend != "native") or (
        route == "F3" and backend != "f3"
    ):
        raise ValueError("route/backend incompatible")
    tc = s57_time_contract(order, dt, clock_provenance)
    if resolution is not None:
        resolution = s55_finite_param(
            resolution, "resolution", 0, np.finfo(float).max
        )
    win = _s61_window(
        theiler_samples, theiler_time, dt, order, clock_provenance
    )
    if win["samples"] is not None and route not in ("battery", "growth"):
        raise ValueError(
            "explicit Theiler is not an option for F1/F2/F3 aggregate routes"
        )
    a, scope = _s61_select(values, cutoff, order)
    dt = tc["dt"]
    n = len(a)
    m_embed = s55_int(m_embed, "m_embed", 2, 8)
    if tau_override is not None:
        tau_override = s55_int(tau_override, "tau_override", 1, max(1, n))
    if d2_method not in ("A2", "D"):
        raise ValueError("invalid d2_method")
    if (
        backend == "native" and (m_embed != 6 or tau_override is not None)
    ) or (backend == "f3" and d2_method != "A2"):
        raise ValueError("incompatible estimator options")
    if route != "battery" and (m_embed != 6 or tau_override is not None):
        raise ValueError("embedding arguments apply only to battery")
    if route not in ("battery", "F2") and d2_method != "A2":
        raise ValueError("d2_method not used by route")
    seed = s55_int(seed, "seed", 0, 2**32 - 1)
    B_boot = s55_int(B_boot, "B_boot", 1, 10000)
    B_iaaft = s55_int(B_iaaft, "B_iaaft", 1, 10000)
    B_perm = s55_int(B_perm, "B_perm", 1, 10000)
    if n_null is not None:
        n_null = s55_int(n_null, "n_null", 1, 10000)
    if not isinstance(with_stress, bool) or not isinstance(fast, bool):
        raise ValueError("boolean options required")
    if route != "F2" and (
        B_boot != 80 or B_iaaft != 99 or B_perm != 49 or not with_stress
    ):
        raise ValueError("F2-only parameters")
    if route != "F3" and (fast or n_null is not None):
        raise ValueError("F3-only null parameters")
    out = {
        "schema": "tlog-s61-prospective-v1",
        "route": route,
        "backend": backend,
        "scope": scope,
        "time_contract": tc,
        "theiler": win,
        "physical_qualification": "NOT_ESTABLISHED",
        "causal_qualification": "NOT_ESTABLISHED",
        "status": "REFUSED_PREFLIGHT",
        "historical": None,
        "theiler_variants": None,
        "field_provenance": {},
    }
    if order == "unordered" and route != "battery":
        out["status"] = "REFUSED_UNORDERED"
        return clean_json(out)
    minlen = (
        20
        if backend == "native" and route in ("battery", "growth", "F1")
        else 40
    )
    info = prepare_series_with_continuity(a, minlen, resolution)
    out["preflight"] = {k: v for k, v in info.items() if k != "array"}
    if route == "battery":
        historical = s57_qualified_battery(
            a,
            backend=backend,
            resolution=resolution,
            d2_method=d2_method,
            m_embed=m_embed,
            tau_override=tau_override,
            order=order,
            dt=dt,
            clock_provenance=clock_provenance,
        )
        out["historical"] = historical
        out["status"] = historical["status"]
        for k, f in historical["fields"].items():
            prov = {
                "analysis_scope_start": 0,
                "analysis_scope_end_exclusive": n,
                "n_selected_slots": n,
                "known_support": f.get("known_support"),
                "status": f["status"],
                "temporal_qualification": f["temporal_qualification"],
                "n_eff_independent": None,
                "support_interpretation": "BOUND_ON_ALL_PREPARATION_NOT_EXACT_PER_FIELD_COUNT",
            }
            if k == "SampleEn" and historical["historical_values_preserved"]:
                step = (
                    1
                    if backend == "native"
                    else max(1, int(math.ceil(n / 320)))
                )
                count = (
                    min(n, 400)
                    if backend == "native"
                    else len(range(0, n, step))
                )
                prov["retained_value_positions"] = {
                    "start": 0,
                    "stride": step,
                    "n": count,
                    "end_index_inclusive": (
                        (count - 1) * step if count else None
                    ),
                    "preprocessing_scope_end_exclusive": n,
                }
            out["field_provenance"][k] = prov
        if (
            win["samples"] is not None
            and historical["historical_values_preserved"]
        ):
            out["theiler_variants"] = _s61_variants(
                a,
                backend,
                win["samples"],
                resolution,
                m_embed,
                tau_override,
                order,
                dt,
                clock_provenance,
            )
            out["theiler"][
                "interpretation"
            ] = "EXPLORATORY_SEPARATE_FIELDS_NOT_FED_TO_HISTORICAL_TRIANGULATION_OR_NULLS"
        return clean_json(out)
    if info["status"] != "ok" or (
        backend == "f3" and f3_input(a, 40)[1] != "OK"
    ):
        return clean_json(out)
    if route == "growth":
        historical = s57_qualified_growth(
            a,
            backend=backend,
            resolution=resolution,
            order=order,
            dt=dt,
            clock_provenance=clock_provenance,
        )
        out["historical"] = historical
        out["status"] = historical["status"]
        if win["samples"] is not None:
            w = win["samples"]
            variant = (
                {
                    "value_per_step": None,
                    "value": None,
                    "status": "NON_ESTIMABLE_EMPTY_TEMPORAL_SUPPORT",
                }
                if w >= n - 1
                else s57_qualified_growth(
                    a,
                    backend=backend,
                    resolution=resolution,
                    theiler=w,
                    order=order,
                    dt=dt,
                    clock_provenance=clock_provenance,
                )
            )
            out["theiler_variants"] = {
                "MaxLyapunov": {
                    **variant,
                    "value": variant["value_per_step"],
                    "theiler_samples": w,
                }
            }
        return clean_json(out)
    if route == "F1":
        historical = voie1(a, seed=seed, resolution=resolution)
    elif route == "F2":
        historical = voie2_series(
            a,
            seed=seed,
            B_boot=B_boot,
            B_iaaft=B_iaaft,
            B_perm=B_perm,
            with_stress=with_stress,
            d2_method=d2_method,
            jobs=1,
            resolution=resolution,
        )
    else:
        historical = f3_analyze(a, fast=fast, seed=seed, n_null=n_null)
    out["historical"] = historical
    out["status"] = "HISTORICAL_ROUTE_RETURNED_DESCRIPTIVE"
    out["field_provenance"] = {
        k: {
            "analysis_scope_start": 0,
            "analysis_scope_end_exclusive": n,
            "n_selected_slots": n,
            "known_support": "NOT_EXPORTED_BY_THIS_ROUTE_USE_BATTERY",
            "calculated_by_route": "NOT_ASSERTED",
            "n_eff_independent": None,
        }
        for k in V25_BATTERY_NAMES
    }
    return clean_json(out)


def s61_prospective_cli(argv):
    p = argparse.ArgumentParser(
        description="Prefix-local TLog analysis, no physical causal claim",
        allow_abbrev=False,
    )
    p.add_argument("--input", required=True)
    p.add_argument("--output")
    q = p.parse_args(argv)

    def pairs(items):
        d = {}
        for k, v in items:
            if k in d:
                raise ValueError("duplicate JSON key")
            d[k] = v
        return d

    def invalid(s):
        raise ValueError("nonstandard JSON constant: " + s)

    try:
        s46_protect_paths(p, [q.input], [q.output])
        path = pathlib.Path(q.input)
        if path.stat().st_size > 64 * 1024 * 1024:
            raise ValueError("input exceeds 64 MiB")
        with path.open("r", encoding="utf-8") as f:
            d = json.load(
                f,
                object_pairs_hook=pairs,
                parse_constant=invalid,
                parse_float=_s61_Decimal,
            )
        if not isinstance(d, dict) or "values" not in d:
            raise ValueError("expected JSON object with values")
        out = s61_prospective_analyze(**d)
        s46_write_json(out, q.output, q.input)
        return 0
    except (ValueError, TypeError, RuntimeError, OSError, OverflowError) as e:
        p.error(str(e))


def s61_prospective_selftest():
    x = np.random.default_rng(611000).normal(size=40).tolist()
    a = s61_prospective_analyze(
        x, cutoff=40, order="ordered_time", backend="f3"
    )
    b = s61_prospective_analyze(
        x + ["ignored", {"also": "ignored"}],
        cutoff=40,
        order="ordered_time",
        backend="f3",
    )
    t = s61_prospective_analyze(
        x,
        cutoff=40,
        order="ordered_time",
        dt=0.1,
        clock_provenance="fixture",
        theiler_time=0.3,
        backend="f3",
    )
    checks = {
        "prefix_exact": a == b,
        "physical_window_exact": t["theiler"]["samples"] == 3,
        "historical_fields_29": len(t["historical"]["fields"]) == 29,
        "separate_variants": set(t["theiler_variants"])
        == {"TwoNN", "LevinaBickel", "SampleEn", "MaxLyapunov"},
    }
    return {
        "name": "S61_prospective",
        "checks": checks,
        "passed": sum(checks.values()),
        "total": len(checks),
        "all_passed": all(checks.values()),
    }




def s61_stable_separation_selftest():
    """Technical software checks; no claim of statistical or physical validity."""
    checks = {}
    x = (np.arange(48, dtype=float).reshape(24, 2) % 7) / 8
    x[12:, 0] += 1.0
    ctl = np.arange(len(x), dtype=float)

    def glob(z):
        return scan_threshold_maxsep(
            z,
            ctl,
            exhaustive=True,
            density_correction="none",
            return_profile=True,
        )

    a, b = glob(x), glob(x + 2.0**30)
    checks["dyadic_offset_profile_anddetail"] = bool(
        a["split_idx"] == b["split_idx"]
        and np.allclose(
            a["profile_scores"], b["profile_scores"], rtol=1e-13, atol=1e-13
        )
        and a["max_separation"] == a["score_mean_abs_at_t0"]
        and b["max_separation"] == b["score_mean_abs_at_t0"]
    )
    # Distinguish zero effect with positive variance from zero-denominator sentinel.
    z = np.tile(np.array([[0.0], [1.0]]), (8, 1))
    a = S61MomentTree(z).global_score(np.array([8]))
    b = S61MomentTree(np.ones((16, 1))).global_score(np.array([8]))
    checks["true_zero_vs_sentinel"] = bool(
        a["legacy_value"][0, 0] == b["legacy_value"][0, 0] == 0
        and a["status_code"][0, 0] == 0
        and b["status_code"][0, 0] == 2
    )
    # Exact dyadic weighted interval, independent centered numpy two-pass reference.
    w = np.arange(1, len(x) + 1, dtype=float) / 8

    def stats(v, w):
        z = v - v[0]
        sw = np.sum(w)
        m = np.sum(z * w[:, None], axis=0) / sw
        return (
            v[0],
            m,
            np.sum(w[:, None] * (z - m) ** 2, axis=0)
            / (sw - np.sum(w * w) / sw),
        )

    u, mu, vu = stats(x[2:10], w[2:10])
    v, mv, vv = stats(x[10:18], w[10:18])
    truth = ((v - u) + (mv - mu)) / np.sqrt(0.5 * (vu + vv))
    got = S61MomentTree(x + 2.0**30, w).score([2], [10], [10], [18])[
        "legacy_value"
    ][0]
    checks["weighted_local_two_pass"] = bool(
        np.allclose(got, truth, rtol=1e-12, atol=1e-12)
    )
    # S46 separate score family: batch and scalar same moments.
    y = x[:, 0]
    s = np.arange(8, len(y) - 7)
    q = s46_ma_scan_values(y, s)
    r = s46_ma_scan_values(y[::-1], s)
    aa, bb = s46_ma_batch_null(np.stack([y, y[::-1]]), s)
    checks["multiaxis_batch_scalar_exact"] = bool(
        np.array_equal(aa, np.array([abs(q[0]), abs(r[0])]))
        and np.array_equal(bb, np.array([abs(q[2]), abs(r[2])]))
    )
    # Raw absolute value squaring would overflow; differences and moments are representable.
    z = (1e160 + np.arange(40) * 1e145)[:, None]
    r = scan_threshold_maxsep(
        z, np.arange(40), exhaustive=True, density_correction="none"
    )
    checks["large_absolute_no_prefix_square"] = bool(
        np.isfinite(r["max_separation"])
    )
    step = np.r_[np.zeros(8), np.ones(8)][:, None]
    t = S61MomentTree(step)
    k = t.score([0], [8], [8], [16], 0.05)
    checks["regularized_floor_status"] = bool(
        k["status_code"][0, 0] == 1 and k["legacy_value"][0, 0] > 0
    )
    try:
        S61MomentTree(np.array([[1e308], [-1e308]]))
        refused = False
    except ValueError:
        refused = True
    checks["out_of_range_refused"] = refused
    c = scan_threshold_maxsep(
        np.ones((40, 1)),
        np.arange(40),
        exhaustive=True,
        return_profile=True,
        density_correction="none",
    )
    checks["tie_first_and_status"] = bool(
        c["split_idx"] == c["profile_splits"][0]
        and c["s61_numeric_contract"]["at_best"]
        == ["NON_ESTIMABLE_SMALL_DENOMINATOR"]
    )
    return {
        "all_passed": all(checks.values()),
        "passed": sum(checks.values()),
        "total": len(checks),
        "checks": checks,
        "scope": "software_only",
    }



# === END TLOG 18 S61_CONTRATS_PROSPECTIFS ===

# === BEGIN TLOG 19 S62_CONTRATS_METROLOGIQUES ===

# S62-A static shared detail and replacement definitions. Insert helper before __main__;
# replace existing scalar and support definitions at their original positions, not monkey patches.
def s62_f3_d2_detail(cloud, theiler=None, *, starts=None, phase=0,
                       theiler_time=None, dt=None, clock_provenance=None):
    """F3 finite-scale correlation slope on one capped cloud and original sample slots.
    Directed distances are historical fit units, not independent observations.
    """
    import warnings
    if theiler is not None and theiler_time is not None:
        raise ValueError("choose only one Theiler unit")
    if theiler_time is None:
        W=s55_int(2 if theiler is None else theiler,"theiler",0,2**63-1)
        window={"mode":"ORIGINAL_SAMPLE_SLOTS","samples":W,"clock_verified":False}
        if dt is not None:
            tc=s57_time_contract("ordered_time",dt,clock_provenance)
            window.update(dt_exact=str(_s61_fraction(dt,"dt")),clock_provenance=tc["clock_provenance"])
    else:
        tc=s57_time_contract("ordered_time",dt,clock_provenance)
        window=_s61_window(None,theiler_time,dt,"ordered_time",clock_provenance)
        W=window["samples"]
    a=np.asarray(cloud,float)
    N=len(a) if a.ndim else 0
    stride=max(1,int(math.ceil(N/min(220,N)))) if N else 1
    phase=s55_int(phase,"phase",0,stride-1)
    if starts is None:
        original=np.arange(N,dtype=np.int64);origin="CONTIGUOUS_ORIGINAL_ROW_SLOTS_DECLARED_BY_ARRAY"
    else:
        if not isinstance(starts,(list,tuple,np.ndarray)) or len(starts)!=N:
            raise ValueError("starts: one integer original slot per row required")
        if isinstance(starts,np.ndarray) and starts.ndim!=1:
            raise ValueError("starts: 1D required")
        original=np.asarray([s55_int(v,"start",0,2**63-1) for v in starts],dtype=np.int64)
        if len(original)>1 and not np.all(original[1:]>original[:-1]):
            raise ValueError("starts must be strictly increasing")
        origin="EXPLICIT_ORIGINAL_SLOTS_NOT_INDEPENDENTLY_VERIFIED"
    sub=a[phase::stride] if a.ndim==2 else np.empty((0,0))
    idx=original[phase::stride];n=len(idx)
    # Nonnegative int64 slots ensure signed differences representable.
    diff=np.abs(idx[:,None]-idx[None,:])
    eligible=diff>W if W<=2**63-1 else np.zeros((n,n),bool)
    n_eligible=int(np.count_nonzero(eligible));n_excluded=n*(n-1)-n_eligible
    result={"value":None,"status":"NON_ESTIMABLE_INPUT","plateau_status":"NOT_APPLICABLE_SINGLE_SCALE_SLOPE",
            "plateau":None,"vectors_before_cap":N,"subsample_stride":stride,"subsample_phase":phase,
            "subsample_vectors":n,"selected_original_slots":idx.tolist(),"original_slot_basis":origin,
            "theiler_argument":W,"theiler_unit":"ORIGINAL_SAMPLE_SLOTS","theiler_window":window,
            "theiler_sampled_index_exclusion":W//stride if starts is None else None,
            "pairs_eligible_directed":n_eligible,"pairs_eligible_undirected":n_eligible//2,
            "pairs_excluded_directed":n_excluded,"pairs_excluded_undirected":n_excluded//2,
            "pairs_positive_directed":0,"pairs_positive_undirected":0,
            "pairs_zero_directed":None,"pairs_zero_undirected":None,
            "pairs_small_positive_directed":None,"pairs_small_positive_undirected":None,
            "pairs_nonfinite_directed":None,"pairs_nonfinite_undirected":None,
            "distance_floor_strict":1e-10,"distance_metric":"F3_COLUMN_STANDARDIZED_CAPPED_CLOUD",
            "metric_evaluated":False,"radii_retained":[],"fit_radius_count":0,
            "radii_quantiles":None,"warnings":[],"warning_observed":False,"warning_count":0,
            "support_basis":"Original slot distance mask on capped F3 cloud; pairs directed, no independent n_eff",
            "n_eff_independent":None,"physical_qualification":"NOT_ESTABLISHED",
            "interpretation":"FINITE_SCALE_CORRELATION_SLOPE_NOT_PLATEAU"}
    if a.ndim!=2 or a.shape[1]<1 or not np.isfinite(a).all():return result
    if N<24:
        result["status"]="NON_ESTIMABLE_FEW_VECTORS";return result
    if n<6:
        result["status"]="NON_ESTIMABLE_FEW_RETAINED_VECTORS";return result
    # Subcloud <=220: general helper does not cap again; use self-only mask.
    dd=f3_pairwise_distances_with_theiler(sub,theiler=0)
    if dd.shape!=(n,n):
        result["status"]="NON_ESTIMABLE_METRIC";return result
    result["metric_evaluated"]=True
    vals_eligible=dd[eligible]
    positive=np.isfinite(vals_eligible)&(vals_eligible>1e-10)
    vals=vals_eligible[positive]
    for label,mask in (("zero",np.isfinite(vals_eligible)&(vals_eligible==0)),
                       ("small_positive",np.isfinite(vals_eligible)&(vals_eligible>0)&(vals_eligible<=1e-10)),
                       ("nonfinite",~np.isfinite(vals_eligible))):
        count=int(np.count_nonzero(mask))
        result["pairs_"+label+"_directed"]=count
        result["pairs_"+label+"_undirected"]=count//2
    result["pairs_positive_directed"]=len(vals);result["pairs_positive_undirected"]=len(vals)//2
    if len(vals)<100:
        result["status"]="NON_ESTIMABLE_FEW_POSITIVE_PAIRS";return result
    q_lo,q_hi=float(np.quantile(vals,.04)),float(np.quantile(vals,.35))
    result["radii_quantiles"]=[q_lo,q_hi]
    if q_hi<=q_lo*1.15:
        result["status"]="NON_ESTIMABLE_RADIUS_SPAN";return result
    rs=np.geomspace(q_lo,q_hi,12)
    cs=np.array([float(np.mean(vals<=r)) for r in rs])
    mask=cs>1e-4
    result["fit_radius_count"]=int(np.count_nonzero(mask));result["radii_retained"]=rs[mask].tolist()
    if np.count_nonzero(mask)<4:
        result["status"]="NON_ESTIMABLE_FEW_RADII";return result
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        v=_finite(np.polyfit(np.log(rs[mask]),np.log(cs[mask]),1)[0])
    observed=[{"category":w.category.__name__,"message":str(w.message)} for w in caught]
    result.update(value=v,status="AVAILABLE_DESCRIPTIVE" if v is not None else "NON_ESTIMABLE_FIT",
                  warnings=observed,warning_observed=bool(observed),warning_count=len(observed))
    return result



def s62_f3_d2_selftest():
    rng=np.random.default_rng(621000);x=rng.normal(size=(221,3))
    q=s62_f3_d2_detail(x,1);p=s57_f3_d2_support(x,1,_finite(f3_correlation_d2_fast(x,1)))
    z=s62_f3_d2_detail(x,theiler_time=.3,dt=.1,clock_provenance="fixture")
    checks={"stride2":q["subsample_stride"]==2,"expected_directed":q["pairs_eligible_directed"]==12210,
            "positive_matches":q["pairs_positive_directed"]==12210,
            "exact_scalar_metadata":p["actual_value_match"],
            "slot_time":z["theiler_argument"]==3,
            "overlong_refusal":s62_f3_d2_detail(x,1000)["value"] is None}
    return {"name":"S62_D2_original_slots","checks":checks,"passed":sum(checks.values()),"total":len(checks),"all_passed":all(checks.values())}


class S62QualifiedSeparation:
    def __init__(self,x,tree_cls,*,resolution=None,weights=None):
        x=np.asarray(x,float)
        if x.ndim!=2 or min(x.shape)<1 or not np.isfinite(x).all():raise ValueError("finite rows × fluxes required")
        n,p=x.shape;self.n=n;self.p=p
        largest=np.max(np.abs(x),axis=0);self.exponent=np.frexp(largest)[1]
        with np.errstate(over="raise",invalid="raise",under="ignore"):
            try:
                z=np.ldexp(x,-self.exponent[None,:]);back=np.ldexp(z,self.exponent[None,:])
            except FloatingPointError as e:raise ValueError("scale not representable") from e
        if not np.array_equal(back,x):raise ValueError("power-of-two scaling loses received float values")
        self.z=z
        self.resolution_declared=resolution is not None
        if resolution is None:self.resolution=None
        else:
            r=np.asarray(resolution,float)
            if r.ndim==0:r=np.full(p,float(r))
            if r.shape!=(p,) or np.any(~np.isfinite(r)) or np.any(r<=0):raise ValueError("strictly positive finite resolution per flux required")
            with np.errstate(over="raise",invalid="raise",under="ignore"):
                try:rr=np.ldexp(r,-self.exponent)
                except FloatingPointError as e:raise ValueError("resolution conversion not representable") from e
            if np.any(rr<=0) or not np.array_equal(np.ldexp(rr,self.exponent),r):raise ValueError("resolution conversion loses supplied float values")
            self.resolution=rr
        self.tree=tree_cls(z,weights)
        self.w=np.ones(n) if weights is None else np.asarray(weights,float)
        # Min/max range query tree on positive-weight observations: detects numeric M2 underflow,
        # distinct from genuinely identical received values. O(np), batched O(log n p).
        self.base=1<<(n-1).bit_length()
        self.mn=np.full((2*self.base,p),np.inf);self.mx=np.full((2*self.base,p),-np.inf)
        self.mn[self.base:self.base+n]=np.where(self.w[:,None]>0,z,np.inf)
        self.mx[self.base:self.base+n]=np.where(self.w[:,None]>0,z,-np.inf)
        k=self.base//2
        while k:
            ii=np.arange(k,2*k);self.mn[ii]=np.minimum(self.mn[2*ii],self.mn[2*ii+1]);self.mx[ii]=np.maximum(self.mx[2*ii],self.mx[2*ii+1]);k//=2
        self.glo=self.mn[1];self.ghi=self.mx[1]
        self.gvar,self.gok=self.tree._var(self.tree._global)
    def _range(self,a,b):
        a,b=self.tree._bounds(a,b);l=a+self.base;r=b+self.base
        lo=np.full((len(a),self.p),np.inf);hi=np.full_like(lo,-np.inf)
        while np.any(l<r):
            ids=np.flatnonzero((l<r)&((l&1)!=0))
            if len(ids):
                lo[ids]=np.minimum(lo[ids],self.mn[l[ids]]);hi[ids]=np.maximum(hi[ids],self.mx[l[ids]]);l[ids]+=1
            ids=np.flatnonzero((l<r)&((r&1)!=0))
            if len(ids):
                r[ids]-=1;lo[ids]=np.minimum(lo[ids],self.mn[r[ids]]);hi[ids]=np.maximum(hi[ids],self.mx[r[ids]])
            l//=2;r//=2
        return lo,hi
    @staticmethod
    def _delta(u,v):
        # TwoSum on compensated tree mean components, numerical equivalence to S61 ddadd.
        a,b=v[0],-u[0];s=a+b;zz=s-a;e=(a-(s-zz))+(b-zz)
        return s+(e+v[1]-u[1])
    def score(self,a,b,c,d,*,floor=0.):
        a,b=self.tree._bounds(a,b);c,d=self.tree._bounds(c,d)
        if a.shape!=c.shape or isinstance(floor,(bool,np.bool_)) or np.ndim(floor)!=0 or not np.isfinite(floor) or floor<0:raise ValueError("paired intervals and finite nonnegative floor")
        u=self.tree.query(a,b);v=self.tree.query(c,d);v1,ok1=self.tree._var(u);v2,ok2=self.tree._var(v)
        lo,hi=self._range(a,b);lo2,hi2=self._range(c,d)
        with np.errstate(over="ignore",invalid="ignore",under="ignore",divide="ignore"):
            sp=np.sqrt(.5*v1+.5*v2);gsp=np.sqrt(self.gvar)
            den=np.maximum(sp,float(floor)*gsp) if floor else sp
            delta=self._delta(u,v)
            val=np.divide(delta,den,out=np.full_like(delta,np.nan),where=den>0)
            sd_orig=np.ldexp(sp,self.exponent[None,:]);den_orig=np.ldexp(den,self.exponent[None,:])
        # statuses: eligibility is numerical/descriptive only, never physical.
        st=np.full(sp.shape,"AVAILABLE_DECLARED_RESOLUTION" if self.resolution_declared else "AVAILABLE_RESOLUTION_UNDECLARED",object)
        st[den>sp]="REGULARIZED_GLOBAL_FLOOR"
        st[(sp==0)&(den>0)]="REGULARIZED_ZERO_WITHIN_VARIANCE"
        st[den==0]="NON_ESTIMABLE_ZERO_WITHIN_VARIANCE"
        if self.resolution_declared:
            # Conservative observable-spread rule, not a calibrated confidence statement.
            # Floor never substitutes for the local raw SD under declared resolution.
            st[sp<self.resolution[None,:]]="UNRESOLVED_DECLARED_RESOLUTION"
        # Floating range vs exact constant: any nonzero range with zero M2 is not a true zero.
        under=((v1==0)&(hi>lo))|((v2==0)&(hi2>lo2))
        # Central moments or variances in the subnormal band lose a potentially
        # material fraction of precision. Refuse rather than classify them as
        # exact zero or report an apparently accurate ratio.
        tiny=np.finfo(float).tiny
        under|=((v1>0)&(v1<tiny))|((v2>0)&(v2<tiny))|((u[2]>0)&(u[2]<tiny))|((v[2]>0)&(v[2]<tiny))
        under|=(sp==0)&((v1>0)|(v2>0))
        if floor:
            under|=((self.gvar==0)&(self.ghi>self.glo))|((self.gvar>0)&(self.gvar<tiny))|((self.tree._global[2]>0)&(self.tree._global[2]<tiny))
        st[under]="NON_ESTIMABLE_NUMERIC_VARIANCE_UNDERFLOW"
        # Non-representable output in original units, including positive value underflow to zero.
        bad=(~np.isfinite(den_orig))|(~np.isfinite(sd_orig))|((den>0)&(den_orig==0))|((sp>0)&(sd_orig==0))|((den>0)&(~np.isfinite(val)))
        st[bad]="NON_ESTIMABLE_NUMERIC_RANGE"
        st[~(ok1&ok2),:]="NON_ESTIMABLE_WEIGHT_SUPPORT"
        ok=np.isin(st,["AVAILABLE_DECLARED_RESOLUTION","AVAILABLE_RESOLUTION_UNDECLARED","REGULARIZED_GLOBAL_FLOOR","REGULARIZED_ZERO_WITHIN_VARIANCE"])
        value=np.where(ok,val,np.nan)
        # Computable ratio kept only as diagnostic even where resolution not met, never sentinel or decision.
        raw_ratio=np.where(np.isfinite(val),val,np.nan)
        return {"value":value,"raw_ratio_diagnostic":raw_ratio,"status":st,"eligible":ok,"raw_sp_original_units":sd_orig,"denominator_original_units":den_orig,"exponent":self.exponent.copy(),"resolution_declared":self.resolution_declared,"physical_qualification":"NOT_ESTABLISHED"}
    def global_score(self,s):
        s=np.asarray(s);return self.score(np.zeros_like(s),s,s,np.full_like(s,self.n))



def s62_qualified_separation_selftest():
    """Opt-in metrological separation contracts only, not a scientific detector."""
    tests={}
    x=np.tile(np.array([[0.],[.125],[.25],[.375]]),(4,1));s=np.array([8])
    z=S62QualifiedSeparation(x,S61MomentTree).global_score(s)
    tests["true_zero"]=bool(z["value"][0,0]==0 and z["eligible"][0,0])
    c=np.ones_like(x);z=S62QualifiedSeparation(c,S61MomentTree).global_score(s)
    tests["constant_refusal"]=bool(np.isnan(z["value"][0,0]) and z["status"][0,0]=="NON_ESTIMABLE_ZERO_WITHIN_VARIANCE")
    c[8:]+=1;z=S62QualifiedSeparation(c,S61MomentTree,resolution=.1).score([0],[8],[8],[16],floor=.05)
    tests["floor_does_not_qualify_resolution"]=bool(np.isnan(z["value"][0,0]) and z["status"][0,0]=="UNRESOLVED_DECLARED_RESOLUTION")
    x[8:]+=.25;a=S62QualifiedSeparation(x,S61MomentTree,resolution=.0625).global_score(s)
    tests["units_converted"]=all(np.array_equal(a["value"],b["value"]) and np.array_equal(a["status"],b["status"]) for b in [S62QualifiedSeparation(np.ldexp(x,k),S61MomentTree,resolution=np.ldexp(.0625,k)).global_score(s) for k in (-500,500)])
    z=S62QualifiedSeparation(np.ldexp(x,-500),S61MomentTree,resolution=.0625).global_score(s)
    tests["units_resolution_not_converted_refusal"]=bool(not np.any(z["eligible"]))
    w=np.r_[1.,np.zeros(7),np.ones(8)];z=S62QualifiedSeparation(x,S61MomentTree,weights=w).global_score(s)
    tests["weight_support_refusal"]=bool(z["status"][0,0]=="NON_ESTIMABLE_WEIGHT_SUPPORT" and np.isnan(z["value"][0,0]))
    z=S62QualifiedSeparation(np.array([1.,0.,np.ldexp(1.,-536),0.,0.])[:,None],S61MomentTree).score([1],[3],[3],[5])
    tests["subnormal_not_true_zero"]=bool(z["status"][0,0]=="NON_ESTIMABLE_NUMERIC_VARIANCE_UNDERFLOW" and np.isnan(z["value"][0,0]))
    try:
        S62QualifiedSeparation(np.array([[1e300],[1e-300]]),S61MomentTree)
        lost=False
    except ValueError:lost=True
    tests["lossy_scale_refusal"]=lost
    return {"all_passed":all(tests.values()),"passed":sum(tests.values()),"total":len(tests),"checks":tests,"scope":"metrological_software_only"}



# === END TLOG 19 S62_CONTRATS_METROLOGIQUES ===

# === BEGIN TLOG 20 S80_NUAGE_NON_ORDONNE ===
# Opt-in technical geometry; no campaign fit, regime, or physical verdict.
S80_CLOUD_MAX_POINTS = 2048


def _s80_received_float64(cloud):
    """Refuse demonstrably lossy conversion of provided real coordinates.

    Binary64-valued inputs are not claims about unobserved precision. CSV
    ingestion already supplies parsed binary64 values; the source decimal
    precision is not reconstructed.
    """
    raw = np.asarray(cloud)
    if raw.dtype.kind not in "iuf" or raw.ndim != 2 or raw.shape[1] == 0:
        raise ValueError("Rectangular real numeric 2-D cloud required")
    with np.errstate(over="ignore", invalid="ignore", under="ignore"):
        a = raw.astype(np.float64, copy=True)
    if raw.dtype.kind in "iu":
        # Python integer comparison is exact even at int64/uint64 endpoints,
        # whereas casting rounded binary64 back to integer can overflow.
        far = raw > 2**53
        if raw.dtype.kind == "i":
            far |= raw < -(2**53)
        if any(int(v) != int(w) for v, w in zip(raw[far], a[far])):
            raise ValueError("Lossy integer to float64 coordinate conversion refused")
    elif raw.dtype.itemsize > np.dtype(np.float64).itemsize:
        finite = np.isfinite(raw)
        if not np.array_equal(raw[finite], a[finite].astype(raw.dtype)):
            raise ValueError("Lossy extended precision to float64 coordinate conversion refused")
    if not isinstance(cloud, np.ndarray):
        # A mixed Python sequence may have been upcast by np.asarray itself.
        # Check exact integers/extended scalars before this coercion as well.
        objs = np.asarray(cloud, dtype=object)
        for v, w in zip(objs.ravel(), a.ravel()):
            if isinstance(v, (bool, np.bool_)):
                raise ValueError("Boolean coordinate refused")
            if isinstance(v, (int, np.integer)) and int(v) != int(w):
                raise ValueError("Lossy sequence integer to float64 conversion refused")
            if isinstance(v, np.floating) and v.dtype.itemsize > 8 and np.isfinite(v):
                if v != v.dtype.type(w):
                    raise ValueError("Lossy sequence extended precision conversion refused")
    return a


def s80_f3_cloud_detail(cloud, *, order, max_points=420, seed=0, k=10, theiler=0):
    """Qualified direct geometry of an explicitly *unordered* received cloud.

    A canonical lexicographic multiset of finite float64 rows (signed zeros
    normalized, multiplicities preserved) precedes PCG64 sampling without
    replacement. Coordinates, not original row numbers, determine the selected
    multiset. Column order/units, density, sample budget and seed remain part of
    the measurement. No IID assumption, time exclusion, physical size or
    calibrated dimension/regime is inferred. Legacy chronological F3 is unchanged.
    """
    if order != "unordered":
        raise ValueError("Explicit unordered declaration required; use historical temporal F3 for time series")
    s55_int(theiler, "theiler", 0, 0)
    budget = s55_int(max_points, "max_points", 6, S80_CLOUD_MAX_POINTS)
    seed = s55_int(seed, "seed", 0, 2**63 - 1)
    k = s55_int(k, "k", 3, S80_CLOUD_MAX_POINTS)
    a = _s80_received_float64(cloud)
    n, ambient = map(int, a.shape)
    result = {
        "status": "NON_ESTIMABLE_INPUT",
        "order": "unordered",
        "order_declared_by_caller": True,
        "n_nominal": n,
        "n_retained": 0,
        "n_effective": None,
        "n_effective_reason": "NOT_ESTABLISHED",
        "physical_size": None,
        "max_points": budget,
        "sampling_seed": seed,
        "sampling_policy": "CANONICAL_MULTISET_PCG64_WITHOUT_REPLACEMENT",
        "stride_raw_slots": None,
        "theiler": 0,
        "ambient_input_dimension": ambient,
        "metric": "COLUMN_STANDARDIZED_ON_RETAINED_ACTIVE_COLUMNS",
        "duplicate_rows_preserved": True,
        "columns": [],
        "selected_multiset_sha256": None,
        "TwoNN": {"value": None, "status": "NON_ESTIMABLE_INPUT"},
        "LevinaBickel": {"value": None, "status": "NON_ESTIMABLE_INPUT"},
        "physical_qualification": "NOT_ESTABLISHED",
        "model_validation": "NOT_ESTABLISHED",
        "calibration": "NONE",
        "received_coordinate_dtype": "float64",
        "source_decimal_precision": "NOT_ESTABLISHED",
        "exchangeability": "NOT_ASSERTED",
    }

    def refuse(status):
        result["status"] = status
        for name in ("TwoNN", "LevinaBickel"):
            result[name]["status"] = status
        return result

    if n < 6:
        return refuse("NON_ESTIMABLE_INSUFFICIENT_ROWS")
    if not np.isfinite(a).all():
        return refuse("NON_ESTIMABLE_NONFINITE_OR_GAP")
    a[a == 0.0] = 0.0
    canonical = a[np.lexsort(a[:, ::-1].T)]
    if n > budget:
        rng = np.random.Generator(np.random.PCG64(seed))
        idx = np.sort(rng.choice(n, size=budget, replace=False))
        sub = canonical[idx]
        result["subsampled"] = True
    else:
        sub = canonical
        result["subsampled"] = False
    result["n_retained"] = len(sub)
    result["selected_multiset_sha256"] = hashlib.sha256(
        np.ascontiguousarray(sub, dtype="<f8").tobytes(order="C")
    ).hexdigest()
    result["selected_multiset_shape"] = [len(sub), ambient]
    result["retained_duplicate_rows"] = int(len(sub) - len(np.unique(sub, axis=0)))
    active = []
    issues = []
    for j in range(ambient):
        col, chosen = canonical[:, j], sub[:, j]
        if np.all(col == col[0]):
            st = "EXACT_CONSTANT_COLUMN_EXCLUDED"
        elif f3_input(col)[1] != "OK":
            st = "NON_ESTIMABLE_FULL_COLUMN_" + f3_input(col)[1]
            issues.append(st)
        elif np.all(chosen == chosen[0]):
            st = "NON_ESTIMABLE_SUBSAMPLE_LOST_VARIATION"
            issues.append(st)
        elif f3_input(chosen)[1] != "OK":
            st = "NON_ESTIMABLE_RETAINED_COLUMN_" + f3_input(chosen)[1]
            issues.append(st)
        else:
            st = "AVAILABLE_DESCRIPTIVE"
            active.append(j)
        result["columns"].append({"index": j, "status": st})
    result["active_columns"] = active
    result["metric_dimension"] = len(active)
    if issues:
        return refuse("NON_ESTIMABLE_COLUMN_SUPPORT")
    if not active:
        return refuse("NON_ESTIMABLE_CONSTANT_CLOUD")
    # Legacy engine receives the canonical retained cloud; cap exactly matches
    # its rows so no second stride decimation occurs. No temporal exclusion.
    u = sub[:, active]
    with np.errstate(all="ignore"):
        t = _finite(f3_twonn_dimension(u, theiler=0, max_points=len(u)))
        lb = s47_f3_levina_bickel_detail(
            u, k=k, theiler=0, max_points=len(u)
        )
    # Do not expose a nonfinite or nonpositive dimension as available.
    t = t if t is not None and t > 0 else None
    result["TwoNN"] = {
        "value": t,
        "status": "AVAILABLE_DESCRIPTIVE" if t is not None else "NON_ESTIMABLE_SUPPORT",
    }
    result["LevinaBickel"] = lb
    count = int(t is not None) + int(lb["value"] is not None)
    result["status"] = (
        "AVAILABLE_DESCRIPTIVE" if count == 2
        else "PARTIAL_DESCRIPTIVE" if count else "NON_ESTIMABLE_SUPPORT"
    )
    return result


def s80_f3_cloud_cli(argv):
    p = argparse.ArgumentParser(
        description=f"TLog {VERSION}: direct unordered geometry, descriptive only",
        allow_abbrev=False,
    )
    p.add_argument("--input", required=True, help="CSV or numeric NPY")
    p.add_argument("--columns", required=True, type=s46_name_list,
                   help="Explicit numeric coordinate names (NPY: x1,x2,...)")
    p.add_argument("--order", required=True, choices=("unordered",))
    p.add_argument("--max-points", type=int, default=420)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--k", type=int, default=10)
    p.add_argument("--theiler", type=int, default=0)
    p.add_argument("--output")
    q = p.parse_args(argv)
    try:
        s46_protect_paths(p, [q.input], [q.output])
        if pathlib.Path(q.input).suffix.lower() == ".npy":
            # Inspect original NPY dtype before the ordinary float64 loader.
            data = np.load(q.input, allow_pickle=False)
            if data.ndim == 1:
                data = data[:, None]
            if data.ndim != 2 or not data.shape[0] or not data.shape[1]:
                raise ValueError("A nonempty vector or 2D cloud is required")
            labels = ["x%d" % (j + 1) for j in range(data.shape[1])]
            if any(c not in labels for c in q.columns):
                raise ValueError("Invalid selected NPY columns")
            names = list(q.columns)
            data = data[:, [labels.index(c) for c in names]]
            ingestion = {
                "source_format": "npy",
                "rows": int(len(data)),
                "source_coordinate_dtype": str(data.dtype),
                "conversion_policy": "LOSSY_RECEIVED_NUMERIC_CONVERSION_REFUSED",
            }
        else:
            data, names, _, _, _, ingestion = s46_input_table(q.input, columns=q.columns)
            ingestion["conversion_policy"] = "CSV_PARSED_BINARY64_SOURCE_DECIMAL_PRECISION_NOT_ESTABLISHED"
        out = s80_f3_cloud_detail(
            data, order=q.order, max_points=q.max_points,
            seed=q.seed, k=q.k, theiler=q.theiler
        )
        out["selected_columns"] = names
        out["ingestion"] = ingestion
        s46_write_json(out, q.output, q.input)
        return 0
    except (ValueError, TypeError, RuntimeError, OSError, OverflowError, _s46_csv.Error) as exc:
        p.error(str(exc))


def s80_unordered_geometry_selftest():
    """Software contracts only; no evidence of estimator accuracy."""
    rng = np.random.default_rng(80803)
    checks = {}
    def estimate(a, **kw):
        return s80_f3_cloud_detail(a, order="unordered", **kw)

    x = rng.normal(size=(768, 4))
    for n in (419, 420, 421, 422, 768):
        a = x[:n]
        r = estimate(a)
        checks[f"permutation_{n}"] = (
            r == estimate(a[::-1]) == estimate(a[rng.permutation(n)])
            and r["n_nominal"] == n and r["n_retained"] == min(n, 420)
            and r["stride_raw_slots"] is None
            and r["physical_qualification"] == "NOT_ESTABLISHED"
        )
    d = np.vstack([x[:768], x[:20]])
    a = estimate(d, max_points=1000)
    checks["duplicates_preserved"] = (
        a == estimate(d[::-1], max_points=1000)
        and a["retained_duplicate_rows"] == 20
    )
    checks["constant_refused"] = estimate(np.ones((768, 3)))["status"] == "NON_ESTIMABLE_CONSTANT_CLOUD"
    checks["gap_not_compacted"] = estimate(np.r_[x[:-1], [[np.nan] * 4]])["status"] == "NON_ESTIMABLE_NONFINITE_OR_GAP"
    try:
        estimate(np.array([[2**53 + 1, j] for j in range(8)], dtype=np.int64))
    except ValueError:
        checks["lossy_int_refused"] = True
    else:
        checks["lossy_int_refused"] = False
    for label, kw in (
        ("temporal_refused", {"order": "ordered_time"}),
        ("theiler_refused", {"order": "unordered", "theiler": 2}),
    ):
        try:
            s80_f3_cloud_detail(x, **kw)
        except ValueError:
            checks[label] = True
        else:
            checks[label] = False
    z = rng.normal(size=64)
    try:
        f3_compute_holographic_state(z, cloud=x)
    except ValueError:
        checks["holographic_cloud_not_ignored"] = True
    else:
        checks["holographic_cloud_not_ignored"] = False
    checks["holographic_legacy_x"] = f3_compute_holographic_state(z)["qualification"] == "NO_PHYSICAL_REGIME_ASSIGNED"
    return {"tests": checks, "passed": sum(checks.values()), "total": len(checks),
            "all_passed": all(checks.values()), "scope": "software_contracts_only"}


# === END TLOG 20 S80_NUAGE_NON_ORDONNE ===

# === BEGIN TLOG 21 PRETRAITEMENT_QUALIFIE ===
"""Controlled preprocessing: preserve measurement, fit and residual separately.

This is an opt-in descriptive transformation, not a classifier, a physical
model or a default stage of F1/F2/F3. A fit can remove a real signal. The same
explicit policy can be replayed on a supplied null; that does not calibrate a
hypothesis test. Causal here refers only to the calculation's past support.
"""


def _v33_text(value, name):
    """Require an explicit nonempty declaration; no physical verification."""
    if not isinstance(value, str) or not value.strip() or len(value) > 1024:
        raise ValueError(name + ": nonempty text declaration required")
    return value.strip()


def _v33_real(value, name, *, lo=None, hi=None):
    if isinstance(value, (bool, np.bool_)) or not isinstance(
        value, (int, float, np.integer, np.floating)
    ):
        raise ValueError(name + ": finite real number required")
    try:
        result = float(value)
    except (OverflowError, ValueError):
        raise ValueError(name + ": finite real number required") from None
    if not math.isfinite(result):
        raise ValueError(name + ": finite real number required")
    if (lo is not None and result < lo) or (hi is not None and result > hi):
        raise ValueError(name + ": outside declared numerical bounds")
    return result


def _v33_int(value, name, lo, hi):
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, (int, np.integer)):
        raise ValueError(name + ": integer required")
    value = int(value)
    if not lo <= value <= hi:
        raise ValueError(name + ": outside allowed bounds")
    return value


def _v33_raw_vector(values):
    """Decode a numeric vector without sorting or dropping rows.

    Missing None is a retained NaN slot. Integer or extended-float input
    which cannot be represented in binary64 is refused rather than rounded.
    Source decimal precision of ordinary decoded real values is not certified.
    """
    array = np.asarray(values, dtype=object)
    if array.ndim != 1 or not 1 <= len(array) <= 100_000:
        raise ValueError("values: nonempty 1-D series (max 100000 slots) required")
    out = np.empty(len(array), dtype=np.float64)
    for i, value in enumerate(array):
        if value is None:
            out[i] = np.nan
            continue
        if isinstance(value, (bool, np.bool_)) or not isinstance(
            value, (int, float, np.integer, np.floating)
        ):
            raise ValueError(f"values[{i}]: numeric or null required")
        try:
            x = float(value)
        except (OverflowError, ValueError):
            raise ValueError(f"values[{i}]: binary64 conversion refused") from None
        if isinstance(value, (int, np.integer)) and (
            not math.isfinite(x) or int(x) != int(value)
        ):
            raise ValueError(f"values[{i}]: lossy integer conversion refused")
        if isinstance(value, np.floating) and value.dtype.itemsize > 8:
            if np.isfinite(value) and (
                not math.isfinite(x) or value.dtype.type(x) != value
            ):
                raise ValueError(f"values[{i}]: lossy extended precision refused")
        out[i] = x
    return out


def _v33_axis_vector(axis, n):
    """Use exact decimal-origin subtraction, retain invalid slots.

    This is intentionally a row-local conversion. Appending an invalid time
    slot does not alter previous valid relative coordinates. A decoded
    binary float may already have lost source precision; never repair it.
    """
    from decimal import Decimal, InvalidOperation, localcontext

    tokens = np.asarray(axis, dtype=object)
    if tokens.shape != (n,):
        raise ValueError("axis: one coordinate per original slot required")
    exact = []
    for value in tokens:
        try:
            if isinstance(value, (bool, np.bool_)) or value is None or not isinstance(
                value, (str, int, float, np.integer, np.floating)
            ):
                raise ValueError()
            token = str(value).strip()
            if not token or len(token) > 128:
                raise ValueError()
            d = Decimal(token)
            if (
                not d.is_finite()
                or abs(d.adjusted()) > 300
                or abs(d.as_tuple().exponent) > 300
            ):
                raise ValueError()
        except (InvalidOperation, ValueError, TypeError):
            d = None
        exact.append(d)
    origin = exact[0]
    coords = np.full(n, np.nan)
    if origin is not None:
        with localcontext() as ctx:
            ctx.prec = 1000
            for i, d in enumerate(exact):
                if d is not None:
                    x = float(d - origin)
                    coords[i] = x if math.isfinite(x) else np.nan
    return coords, exact, str(origin) if origin is not None else None


def _v33_axis_transition(previous, current, previous_exact, current_exact,
                         expected_step, gap_limit, tolerance):
    """Return status of a step using only its two adjacent slots."""
    if not np.isfinite(previous) or not np.isfinite(current):
        return "AXIS_SLOT_INVALID"
    if previous_exact is None or current_exact is None or current_exact <= previous_exact:
        return "AXIS_DUPLICATE_OR_REVERSED"
    step = current - previous
    if not math.isfinite(step) or step <= 0.0:
        return "AXIS_PRECISION_LOSS"
    if expected_step is not None and abs(step - expected_step) > tolerance * expected_step:
        return "AXIS_STEP_MISMATCH"
    if gap_limit is not None and step > gap_limit:
        return "AXIS_GAP_LIMIT_EXCEEDED"
    return "CONTIGUOUS"


def _v33_affine_model(x, y, resolution):
    """Stable affine least squares in scaled, anchored differences.

    The fit never sees a prediction target or future rows. Exact constants
    are valid transformations with zero residual, not available dimensions.
    Nonrepresentable differences and unresolved nonconstant spans abstain.
    """
    if len(x) < 2 or not np.isfinite(x).all() or not np.isfinite(y).all():
        return None, "REFUSED_FIT_SUPPORT"
    with np.errstate(over="ignore", invalid="ignore", under="ignore"):
        dx = x - x[-1]
        dy = y - y[-1]
    if not np.isfinite(dx).all() or not np.isfinite(dy).all():
        return None, "REFUSED_NONREPRESENTABLE_SPAN"
    xs = float(np.max(np.abs(dx)))
    ys = float(np.max(np.abs(dy)))
    if xs <= 0:
        return None, "REFUSED_AXIS_SPAN"
    model = {
        "x_anchor": float(x[-1]), "y_anchor": float(y[-1]),
        "x_scale": xs, "y_scale": ys,
        "x_mean": 0.0, "y_mean": 0.0, "beta": 0.0,
    }
    if ys == 0:
        return model, "AVAILABLE_CONSTANT_FIT"
    rc = v25_resolution_contract(y, resolution)
    if rc["span"] is None:
        return None, "REFUSED_NONREPRESENTABLE_SPAN"
    if rc["unresolved"]:
        return None, "REFUSED_UNRESOLVED_INPUT_VARIATION"
    xx, yy = dx / xs, dy / ys
    xm, ym = float(np.mean(xx)), float(np.mean(yy))
    xc = xx - xm
    den = float(np.dot(xc, xc))
    if den <= np.finfo(float).eps or not math.isfinite(den):
        return None, "REFUSED_AXIS_CONDITION"
    beta = float(np.dot(xc, yy - ym) / den)
    if not math.isfinite(beta):
        return None, "REFUSED_AFFINE_COEFFICIENT"
    model.update(x_mean=xm, y_mean=ym, beta=beta)
    return model, "AVAILABLE_AFFINE_FIT"


def _v33_affine_value(model, coordinate, raw_value):
    """Return trend, anchored offset and residual (not a refit)."""
    anchor = model["y_anchor"]
    with np.errstate(over="ignore", invalid="ignore", under="ignore", divide="ignore"):
        q = (float(coordinate) - model["x_anchor"]) / model["x_scale"]
        delta = model["y_scale"] * (
            model["y_mean"] + model["beta"] * (q - model["x_mean"])
        )
        fitted = anchor + delta
        residual = (float(raw_value) - anchor) - delta
    if not all(math.isfinite(v) for v in (fitted, delta, residual)):
        return None
    return float(fitted), float(delta), float(residual)


def _v33_slots(mask):
    # Preserve original contiguous index runs; no interpolation or compaction.
    runs = []
    for i, good in enumerate(mask):
        if good:
            if runs and runs[-1][1] == i:
                runs[-1][1] = i + 1
            else:
                runs.append([i, i + 1])
    return runs


def _v33_array_json(a):
    return [float(x) if math.isfinite(float(x)) else None for x in a]


def _v33_battery_set(raw, trend, residual, available, *, backend, resolution,
                     axis_kind, expected_step, clock_provenance):
    """All three inputs use ONE common contiguous source-slot slice.

    Estimator-specific internal supports and categorical fields remain their
    native meanings; identical external support does not imply identical
    internal support, effective size or physical comparability.
    """
    runs = _v33_slots(available)
    out = {
        "status": "NON_ESTIMABLE_COMMON_SUPPORT",
        "common_source_runs_half_open": runs,
        "common_source_slice": None,
        "common_count": 0,
        "representations": {},
        "classes_aggregated": False,
        "physical_qualification": "NOT_ESTABLISHED",
        "support_policy": "no combining separated runs; no arbitrary segment selection",
    }
    if len(runs) != 1:
        if runs:
            out["status"] = "REFUSED_DISCONTIGUOUS_COMMON_SUPPORT"
        return out
    start, stop = runs[0]
    if stop - start > 4096:
        out["status"] = "REFUSED_BATTERY_WORK_BUDGET"
        return out
    opts = dict(backend=backend, resolution=resolution)
    if axis_kind == "time":
        opts.update(order="ordered_time", dt=expected_step,
                    clock_provenance=clock_provenance)
    else:
        # Time is not a synonym for ordered scale or ordinal index.
        opts.update(order="undeclared")
    out["common_source_slice"] = [start, stop]
    out["common_count"] = stop - start
    out["status"] = "AVAILABLE_DESCRIPTIVE_SET"
    for name, arr in (("raw", raw), ("trend", trend), ("residual", residual)):
        report = s57_qualified_battery(arr[start:stop], **opts)
        out["representations"][name] = report
    if not all(v["status"] == "AVAILABLE_DESCRIPTIVE" for v in out["representations"].values()):
        out["status"] = "PARTIAL_OR_REFUSED_REPRESENTATION"
    return out


def detrend_series(
    values, axis, *, method, axis_kind, axis_unit, value_unit, order,
    min_support, window=None, expected_step=None, gap_limit=None,
    axis_tolerance=1e-6, resolution=None, clock_provenance=None,
    battery=False, backend="native",
):
    """Preserve raw, fitted trend, and residual on original row slots.

    retrospective_affine: whole contiguous series; never prospective.
    causal_rolling_affine / causal_prefix_affine: fit prior slots only
    (strictly less than the current index), never bridge a missing row or
    rejected axis step. A causal-series summary/battery is descriptive
    over its declared report support, not a historical sequence of decisions.

    Numeric calculations are binary64. The optional battery applies the same
    common contiguous input slice to all three representations, not a
    physical equivalence test. No detrending is applied by other entrypoints.
    """
    if method not in (
        "retrospective_affine", "causal_rolling_affine", "causal_prefix_affine",
    ):
        raise ValueError("method: explicit supported affine method required")
    if axis_kind not in ("time", "index", "scale") or order != "ordered":
        raise ValueError("declared ordered time/index/scale axis required")
    axis_unit = _v33_text(axis_unit, "axis_unit")
    value_unit = _v33_text(value_unit, "value_unit")
    if clock_provenance is not None:
        clock_provenance = _v33_text(clock_provenance, "clock_provenance")
    if axis_kind == "time" and (clock_provenance is None or expected_step is None):
        raise ValueError("time requires declared clock provenance and regular expected_step")
    if type(battery) is not bool or backend not in ("native", "f3"):
        raise ValueError("battery must be boolean and backend native/f3")
    minimum = _v33_int(min_support, "min_support", 3, 100_000)
    if method == "causal_rolling_affine":
        window = _v33_int(window, "window", minimum, 100_000)
    elif window is not None:
        raise ValueError("window applies only to causal_rolling_affine")
    if expected_step is not None:
        expected_step = _v33_real(expected_step, "expected_step", lo=np.nextafter(0.0, 1.0))
    if gap_limit is not None:
        gap_limit = _v33_real(gap_limit, "gap_limit", lo=np.nextafter(0.0, 1.0))
    if expected_step is None and gap_limit is None:
        raise ValueError("declare expected_step and/or gap_limit; no inferred cadence")
    tolerance = _v33_real(axis_tolerance, "axis_tolerance", lo=0.0, hi=0.1)
    if resolution is not None:
        resolution = _v33_real(resolution, "resolution", lo=0.0)
    raw = _v33_raw_vector(values)
    n = len(raw)
    if method != "retrospective_affine":
        work = n * min(n, window if window is not None else n)
        if work > 20_000_000:
            raise ValueError("causal affine work budget exceeded; choose shorter declared window")
    coords, exact, origin = _v33_axis_vector(axis, n)
    finite = np.isfinite(raw) & np.isfinite(coords)
    transitions = ["FIRST_SLOT"] + [
        _v33_axis_transition(
            coords[i-1], coords[i], exact[i-1], exact[i],
            expected_step, gap_limit, tolerance,
        )
        for i in range(1, n)
    ]
    trend = np.full(n, np.nan)
    residual = np.full(n, np.nan)
    anchor = np.full(n, np.nan)
    offset = np.full(n, np.nan)
    fit_bounds = [None] * n
    row_status = ["NOT_EVALUATED"] * n
    retrospective = method == "retrospective_affine"

    def evaluate(i, model, status, start, stop):
        result = _v33_affine_value(model, coords[i], raw[i])
        if result is None:
            row_status[i] = "REFUSED_NONREPRESENTABLE_FITTED_VALUE"
            return
        trend[i], offset[i], residual[i] = result
        anchor[i] = model["y_anchor"]
        fit_bounds[i] = [start, stop]
        row_status[i] = status

    if retrospective:
        if n < minimum:
            row_status = ["REFUSED_INSUFFICIENT_SUPPORT"] * n
        elif not finite.all() or any(t != "CONTIGUOUS" for t in transitions[1:]):
            row_status = ["REFUSED_RETROSPECTIVE_DISCONTINUITY"] * n
        else:
            model, status = _v33_affine_model(coords, raw, resolution)
            if model is None:
                row_status = [status] * n
            else:
                for i in range(n):
                    evaluate(i, model, status, 0, n)
    else:
        run_start = 0
        for i in range(n):
            if not finite[i]:
                row_status[i] = "REFUSED_MISSING_OR_INVALID_SLOT"
                run_start = i + 1
                continue
            if i > run_start and transitions[i] != "CONTIGUOUS":
                # A strictly increasing declared gap starts a new history.
                # A duplicate, reversal or collapsed coordinate is itself invalid.
                if transitions[i] in ("AXIS_STEP_MISMATCH", "AXIS_GAP_LIMIT_EXCEEDED"):
                    row_status[i] = "WARMUP_AXIS_BOUNDARY"
                    run_start = i
                else:
                    row_status[i] = "REFUSED_INVALID_AXIS_STEP"
                    run_start = i + 1
                continue
            start = max(run_start, i - window) if window is not None else run_start
            if i - start < minimum:
                row_status[i] = "WARMUP_PAST_SUPPORT"
                continue
            model, status = _v33_affine_model(coords[start:i], raw[start:i], resolution)
            if model is None:
                row_status[i] = status
                continue
            evaluate(i, model, status, start, i)
    available = np.isfinite(trend) & np.isfinite(residual)
    with np.errstate(over="ignore", invalid="ignore"):
        delta_raw = raw[available] - anchor[available]
        reconstruction = offset[available] + residual[available]
        err = np.abs(reconstruction - delta_raw)
    finite_error = err[np.isfinite(err)]
    exact_roundtrip = int(np.count_nonzero(reconstruction == delta_raw))
    out = {
        "schema": "tlog-detrend-result-v1",
        "status": (
            "AVAILABLE_TRANSFORM" if available.all()
            else "PARTIAL_TRANSFORM" if available.any()
            else "NON_ESTIMABLE_TRANSFORM"
        ),
        "candidate": VERSION,
        "physical_qualification": "NOT_ESTABLISHED",
        "causal_inference": "NOT_ESTABLISHED",
        "prediction_validated": False,
        "method": method,
        "fit_support_policy": (
            "RETROSPECTIVE_FULL_SUPPORT_NEVER_PROSPECTIVE" if retrospective
            else "STRICTLY_PAST_ONLY_CURRENT_VALUE_NOT_IN_FIT"
        ),
        "config": {
            "method": method, "axis_kind": axis_kind, "axis_unit": axis_unit,
            "value_unit": value_unit, "order": order,
            "min_support": minimum, "window": window,
            "expected_step": expected_step, "gap_limit": gap_limit,
            "axis_tolerance": tolerance, "resolution": resolution,
            "clock_provenance": clock_provenance, "battery": battery,
            "backend": backend,
        },
        "axis": {
            "coordinates_relative_to_exact_origin": _v33_array_json(coords),
            "origin_exact_decoded": origin,
            "kind": axis_kind, "unit": axis_unit,
            "slot_transitions": transitions,
            "order_declared_not_physically_verified": True,
        },
        "n_original": n,
        "raw_binary64_sha256": hashlib.sha256(
            np.ascontiguousarray(raw, dtype="<f8").tobytes()
        ).hexdigest(),
        "raw": _v33_array_json(raw),
        "raw_state": [
            "FINITE" if math.isfinite(x) else
            "NAN_OR_MISSING" if math.isnan(x) else
            "POSITIVE_INFINITY" if x > 0 else "NEGATIVE_INFINITY"
            for x in raw
        ],
        "raw_encoding": "decoded binary64; nonfinite slots represented by null plus raw_state",
        "trend": _v33_array_json(trend),
        "trend_anchor": _v33_array_json(anchor),
        "trend_offset_from_anchor": _v33_array_json(offset),
        "residual": _v33_array_json(residual),
        "decomposition": {
            "identity": "raw - trend_anchor = trend_offset_from_anchor + residual (up to rounding)",
            "absolute_trend_rounding": "trend is anchor+offset rounded to binary64; residual calculated in anchored coordinates",
            "available_exact_delta_roundtrips": exact_roundtrip,
            "max_finite_delta_reconstruction_error": float(np.max(finite_error)) if len(finite_error) else None,
            "nonfinite_reconstruction_errors": int(np.count_nonzero(~np.isfinite(err))),
        },
        "available_mask": available.tolist(),
        "fit_source_indices_half_open": fit_bounds,
        "row_status": row_status,
        "common_source_runs_half_open": _v33_slots(available),
        "n_available": int(available.sum()),
        "n_independent": None,
        "battery": None,
        "warnings": [
            "A fitted trend may remove a real transition or persistent physical signal.",
            "The causal residual may return to zero after a real level change as history adapts.",
            "Retrospective affine fitting depends on future rows relative to earlier indices.",
            "Residual covariance/energy is transformed; compare nulls with the same policy and support.",
            "Source decimal precision, physical calibration and estimator independence are not established.",
        ],
    }
    if battery:
        out["battery"] = _v33_battery_set(
            raw, trend, residual, available, backend=backend, resolution=resolution,
            axis_kind=axis_kind, expected_step=expected_step,
            clock_provenance=clock_provenance,
        )
    return out


def detrend_request(request):
    """Strict JSON-request facade, including optional user-supplied null series.

    Transform every null with exactly the observed policy, and expose
    mismatched support. This is not an automatic null-model generator, test
    or p-value. No null is selected or dropped to improve agreement.
    """
    if not isinstance(request, dict) or request.get("schema") != "tlog-detrend-v1":
        raise ValueError("schema tlog-detrend-v1 required")
    required = {
        "schema", "values", "axis", "method", "axis_kind", "axis_unit",
        "value_unit", "order", "min_support",
    }
    optional = {
        "window", "expected_step", "gap_limit", "axis_tolerance", "resolution",
        "clock_provenance", "battery", "backend", "null_series",
    }
    if not required <= set(request) or set(request) - (required | optional):
        raise ValueError("missing or unknown detrend-request fields")
    options = {k: v for k, v in request.items() if k not in ("schema", "values", "axis", "null_series")}
    nulls = request.get("null_series", [])
    if not isinstance(nulls, list) or len(nulls) > 32:
        raise ValueError("null_series: list of at most 32 explicit vectors required")
    n = len(request["values"])
    if (len(nulls)+1) * n > 200_000:
        raise ValueError("combined observed/null work budget exceeded")
    if options.get("method") != "retrospective_affine":
        w = options.get("window")
        if not isinstance(w, int) or isinstance(w, bool):
            w = n
        if (len(nulls)+1) * n * min(n, w) > 20_000_000:
            raise ValueError("combined causal affine work budget exceeded")
    if options.get("battery") and len(nulls) > 6:
        raise ValueError("null battery work budget exceeded")
    out = detrend_series(request["values"], request["axis"], **options)
    reports = []
    for values in nulls:
        if not isinstance(values, (list, tuple, np.ndarray)) or len(values) != n:
            raise ValueError("each null must retain exactly the observed source-slot count")
        transformed = detrend_series(values, request["axis"], **options)
        same = transformed["available_mask"] == out["available_mask"]
        reports.append({
            "same_transform_policy": transformed["config"] == out["config"],
            "same_common_slot_mask": same,
            "comparison_qualification": (
                "SAME_TRANSFORM_AND_NONEMPTY_EXTERNAL_SUPPORT_ONLY"
                if same and out["n_available"] else
                "REFUSED_SUPPORT_NOT_COMPARABLE"
            ),
            "result": transformed,
        })
    out["null_replays"] = reports
    out["null_testing"] = "NOT_CALIBRATED_NO_P_VALUE"
    return out


def _v33_json_object(path):
    """Strict input JSON: duplicate keys and nonstandard NaN/Infinity refused."""
    def pairs(items):
        out = {}
        for key, value in items:
            if key in out:
                raise ValueError("duplicate JSON key: " + str(key))
            out[key] = value
        return out

    def bad_constant(token):
        raise ValueError("nonstandard JSON numeric token: " + token)

    from decimal import Decimal
    def real_token(token):
        # Refuse overflow/underflow rather than silently manufacturing zero.
        # Exact axis coordinates should be supplied as decimal strings.
        if len(token) > 128:
            raise ValueError("JSON numeric token too long")
        decoded = float(token)
        if not math.isfinite(decoded) or (decoded == 0 and Decimal(token) != 0):
            raise ValueError("JSON number not representable as nonzero finite binary64")
        return decoded
    source = pathlib.Path(path)
    if source.stat().st_size > 64 * 1024 * 1024:
        raise ValueError("JSON input exceeds 64 MiB")
    return json.loads(source.read_text(encoding="utf-8-sig"),
                      object_pairs_hook=pairs, parse_constant=bad_constant,
                      parse_float=real_token)


def _v33_series_csv(path, column, axis_column):
    """Read exactly two selected CSV columns, retaining all original row slots."""
    from decimal import Decimal, InvalidOperation
    import re

    if column == axis_column:
        raise ValueError("distinct value and axis columns required")
    source = pathlib.Path(path)
    if source.stat().st_size > 64 * 1024 * 1024:
        raise ValueError("CSV input exceeds 64 MiB")
    values, axis = [], []
    missing = {"", "na", "n/a", "nan", "null", "none"}
    with source.open(encoding="utf-8-sig", newline="") as fp:
        reader = csv.reader(fp, strict=True)
        header = [x.strip() for x in next(reader, [])]
        if not header or any(not x for x in header) or len(header) != len(set(header)):
            raise ValueError("CSV unique nonempty header required")
        if column not in header or axis_column not in header:
            raise ValueError("selected CSV columns not found")
        j, k = header.index(column), header.index(axis_column)
        for row in reader:
            if len(values) >= 100_000:
                raise ValueError("CSV series exceeds 100000 rows")
            if not row:
                row = [""] * len(header)
            if len(row) != len(header):
                raise ValueError("CSV row width differs from header")
            v = row[j].strip()
            if v.lower() in missing:
                values.append(None)
            else:
                try:
                    if len(v) > 128:
                        raise ValueError()
                    dec = Decimal(v)
                    number = float(dec)
                    if dec.is_finite() and not math.isfinite(number):
                        raise ValueError()
                    if dec.is_finite() and re.fullmatch(r"[+-]?[0-9]+",v) and Decimal(number) != dec:
                        raise ValueError()
                    if dec.is_finite() and number == 0.0 and dec != 0:
                        raise ValueError()
                except (InvalidOperation, ValueError, OverflowError):
                    raise ValueError(f"CSV row {reader.line_num}: value not representable") from None
                values.append(number)
            token = row[k].strip()
            axis.append(None if token.lower() in missing else token)
    return values, axis


def _v33_input_sha(path):
    p = pathlib.Path(path)
    if p.stat().st_size > 64 * 1024 * 1024:
        raise ValueError("input exceeds 64 MiB")
    digest = hashlib.sha256()
    with p.open("rb") as fp:
        for block in iter(lambda:fp.read(1024*1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _v33_write_json(result, output, input_path):
    """Strict JSON; new routes never clobber an existing output.

    Publish a fully written temporary file by an atomic no-overwrite hard
    link in the destination directory. If unsupported, fail safely rather
    than fall back to a replacement. Historical routes retain their policy.
    """
    import os
    import tempfile

    payload = json.dumps(clean_json(result), ensure_ascii=False,
                         allow_nan=False, indent=2, sort_keys=True)+"\n"
    if output is None:
        print(payload,end="")
        return
    target=pathlib.Path(output)
    s46_protect_paths(None,[input_path],[target])
    if target.exists() or target.is_symlink():
        raise ValueError("output already exists; choose a new output filename")
    temporary=None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",encoding="utf-8",dir=target.parent,prefix=".tlog-v33-",
            delete=False
        ) as fp:
            temporary=fp.name
            fp.write(payload)
            fp.flush()
            os.fsync(fp.fileno())
        os.link(temporary,target)  # exclusive creation; fails if target appears
    finally:
        if temporary is not None:
            os.unlink(temporary)


def _v33_detrend_cli(argv):
    p = argparse.ArgumentParser(
        description="TLog: detrending opt-in / décomposition brute-tendance-résidu qualifiée",
        epilog="JSON schema tlog-detrend-v1, or CSV with declared columns/axis/method. No physical verdict.",
        allow_abbrev=False,
    )
    p.add_argument("--input", required=True)
    p.add_argument("--output")
    p.add_argument("--column")
    p.add_argument("--axis-column")
    p.add_argument("--method", choices=(
        "retrospective_affine", "causal_rolling_affine", "causal_prefix_affine",
    ))
    p.add_argument("--axis-kind", choices=("time", "index", "scale"))
    p.add_argument("--axis-unit")
    p.add_argument("--value-unit")
    p.add_argument("--order", choices=("ordered",))
    p.add_argument("--min-support", type=int)
    p.add_argument("--window", type=int)
    p.add_argument("--expected-step", type=float)
    p.add_argument("--gap-limit", type=float)
    p.add_argument("--axis-tolerance", type=float)
    p.add_argument("--resolution", type=float)
    p.add_argument("--clock-provenance")
    p.add_argument("--battery", action="store_true", default=None)
    p.add_argument("--backend", choices=("native", "f3"))
    q = p.parse_args(argv)
    try:
        s46_protect_paths(p, [q.input], [q.output])
        opts = {k: v for k, v in vars(q).items()
                if k not in ("input", "output", "column", "axis_column") and v is not None}
        suffix = pathlib.Path(q.input).suffix.lower()
        before = _v33_input_sha(q.input)
        if suffix == ".json":
            if opts or q.column is not None or q.axis_column is not None:
                raise ValueError("JSON carries all transform parameters; no CLI override")
            result = detrend_request(_v33_json_object(q.input))
        elif suffix == ".csv":
            if not q.column or not q.axis_column:
                raise ValueError("CSV requires explicit value and axis columns")
            values, axis = _v33_series_csv(q.input, q.column, q.axis_column)
            result = detrend_series(values, axis, **opts)
            result["selected_columns"] = {"values": q.column, "axis": q.axis_column}
        else:
            raise ValueError("explicit CSV or JSON input required")
        if before != _v33_input_sha(q.input):
            raise ValueError("input changed during read/computation")
        result["raw_file_sha256"] = before
        _v33_write_json(result, q.output, q.input)
        return 0
    except (ValueError, TypeError, OverflowError, OSError, RuntimeError, csv.Error) as exc:
        p.error(str(exc))


def _v33_detrend_selftest():
    rng = np.random.default_rng(83021)
    x = np.arange(96.0)
    y = 30 + 0.04*x + rng.normal(size=len(x))
    common = dict(axis_kind="time", axis_unit="s", value_unit="V", order="ordered",
                  min_support=8, expected_step=1, clock_provenance="declared fixture")
    def apply(y_, x_=x, method="causal_rolling_affine", **extra):
        opts = dict(common)
        opts.update(window=12 if method == "causal_rolling_affine" else None)
        opts.update(extra)
        return detrend_series(y_, x_, method=method, **opts)
    a = apply(y)
    b = apply(np.r_[y, 100.0, np.nan], np.r_[x, 96.0, 97.0])
    c = apply(y + np.r_[np.zeros(95), 700])
    retrospective = apply(y, method="retrospective_affine")
    retro_suffix = apply(np.r_[y, 100.0], np.r_[x, 96.0], method="retrospective_affine")
    const = apply(np.full(96, 9.0))
    gap = apply(np.r_[y[:30], np.nan, y[31:]])
    ramp = apply(2 + 3*x, method="retrospective_affine")
    offset_axis = [str(10**19 + i) for i in range(len(x))]
    large = apply(y, offset_axis)
    near = apply(1e15 + 0.125 * (np.arange(len(x)) % 2))
    battery_report = apply(y, battery=True)
    null = detrend_request({
        "schema": "tlog-detrend-v1", "values": y.tolist(), "axis": x.tolist(),
        "method": "causal_rolling_affine", "window": 12, **common,
        "null_series": [y[::-1].tolist(), np.r_[y[:30], np.nan, y[31:]].tolist()],
    })
    interval = battery_report["battery"]["common_source_slice"]
    fields = battery_report["battery"]["representations"]
    checks = {
        "raw_preserved": a["raw"] == y.tolist(),
        "prefix_trajectory": all(a[k] == b[k][:len(y)] for k in
                                 ("trend", "residual", "row_status", "available_mask", "fit_source_indices_half_open")),
        "target_not_in_fit": a["trend"] == c["trend"],
        "causal_fit_bounds": all(v is None or v[1] == i for i,v in enumerate(a["fit_source_indices_half_open"])),
        "retro_is_not_prospective": retrospective["trend"] != retro_suffix["trend"][:len(y)]
                                      and "NEVER_PROSPECTIVE" in retrospective["fit_support_policy"],
        "constant_is_safe": const["residual"][8:] == [0.0]*88,
        "gap_slots_preserved": gap["n_original"] == 96 and not any(gap["available_mask"][30:39]),
        "ramp_removed_not_physics": max(abs(z) for z in ramp["residual"]) < 1e-10,
        "exact_decimal_axis": large["trend"] == a["trend"],
        "unresolved_input_refused": near["n_available"] == 0,
        "same_external_battery_support": interval == [8,96] and all(
            v["n_raw"] == 88 and len(v["fields"]) == 29 for v in fields.values()),
        "null_replay_support": null["null_replays"][0]["same_common_slot_mask"]
                            and not null["null_replays"][1]["same_common_slot_mask"],
        "no_null_p_value": null["null_testing"] == "NOT_CALIBRATED_NO_P_VALUE",
        "no_physical_certification": a["physical_qualification"] == "NOT_ESTABLISHED",
    }
    return {"tests": checks, "passed": sum(checks.values()),
            "total": len(checks), "all_passed": all(checks.values()),
            "scope": "software_contracts_only"}


# === END TLOG 21 PRETRAITEMENT_QUALIFIE ===

# === BEGIN TLOG 22 CALIBRATION_CONDITIONNELLE_DU_FLOT ===
"""Experimental conditional calibration of a declared scalar coupling.

This API is intentionally independent of detrending and T_log. Only raw
positive coupling measurements with explicitly declared physical length ratios,
interaction and independent dimension anchors are eligible. It must not be
fed residuals, normalized TLog scores or a coupling reconstructed from d.
A successful numerical fit is not physical certification.
"""


def _v33_flow_contract(raw):
    required = {
        "axis_kind", "axis_unit", "coupling_unit", "coupling_source",
        "measurement_representation", "geometry_source", "geometry_independent",
        "interaction", "split_provenance", "bounds", "max_condition",
        "max_holdout_group_log_mae", "max_holdout_D_mae",
        "min_holdout_inverse_coverage",
    }
    if not isinstance(raw, dict) or set(raw) != required:
        raise ValueError("flow contract: missing or unknown fields")
    if raw["axis_kind"] != "length_ratio" or raw["axis_unit"] != "dimensionless":
        raise ValueError("flow requires declared dimensionless physical length ratios b")
    if raw["measurement_representation"] != "raw_positive_coupling":
        raise ValueError("flow calibration requires the raw positive measured coupling, never a residual or TLog-derived score")
    if raw["geometry_independent"] is not True:
        raise ValueError("external independent dimension anchors must be explicitly declared")
    out = {key: _v33_text(raw[key], key) for key in (
        "coupling_unit", "coupling_source", "geometry_source", "interaction", "split_provenance",
    )}
    out.update(
        axis_kind=raw["axis_kind"], axis_unit=raw["axis_unit"],
        measurement_representation=raw["measurement_representation"],
        geometry_independent=True,
        max_condition=_v33_real(raw["max_condition"], "max_condition", lo=1, hi=1e10),
        max_holdout_group_log_mae=_v33_real(
            raw["max_holdout_group_log_mae"], "max_holdout_group_log_mae", lo=np.nextafter(0.0,1.0),hi=10),
        max_holdout_D_mae=_v33_real(
            raw["max_holdout_D_mae"], "max_holdout_D_mae", lo=np.nextafter(0.0,1.0),hi=1000),
        min_holdout_inverse_coverage=_v33_real(
            raw["min_holdout_inverse_coverage"], "min_holdout_inverse_coverage",lo=np.nextafter(0.0,1.0),hi=1),
    )
    if not isinstance(raw["bounds"], dict) or set(raw["bounds"]) != {"c", "dc", "a"}:
        raise ValueError("explicit finite c, dc, a bounds required; no implicit reference 4")
    bounds = {}
    for name in ("c", "dc", "a"):
        v = raw["bounds"][name]
        if not isinstance(v, (tuple, list)) or len(v) != 2:
            raise ValueError("each bound must contain lower and upper limits")
        lo = _v33_real(v[0], name + "_lower", lo=0, hi=1e6)
        hi = _v33_real(v[1], name + "_upper", lo=0, hi=1e6)
        if hi <= lo or (name == "c" and lo <= 0):
            raise ValueError("strict nondegenerate bounds and strictly positive c lower bound required")
        bounds[name] = [lo, hi]
    out["bounds"] = bounds
    return out


def _v33_flow_row(row, *, anchor):
    """Schema validation only. Observations are never sorted or normalized."""
    required = {"group", "b", "u", "D"} if anchor else {
        "group", "b", "u", "d_geometry", "geometry_estimand", "geometry_source",
    }
    if not isinstance(row, dict) or set(row) != required:
        raise ValueError("flow group: missing or unknown fields")
    result = {"group": _v33_text(row["group"], "group")}
    b = _v33_raw_vector(row["b"])
    u = _v33_raw_vector(row["u"])
    if (
        b.shape != u.shape or len(b) < 4 or len(b) > 1024
        or not np.isfinite(b).all() or not np.isfinite(u).all()
        or np.any(u <= 0) or b[0] != 1.0 or np.any(np.diff(b) <= 0)
    ):
        raise ValueError("flow group: 4..1024 matched samples, positive raw coupling, b=1 then strictly increasing finite ratios required")
    # Distinct b values must still be distinct under log, and not collapse at
    # source precision. The given curve is not itself a dimension anchor.
    ell = np.log(b)
    if not np.all(np.diff(ell) > 0):
        raise ValueError("flow group: logarithmic scale resolution lost")
    ylog = np.log(u)
    if np.ptp(ylog) <= 32 * np.finfo(float).eps * max(1., float(np.max(abs(ylog)))):
        raise ValueError("flow group: constant or unresolved coupling; no informative flow fit")
    result.update(b=b, u=u, ell=ell, ylog=ylog)
    if anchor:
        result["D"] = _v33_real(row["D"], "external D", lo=np.nextafter(0.,1.),hi=1000)
    else:
        result["d_geometry"] = _v33_real(
            row["d_geometry"], "independently reported d_geometry",lo=np.nextafter(0.,1.),hi=1000)
        result["geometry_estimand"] = _v33_text(row["geometry_estimand"],"geometry_estimand")
        result["geometry_source"] = _v33_text(row["geometry_source"],"target geometry_source")
    # Duplicate declared identities and bit-identical acquisition curves are
    # refused across splits. This does not verify statistical independence.
    result["acquisition_sha256"] = hashlib.sha256(
        np.ascontiguousarray(np.c_[b,u], dtype="<f8").tobytes()
    ).hexdigest()
    return result


def _v33_flow_log_prediction(ell, u0, D, params):
    """Exact integrated scalar law in logarithmic coordinates.

    du/dln b = c(dc-D)u - a u² ; k=c(dc-D).
    u(ell)^-1 = exp(-k ell)/u0 + a * (1-exp(-k ell))/k.
    The k=0 limit uses ell. The initial observation is an anchor, not a
    target, and its measurement noise is not modelled here.
    """
    c, dc, a = map(float, params)
    k = c * (dc - D)
    t = ell[1:]
    x = k * t
    if not np.isfinite(x).all() or np.any(np.abs(x) > 500):
        raise ValueError("flow scale-coefficient product outside numerical contract")
    with np.errstate(over="ignore", invalid="ignore", divide="ignore", under="ignore"):
        # Stable integral phi = ell * (-expm1(-x)/x), including small |x|.
        ratio = np.ones_like(x)
        np.divide(-np.expm1(-x), x, out=ratio, where=x != 0)
        phi_log = np.log(t) + np.log(ratio)
        base = -x - math.log(u0)
        if a == 0:
            pred = -base
        else:
            pred = -np.logaddexp(base, math.log(a) + phi_log)
    if not np.isfinite(pred).all():
        raise ValueError("nonrepresentable integrated flow prediction")
    return np.r_[math.log(u0), pred]


def _v33_flow_fit(train, contract):
    """Fit on TRAIN only in normalized parameter coordinates.

    Every group's squared residual has unit total weight independent of the
    number of scale samples. The fit and its numerical diagnostics are not
    recalculated from holdout or target observations.
    """
    from scipy.optimize import least_squares

    lower = np.array([contract["bounds"][k][0] for k in ("c", "dc", "a")])
    upper = np.array([contract["bounds"][k][1] for k in ("c", "dc", "a")])
    width = upper - lower
    d = np.array([row["D"] for row in train])
    levels, counts = np.unique(d, return_counts=True)
    if len(levels) < 3 or any(counts < 2):
        return {"status": "NON_IDENTIFIABLE_INSUFFICIENT_EXTERNAL_DIMENSION_LEVELS",
                "level_counts": {str(float(x)):int(y) for x,y in zip(levels,counts)}}
    # Bound entire training solver domain; no extrapolation from absurd
    # parameter/scale combinations or dependence on the holdout.
    max_delta = max(abs(upper[1]-min(d)),abs(lower[1]-max(d)))
    max_logb = max(float(row["ell"][-1]) for row in train)
    if upper[0] * max_delta * max_logb > 500:
        return {"status": "REFUSED_NUMERICAL_DOMAIN_BOUNDS"}
    def unpack(theta):
        return lower + width*theta
    def residual(theta):
        params = unpack(theta)
        parts = [
            (_v33_flow_log_prediction(r["ell"],float(r["u"][0]),r["D"],params)[1:]
             -r["ylog"][1:])/math.sqrt(len(r["u"])-1)
            for r in train
        ]
        return np.concatenate(parts)
    candidates = []
    for initial in ([.5,.5,.5],[.5,.25,.35],[.5,.75,.65]):
        fit = least_squares(residual, initial, bounds=(np.zeros(3),np.ones(3)),
                            max_nfev=1500, ftol=1e-10, xtol=1e-10, gtol=1e-10)
        if fit.success and np.isfinite(fit.x).all() and np.isfinite(fit.cost):
            candidates.append(fit)
    if not candidates:
        return {"status": "NON_ESTIMABLE_FIT_FAILURE"}
    best = min(candidates,key=lambda f:float(f.cost))
    params = unpack(best.x)
    singular = np.linalg.svd(best.jac,compute_uv=False)
    rank = int(np.count_nonzero(
        singular>np.finfo(float).eps*max(best.jac.shape)*singular[0]
    ))
    condition = float(singular[0]/singular[-1]) if singular[-1]>0 else math.inf
    boundary = bool(np.any(best.x < 1e-5) or np.any(best.x > 1-1e-5) or np.any(best.active_mask))
    status = "AVAILABLE_TRAIN_FIT_CONDITIONAL"
    if rank < 3 or not math.isfinite(condition) or condition > contract["max_condition"]:
        status = "NON_IDENTIFIABLE_RANK_OR_CONDITION"
    elif boundary:
        status = "REFUSED_FIT_PARAMETER_BOUNDARY"
    return {
        "status":status,
        "params":{"c":float(params[0]),"dc":float(params[1]),"a":float(params[2])},
        "level_counts":{str(float(x)):int(y) for x,y in zip(levels,counts)},
        "optimizer_successful_starts":len(candidates),
        "normalized_jacobian_singular_values":[float(x) for x in singular],
        "normalized_jacobian_rank":rank,
        "normalized_jacobian_condition":_finite(condition),
        "normalized_jacobian_definition":"parameter coordinates normalized by declared bound widths",
        "parameter_boundary":boundary,
        "train_group_mean_squared_log_error":float(2*best.cost/len(train)),
        "train_dimension_interval":[float(min(d)),float(max(d))],
        "train_initial_coupling_interval":[
            min(float(r["u"][0]) for r in train),max(float(r["u"][0]) for r in train)
        ],
        "train_max_length_ratio":max(float(r["b"][-1]) for r in train),
        "fit_on":"TRAIN_ONLY",
    }


def _v33_flow_supported(row, fitted, *, anchor):
    dlo,dhi = fitted["train_dimension_interval"]
    ulo,uhi = fitted["train_initial_coupling_interval"]
    if not ulo <= float(row["u"][0]) <= uhi:
        return "REFUSED_OUTSIDE_TRAIN_INITIAL_COUPLING"
    if row["b"][-1] > fitted["train_max_length_ratio"]:
        return "REFUSED_OUTSIDE_TRAIN_LENGTH_RATIO"
    if anchor and not dlo <= row["D"] <= dhi:
        return "REFUSED_OUTSIDE_TRAIN_DIMENSION"
    return "SUPPORTED_DECLARED_RANGE_ONLY"


def _v33_flow_inverse(row, fitted):
    """Infer D from held/target coupling only, never use reported geometry.

    A boundary or flat inverse is refused. This is an inverse of the declared
    scalar law, not an automatically discovered physical dimension.
    """
    from scipy.optimize import minimize_scalar

    dlo,dhi = fitted["train_dimension_interval"]
    p = [fitted["params"][k] for k in ("c","dc","a")]
    ell,u,y = row["ell"],float(row["u"][0]),row["ylog"][1:]
    def loss(d):
        diff = _v33_flow_log_prediction(ell,u,float(d),p)[1:]-y
        return float(np.mean(diff**2))
    sol = minimize_scalar(loss,method="bounded",bounds=(dlo,dhi),
                          options={"xatol":1e-8,"maxiter":200})
    if not sol.success or not math.isfinite(sol.fun):
        return {"status":"NON_ESTIMABLE_INVERSE_SOLVER","D_dyn":None}
    eps = max(1e-7, 1e-6*(dhi-dlo))
    estimate=float(sol.x)
    if min(estimate-dlo,dhi-estimate) <= eps:
        return {"status":"REFUSED_INVERSE_BOUNDARY","D_dyn":None}
    y1=_v33_flow_log_prediction(ell,u,estimate+eps,p)[1:]
    y0=_v33_flow_log_prediction(ell,u,estimate-eps,p)[1:]
    sensitivity=float(np.sqrt(np.mean(((y1-y0)/(2*eps))**2)))
    if not math.isfinite(sensitivity) or sensitivity <= 1e-6:
        return {"status":"NON_IDENTIFIABLE_INVERSE_SENSITIVITY","D_dyn":None}
    return {"status":"AVAILABLE_CONDITIONAL_INVERSE","D_dyn":estimate,
            "inverse_log_rmse":float(math.sqrt(sol.fun)),
            "inverse_log_mae":float(np.mean(abs(_v33_flow_log_prediction(ell,u,estimate,p)[1:]-y))),
            "numerical_inverse_sensitivity_rms_per_D":sensitivity,
            "uncertainty":"NOT_CALIBRATED_NO_PHYSICAL_CERTIFICATION"}


def calibrate_scalar_flow(request):
    """Experimental scalar-flow calibration and held-out qualification.

    A coherent declared interaction, length-ratio axis, units, external D
    anchors and disjoint groups are mandatory. Parameters c, d_c and a fit
    only TRAIN. Unknown target D_dyn can be estimated under the frozen scalar
    law only when the holdout meets the caller's explicit predictive limits.
    Target d_geometry is recorded separately and never inserted into the fit.
    The T_log original formula and d_ref=4 default are not changed.
    """
    if not isinstance(request,dict) or request.get("schema")!="tlog-flow-calibration-v1":
        raise ValueError("schema tlog-flow-calibration-v1 required")
    required={"schema","contract","train","holdout"}
    if not required<=set(request) or set(request)-(required|{"targets"}):
        raise ValueError("flow request: missing or unknown fields")
    contract=_v33_flow_contract(request["contract"])
    splits={}
    for key in ("train","holdout","targets"):
        rs=request.get(key,[])
        if not isinstance(rs,list) or len(rs)>256:
            raise ValueError("flow groups: list, maximum 256 per split")
        splits[key]=[_v33_flow_row(r,anchor=key!="targets") for r in rs]
    allrows=sum(splits.values(),[])
    if sum(len(r["u"]) for r in allrows)>50_000:
        raise ValueError("flow group work budget exceeded")
    ids=[r["group"] for r in allrows]
    hashes=[r["acquisition_sha256"] for r in allrows]
    if len(ids)!=len(set(ids)) or len(hashes)!=len(set(hashes)):
        raise ValueError("duplicate group identity or acquisition across train/holdout/targets")
    train,held,targets=(splits[k] for k in ("train","holdout","targets"))
    out={
        "schema":"tlog-flow-calibration-result-v1",
        "candidate":VERSION,
        "status":"NON_ESTIMABLE_CONTRACT",
        "physical_qualification":"NOT_ESTABLISHED",
        "universal_physical_law_established":False,
        "physical_dimension_certified":False,
        "formula_original":"T_log=(d-4)*ln(n); unchanged",
        "model":"du/dln(b)=c*(dc-D)*u-a*u^2; scalar conditional model",
        "parameters_units":{"c":"dimensionless","dc":"dimensionless reference",
                            "a":"inverse of declared coupling_unit"},
        "contract":contract,
        "independence":"DECLARED_ONLY_NOT_VERIFIED",
        "input_counts":{k:len(v) for k,v in splits.items()},
        "same_declared_geometry_and_coupling_source":contract["geometry_source"]==contract["coupling_source"],
        "acquisition_hashes":{k:[r["acquisition_sha256"] for r in v] for k,v in splits.items()},
        "fit":None,
        "holdout":None,
        "targets":[],
        "limitations":[
            "The scalar law is a conditional model, not a universal calibration formula.",
            "Independent D anchors and an externally declared interaction are required; metadata do not establish their physical validity. Identical source labels are not proof of measurement independence.",
            "No uncertainty interval is calibrated; the initial measured coupling is treated as an anchor, not an error model.",
            "Multiple couplings, hidden bias, crossovers and omitted terms can invalidate the model even if an internal fit is good.",
            "Raw positive coupling is required; residuals, TLog-derived scores and automatic substitutions are not admissible.",
            "D_declared, D_dyn, d_geometry and fitted dc are distinct quantities; no conflation or averaging.",
        ],
    }
    if len(train)<6:
        out["status"]="NON_IDENTIFIABLE_INSUFFICIENT_EXTERNAL_GROUPS"
        return out
    fitted=_v33_flow_fit(train,contract)
    out["fit"]=fitted
    if fitted["status"]!="AVAILABLE_TRAIN_FIT_CONDITIONAL":
        out["status"]=fitted["status"]
        return out
    if len(held)<3 or len({r["D"] for r in held})<2:
        out["status"]="REFUSED_INSUFFICIENT_INDEPENDENT_DECLARED_HOLDOUT"
        return out
    p=[fitted["params"][k] for k in ("c","dc","a")]
    observed=[]
    for r in held:
        status=_v33_flow_supported(r,fitted,anchor=True)
        entry={"group":r["group"],"D_declared":r["D"],"support_status":status,
               "group_log_mae":None,"constant_log_mae":None,
               "inverse":{"status":"REFUSED_SUPPORT","D_dyn":None}}
        if status=="SUPPORTED_DECLARED_RANGE_ONLY":
            pred=_v33_flow_log_prediction(r["ell"],float(r["u"][0]),r["D"],p)
            entry["group_log_mae"]=float(np.mean(abs(pred[1:]-r["ylog"][1:])))
            entry["constant_log_mae"]=float(np.mean(abs(r["ylog"][0]-r["ylog"][1:])))
            entry["inverse"]=_v33_flow_inverse(r,fitted)
        observed.append(entry)
    forward=[r["group_log_mae"] for r in observed if r["group_log_mae"] is not None]
    inv=[abs(r["D_declared"]-r["inverse"]["D_dyn"]) for r in observed
         if r["inverse"]["D_dyn"] is not None]
    coverage=len(inv)/len(held)
    failures=[]
    if len(forward)!=len(held):
        failures.append("HOLDOUT_OUTSIDE_TRAIN_SUPPORT")
    if len(forward)!=len(held) or max(forward)>contract["max_holdout_group_log_mae"]:
        failures.append("HOLDOUT_GROUP_LOG_MAE_GATE")
    if coverage<contract["min_holdout_inverse_coverage"]:
        failures.append("HOLDOUT_INVERSE_COVERAGE_GATE")
    if not inv or float(np.mean(inv))>contract["max_holdout_D_mae"]:
        failures.append("HOLDOUT_INVERSE_DIMENSION_MAE_GATE")
    out["holdout"]={
        "status":"PASSED_DECLARED_NUMERICAL_LIMITS" if not failures else "REFUSED_DECLARED_HOLDOUT_LIMITS",
        "groups_total":len(held),"groups_forward_available":len(forward),
        "group_mean_log_mae":float(np.mean(forward)) if forward else None,
        "max_group_log_mae":max(forward) if forward else None,
        "group_mean_constant_log_mae":float(np.mean([r["constant_log_mae"] for r in observed if r["constant_log_mae"] is not None])) if forward else None,
        "inverse_available":len(inv),"inverse_coverage":coverage,
        "inverse_D_mae":float(np.mean(inv)) if inv else None,
        "groups":observed,
        "failed_gates":failures,
        "fit_influenced_by_holdout":False,
    }
    passed=not failures
    out["status"]="AVAILABLE_CONDITIONAL_PREDICTIVE_CALIBRATION" if passed else "REFUSED_HOLDOUT"
    for r in targets:
        status=_v33_flow_supported(r,fitted,anchor=False)
        entry={"group":r["group"],"d_geometry":r["d_geometry"],
               "geometry_estimand":r["geometry_estimand"],"geometry_source":r["geometry_source"],
               "D_declared":None,"dc_fit":fitted["params"]["dc"],
               "same_declared_geometry_and_coupling_source":r["geometry_source"]==contract["coupling_source"],
               "D_dyn":None,"support_status":status,
               "status":"REFUSED_HOLDOUT" if not passed else status,
               "physical_qualification":"NOT_ESTABLISHED"}
        if passed and status=="SUPPORTED_DECLARED_RANGE_ONLY":
            inverse=_v33_flow_inverse(r,fitted)
            entry.update(inverse)
            if inverse["D_dyn"] is not None:
                mae=inverse["inverse_log_mae"]
                # Apply the same declared log-MAE discrepancy limit as holdout.
                if mae > contract["max_holdout_group_log_mae"]:
                    entry.update(status="REFUSED_TARGET_FLOW_MODEL_DISCREPANCY",D_dyn=None)
        out["targets"].append(entry)
    return out


def _v33_flow_cli(argv):
    p=argparse.ArgumentParser(
        description="TLog: conditional scalar-flow calibration / étalonnage expérimental conditionnel",
        epilog="JSON schema tlog-flow-calibration-v1 required; raw positive measured coupling only, TRAIN/HOLDOUT declared independently.",
        allow_abbrev=False,
    )
    p.add_argument("--input",required=True,help="explicit JSON request")
    p.add_argument("--output")
    q=p.parse_args(argv)
    try:
        s46_protect_paths(p,[q.input],[q.output])
        if pathlib.Path(q.input).suffix.lower()!=".json":
            raise ValueError("flow calibration requires explicit JSON contract")
        before=_v33_input_sha(q.input)
        result=calibrate_scalar_flow(_v33_json_object(q.input))
        if before!=_v33_input_sha(q.input):
            raise ValueError("input changed during read/computation")
        result["raw_file_sha256"]=before
        _v33_write_json(result,q.output,q.input)
        return 0
    except (ValueError,TypeError,OverflowError,OSError,RuntimeError,ArithmeticError) as exc:
        p.error(str(exc))


def _v33_flow_selftest():
    # Software-only exact closed-law witness; not a scientific dataset.
    b=np.array([1.,1.2,1.7,2.5,4.])
    p=[.72,3.4,.45]
    def row(group,D,u0):
        ell=np.log(b);k=p[0]*(p[1]-D)
        phi=ell if k==0 else -np.expm1(-k*ell)/k
        u=1/(np.exp(-k*ell)/u0+p[2]*phi)
        return {"group":group,"D":D,"b":b.tolist(),"u":u.tolist()}
    train=[row(f"T{j}{i}",D,u) for j,D in enumerate((2.,3.,4.,5.))
           for i,u in enumerate((.10,.25))]
    held=[row(f"H{j}",D,.14+.02*j) for j,D in enumerate((2.5,3.5,4.5))]
    target=row("Q",3.2,.17);target.pop("D")
    target.update(d_geometry=3.1,geometry_estimand="declared independent local proxy",geometry_source="fixture")
    contract={
        "axis_kind":"length_ratio","axis_unit":"dimensionless","coupling_unit":"dimensionless",
        "coupling_source":"fixture raw independently measured", "measurement_representation":"raw_positive_coupling",
        "geometry_source":"fixture external anchors","geometry_independent":True,"interaction":"fixture scalar law",
        "split_provenance":"separate fixture groups",
        "bounds":{"c":[.1,2.],"dc":[1.,8.],"a":[0.,2.]},
        "max_condition":1e6,"max_holdout_group_log_mae":1e-5,
        "max_holdout_D_mae":1e-5,"min_holdout_inverse_coverage":1.,
    }
    req={"schema":"tlog-flow-calibration-v1","contract":contract,"train":train,
         "holdout":held,"targets":[target]}
    good=calibrate_scalar_flow(req)
    badheld=[dict(r,u=[float(v*(1+0.25*i)) for i,v in enumerate(r["u"])]) for r in held]
    bad=calibrate_scalar_flow(dict(req,holdout=badheld))
    deficient=calibrate_scalar_flow(dict(req,train=train[:4]))
    checks={
        "exact_known_scalar_fit":good["status"]=="AVAILABLE_CONDITIONAL_PREDICTIVE_CALIBRATION"
                              and max(abs(good["fit"]["params"][k]-v) for k,v in zip(("c","dc","a"),p))<1e-5,
        "target_dimension_separate":good["targets"][0]["d_geometry"]==3.1
                             and good["targets"][0]["D_dyn"] is not None
                             and abs(good["targets"][0]["D_dyn"]-3.2)<1e-5,
        "holdout_no_refit":good["fit"]==bad["fit"] and bad["status"]=="REFUSED_HOLDOUT"
                       and bad["targets"][0]["D_dyn"] is None,
        "insufficient_dimensional_anchors":deficient["status"]=="NON_IDENTIFIABLE_INSUFFICIENT_EXTERNAL_GROUPS",
        "not_physical":good["physical_qualification"]=="NOT_ESTABLISHED"
                    and not good["physical_dimension_certified"],
        "theory_reference_preserved":tension_formula(3.,100)==-math.log(100.),
    }
    for name,changed in (
        ("residual_refused",dict(req,contract=dict(contract,measurement_representation="residual"))),
        ("undeclared_geometry_refused",dict(req,contract=dict(contract,geometry_independent=False))),
        ("duplicate_group_refused",dict(req,holdout=[train[0]]+held)),
        ("constant_group_refused",dict(req,holdout=[dict(held[0],u=[1.]*len(b))]+held[1:])),
    ):
        try:
            calibrate_scalar_flow(changed)
        except ValueError:
            checks[name]=True
        else:
            checks[name]=False
    return {"tests":checks,"passed":sum(checks.values()),"total":len(checks),
            "all_passed":all(checks.values()),"scope":"software_contracts_only"}


# === END TLOG 22 CALIBRATION_CONDITIONNELLE_DU_FLOT ===


# === BEGIN TLOG 23 TABLE_UNIQUE_DES_INTERFACES ===
# Extending the toolkit requires one explicit entry here. No runtime wrapping,
# replacement or source loading: every callable is defined statically above.
V30_ROUTES: Dict[str, Callable[[List[str]], int]] = {
    '--f3': f3_main,
    '--blackbox': f3_main,
    '--multiaxis': lambda argv: s46_feature_cli(argv, 'multiaxis'),
    '--loupe': lambda argv: s46_feature_cli(argv, 'loupe'),
    '--periodic-exploratory': s46_periodic_cli,
    '--s55-spectrum': lambda argv: s55_feature_cli(argv, 's55-spectrum'),
    '--s55-axis': lambda argv: s55_feature_cli(argv, 's55-axis'),
    '--qualified-growth': lambda argv: s57_qualified_cli(argv, 'growth'),
    '--qualified-battery': lambda argv: s57_qualified_cli(argv, 'battery'),
    '--s57-multiflux': s57_multiflux_cli,
    '--prospective': s61_prospective_cli,
    '--s80-f3-cloud': s80_f3_cloud_cli,
    '--detrend': _v33_detrend_cli,
    '--calibrate-flow': _v33_flow_cli,
}

V30_EXTENSION_SELFTESTS: Dict[str, Callable[[], Any]] = {
    'S46_integration': s46_extension_selftest,
    'S47_LB_model_guard': s47_lb_model_guard_selftest,
    'S51_D1_grid_metadata': s51_d1_grid_metadata_selftest,
    'S55_additive_contract': s55_extension_selftest,
    'S57_qualification': s57_qualification_selftest,
    'S57_multiflux': s57_multiflux_selftest,
    'S61_prospective': s61_prospective_selftest,
    'S61_stable_separation': s61_stable_separation_selftest,
    'S62_D2_original_slots': s62_f3_d2_selftest,
    'S62_qualified_separation': s62_qualified_separation_selftest,
    'S80_unordered_geometry': s80_unordered_geometry_selftest,
    'V33_controlled_preprocessing': _v33_detrend_selftest,
    'V33_conditional_flow_calibration': _v33_flow_selftest,
}
# === END TLOG 23 TABLE_UNIQUE_DES_INTERFACES ===

if __name__ == "__main__":
    raise SystemExit(main())
