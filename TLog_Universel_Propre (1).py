#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# TLog Universel Propre 2.0.0 — réécriture des moteurs, 2026-12-28,
# sur le mot de Zackary Drasse-Ménard : privé, rien publié.
# Archive intacte nommée : TLog_Private_Next_Monolith.py
# 3.13.0-private-gouvernance-section37, SHA-256 a17b6068c1626335
# 87f92816f8f61c42cdc0a1a8ca2f563d466aa4e6e5b02b2f ; original
# V3.2.4 intact f89401dc... Théorie C1-C8 embarquée verbatim.
#
# Architecture, autour des classes, qualification avant mesure :
#   donnée -> qualification unique -> C1 confinement,
#   C2 saturation-rugosité, C3 criticité-transition,
#   C4 criticité-ralentissement, C5 dynamique-complexité,
#   C6 chaos, C7 nulls simples, C8 IAAFT seul -> lecture
#   ancres/rang, seuils axe/rotation/cascade/mono, cassure,
#   aiguillage, hybride explicite seulement, gouvernance.
# Cascade : rangs C7/C8 du seuil central contre nulls sélectionnés
# (--nulls, défaut sûr iaaft,blanc,fbm_h05 sans permutation ;
# permutation seulement explicite avec --exchangeability iid ;
# blocs circulaires et résidus de tendance lisse sans iid).
# Chaque seuil sort avec sa zone d'instabilité multi-fenêtres,
# jamais point seul ; le pas d'échantillonnage se déclare.
#
# Routes canoniques seulement, une porte par tâche :
#   lecture    : --qualification | --ancres | --rang
#   seuils     : --axe | --rotation | --cascade | --mono |
#                --cassure | --aiguillage
#   hybride    : --hybride --enable-hybride (explicite,
#                non certifié, jamais diagnostic)
#   portes     : --evaluate-gates (opt-in, protocole
#                préenregistré, candidat ou abstention)
#   conditions : --tlog-conditions (opt-in, opérateur/axe D/
#                multi-échelles déclarés ou calibration jeu A/B,
#                refus sinon, jamais de référence figée ;
#                statut gradué hors échantillon si calibration)
#   survie     : --survie (opt-in, durée/événement, censure à
#                droite explicite, KM/log-rank/Cox propre,
#                baselines, hors échantillon, non certifié)
#   calibration: --calibration-d --enable-calibration-d
#                (opt-in explicite, formule sœur de T_log,
#                découpage temporel/blocs déclaré, apprend
#                R et s sur A, évalue et inverse D sur B,
#                refus de fuite, domaine de validité nommé,
#                statut gradué CALIBREE_VALIDEE_HORS_ECHANTILLON /
#                CALIBREE_FRAGILE / NON_VALIDEE, seuils gelés B)
#   multi-ref  : --multi-references --enable-multi-references
#                (opt-in explicite, flot couplé deux observables,
#                dc1/dc2 apprises séparément sur A, évaluées
#                sur B, refus non identifiable, statut gradué)
#   direction  : --direction-rang --enable-direction-rang
#                (opt-in explicite, d_erank/d_pr deux
#                familles séparées jamais moyennées,
#                descriptif seulement, jamais verdict)
#   figures    : --figures DIR opt-in défaut OFF sur
#                --rotation/--cascade/--ancres/--axe/--mono
#                (micro+méso PNG depuis le JSON mesuré) ;
#                route --figures macro multi-JSON
#   gouvernance: --protocole | --verify | --capabilities |
#                --selftest | --theory | --doctor
# Aucune ancienne route n'est une commande ici ; correspondance
# documentée dans --capabilities, exclues nommées, archive intacte.
# Référence 4, T_log, régime et prédiction non démontrés,
# écrit dans les sorties. Tests et calibrations hors fichier.
# Source modulaire : modules_propre/ ; ce fichier est assemblé
# par modules_propre/build_propre.py, ne pas éditer à la main.
"""TLog Universel Propre — instrument agnostique C1-C8.

Qualification avant mesure, familles à un vote, anti-bord strict,
garde anti-artefact m, rang plutôt qu'alarme, abstention,
zone d'instabilité et pas d'échantillonnage déclaré.
Aucun résultat de campagne embarqué ; autotests logiciels seulement.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import pathlib
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple, Union

import numpy as np
from scipy import signal as sp_signal
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist

VERSION = "2.11.0-universel-propre-direction-rang"
SCHEMA_ID = "tlog-universel-propre-v11"
SCEAU_SHA256 = 'fd409e50db89179f5f2ea8f4dc80f430830a50535cd1a9fb3a4c3aa764967911'
MODULES_PRESENTS = [
    "entete", "theorie", "numerique", "estimateurs", "nulls", "axe",
    "familles_cassure", "qualification", "classes_ancres",
    "cascade_mono", "rang", "anti_bord_grille", "aiguillage",
    "hybride", "rotation", "zone_pas", "gouvernance", "portes",
    "figures", "conditions_tlog", "survie", "calibration_d",
    "multi_references", "direction_rang",
    "routes",
]

# Théorie C1-C8 embarquée verbatim, SHA vérifié par --verify.
THEORIE_C1_C8_SHA256 = "60717262c14c64d2602cfdd049115ec6e69c47792263891d4896682a55f03809"
THEORIE_C1_C8 = 'CLASSE 1 : MÉTHODES DE CONFINEMENT\n\nObjectif : Mesurer si le système reste borné et revient, ou s\'il fuit.\n\n1. Ratio d\'étendue\n   - Description : Étendue de la deuxième moitié comparée à la première.\n   - Pourquoi c\'est une ancre de confinement : Borné et stable si le système est confiné, croissant s\'il fuit.\n\n2. Ratio d\'écart-type\n   - Description : Écart-type du dernier quart comparé au premier quart.\n   - Pourquoi c\'est une ancre de confinement : Mesure la croissance ou la saturation de l\'amplitude.\n\n3. Retour à la moyenne\n   - Description : Tendance du système à revenir vers son niveau de base.\n   - Pourquoi c\'est une ancre de confinement : Un système confiné revient, un système en fuite dérive.\n\nPhilosophie : Ces méthodes lisent le confinement directement. Le confinement n\'est pas la rugosité : un système confiné peut être rugueux ou lisse.\n\nCLASSE 2 : MÉTHODES DE SATURATION-RUGOSITÉ (d < 4)\n\nObjectif : Mesurer la rugosité du signal, la structure stable, le "sol" du système.\n\n1. Higuchi Fractal Dimension (HFD)\n   - Description : Mesure la rugosité du signal via la longueur de courbe à différentes échelles.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Bornée par la topologie des séries temporelles.\n\n2. Katz Fractal Dimension\n   - Description : Ratio distance totale / extension maximale du signal.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Simple, rapide, pour signaux stationnaires.\n\n3. Petrosian Fractal Dimension\n   - Description : Basée sur les changements de signe de la dérivée.\n   - Plage typique : 1.0 - 1.5\n   - Pourquoi c\'est une ancre de saturation-rugosité : Très rapide, pour détection en temps réel.\n\n4. Sevcik Fractal Dimension\n   - Description : Approximation de la dimension de Hausdorff pour courbes.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Alternative simple à Higuchi.\n\n5. Box-Counting (Dimension de Minkowski)\n   - Description : Compte les boîtes nécessaires pour couvrir la courbe.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Méthode classique, intuitive.\n\n6. DFA + Hurst (d = 2 - H)\n   - Description : Calcule l\'exposant de Hurst après détreding, puis déduit d.\n   - Plage typique : 1.0 - 2.0\n   - Pourquoi c\'est une ancre de saturation-rugosité : Robustesse aux tendances non-stationnaires.\n\n7. Entropie Permutée\n   - Description : Complexité basée sur l\'ordre des motifs.\n   - Plage typique : 0.0 - 1.0 (normalisé)\n   - Pourquoi c\'est une ancre de saturation-rugosité : Mesure l\'ordre/désordre séquentiel.\n\nPhilosophie : Ces méthodes donnent la dimension minimale et la rugosité. La rugosité n\'est pas le confinement, lu en C1.\n\nCLASSE 3 : MÉTHODES DE CRITICITÉ-TRANSITION (d ≈ 4)\n\nObjectif : Mesurer la dimension de transition, la complexité apparente des interactions actuelles.\n\n1. Dimension de Corrélation (D₂)\n   - Description : Mesure la densité de points dans l\'espace des phases.\n   - Pourquoi c\'est une ancre de criticité-transition : Capture la complexité dynamique immédiate.\n\n2. Algorithme de Grassberger-Procaccia\n   - Description : Implémentation pratique de D₂.\n   - Pourquoi c\'est une ancre de criticité-transition : Standard pour l\'analyse de chaos déterministe.\n\n3. Dimension d\'Information (D₁)\n   - Description : Basée sur l\'entropie de Shannon.\n   - Pourquoi c\'est une ancre de criticité-transition : Mesure la complexité informationnelle.\n\n4. Visibility Graph\n   - Description : Transforme la série en réseau et mesure sa dimension fractale.\n   - Pourquoi c\'est une ancre de criticité-transition : Capture les propriétés de transition.\n\n5. Two-Nearest Neighbors (TwoNN)\n   - Description : Estimation par plus proches voisins.\n   - Pourquoi c\'est une ancre de criticité-transition : Méthode statistique robuste pour dimension modérée.\n\n6. DANCo\n   - Description : Combine l\'estimateur MLE avec une correction du biais de courbure.\n   - Pourquoi c\'est une ancre de criticité-transition : Haute fidélité pour systèmes modérément complexes.\n\n7. Fisher Information Metric\n   - Description : Utilise la géométrie de l\'information.\n   - Pourquoi c\'est une ancre de criticité-transition : Sensible aux transitions de phase.\n\nPhilosophie : Ces méthodes lisent la géométrie au point de bascule. Le ralentissement critique se lit en C4.\nCLASSE 4 : MÉTHODES DE CRITICITÉ-RALENTISSEMENT\n\nObjectif : Mesurer le ralentissement critique, les corrélations qui croissent au point de bascule.\n\n1. Temps de corrélation intégré (tau)\n   - Description : Somme des autocorrélations, durée de la mémoire du système.\n   - Pourquoi c\'est une ancre de ralentissement : Tau croît au point critique.\n\n2. Autocorrélation lag-1\n   - Description : Corrélation entre valeurs voisines.\n   - Pourquoi c\'est une ancre de ralentissement : Elle tend vers 1 au ralentissement critique.\n\n3. Susceptibilité\n   - Description : Réponse du système à une petite perturbation, variance croissante.\n   - Pourquoi c\'est une ancre de ralentissement : Elle croît au point de bascule.\n\nPhilosophie : Ces méthodes lisent le ralentissement, pas la géométrie de transition, lue en C3. La criticité peut se manifester sur plusieurs chemins.\n\nCLASSE 5 : MÉTHODES DE DYNAMIQUE-COMPLEXITÉ (d > 4)\n\nObjectif : Capturer la dimension maximale, les degrés de liberté cachés, la complexité dynamique du système.\n\n1. Estimateur de Levina-Bickel (MLE)\n   - Description : Maximum Likelihood Estimation via plus proches voisins.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Peut révéler des dimensions élevées cachées.\n\n2. PCA intrinsèque\n   - Description : Nombre de composantes pour 95% de la variance.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Capture la dimension apparente en multivarié.\n\n3. Local PCA\n   - Description : PCA appliquée localement.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Détecte les variations locales de dimension.\n\n4. Dimension de Graphe (Cluster-Growing)\n   - Description : Compte comment le nombre de nœuds accessibles croît avec la distance topologique.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Non bornée, peut être très élevée.\n\n5. Homologie Persistante\n   - Description : Utilise la topologie algébrique pour trouver des "trous" dans les données.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Mesure la topologie complexe.\n\n6. Mixture de Facteurs (MFA)\n   - Description : Modélisation par sous-espaces multiples.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Adaptée aux données hétérogènes.\n\n7. Dimension Algorithmique (Kolmogorov)\n   - Description : Complexité de la description la plus courte.\n   - Pourquoi c\'est une ancre de dynamique-complexité : Non bornée théoriquement.\n\nPhilosophie : Ces méthodes cherchent les dimensions cachées et la complexité dynamique. Une valeur élevée dit la complexité du système, pas son chaos.\nCLASSE 6 : MÉTHODES DE CHAOS (Divergence)\n\nObjectif : Mesurer le chaos et la divergence dynamique, la sensibilité du système.\n\n1. Pente spectrale (β)\n   - Description : Décroissance en fréquence P(f) ∝ f^{-β}.\n   - Pourquoi c\'est une ancre de chaos : Mesure universelle de structure temporelle.\n\n2. Exposant de Hurst (H)\n   - Description : Persistance/anti-persistance.\n   - Pourquoi c\'est une ancre de chaos : Référence standard pour auto-similarité.\n\n3. Entropie d\'échantillon (Sample Entropy)\n   - Description : Complexité/prédictibilité.\n   - Pourquoi c\'est une ancre de chaos : Mesure de régularité indépendante.\n\n4. Coefficient de Lyapunov maximal (λ)\n   - Description : Sensibilité aux conditions initiales.\n   - Pourquoi c\'est une ancre de chaos : Référence de stabilité dynamique.\n\n5. Indice de multifractalité (Δα)\n   - Description : Largeur du spectre multifractal.\n   - Pourquoi c\'est une ancre de chaos : Mesure d\'hétérogénéité structurelle.\n\n6. Spectre de singularités\n   - Description : Distribution des dimensions locales.\n   - Pourquoi c\'est une ancre de chaos : Signature complète des échelles.\n\nPhilosophie : Ces méthodes lisent le chaos et la divergence du système, sa sensibilité et son instabilité dynamique.\n\nCLASSE 7 : MÉTHODES NULL SIMPLES (Point de Référence)\n\nObjectif : Donner une mesure de base indépendante, sans le spectre de la série, référence des classes C1 à C4.\n\n1. Bruit blanc\n   - Description : Série aléatoire sans structure temporelle, même moyenne et même écart-type.\n   - Comment elle sert de référence : Référence d\'absence de structure.\n\n2. Mouvement brownien fractionnaire (fBm, H = 0,5)\n   - Description : Série auto-similaire de référence.\n   - Comment elle sert de référence : Référence d\'auto-similarité neutre.\n\n3. Permutation\n   - Description : Mêmes valeurs, ordre mélangé.\n   - Comment elle sert de référence : Référence sans ordre temporel.\n\nPhilosophie : Ces méthodes ne donnent pas directement d pour T_log. Elles qualifient C1 confinement, C2 saturation-rugosité, C3 criticité-transition et C4 criticité-ralentissement, à taille, fenêtre et cadence égales.\n\nCLASSE 8 : MÉTHODE NULL SPECTRALE (IAAFT)\n\nObjectif : Donner la référence qui garde le spectre et la distribution de la série, référence de dynamique non linéaire pour C5 dynamique-complexité et C6 chaos seulement.\n\n1. IAAFT\n   - Description : Surrogat qui garde la distribution et le spectre, phases randomisées.\n   - Comment elle sert de référence : Référence de structure linéaire sans dynamique non linéaire.\n\nPhilosophie : Cette méthode ne donne pas directement d pour T_log. Sortir de ce nul dit qu\'il reste de la dynamique au-delà du spectre et de la distribution. Séparation C7/C8 non démontrée au critère gelé le 27 décembre 2026, définition de travail restreinte à C5 et C6, là où l\'écart est mesuré.\n\n\nTITRE : Le Paramètre de Tension Logarithmique\n\n\nT_log : Un Indicateur de Régimes Dynamiques\n\n\nAUTEUR : TagPrint\n\n\nDATE : ∞\n\n\nRÉSUMÉ :\n\nCe document introduit le paramètre T_log, une mesure heuristique conçue pour classifier la dynamique de systèmes complexes.\nInspiré par les concepts de dimension critique en physique statistique, T_log évalue si un système tend vers la **saturation (stabilité)**,\nla **criticité (transition)** ou la **divergence (instabilité)** en fonction de sa taille (n) et de sa dimension effective (d).\nSa formulation simple permet de caractériser l\'état d\'un système et d\'anticiper son évolution, avec des applications potentielles\ndans des domaines variés allant des réseaux sociaux à la cosmologie.\n\n\n\n1.\n\nINTRODUCTION\n\n\nL\'analyse des systèmes complexes requiert des indicateurs pour caractériser leur état dynamique.\nLes systèmes évoluent rarement de manière linéaire ; ils traversent des régimes distincts de stabilité, de transition rapide ou de croissance chaotique.\nLe paramètre T_log est proposé comme un outil simple pour identifier ces régimes en se basant sur deux propriétés fondamentales :\nla taille du système et sa structure dimensionnelle.\n\n\n2.\n\nFORMULATION MATHÉMATIQUE\n\nLe paramètre de tension est défini par :\n\nT_log(n, d) = (d - 4) * log(n)\n\nOù :\n- d : La dimension effective (ou fractale) du système.\n- n : La taille de l\'échantillon ou du système (nombre de points).\n- 4 : La dimension critique (d_crit), point de référence où T_log est nul.\n\nLe signe de T_log dépend de la position de d par rapport à d_crit = 4.\n\n\n3.\n\nLA GRAMMAIRE DE LA MANIFESTATION\n\nT_log permet de diagnostiquer l\'état structurel et énergétique d\'un système selon trois régimes fondamentaux :\n\n- Saturation (Stabilité / Confinement) :\nCondition : T_log < 0 (quand d < 4)\nAction : L\'énergie est BLOQUÉE/CONFINÉE. Tendance à l\'ordre stable.\nSignification : La taille (n) domine la complexité (d). Le système est contraint à une structure de basse dimension,\nfavorisant la stabilité et le confinement énergétique (ex : Soleil, Fluctuations des marchés calmes).\n\n- Criticité (Équilibre / Transition) :\nCondition : T_log ≈ 0 (quand d ≈ 4)\nAction : L\'énergie est libérée de manière optimale, critique. Tendance à la transition.\nSignification : Équilibre parfait entre la taille (n) et la complexité (d). Le système est au seuil de transition (point de bascule).\n\n- Divergence (Instabilité / Explosion) :\nCondition : T_log > 0 (quand d > 4)\nAction : L\'énergie est AMPLIFIÉE/LIBÉRÉE. Tendance au chaos.\nSignification : La complexité (d) domine la taille (n). Le système est en dynamique-complexité élevée (C5), le chaos se lisant en C6,\nfavorisant une instabilité structurelle (ex : Processus chaotiques, Tsunami).\n\n\n4.\n\n\nAVANTAGES ET LIMITES\n\n\nAvantages :\n- Simplicité :\nFacile à calculer une fois n et d connus.\n\n- Généralité :\nConceptuellement indépendant de la nature spécifique du système.\n\n- Pouvoir interprétatif :\nFournit une classification qualitative immédiate des dynamiques.\n\nLimites :\n- Heuristique :\nLa formule n\'est pas dérivée d\'un principe premier pour tous les domaines ; c\'est un modèle inspiré de la physique.\n\n- Dépendance à d :\nL\'utilité du paramètre repose entièrement sur une définition et une mesure robuste\xa0de la dimension effective d.\n\n- Universalité à prouver :\nLa pertinence de la référence d=4 doit être validée empiriquement dans chaque domaine d\'application.\n\n\n---\n\n\nVoie 1 : L\'Hypothèse de la "Dimension fixe" (La Loupe de Surface)\nDans cette approche, on accepte que la donnée (série temporelle) soit une projection simplifiée du système.\n\n\nPhilosophie :\n\n\nOn considère que même si le système global est multidimensionnel, le signal mesuré (par ex: le taux de PM2.5) contient\nune "empreinte" suffisante pour mesurer son intensité entre différentes villes ou périodes et comprendre sa dynamique (par ex: pm2.5 vs ville).\nLe but n\'est plus de prédire la vraie tension ultime du système (par ex: climatique), mais de surveiller sa résilience. Ou plutôt sa tension.\n\n\nLe risque :\n\n\nLe risque est l\'aveuglement. Si la "corde" (le signal PM2.5) casse à cause d\'une force invisible à cette échelle (ex: une nouvelle interaction chimique complexe),\nle modèle\xa0de base fixé avec un d fixe ne le verra qu\'une fois la rupture consommée.\xa0\n\n\n---\n\n\nVoie 2 : La "Triangulation d\'Échelle" (La Loupe Multidimensionnelle)\xa0La Stratégie des ancres C1 à C8 (Confinement, Saturation-Rugosité, Criticité-Transition, Criticité-Ralentissement, Dynamique-Complexité, Chaos, Null simples, Null spectral IAAFT)\n\n\nCette voie refuse de se contenter d\'une seule mesure de $d$ et cherche à capturer la "vraie tension".\n\n\nPhilosophie :\n\n\nOn considère que pour valider scientifiquement le régime du système, il faut tester si la complexité des régimes la tension à travers les régimes.\nÀ l\'aide d\'ajout de plusieurs méthodes, ainsi reflétant différent régime du système (saturation, critique, divergence).\n\n\n2. La Phase Holographique (Avant le $T_{log}$ finale)\n\nC\'est l\'étape de la "loupe multiple". Avant de dire quoi que ce soit sur le systèmes/datas étudié, projetez les données sur trois ancres\n(Saturation, Transition, Divergence). Ce que vous voyez : Non pas un point, mais un spectre. Cela ne porte pas sur une simple comparaison de méthodes,\nmais sur un système dynamique. Vous ne cherchez pas la convergence (que tous les $d$ disent la même chose), vous cherchez à capturer le système\nentre plusieurs feux. La Stratégie des ancres C1 à C8 (Confinement, Saturation-Rugosité, Criticité-Transition, Criticité-Ralentissement, Dynamique-Complexité, Chaos, Null simples, Null spectral IAAFT).\n\n\nIl faut forcer le système à révéler sa tension en calculant :\n\nUne Ancre de Saturation ($d_{bas}$) : Utiliser une méthode type Higuchi ou Katz (bornée entre 1 et 2). Elle représente la structure stable, le "sol" du système.\nUne Ancre de Transition ($d_{moyen}$) : Utiliser la PCA ou la Dimension d\'Information. Une dimension se rapprochant de la criticité. Elle capte la complexité\napparente des interactions actuelles.\nUne Ancre de Divergence ($d_{haut}$) : Utiliser un estimateur type Levina-Bickel ou la dimension de Lyapunov sur\nl\'espace des phases. Elle va chercher les degrés de liberté cachés, là où le système pourrait "exploser".\nDes Ancres null C7 et C8 ($d_{null}$) :\xa0Elle est conçue pour servir de "contrepoids" ou de validation aux méthodes (M1), (M2) et (M3).\nL\'important est que C7 et C8, les références nulles, soient indépendantes conceptuellement des classes C1 à C6, tout en étant calculable sur les mêmes données.\n\n\nOn calibre des $d$ de différentes natures :\xa0\n\n\nC\'est le point le plus important : on ne conclut rien tant que la robustesse n\'est pas prouvée. Avant de parler d\'hologramme ou de tension,\nchaque $d$ calculé (HFD, PCA, Levina-Bickel, etc.) doit passer par des tests de stress (bruit, perte de données, sensibilité aux paramètres, etc).\nEnfin savoir si le signal est "réel" : Intégrer des modèles nuls,\xa0et des analyses de falsification.\xa0\n\n\nPour vérifier que les références nulles C7 et C8 sont bien définies, elles doivent passer ces tests :\n1. **Invariance d\'échelle** : Rester stable sous changement d\'unités\n2. **Monotonie** : Varier de manière cohérente avec la complexité\n3. **Interprétabilité** : Avoir une signification physique claire\n4. **Robustesse** : Résister au bruit de mesure\n\nCe n\'est qu\'une fois que l\'on sait que chaque méthode est "solide" (qu\'elle ne produit pas qu\'un seul signal aléatoire) que l\'on peut penser à la triangulation.\n\n\n2.1. La non-convergence comme Signal, pas comme Erreur\n\nJe rejette l\'idée que les ancres (les différents $d$) doivent être "proches" pour que le système soit cohérent. Si une méthode de base dimension (saturation)\ndonne $d=1.5$ et une méthode de haute dimension (divergence) donne $d=8$, cet écart n\'est pas un "flou" à corriger ou à éliminer par un seuil. C\'est la\nsignature réelle de la complexité du système à cet instant $t$. Dire que le système est en "mutation" seulement si l\'image est floue est une conclusion hâtive.\nLe système est cet hologramme de tensions multiples. Vouloir rapprocher les points, c\'est falsifier la nature intrinsèque des données. D\'où l\'important d\'une bonne\npréparations, vérification et nettoyage des données. La Vraie Tension : Elle ne se trouve pas dans un point moyenné, mais dans l\'étendue totale du spectre\ncouvert par les différents $d$. La Triangulation sans perte : Au lieu de chercher à produire un chiffre unique qui rassurerait l\'observateur, la triangulation\ndoit servir à cartographier l\'incertitude. Si vous avez trois régimes ($d$ bas, moyen, haut), la "tension" est le champ de force qui existe entre eux.\n\n\nApplication :\xa0 doit vérifier que chaque méthode calcule un signale réelle et pas fictif du système. La Voie 2 cherche à prouver\nscientifiquement que la tension mesurée n\'est pas un mirage en calibrant le système sur plusieurs dimensions.\n\n\n\n\n3. La Triangulation (Le Spectre de Tension)\n\nCalcule un $T_{log}$ final avec incertitude.\n\n\nLa triangulation ne doit pas être un prétexte pour lisser la donnée, mais elle reste une étape nécessaire pour extraire la "substance" du système.\nC\'est là que réside la subtilité : trianguler n\'est pas moyenner.\xa0La triangulation est l\'acte de faire interagir les régimes pour voir ce qu\'ils révèlent\nensemble, sans pour autant sacrifier la singularité de chaque mesure.\n\n\n"Vecteur de Tension" comme approche géométrique pour la triangulation.\xa0\u200bL\'idée de traiter les d comme un vecteur.\xa0\u200b\n\n\nPrincipe :\n\n\nOn définit un point de référence (le système au repos), qualifié par C7 et C8.\nChaque ancre (d_{confinement}, d_{rugosite}, d_{transition}, d_{ralentissement}, d_{complexite}, d_{chaos}, d_{null}, d_{iaaft}) devient une coordonnée dans un espace à 8 dimensions.\xa0\n\n\nLa Triangulation comme "Confrontation de Vérités"\n\n\nSi on ne fait que l\'étaler (le spectre), on a une collection de mesures. Si on triangule, on cherche la tension structurelle.\xa0\nImaginez trois cordes tirant un objet dans trois directions (les trois régimes). L\'objet ne va pas au "centre" (moyenne),\nil se déplace là où la tension est la plus forte.\xa0Le $T_{log}$ final devient alors la mesure de cette force résultante. C\'est cela\nqui rend le signal "réel" :\xa0 il est la tension, le\xa0point d\'équilibre (ou de rupture) des méthodes et régimes testées.\n\n\nPourquoi la méthode de "moyennes" sont incorrectes ici ? Car elles partent du principe que l\'écart entre les mesures est une "erreur".\xa0Dans les systèmes\ncomplexes,\xa0l\'écart entre un $d$ de base et un $d$ de haute dimension est l\'information la plus précieuse.\xa0Moyenner, c\'est considérer que le\xa0système\ndoit se comporter de manière ordonnée. Trianguler sans moyenner, c\'est accepter que le système puisse être simultanément simple et chaotique.\xa0\nOn vérifie la robustesse de chaque "loupe" (Test de stress). On étale les résultats pour voir le spectre (L\'image holographique). On triangule pour définir la\nTension Globale, qui n\'est pas une moyenne, mais la mesure de l\'écartement et de la puissance des régimes en présence.\xa0C\'est ainsi que l\'on obtient un\n$T_{log}$ qui a une chance de conclure sur un régime global de manière fiable.\xa0On ne cherche pas à réduire le bruit, on cherche à comprendre ce que le\nbruit nous dit de la structure.\n\n\n\n\nCONCLUSION\n\n\nLe paramètre T_log est proposé comme un puissant outil heuristique pour l\'analyse des systèmes complexes.\nEn reliant la taille (n) et la structure (d) d\'un système, il offre un cadre unifié pour identifier les régimes de saturation, de criticité et de divergence.\nBien que son universalité nécessite des validations empiriques approfondies, il constitue un point de départ prometteur pour analyser\net anticiper les transitions structurelles dans des contextes variés.\n\n\n\n\n'

CLASSES_C1_C8 = {
    "C1": "confinement", "C2": "saturation-rugosite",
    "C3": "criticite-transition",
    "C4": "criticite-ralentissement",
    "C5": "dynamique-complexite", "C6": "chaos",
    "C7": "nulls simples", "C8": "IAAFT seul",
}
# Numérique et prétraitement — constantes axe, fini/JSON, résolution, zscore, plongement.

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

def _fini_ou_none(val: Any) -> Optional[float]:
    """Float fini ou None, jamais de NaN silencieux."""
    try:
        v = float(val)
        return v if math.isfinite(v) else None
    except (ValueError, TypeError, OverflowError):
        return None

def nettoyer_json(obj: Any) -> Any:
    """Convertit récursivement un objet en JSON strict (NaN/Inf -> None)."""
    if isinstance(obj, dict):
        return {str(k): nettoyer_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [nettoyer_json(v) for v in obj]
    if isinstance(obj, np.ndarray):
        return [nettoyer_json(v) for v in obj.tolist()]
    if isinstance(obj, (bool, np.bool_)):
        return bool(obj)
    if isinstance(obj, (int, np.integer)):
        return int(obj)
    if isinstance(obj, (float, np.floating)):
        return _fini_ou_none(obj)
    return obj

def contrat_resolution(x, resolution=None, numerical_ulps=32.0):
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
        "span": _fini_ou_none(span),
        "resolution_declared": resolution,
        "numerical_ulps": numerical_ulps,
        "representation_floor": _fini_ou_none(floor),
        "effective_floor": _fini_ou_none(lim),
        "unresolved": bool(
            span is not None and math.isfinite(span) and 0 < span <= lim
        ),
        "resolution_source": (
            "declared_and_representation"
            if resolution is not None
            else "representation_only"
        ),
    }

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

def _etendue_unite_resolue(x, min_len):
    """Return a finite relative series or None; no implicit missing-value handling.

    This is numerical qualification only, not a physical noise model. Input resolution
    declared by the caller is enforced upstream by prepare_series_with_continuity.
    """
    a = np.asarray(x, dtype=float)
    if a.ndim != 1 or len(a) < min_len or not np.isfinite(a).all():
        return None
    info = contrat_resolution(a)
    span = info["span"]
    if span is None or span <= 0 or info["unresolved"]:
        return None
    return (a - float(np.min(a))) / span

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
    """Choix (m, tau) de plongement borné."""
    tau = ami_tau(x)
    n = len(x)
    m = m_target
    while m > 2 and n - (m - 1) * tau < max(40, 6 * m):
        m -= 1
    if n - (m - 1) * tau < 20:
        tau = 1
        m = min(3, max(2, n // 15))
    return m, tau

# Exact4 témoin dormant — aucune route, aucun verdict régime.
def temoin_exact4_dormant(counts, alpha=0.02):
    """Témoin dormant exact4 (candidate V3.2.5 généralisée dev25).

    Aucune route canonique ne l'expose ; décision exacte bornée,
    log_p et sous-débordement nommés. Hors cœur C1-C8.
    """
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


def exact4_temoin_autotest():
    """Autotest témoin exact4 dormant, logiciel seulement."""
    c = [10] * 16
    out = temoin_exact4_dormant(c)
    vide = temoin_exact4_dormant([0] * 16)
    return {"all_passed": bool(out.get("status") == "ok"
                               and vide.get("p") is None),
            "passed": 2, "total": 2,
            "checks": {"exact4_ok": out.get("status") == "ok",
                       "exact4_vide_nomme": vide.get("p") is None},
            "scope": "exact4_temoin_dormant_logiciel_seulement"}
# Estimateurs des champs C2-C6 — formules des champs de batterie, registre par groupe.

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
    return _fini_ou_none(np.polyfit(ks, lk, 1)[0])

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
    return _fini_ou_none(math.log10(L / a) / denom)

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
    return _fini_ou_none(math.log10(n) / denom)

def sevcik_fd(x: np.ndarray) -> Optional[float]:
    """Dimension fractale de Sevcik (approximation Hausdorff pour courbes)."""
    n = len(x)
    if n < 10:
        return None
    yn = _etendue_unite_resolue(x, 10)
    if yn is None:
        return None
    dx = 1.0 / (n - 1.0)
    L = float(np.sum(np.sqrt(dx * dx + np.diff(yn) ** 2)))
    if L <= 0:
        return None
    return _fini_ou_none(1.0 + math.log(L) / math.log(2.0 * (n - 1.0)))

def box_counting_fd(x: np.ndarray, n_scales: int = 8) -> Optional[float]:
    """Dimension de Minkowski (box-counting) sur la courbe normalisée [0, 1]^2."""
    n = len(x)
    if n < 20:
        return None
    yn = _etendue_unite_resolue(x, 20)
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
    return _fini_ou_none(np.polyfit(lns, lnc, 1)[0])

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
    u = _etendue_unite_resolue(x, 32)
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
    return _fini_ou_none(np.polyfit(lw, lf, 1)[0])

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
    return _fini_ou_none(2.0 - h)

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
    return _fini_ou_none(np.clip(pe_norm, 0.0, 1.0))

def _d2_distances(
    mat: np.ndarray, starts: np.ndarray, theiler: int, cap: int = 600
) -> Tuple[Optional[np.ndarray], int]:
    """Distances euclidiennes du nuage plongé."""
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
    """Médiane de fenêtre stable des pentes D2."""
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
        curve[m] = _fini_ou_none(slope)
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
    return _fini_ou_none(win[1]) if win is not None else None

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
    return _fini_ou_none(-np.polyfit(le, lh, 1)[0])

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
    return _fini_ou_none(max(0.5, min(10.0, gamma)))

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
    out["median_log_ratio"] = _fini_ou_none(med)
    denom = float(np.sum(x_reg * x_reg))
    if not math.isfinite(denom) or denom <= 1e-12:
        out["status"] = "NON_ESTIMABLE_RATIO_CONCENTRATION"
        return out
    d = _fini_ou_none(float(np.sum(x_reg * y_reg)) / denom)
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
    """TwoNN sur série plongée (C3)."""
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
    return _fini_ou_none(fim)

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
    result["max_coordinate_span_raw"] = _fini_ou_none(scale)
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
    raw = _fini_ou_none(float(np.median(1.0 / inv_d[pos])))
    result["raw_dimension_before_model_guard"] = raw
    m = int(P.shape[1])
    med_inv = float(np.median(inv_d[pos]))
    result["ambient_dimension"] = m
    result["median_mean_log_ratio"] = _fini_ou_none(med_inv)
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
    """Levina-Bickel sur série plongée (C5)."""
    z = _zscore(x)
    m, tau = _choose_embed_params(z, m_target=8)
    mat, _ = takens_embedding(z, m, tau)
    return levina_bickel_cloud(mat, k=k)

def pca95_nuage_detail(mat, variance_threshold=0.95):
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
    return pca95_nuage_detail(mat, variance_threshold)["value"]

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
    return _fini_ou_none(np.median(dims)) if dims else None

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
    return _fini_ou_none(np.median(slopes)) if slopes else None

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
    return _fini_ou_none(np.median(dims)) if dims else None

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
    return _fini_ou_none(norm)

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
    beta = _fini_ou_none(-slope)
    raw_ds = _fini_ou_none((5.0 - beta) / 2.0) if beta is not None else None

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
        "r2_loglog": _fini_ou_none(r2),
        "powerlaw_applicable": bool(applicable),
        "regime_spectral": regime,
        "spectral_dimension_physique": ds_phys,
        "spectral_dimension_brute_info": raw_ds,
        "n_points_fit": int(len(lf_fit)),
    }

def hurst_rs_raw(x: np.ndarray) -> Optional[float]:
    """Exposant de Hurst par analyse R/S classique (témoin ; biaisé haut sur fBm intégré)."""
    n = len(x)
    if n < 40:
        return None
    u = _etendue_unite_resolue(x, 40)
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
            seg = _etendue_unite_resolue(u[s * w : (s + 1) * w], w)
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
    return _fini_ou_none(np.polyfit(lw, lrs, 1)[0])

def hurst_exponent(x: np.ndarray) -> Optional[float]:
    """Exposant de Hurst corrigé V2.1.0 via DFA-1 (sans le biais R/S sur fBm intégré).

    - alpha <= 1 (bruit fractionnaire fGn) -> H = alpha
    - alpha > 1  (mouvement brownien fBm)  -> H = alpha - 1
    """
    a = dfa_alpha(x)
    if a is None:
        return hurst_rs_raw(x)
    h = a if a <= 1.0 else (a - 1.0)
    return _fini_ou_none(max(0.01, min(0.99, h)))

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
    return _fini_ou_none(-math.log(A / B))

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
    return _fini_ou_none(np.polyfit(steps, divs, 1)[0])

def multifractal_spectrum(
    x: np.ndarray,
) -> Tuple[Optional[float], Optional[float]]:
    """Largeur multifractale Delta_alpha et f_max via MFDFA simplifié."""
    n = len(x)
    if n < 64:
        return None, None
    u = _etendue_unite_resolue(x, 64)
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
    return _fini_ou_none(max(0.0, delta_alpha)), _fini_ou_none(f_max)

CHAMPS_BATTERIE_PAR_GROUPE = {
    'rugosite': (
        'Higuchi',
        'Katz',
        'Petrosian',
        'Sevcik',
        'BoxCounting',
        'DFA_Dim',
        'PermutationEntropy',
    ),
    'transition': (
        'CorrelationD2',
        'InformationD1',
        'TwoNN',
        'VisibilityGraph',
        'FisherInfo',
    ),
    'complexite': (
        'LevinaBickel',
        'PCAIntrinsic95',
        'LocalPCA',
        'GraphDimension',
        'MFA_Dim',
        'LZ76_Witness',
    ),
    'chaos': (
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

def batterie_champs(
    x: np.ndarray, d2_method: str = "A2"
) -> Dict[str, Optional[float]]:
    """Batterie complète d'estimateurs alignés sur les 4 classes de TLog.txt."""

    def _safe(fn: Callable[[], Optional[float]]) -> Optional[float]:
        try:
            return _fini_ou_none(fn())
        except Exception:
            return None

    sp_det = spectral_beta_detail(x)
    da, fmax = multifractal_spectrum(x)
    return {
        # Champs C2 saturation-rugosité
        "Higuchi": _safe(lambda: higuchi_fd(x)),
        "Katz": _safe(lambda: katz_fd(x)),
        "Petrosian": _safe(lambda: petrosian_fd(x)),
        "Sevcik": _safe(lambda: sevcik_fd(x)),
        "BoxCounting": _safe(lambda: box_counting_fd(x)),
        "DFA_Dim": _safe(lambda: dfa_dimension(x)),
        "PermutationEntropy": _safe(lambda: permutation_entropy(x)),
        # Champs C3 criticité-transition
        "CorrelationD2": _safe(lambda: correlation_d2(x, method=d2_method)),
        "InformationD1": _safe(lambda: information_d1(x)),
        "TwoNN": _safe(lambda: two_nn_series(x)),
        "VisibilityGraph": _safe(lambda: visibility_graph_dimension(x)),
        "FisherInfo": _safe(lambda: fisher_information_metric(x)),
        # Champs C5 dynamique-complexité (sous-familles homogènes exposées séparément)
        "LevinaBickel": _safe(lambda: levina_bickel_series(x)),
        "PCAIntrinsic95": _safe(lambda: pca_intrinsic_95(x)),
        "LocalPCA": _safe(lambda: local_pca_dimension(x)),
        "GraphDimension": _safe(lambda: graph_cluster_dimension(x)),
        "MFA_Dim": _safe(lambda: mfa_dimension(x)),
        "LZ76_Witness": _safe(lambda: lz76_complexity(x)),
        # Champs C6 chaos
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
# Nulls C7/C8, primitives — IAAFT, séries nulles, rang contre nul.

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

NULLS_DEFAUT = ("blanc", "fbm_h05", "iaaft", "permutation")

# Nulls cascade sélectionnables (--nulls), génériques, aucun domaine.
# Défaut sûr pour un axe ordonné : sans permutation brute, qui exige
# une échangeabilité IID déclarée explicitement. blocs (permutation
# circulaire par blocs) et residus (permutation des résidus d'une
# tendance lisse) préservent une structure déclarée : pas d'IID requis.
NULLS_CASCADE_AUTORISES = ("blanc", "permutation", "fbm_h05",
                           "iaaft", "blocs", "residus")
NULLS_CASCADE_DEFAUT = ("iaaft", "blanc", "fbm_h05")
NULLS_CASCADE_ALIAS = {"fbm": "fbm_h05",
                       "permutation_blocs": "blocs",
                       "permutation_residus": "residus",
                       "résidus": "residus"}
# Nuls de permutation brute des lignes/valeurs : IID déclaré exigé.
# Les permutations structurées (blocs, résidus) n'en font pas partie.
NULLS_PERMUTATION_BRUTE = frozenset({
    "permutation", "permutation_lien", "permutation_rotations",
    "permutation_rotations_brutes", "permutation_rotations_familles"})

def parse_nulls_cascade(spec, exchangeability=None):
    """Liste --nulls normalisée, ou refus nommé.

    spec None ou "defaut" : défaut sûr sans permutation. Chaîne vide :
    aucun nul (choix explicite). Alias fbm -> fbm_h05. Doublons
    dédupliqués en gardant l'ordre déclaré (ordre RNG des ancres).
    exchangeability fourni : permutation sans iid refusée.
    """
    if spec is None or (isinstance(spec, str)
                        and spec.strip().lower() == "defaut"):
        kinds = list(NULLS_CASCADE_DEFAUT)
    elif isinstance(spec, str):
        kinds = []
        for brut in spec.split(","):
            k = brut.strip().lower()
            if not k:
                continue
            k = NULLS_CASCADE_ALIAS.get(k, k)
            if k not in NULLS_CASCADE_AUTORISES:
                raise ValueError(
                    "nul cascade inconnu : %r (autorisés : %s ; "
                    "alias fbm)" % (brut.strip(),
                                    ",".join(NULLS_CASCADE_AUTORISES)))
            if k not in kinds:
                kinds.append(k)
    else:
        kinds = []
        for brut in spec:
            k = str(brut).strip().lower()
            k = NULLS_CASCADE_ALIAS.get(k, k)
            if k not in NULLS_CASCADE_AUTORISES:
                raise ValueError("nul cascade inconnu : %r" % (brut,))
            if k not in kinds:
                kinds.append(k)
    if exchangeability is not None:
        if exchangeability not in ("undeclared", "iid"):
            raise ValueError(
                "exchangeability doit valoir undeclared ou iid")
        if "permutation" in kinds and exchangeability != "iid":
            raise ValueError(
                "permutation brute seulement explicite avec "
                "--exchangeability iid déclaré ; défaut sûr sans "
                "permutation : iaaft,blanc,fbm_h05, ou blocs/residus "
                "sans iid")
    return tuple(kinds)

def longueur_bloc_defaut(n):
    """Longueur de bloc par défaut : max(5, round(n^(1/3))), bornée."""
    n = int(n)
    return int(min(max(5, round(n ** (1.0 / 3.0))), max(1, n // 2)))

def _indices_blocs_circulaires(n, block_len, rng):
    """Indices d'une permutation circulaire par blocs (cassure v2).

    Départ circulaire aléatoire, blocs de longueur déclarée permutés,
    tronqué à n : l'ordre local intra-bloc est préservé.
    """
    n, block_len = int(n), int(block_len)
    if not 1 <= block_len < n:
        raise ValueError(
            "longueur de bloc : 1 <= block_len < n requis (%r, n=%d)"
            % (block_len, n))
    n_blocks = int(math.ceil(n / block_len))
    start = int(rng.integers(0, n))
    idx = (start + np.arange(n_blocks * block_len)) % n
    blocks = idx.reshape(n_blocks, block_len)
    return blocks[rng.permutation(n_blocks)].ravel()[:n]

def _tendance_lisse_residus(Y, z=None):
    """Tendance spline naturelle df4 et résidus, par colonne.

    z : abscisse normalisée [0,1] de l'axe trié ; défaut : rang/n.
    Même base que la cassure (base_spline, module familles).
    """
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    n = len(y)
    if z is None:
        z = np.arange(n, dtype=float) / max(n - 1, 1)
    basis = base_spline(np.asarray(z, dtype=float))
    q, _ = np.linalg.qr(basis)
    tendance = q @ (q.T @ y)
    return tendance, y - tendance

RANG_NUL_Z_STD_MIN_ABS = 1e-8

RANG_NUL_Z_STD_MIN_REL = 1e-8

def serie_nulle(x, kind, rng, block_len=None):
    """Un tirage nul explicite, même taille que x.

    blanc : gaussien même moyenne et écart-type que x.
    fbm_h05 (alias fbm) : mouvement brownien (H=0,5), renormalisé
    même moyenne et écart-type que x.
    iaaft : même distribution exacte et amplitudes spectrales que x.
    permutation : mêmes valeurs, ordre détruit (IID déclaré exigé
    par l'appelant, jamais ici en silence).
    blocs : permutation circulaire par blocs, longueur déclarée ou
    max(5, round(n^(1/3))) ; ordre local intra-bloc préservé.
    residus : tendance lisse spline df4 sur le rang + résidus
    permutés ; la tendance douce est gardée, pas le seuil.
    """
    x = np.asarray(x, dtype=float).ravel()
    n = len(x)
    kind = NULLS_CASCADE_ALIAS.get(str(kind).strip().lower(),
                                   str(kind).strip().lower())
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
        return surrogat_iaaft_residus(x[:, None], rng)[:, 0]
    if kind == "permutation":
        return rng.permutation(x)
    if kind == "blocs":
        longueur = (longueur_bloc_defaut(n) if block_len is None
                    else int(block_len))
        return x[_indices_blocs_circulaires(n, longueur, rng)]
    if kind == "residus":
        tendance, residus = _tendance_lisse_residus(x)
        return tendance[:, 0] + residus[rng.permutation(n), 0]
    raise ValueError("nul inconnu : %r" % (kind,))

def flux_nul(Y, kind, rng, block_len=None, z=None):
    """Matrice de flux nulle (n x familles), axe trié supposé.

    blanc/fbm_h05 : tirages indépendants par famille, même moyenne
    et écart-type par famille (corrélation croisée cassée, nommé).
    iaaft : phases conjointes, marginales exactes, spectres gardés.
    permutation/blocs : lignes permutées conjointement (corrélation
    croisée gardée, lien à l'axe cassé ; blocs garde l'ordre local).
    residus : tendance lisse par famille sur z (axe normalisé) +
    résidus permutés conjointement.
    """
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    n = len(y)
    kind = NULLS_CASCADE_ALIAS.get(str(kind).strip().lower(),
                                   str(kind).strip().lower())
    if kind in ("blanc", "fbm_h05"):
        return np.column_stack([
            serie_nulle(y[:, j], kind, rng) for j in range(y.shape[1])])
    if kind == "iaaft":
        return surrogat_iaaft_residus(y, rng)
    if kind == "permutation":
        return y[rng.permutation(n)]
    if kind == "blocs":
        longueur = (longueur_bloc_defaut(n) if block_len is None
                    else int(block_len))
        return y[_indices_blocs_circulaires(n, longueur, rng)]
    if kind == "residus":
        tendance, residus = _tendance_lisse_residus(y, z=z)
        return tendance + residus[rng.permutation(n)]
    raise ValueError("nul inconnu : %r" % (kind,))

def _rang_contre_nul(real, null_vals):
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
    seuil = RANG_NUL_Z_STD_MIN_ABS + RANG_NUL_Z_STD_MIN_REL * abs(med)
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
# Axe multi-flux, seuils maxsep/local — scan, hygiène, verdict permutation, chargement tableau.

def _validate_axe_aggregation(aggregation: str, topk: int) -> int:
    """Valide agrégation et topk de l'axe."""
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

def _somme_deux(a, b):
    """Somme compensée de deux flottants (Knuth)."""
    s = a + b
    z = s - a
    return s, (a - (s - z)) + (b - z)

def _addition_double_double(ah, al, bh, bl):
    """Addition double-double compensée."""
    x, e = _somme_deux(ah, bh)
    return _somme_deux(x, e + al + bl)

def _fusion_moments(a, b):
    """Fusion exacte de moments centraux."""
    ah, al, av, aw, ap, ac = a
    bh, bl, bv, bw, bp, bc = b
    w = aw + bw
    ok = w > 0
    wb = np.divide(bw, w, out=np.zeros_like(w), where=ok)
    # Empty chunks carry zero mean; never square a difference for an empty merge.
    both = (aw > 0) & (bw > 0)
    delta_h, delta_l = _addition_double_double(bh, bl, -ah, -al)
    delta_h = np.where(both[:, None], delta_h, 0.0)
    delta_l = np.where(both[:, None], delta_l, 0.0)
    mh, ml = _addition_double_double(ah, al, delta_h * wb[:, None], delta_l * wb[:, None])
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

class ArbreMoments:
    """Arbre de moments fusionnables, requêtes par split."""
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
                    val = _fusion_moments(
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
                        k = _fusion_moments(
                            tuple(v[ids] for v in left), self._get(l[ids])
                        )
                        for old, new in zip(left, k):
                            old[ids] = new
                        l[ids] += 1
                    ids = np.flatnonzero((l < r) & ((r & 1) != 0))
                    if len(ids):
                        r[ids] -= 1
                        k = _fusion_moments(
                            self._get(r[ids]), tuple(v[ids] for v in right)
                        )
                        for old, new in zip(right, k):
                            old[ids] = new
                    l //= 2
                    r //= 2
                return _fusion_moments(left, right)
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
                dh, dl = _addition_double_double(v[0], v[1], -u[0], -u[1])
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

STATUTS_MOMENTS = {
    0: "AVAILABLE_DESCRIPTIVE",
    1: "REGULARIZED_GLOBAL_FLOOR",
    2: "NON_ESTIMABLE_SMALL_DENOMINATOR",
    3: "NON_ESTIMABLE_WEIGHT_SUPPORT",
    4: "UNRESOLVED_DECLARED_RESOLUTION",
}

def _d_detail_top(fs, split_idx, d_signed, detail_top, weights=None):
    """Détail des flux dominants au split retenu."""
    if d_signed.size == 0 or detail_top <= 0:
        return []
    t = ArbreMoments(fs, weights)
    a = t.query([0], [split_idx])
    b = t.query([split_idx], [len(fs)])
    m1 = a[0][0] + a[1][0]
    m2 = b[0][0] + b[1][0]
    dh, dl = _addition_double_double(b[0], b[1], -a[0], -a[1])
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

def _scan_maxsep(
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
        raw_min = max(6, int(float(min_group_frac) * n_original))
        raw_adm = _admissible_splits(
            cs, raw_min, n_original - raw_min, tie_safe=tie_safe)
        if len(raw_adm) == 0:
            density_applied = \
                "uniformize_not_applied_no_raw_admissible_split"
        elif grid_diag["n_unique"] < 20:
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

    _moments_tree = ArbreMoments(fs, weights)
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
    _moments_status_counts = np.zeros(5, dtype=int)
    scores = np.empty(len(splits), dtype=float)
    for a in range(0, len(splits), 512):
        blk = splits[a : a + 512]
        _moments_res = _moments_tree.global_score(blk)
        scores[a : a + len(blk)] = _aggregate_abs_d(
            np.abs(_moments_res["legacy_value"]),
            aggregation=aggregation,
            topk=topk,
        )
        _moments_status_counts += np.bincount(
            _moments_res["status_code"].ravel(), minlength=5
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

    _moments_best = _moments_tree.global_score(np.array([best_idx], dtype=int))
    d_best = _moments_best["legacy_value"][0]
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
                zip(STATUTS_MOMENTS.values(), map(int, _moments_status_counts))
            ),
            "at_best": [
                STATUTS_MOMENTS[int(z)] for z in _moments_best["status_code"][0]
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

def _scan_local(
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
        n_raw = len(cs)
        raw_ok = any(
            len(_admissible_splits(
                cs, max(6, int(round(float(wf) * n_raw))),
                n_raw - max(6, int(round(float(wf) * n_raw))),
                tie_safe=tie_safe)) > 0
            for wf in window_fracs
            if 2 * max(6, int(round(float(wf) * n_raw))) < n_raw)
        if not raw_ok:
            density_applied = \
                "uniformize_not_applied_no_raw_admissible_split"
        elif grid_diag["n_unique"] < 20:
            density_applied = "inverse_density_fallback_discrete"
        else:
            fs, cs = _uniformize_flux(fs, cs)
    n, p = fs.shape
    weights = None
    if density_applied.startswith("inverse_density"):
        weights, _ = _inverse_density_weights(cs, cap=weight_cap)
    scales: List[Dict[str, Any]] = []
    profiles: Dict[str, Any] = {}
    _moments_tree = ArbreMoments(fs, weights) if n and p else None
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
        _moments_status_counts = np.zeros(5, dtype=int)
        for a in range(0, len(splits), 512):
            blk = splits[a : a + 512]
            _moments_res = _moments_tree.score(
                blk - h, blk, blk, blk + h, sp_floor_frac
            )
            d_blk = _moments_res["legacy_value"]
            _moments_status_counts += np.bincount(
                _moments_res["status_code"].ravel(), minlength=5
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
        _moments_best = _moments_tree.score(
            np.array([best_idx - h]),
            np.array([best_idx]),
            np.array([best_idx]),
            np.array([best_idx + h]),
            sp_floor_frac,
        )
        d_best = _moments_best["legacy_value"][0]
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
                    zip(STATUTS_MOMENTS.values(), map(int, _moments_status_counts))
                ),
                "at_best": [
                    STATUTS_MOMENTS[int(z)] for z in _moments_best["status_code"][0]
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

def _verdict_permutation(
    real: Optional[float], nulls: Sequence[float], floor: float = 0.07
) -> Tuple[str, Optional[Dict[str, Any]]]:
    """Verdict lien contre nul permutation."""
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

def charger_tableau(
    path: Union[str, pathlib.Path],
) -> Tuple[List[str], np.ndarray]:
    """Charge un CSV sans compaction silencieuse.

    BOM toléré (utf-8-sig), lignes vides = slots NaN explicites à
    leur indice exact puis refus nommés, en-tête dupliqué/vide et
    nombre de colonnes incohérent refusés, csv strict.
    """
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f, strict=True))
    if len(rows) < 2:
        raise ValueError("CSV trop court.")
    header = rows[0]
    ncols = len(header)
    if not ncols or not all(h.strip() for h in header) or \
            len(set(header)) != ncols:
        raise ValueError("En-tête CSV dupliqué, vide ou invalide refusé")
    values, trous = [], []
    for i, r in enumerate(rows[1:], start=2):
        if not r or (len(r) == 1 and not r[0].strip() and ncols > 1):
            values.append([float("nan")] * ncols)
            trous.append(i)
        elif len(r) != ncols:
            raise ValueError(
                "Nombre de colonnes incohérent ligne %d" % i)
        else:
            row = []
            for v in r:
                if not v.strip():
                    row.append(float("nan"))
                    trous.append(i)
                else:
                    row.append(float(v))
            values.append(row)
    mat = np.asarray(values, dtype=float).reshape(-1, ncols)
    if trous or not np.all(np.isfinite(mat)):
        raise ValueError(
            "Valeurs non finies ou trous CSV sans compaction, "
            "lignes %s : refus, aucun décalage de ligne"
            % (sorted(set(trous))[:20],))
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

def flux_uniques(matrix):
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
    """Scan maxsep Cohen-d le long du contrôle."""
    f, k, g = flux_uniques(flux_matrix)
    c = np.asarray(control_vals, float)
    if not np.isfinite(c).all():
        raise ValueError("Contrôle non fini")
    out = _scan_maxsep(f, c, *args, **kwargs)
    out.update(duplicate_groups=g, retained_original_flux_indices=k)
    for d in out.get("d_signed_top", []):
        d["flux_index"] = k[int(d["flux_index"])]
    return out

def scan_threshold_local(flux_matrix, control_vals, *args, **kwargs):
    """Scan local de séparation le long du contrôle."""
    f, k, g = flux_uniques(flux_matrix)
    c = np.asarray(control_vals, float)
    if not np.isfinite(c).all():
        raise ValueError("Contrôle non fini")
    out = _scan_local(f, c, *args, **kwargs)
    out.update(duplicate_groups=g, retained_original_flux_indices=k)
    # best_overall is the same dict object as one of scales; map it only once.
    for d in out.get("scales", []):
        d["top_flux_indices"] = [k[int(i)] for i in d["top_flux_indices"]]
    return out

def groupe_controle(ctrl, flux):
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
def _poids_lissage(control_tuple, bandwidth_frac):
    """Poids de lissage physique selon bande passante."""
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

def lissage_physique(flux, control, bandwidth_frac=0.18):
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
        return _poids_lissage(tuple(c), float(bandwidth_frac)) @ f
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
    trend = lissage_physique(fs, cs, bandwidth_frac)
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
        s = s - lissage_physique(s, cs, bandwidth_frac)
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
        header, mat = charger_tableau(csv_or_table)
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
        flux_mat, keep, dups = flux_uniques(flux_mat)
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
                ctrl_vec, flux_mat, grouping = groupe_controle(
                    ctrl_vec, flux_mat
                )
        observed_mat = (
            flux_mat - lissage_physique(flux_mat, ctrl_vec, bandwidth_frac)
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
            _moments_null_audit = []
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
                    _moments_local_contract = None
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
                        _moments_local_contract = [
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
                            "local_contract": _moments_local_contract,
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
                _moments_null_audit = [a for _, _, a in pairs]
            verdict, stats = _verdict_permutation(real, null_scores)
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
                    "nulls": _moments_null_audit,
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
                lverdict, lstats = _verdict_permutation(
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
# Familles, trois verdicts, cassure — familles un vote, lien/cassure/régime, cassure deux étages.

def base_spline_df(z, df):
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

def cassure_etape1(ctrl, Y, seed=0, n_perm=199, dfs=(4, 6, 8, 12)):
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
        basis = base_spline_df(z, df)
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
        "version": VERSION,
    }

def surrogat_iaaft_residus(y_res, rng, n_iter=20):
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

ARCHIVE_PARENT_SHA256 = (
    "f89401dc3e894aa3c42a909b67e0fb75baa36d65d9d2024ffe09a8ec3fa70464"
)

FAMILLES_DEFAUT_DECLAREES = (
    ("m", "abs_m", "m2", "m4"),
    ("mz2", "m4", "binder"),
    ("energy", "e2"),
)

def familles_defaut(flux_names, declared=None):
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
    for group in FAMILLES_DEFAUT_DECLAREES:
        keep = [f for f in group if f in names and f not in seen]
        # m4 appartient à la première famille présente seulement.
        if len(keep) >= 2:
            fams.append(keep)
            seen.update(keep)
    for f in names:
        if f not in seen:
            fams.append([f])
    return fams

def familles_agreger(header, mat, control, declared=None):
    """Agrège par famille : standardisation, signes alignés, moyenne."""
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    c_idx = header.index(control)
    flux_names = [h for i, h in enumerate(header) if i != c_idx]
    flux = mat[:, [i for i in range(len(header)) if i != c_idx]]
    if not np.isfinite(mat).all():
        raise ValueError("Valeurs non finies: refus sans compaction")
    fams = familles_defaut(flux_names, declared)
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

def base_spline(z):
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

def cassure_spline(ctrl, Y, seed=0, n_perm=199):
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
    basis = base_spline(z)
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

def trois_verdicts(header, mat, control, seed=0, declared_families=None,
                      with_lien=True, n_perm=199):
    """Lien, cassure, régime : trois lectures séparées."""
    agg = familles_agreger(header, mat, control, declared_families)
    cassure = cassure_spline(agg["control_values"], agg["Y"], seed=seed, n_perm=n_perm)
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
        "version_private_next": VERSION,
        "parent_sha256": ARCHIVE_PARENT_SHA256,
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

def familles_rotations(header, mat, control, seed=0, declared_families=None):
    """Rotations entre familles agrégées seulement (chantier 3)."""
    agg = familles_agreger(header, mat, control, declared_families)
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

def route_axe(argv=None):
    """Route canonique --axe, contrat en gouvernance."""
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
    header, mat = charger_tableau(q.input)
    declared = json.loads(q.families_json) if q.families_json else None
    out = trois_verdicts(header, mat, q.control, seed=q.seed,
                            declared_families=declared,
                            with_lien=not q.no_lien)
    if q.rotations_familles:
        out["rotations_familles"] = familles_rotations(
            header, mat, q.control, seed=q.seed, declared_families=declared)
    emettre(out, q.output)
    return 0

def axe_autotest():
    """Autotest logiciel axe, aucun verdict scientifique."""
    rng = np.random.default_rng(20261227)
    n = 400
    ctrl = np.linspace(0.0, 1.0, n)
    tests = {}
    # Pente douce pure : pas de cassure attendue.
    y_smooth = np.column_stack([
        1.0 / (1.0 + np.exp(-5.0 * (ctrl - 0.5))) + rng.normal(0, 0.3, n),
        -1.0 / (1.0 + np.exp(-5.0 * (ctrl - 0.5))) + rng.normal(0, 0.3, n),
    ])
    r = cassure_spline(ctrl, y_smooth, seed=1, n_perm=99)
    tests["pente_douce_pas_de_cassure"] = r["decision"] != "CASSURE"
    # Vraie marche : cassure attendue près de 0,5.
    y_step = np.column_stack([
        (ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n),
        -(ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n),
    ])
    r2 = cassure_spline(ctrl, y_step, seed=1, n_perm=99)
    tests["marche_cassure"] = r2["decision"] == "CASSURE"
    tests["marche_localisation"] = abs(r2["threshold_control"] - 0.5) < 0.05
    fams = familles_defaut(["m", "abs_m", "m2", "m4", "energy", "e2"])
    tests["familles_derivees"] = ["m", "abs_m", "m2", "m4"] in fams and ["energy", "e2"] in fams
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "next_logiciel_seulement"}

CASSURE_LAG1_SEUIL = 0.2  # gelé au protocole dev7, ne pas régler

def lag1_moyen(residus):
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

def cassure_deux_etages(ctrl, Y, seed=0, n_perm=99, dfs=(4, 6, 8, 12),
                  iaaft_iter=20):
    """Cassure deux étages (dev7 A, protocole gelé 2026-12-27).

    Étage 1 : cassure_etape1 (spline df par BIC, deltaBIC, blocs).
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
    etape1 = cassure_etape1(ctrl, Y, seed=seed, n_perm=n_perm, dfs=dfs)
    if etape1.get("decision") == "NON_EVALUABLE":
        out = dict(etape1)
        out.update({"version": VERSION, "etage": 0,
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
        basis = base_spline_df(z, df)
        q, _ = np.linalg.qr(basis)
        y_res = y - q @ (q.T @ y)
        rss = float(np.sum(y_res ** 2))
        k = n_fam * df + n_fam
        bic = n_total * np.log(max(rss, 1e-300) / n_total) + k * np.log(n_total)
        if best is None or bic < best[1]:
            best = (df, bic, q, y_res, rss)
    best_df, bic_a, q, y_res, rss_a = best
    lag1, lag1_par_famille = lag1_moyen(y_res)
    out = dict(etape1)
    out.update({
        "version": VERSION,
        "version_etage1": etape1.get("version"),
        "lag1_residus_lisses": lag1,
        "lag1_par_famille": lag1_par_famille,
        "lag1_seuil_gele": CASSURE_LAG1_SEUIL,
        "decision_v2": etape1["decision"],
    })
    if lag1 <= CASSURE_LAG1_SEUIL:
        out.update({"etage": 1, "p_iaaft": None, "perm_iaaft_calculees": False,
                    "rule": "lag1<=0,2 : décision v2 tranche "
                            "(deltaBIC>10 et p_bloc<0,05)"})
        return out
    if etape1["delta_bic"] <= 10.0 or int(n_perm) == 0:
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
        surr = surrogat_iaaft_residus(residus_retires, rng, n_iter=iaaft_iter)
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

def route_cassure(argv=None):
    """Route canonique --cassure, contrat en gouvernance."""
    ap = argparse.ArgumentParser(
        description="Cassure deux étages (v2 puis IAAFT marche "
                    "retirée si lag1>0,2), trois verdicts séparés")
    ap.add_argument("--input", required=True)
    ap.add_argument("--control", required=True)
    ap.add_argument("--seed", type=int, default=20261227)
    ap.add_argument("--output")
    ap.add_argument("--no-lien", action="store_true")
    q = ap.parse_args(argv)
    header, mat = charger_tableau(q.input)
    agg = familles_agreger(header, mat, q.control)
    out = {
        "version": VERSION, "control": q.control,
        "n": int(len(agg["control_values"])),
        "n_flux": agg["n_flux"], "n_families": agg["n_families"],
        "families": agg["families"],
        "CASSURE_V4": cassure_deux_etages(agg["control_values"], agg["Y"],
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
    emettre(out, q.output)
    return 0

def cassure_autotest():
    """Autotest logiciel cassure, aucun verdict scientifique."""
    rng = np.random.default_rng(20261227)
    tests = {}
    n = 400
    ctrl = np.linspace(0.0, 1.0, n)
    # lag1 exact sur série alternée : corrélation -1
    alt = np.tile([1.0, -1.0], 200)
    tests["lag1_alterne"] = abs(lag1_moyen(alt)[0] + 1.0) < 0.01
    # bruit iid pur : étage 1, pas de cassure
    y_iid = rng.normal(0, 0.5, size=(n, 2))
    r = cassure_deux_etages(ctrl, y_iid, seed=1)
    tests["iid_etage1_pas_de_cassure"] = (
        r["etage"] == 1 and r["decision"] != "CASSURE")
    # marche iid : cassure (quel que soit l'étage déclenché)
    y_step = np.column_stack([
        (ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n),
        -(ctrl >= 0.5).astype(float) + rng.normal(0, 0.3, n)])
    r = cassure_deux_etages(ctrl, y_step, seed=1)
    tests["marche_iid_cassure"] = r["decision"] == "CASSURE"
    # AR(1) pur fort, pas de marche : étage 2 déclenché, refusé
    e = rng.normal(size=n)
    ar = np.zeros(n)
    for i in range(1, n):
        ar[i] = 0.8 * ar[i - 1] + e[i]
    r = cassure_deux_etages(ctrl, np.column_stack([ar, -ar]), seed=1)
    tests["ar_pur_etage2_refuse"] = (
        r["lag1_residus_lisses"] > CASSURE_LAG1_SEUIL
        and r["decision"] != "CASSURE")
    # marche + bruit AR(1) : étage 2, cassure retrouvée
    e2 = rng.normal(0, 0.3, size=(n, 2))
    noise = np.zeros((n, 2))
    for i in range(1, n):
        noise[i] = 0.5 * noise[i - 1] + np.sqrt(0.75) * e2[i]
    y_step_ar = np.column_stack([
        (ctrl >= 0.5).astype(float), -(ctrl >= 0.5).astype(float)]) + noise
    r = cassure_deux_etages(ctrl, y_step_ar, seed=1)
    tests["marche_ar_etage2_cassure"] = (
        r["etage"] == 2 and r["decision"] == "CASSURE")
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "cassure_logiciel_seulement"}
# Qualification unique avant mesure — un verdict qualifié/non, raisons, intégrité source.

def _qualification_entier(value, name, low, high):
    """Entier de qualification borné ou refus."""
    if (isinstance(value, (bool, np.bool_))
            or not isinstance(value, (int, np.integer))
            or not low <= int(value) <= high):
        raise ValueError(f"{name}: integer between {low} and {high} required")
    return int(value)

def _qualification_fini(value, name, low, high):
    """Flottant fini de qualification ou refus."""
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

def qualification(header, mat, column=None, order="undeclared",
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
    _res = contrat_resolution(x) if n_finite == n and n else {}
    add("support", n >= 30 and n_finite == n
        and n_finite_all == mat.size
        and not _res.get("unresolved"),
        {"n": n, "n_finis": n_finite, "colonne": header[idx],
         "n_finis_toutes_colonnes": n_finite_all,
         "n_cellules": int(mat.size),
         "colonnes_non_finies": [header[j] for j in range(len(header))
                                  if not np.isfinite(mat[:, j]).all()],
         "constant": bool(n and np.ptp(x[np.isfinite(x)]) == 0)
         if n_finite else None,
         "resolution": _res,
         "resolution_statut": ("unresolved_resolution"
                               if _res.get("unresolved")
                               else "resolved_or_constant")})

    # 2. Intégrité de la source, avertissement nommé.
    try:
        seal = integrite_source()
        add("integrite_source", bool(seal.get("verified")), seal,
            bloquant=False)
    except Exception as exc:
        add("integrite_source", False,
            "%s: %s" % (type(exc).__name__, exc), bloquant=False)

    # 3. Contrat de nul : permutation seulement si échangeabilité déclarée.
    try:
        nn = _qualification_entier(n_null, "n_null", 0, 199)
        sd = _qualification_entier(seed, "seed", 0, 2**63 - 1)
        al = _qualification_fini(alpha, "alpha", np.nextafter(0.0, 1.0),
                         np.nextafter(1.0, 0.0))
        if exchangeability not in ("undeclared", "iid"):
            raise ValueError("exchangeability must be undeclared or iid")
        kinds = ([str(k).lower() for k in null_kinds]
                 if null_kinds is not None else ["permutation"])
        # Permutation brute seulement : blocs/résidus structurés
        # préservent une structure déclarée, pas d'IID exigé.
        if nn and any(k in NULLS_PERMUTATION_BRUTE for k in kinds)\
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
            dtv = _qualification_fini(dt, "dt", np.nextafter(0.0, 1.0),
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
            end = _qualification_entier(cutoff, "cutoff", 1, n)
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
            count = _qualification_entier(theiler_samples, "theiler_samples", 0, 10**18)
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
        "version": VERSION,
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

def route_qualification(argv=None):
    """Route canonique --qualification, contrat en gouvernance."""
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
    header, mat = charger_tableau(q.input)
    out = qualification(
        header, mat, column=q.column, order=q.order, dt=q.dt,
        clock_provenance=q.clock_provenance, cutoff=q.cutoff,
        theiler_samples=q.theiler_samples, n_null=q.n_null,
        seed=q.seed, alpha=q.alpha, exchangeability=q.exchangeability)
    out["source"] = q.input
    emettre(out, q.output)
    return 0 if out["qualifie"] else 2

def qualification_autotest():
    """Autotest logiciel qualification, aucun verdict scientifique."""
    rng = np.random.default_rng(20261227)
    x = np.cumsum(rng.normal(size=200))
    header = ["t", "x"]
    mat = np.column_stack([np.arange(200, dtype=float), x])
    ok = qualification(header, mat, column="x",
                          order="ordered_time", dt=1.0,
                          clock_provenance="autotest")
    bad = qualification(header, mat[:10], column="x")
    bad_time = qualification(header, mat, column="x", dt=1.0)
    tests = {
        "serie_qualifiee": bool(ok["qualifie"]),
        "serie_courte_refusee": not bad["qualifie"] and bool(bad["raisons"]),
        "refus_temps": not bad_time["qualifie"],
        "contrats_presents": len(ok["checks"]) == 7,
        "aucun_verdict_regime": ok["aucun_verdict_regime"] is True,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "qualification_logiciel_seulement"}

def integrite_source():
    """Intégrité propre : sceau section 38, pas l'ancien sceau parent."""
    here = pathlib.Path(__file__).read_bytes()
    import re
    m = re.search(rb"(?m)^SCEAU_SHA256 = '([0-9a-f]{64})'$", here)
    if not m:
        return {"verified": False, "reason": "SCEAU_ABSENT"}
    a, b = m.span(1)
    got = hashlib.sha256(here[:a] + b"0" * 64 + here[b:]).hexdigest()
    return {"verified": got == m.group(1).decode() == SCEAU_SHA256,
            "expected": SCEAU_SHA256, "canonical_sha256": got,
            "canonicalization": "only SCEAU_SHA256 digits zeroed",
            "authenticity": "EXTERNAL_RAW_SHA256_REQUIRED"}
# Classes C1-C8, ancres, garde m — C1 confinement, C4 ralentissement, champs C2/C3/C5/C6, C7 nulls simples, C8 IAAFT seul, garde anti-artefact m.

ROLES_CLASSES = {
    "C1": "confinement", "C2": "saturation-rugosite",
    "C3": "criticite-transition", "C4": "criticite-ralentissement",
    "C5": "dynamique-complexite", "C6": "chaos", "C7": "nulls",
}

CHAMPS_PAR_CLASSE = {"C2": "rugosite", "C3": "transition", "C5": "complexite", "C6": "chaos"}

def c1_confinement(x):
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

def c4_ralentissement(x):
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

def _entree_classe(role, champs):
    """Entrée de classe : champs, indice descriptif."""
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

def ancres_classes_base(x, n_null=0, seed=0, nulls=NULLS_DEFAUT,
                        block_len=None):
    """Lecture C1-C7 d'une série, sans verdict de régime.

    Qualification faite par la route avant cet appel. C7 rang contre
    nul seulement si n_null > 0. Aucune moyenne globale.
    """
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    n = len(x)
    if n < 30:
        raise ValueError("série trop courte pour la batterie")
    battery = batterie_champs(x)
    classes = {}
    classes["C1"] = _entree_classe(
        ROLES_CLASSES["C1"], c1_confinement(x))
    for new_cls, old_cls in CHAMPS_PAR_CLASSE.items():
        champs = {}
        for f in CHAMPS_BATTERIE_PAR_GROUPE[old_cls]:
            v = battery.get(f)
            champs[f] = float(v) if isinstance(v, (int, float))\
                and np.isfinite(v) else v
        classes[new_cls] = _entree_classe(ROLES_CLASSES[new_cls], champs)
        if new_cls == "C3":
            classes["C4"] = _entree_classe(
                ROLES_CLASSES["C4"], c4_ralentissement(x))
    # ordre C1..C6
    classes = {k: classes[k] for k in ("C1", "C2", "C3", "C4", "C5", "C6")}
    c7 = {"role": ROLES_CLASSES["C7"], "n_null_par_nul": int(n_null),
          "nulls": list(nulls) if int(n_null) > 0 else [],
          "note": "référence transversale, qualifie les relations, "
                  "pas une ancre d, aucun verdict"}
    if int(n_null) > 0:
        rng = np.random.default_rng(int(seed))
        rang = {}
        for kind in nulls:
            null_series = [serie_nulle(x, kind, rng,
                                       block_len=block_len)
                           for _ in range(int(n_null))]
            null_batt = [batterie_champs(y) for y in null_series]
            null_c1 = [c1_confinement(y) for y in null_series]
            null_c4 = [c4_ralentissement(y) for y in null_series]
            per_class = {}
            sources = {"C1": null_c1, "C4": null_c4}
            for cls in ("C1", "C2", "C3", "C4", "C5", "C6"):
                champs_rang = {}
                for f, real in classes[cls]["champs"].items():
                    if cls in sources:
                        vals = [d.get(f) for d in sources[cls]]
                    else:
                        vals = [b.get(f) for b in null_batt]
                    champs_rang[f] = _rang_contre_nul(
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
        "version": VERSION, "n": int(n),
        "theorie_sha256": THEORIE_C1_C8_SHA256,
        "classes": classes, "vecteur_tension_c1_c8_base": tension,
        "note_vecteur_tension": ("composantes non commensurables : "
            "score confinement log-ratio, log tau C4, indices "
            "descriptifs médians C2/C3/C5/C6 ; ne pas comparer "
            "entre classes"),
        "aucune_moyenne_globale": True, "verdict_regime": None,
        "note": ("réseau non linéaire, coexistence possible, "
                 "référence 4 et T_log non démontrés"),
    }

GARDE_M_DEFAUT = (2, 3, 4, 5, 6, 7, 8)

GARDE_M_PENTE_SUIT = (0.7, 1.3)   # pente d vs m « proche de 1 »

GARDE_M_CORR_MIN = 0.9

GARDE_M_INTERVALLE_SEUIL4 = (3.5, 4.5)

GARDE_M_ESTIMATEURS = ("TwoNN", "LevinaBickel")

GARDE_M_NULS_C7 = ("blanc", "iaaft")

def _garde_m_parse(m_declared):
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

def _garde_m_cloud(x, m, retard, n_vecteurs):
    """Nuage plongé pour la garde m."""
    idx = (np.arange(n_vecteurs)[:, None]
           + retard * np.arange(m)[None, :])
    return x[idx]

def _garde_m_d_par_m(x, m_list, retard=1):
    """d(m) TwoNN/LB delay, nombre de vecteurs constant quel que soit m."""
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    retard = _qualification_entier(retard, "retard", 1, 1000)
    # Vecteurs constants quel que soit m, construction dev8 :
    # n - retard*max(m) départs (1016 pour n=1024, m<=8, retard 1).
    n_vecteurs = len(x) - retard * max(m_list)
    if n_vecteurs < 30:
        raise ValueError(
            "série trop courte pour le balayage m déclaré "
            "(vecteurs delay < 30)")
    d = {est: {} for est in GARDE_M_ESTIMATEURS}
    for m in m_list:
        cloud = _garde_m_cloud(x, m, retard, n_vecteurs)
        d["TwoNN"][str(m)] = two_nn_points(cloud)
        d["LevinaBickel"][str(m)] = levina_bickel_cloud(cloud, k=10)
    return d, int(n_vecteurs)

def _garde_m_normalise_d(d_par_m, m_list):
    """Accepte {est:{m:d}} ou le format dev8 {m:{est:d}}."""
    if not isinstance(d_par_m, dict):
        raise ValueError("d_par_m: dict requis")
    out = {est: {} for est in GARDE_M_ESTIMATEURS}
    if any(est in d_par_m for est in GARDE_M_ESTIMATEURS):
        for est in GARDE_M_ESTIMATEURS:
            src = d_par_m.get(est) or {}
            for m in m_list:
                v = src.get(str(m), src.get(m))
                out[est][str(m)] = (float(v) if isinstance(
                    v, (int, float)) and np.isfinite(v) else None)
    else:
        for m in m_list:
            src = d_par_m.get(str(m), d_par_m.get(m)) or {}
            for est in GARDE_M_ESTIMATEURS:
                v = src.get(est)
                out[est][str(m)] = (float(v) if isinstance(
                    v, (int, float)) and np.isfinite(v) else None)
    return out

def _garde_m_pente(d_est, m_list):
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
    lo, hi = GARDE_M_PENTE_SUIT
    suit = bool(lo <= float(pente) <= hi and corr >= GARDE_M_CORR_MIN)
    base.update({"pente_d_vs_m": float(pente),
                 "ordonnee_origine": float(ordonnee),
                 "correlation": corr, "suit_m": suit, "testable": True,
                 "critere_suit_m": {
                     "pente_entre": [lo, hi],
                     "correlation_min": GARDE_M_CORR_MIN}})
    return base

def garde_m_declaration(x=None, m_declared=GARDE_M_DEFAUT,
                           retard=1, d_par_m=None):
    """Déclaration m + pente d(m) par estimateur, sans alerte ni verdict.

    x : série (d(m) calculé delay, retard déclaré, vecteurs constants,
    valeurs brutes, TwoNN trim 0,10 et LevinaBickel k=10 du monolithe),
    ou d_par_m fourni tel quel (relecture de checkpoints).
    """
    m_list = _garde_m_parse(m_declared)
    retard = _qualification_entier(retard, "retard", 1, 1000)
    n = n_vecteurs = None
    if d_par_m is not None:
        d = _garde_m_normalise_d(d_par_m, m_list)
        source = "d_par_m_fourni"
    elif x is not None:
        xv = np.asarray(x, dtype=float).ravel()
        if not np.isfinite(xv).all():
            raise ValueError("non-finis refusés, aucun filtrage silencieux")
        n = int(len(xv))
        d, n_vecteurs = _garde_m_d_par_m(xv, m_list, retard)
        source = "serie_delay"
    else:
        raise ValueError("garde_m_declaration: x ou d_par_m requis")
    pentes = {est: _garde_m_pente(d[est], m_list)
              for est in GARDE_M_ESTIMATEURS}
    suit = [est for est in GARDE_M_ESTIMATEURS
            if pentes[est]["suit_m"] is True]
    non_testable = [est for est in GARDE_M_ESTIMATEURS
                    if not pentes[est]["testable"]]
    if suit:
        statut = "ARTEFACT_M_SUSPECT"
    elif non_testable:
        statut = "NON_TESTABLE_M"
    else:
        statut = "D_NE_SUIT_PAS_M"
    return {
        "version": VERSION,
        "m_declares": m_list, "retard": retard, "n": n,
        "n_vecteurs_delay_constant": n_vecteurs, "source_d": source,
        "estimateurs": list(GARDE_M_ESTIMATEURS),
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

def _garde_m_hors_nul(rank):
    """Rang hors nul, deux côtés."""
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

def _garde_m_c7_lookup(c7_rangs, est, m):
    """Rang C7 d'une composante : {est:{m:{nul:rang}}} ou héritage
    dev8 {est:{nul:rang}} qui ne vaut que pour m=4. None si absent."""
    if not isinstance(c7_rangs, dict) or est not in c7_rangs:
        return None
    src = c7_rangs[est]
    if not isinstance(src, dict):
        return None
    if str(m) in src or m in src:
        return src.get(str(m), src.get(m))
    if any(k in src for k in GARDE_M_NULS_C7):
        return src if int(m) == 4 else None
    return None

def _garde_m_c7_calcule(x, m_list, retard, n_null, seed, nulls,
                        block_len=None):
    """Lecture C7 rang nul des composantes d(m), blanc et IAAFT."""
    rng = np.random.default_rng(int(seed))
    rangs = {est: {} for est in GARDE_M_ESTIMATEURS}
    d_reel, _ = _garde_m_d_par_m(x, m_list, retard)
    for kind in nulls:
        vals = {est: {str(m): [] for m in m_list}
                for est in GARDE_M_ESTIMATEURS}
        for _ in range(int(n_null)):
            xs = serie_nulle(x, kind, rng, block_len=block_len)
            d_nul, _ = _garde_m_d_par_m(xs, m_list, retard)
            for est in GARDE_M_ESTIMATEURS:
                for m in m_list:
                    vals[est][str(m)].append(d_nul[est][str(m)])
        for est in GARDE_M_ESTIMATEURS:
            for m in m_list:
                rangs[est].setdefault(str(m), {})[kind] = _rang_contre_nul(
                    d_reel[est][str(m)], vals[est][str(m)])
    return rangs

def alerte_seuil4_gardee(x=None, m_declared=GARDE_M_DEFAUT,
                            retard=1, d_par_m=None, c7_rangs=None,
                            n_null=0, seed=0,
                            nulls=GARDE_M_NULS_C7,
                            intervalle=GARDE_M_INTERVALLE_SEUIL4,
                            block_len=None):
    """Alerte seuil 4 gardée : artefact m d'abord, C7 obligatoire ensuite.

    Composante candidate : d(m) dans l'intervalle déclaré, par
    estimateur et par m déclaré. Elle ne devient alerte que si
    (1) la pente d(m) de son estimateur est testable et ne suit pas m,
    et (2) une lecture C7 la place hors nul blanc ET hors nul IAAFT
    (c7_rangs fourni, ou calculée si n_null > 0 et x fourni).
    Sans C7, avec C7 dans le nul, si d suit m, ou sans balayage m
    testable : refus nommé, jamais d'alerte silencieuse.
    """
    m_list = _garde_m_parse(m_declared)
    lo = _qualification_fini(intervalle[0], "intervalle[0]", -1e9, 1e9)
    hi = _qualification_fini(intervalle[1], "intervalle[1]", -1e9, 1e9)
    if not lo < hi:
        raise ValueError("intervalle seuil 4: borne basse < borne haute")
    declaration = garde_m_declaration(
        x=x, m_declared=m_list, retard=retard, d_par_m=d_par_m)
    c7_source = "fourni" if c7_rangs is not None else None
    if c7_rangs is None and int(n_null) > 0:
        if x is None:
            raise ValueError(
                "C7 à calculer (n_null > 0) exige la série x")
        nulls = parse_nulls_cascade(list(nulls))
        for kind in nulls:
            if kind not in NULLS_CASCADE_AUTORISES:
                raise ValueError("nul C7 inconnu : %r" % (kind,))
        xv = np.asarray(x, dtype=float).ravel()
        if not np.isfinite(xv).all():
            raise ValueError("non-finis refusés, aucun filtrage silencieux")
        c7_rangs = _garde_m_c7_calcule(
            xv, m_list, retard, int(n_null), seed, nulls,
            block_len=block_len)
        c7_source = "calcule_n_null_%d" % int(n_null)
    composantes = []
    for est in GARDE_M_ESTIMATEURS:
        pente = declaration["pentes"][est]
        for m in m_list:
            v = declaration["d_par_m"][est][str(m)]
            if v is None or not lo <= v <= hi:
                continue
            rang = _garde_m_c7_lookup(c7_rangs, est, m)
            hors = {}
            if isinstance(rang, dict):
                for kind in GARDE_M_NULS_C7:
                    hors[kind] = _garde_m_hors_nul(rang.get(kind))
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
                    hors.get(k) is None for k in GARDE_M_NULS_C7):
                statut_c, raison = (
                    "REFUSEE_SANS_C7",
                    "lecture C7 rang nul blanc+IAAFT absente ou "
                    "incomplète pour cette composante")
            elif not all(hors[k] for k in GARDE_M_NULS_C7):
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
        "version": VERSION,
        "intervalle_seuil4": [lo, hi],
        "m_declares": m_list, "retard": int(retard),
        "garde_m": declaration,
        "c7_exige": True, "c7_nuls_requis": list(GARDE_M_NULS_C7),
        "c7_nuls_calcules": (list(nulls) if c7_source and
                             str(c7_source).startswith("calcule")
                             else None),
        "c7_source": c7_source, "c7_rangs": c7_rangs,
        "alerte_brute": brute, "alerte_gardee": bool(gardee),
        "statut": statut, "composantes_candidates": composantes,
        "aucun_verdict_regime": True, "reference4_demontree": False,
        "note": ("alerte gardée = candidate qui survit à la garde m "
                 "et à C7 ; ni verdict de régime, ni preuve du seuil 4"),
    }

def qualification_garde_m(header, mat, column=None,
                            m_declared=GARDE_M_DEFAUT, retard=1,
                            **qual_kwargs):
    """Qualification unique + déclaration m, avant C1-C7.

    Le verdict qualifie/non de qualification est inchangé : la
    garde m avertit (check non bloquant) et bloque seulement
    l'alerte seuil 4, pas le droit de mesurer.
    """
    m_list = _garde_m_parse(m_declared)
    out = qualification(header, mat, column=column, **qual_kwargs)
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
            declaration = garde_m_declaration(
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

def garde_m_autotest():
    """Autotest logiciel garde m, aucun verdict scientifique."""
    rng = np.random.default_rng(1000)
    blanc = rng.normal(size=512)
    x = 0.37
    logi = []
    for _ in range(512 + 500):
        x = 4.0 * x * (1.0 - x)
        logi.append(x)
    logi = np.asarray(logi[500:])
    decl_blanc = garde_m_declaration(blanc)
    decl_logi = garde_m_declaration(logi)
    # Plateau fabriqué d≈4 : pente faible, candidate à m=4.
    plateau = {"TwoNN": {str(m): v for m, v in zip(
        GARDE_M_DEFAUT, (1.9, 3.0, 3.9, 4.0, 4.05, 4.1, 4.1))},
        "LevinaBickel": {str(m): 1.0 for m in GARDE_M_DEFAUT}}
    c7_hors = {"TwoNN": {"blanc": {"qualification": "hors_nul"},
                         "iaaft": {"qualification": "hors_nul"}}}
    c7_dans = {"TwoNN": {str(m): {
        "blanc": {"qualification": "dans_le_nul"},
        "iaaft": {"qualification": "hors_nul"}}
        for m in GARDE_M_DEFAUT}}
    suit = {"TwoNN": {str(m): float(m) for m in GARDE_M_DEFAUT},
            "LevinaBickel": {str(m): 1.0 for m in GARDE_M_DEFAUT}}
    mat = np.column_stack([np.arange(512, dtype=float), blanc])
    qualif = qualification_garde_m(
        ["t", "x"], mat, column="x", order="ordered_time")
    tests = {
        "blanc_suit_m": decl_blanc["statut"] == "ARTEFACT_M_SUSPECT"
        and set(decl_blanc["estimateurs_suivant_m"])
        == set(GARDE_M_ESTIMATEURS),
        "logistique_ne_suit_pas_m":
            decl_logi["statut"] == "D_NE_SUIT_PAS_M",
        "plateau_avec_c7_alerte": alerte_seuil4_gardee(
            d_par_m=plateau, c7_rangs=c7_hors)["alerte_gardee"] is True,
        "plateau_sans_c7_refusee": alerte_seuil4_gardee(
            d_par_m=plateau)["statut"] == "REFUSEE_SANS_C7",
        "plateau_c7_dans_nul_refusee": alerte_seuil4_gardee(
            d_par_m=plateau, c7_rangs=c7_dans)["statut"]
            == "REFUSEE_C7_DANS_NUL",
        "suit_m_meme_avec_c7_refusee": alerte_seuil4_gardee(
            d_par_m=suit, c7_rangs=c7_hors)["statut"]
            == "REFUSEE_ARTEFACT_M",
        "m_unique_non_testable": alerte_seuil4_gardee(
            d_par_m={"TwoNN": {"4": 4.0}, "LevinaBickel": {"4": 4.0}},
            m_declared=4, c7_rangs=c7_hors)["statut"]
            == "REFUSEE_NON_TESTABLE_M",
        "qualification_declare_m": qualif["m_declares"]
        == list(GARDE_M_DEFAUT)
        and qualif["garde_m"]["statut"] == "ARTEFACT_M_SUSPECT"
        and "garde_m_declaration" in qualif["avertissements"]
        and qualif["qualifie"] is True,
        "pas_de_verdict": decl_blanc["aucun_verdict_regime"] is True
        and decl_blanc["reference4_demontree"] is False,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "garde_m_logiciel_seulement"}

C7_NULLS = ("blanc", "permutation", "fbm_h05")

C8_NULLS = ("iaaft",)

def ancres_c1_c8(x, n_null=0, seed=0, nulls=None, block_len=None):
    """Lecture C1-C8, sans verdict de régime. Qualification par la route.

    nulls=None : sélection historique C7+C8, ordre RNG inchangé.
    nulls fourni : sélection explicite (cascade), iaaft reste C8,
    les autres C7 ; ordre déclaré = ordre de génération des ancres.
    """
    selection = (C7_NULLS + C8_NULLS if nulls is None
                 else parse_nulls_cascade(list(nulls)))
    c7_nulls = tuple(k for k in selection if k != "iaaft")
    c8_nulls = tuple(k for k in selection if k == "iaaft")
    base = ancres_classes_base(
        x, n_null=n_null if selection else 0, seed=seed,
        nulls=selection, block_len=block_len)
    classes = dict(base["classes"])
    rang = classes["C7"].get("rang_contre_nul_par_classe", {})
    classes["C7"] = {
        "role": "nulls-simples", "n_null_par_nul": int(n_null),
        "nulls": list(c7_nulls) if int(n_null) > 0 else [],
        "reference_pour": ["C1","C2","C3","C4"],
        "note": "références C1-C4 sans le spectre de la série, aucun verdict"}
    classes["C8"] = {
        "role": "null-spectral-iaaft", "n_null_par_nul": int(n_null),
        "nulls": list(c8_nulls) if int(n_null) > 0 else [],
        "reference_pour": ["C5","C6"],
        "separation_c7_c8": "non démontrée au critère gelé 2026-12-27",
        "note": "spectre et distribution gardés, dynamique non linéaire "
                "cassée, référence C5/C6 seulement, aucun verdict"}
    if int(n_null) > 0:
        classes["C7"]["rang_contre_nul_par_classe"] = {
            k: rang[k] for k in c7_nulls if k in rang}
        classes["C8"]["rang_contre_nul_par_classe"] = {
            k: rang[k] for k in c8_nulls if k in rang}
        classes["C7"]["cout_batteries_partage"] = (
            1 + len(selection) * int(n_null))
    tension = dict(base["vecteur_tension_c1_c8_base"])
    tension["C8"] = None
    return {"version": VERSION, "n": base["n"],
            "theorie_sha256": THEORIE_C1_C8_SHA256, "classes": classes,
            "vecteur_tension_c1_c8": tension,
            "aucune_moyenne_globale": True, "verdict_regime": None,
            "note": ("réseau non linéaire, C7 référence C1-C4, C8 IAAFT "
                     "référence C5/C6, séparation C7/C8 non démontrée, "
                     "référence 4 et T_log non démontrés")}

def route_ancres(argv=None):
    """Route canonique --ancres, contrat en gouvernance."""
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
    header, mat = charger_tableau(q.input)
    if q.column:
        idx = list(header).index(q.column)
    else:
        idx = 1 if len(header) > 1 and header[0] in ("step", "index", "t") else 0
    qualif = qualification(
        header, mat, column=header[idx], order=q.order,
        n_null=q.n_null, seed=q.seed,
        exchangeability=q.exchangeability,
        null_kinds=list(C7_NULLS) + list(C8_NULLS)
        if q.n_null else [])
    out = {"qualification": qualif, "source": q.input, "column": header[idx]}
    if qualif.get("qualifie"):
        out.update(ancres_c1_c8(mat[:, idx], n_null=q.n_null, seed=q.seed))
    else:
        out["verdict_regime"] = None
        out["note"] = "non qualifié : classes non calculées"
    emettre(out, q.output)
    return 0 if qualif.get("qualifie") else 2

def ancres_c1_c8_autotest():
    """Autotest logiciel ancres c1 c8, aucun verdict scientifique."""
    rng = np.random.default_rng(20261227)
    t = np.arange(300)
    sine = np.sin(2.0 * np.pi * t / 25.0) + 0.05 * rng.normal(size=300)
    a = ancres_c1_c8(sine, n_null=2, seed=7)
    tests = {
        "huit_classes": list(a["classes"]) == [f"C{i}" for i in range(1, 9)],
        "theorie_verbatim_sha": hashlib.sha256(
            THEORIE_C1_C8.encode("utf-8")).hexdigest() == THEORIE_C1_C8_SHA256,
        "c7_sans_iaaft": set(a["classes"]["C7"]["rang_contre_nul_par_classe"])
            == set(C7_NULLS),
        "c8_iaaft_seul": set(a["classes"]["C8"]["rang_contre_nul_par_classe"])
            == {"iaaft"},
        "pas_de_verdict": a["verdict_regime"] is None,
        "c8_restreinte_c5_c6": a["classes"]["C8"]["reference_pour"] == ["C5", "C6"],
        "c7_reference_c1_c4": a["classes"]["C7"]["reference_pour"] == ["C1", "C2", "C3", "C4"],
    }
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "c1c8_logiciel_seulement"}
# Cascade cinq seuils et mono-colonne — cascade, bootstrap, walk-forward, CSD, témoins, mono.

# Aucun poids par domaine : instrument agnostique, aucun nom de
# domaine dans le moteur, aucune route spécifique.
CASCADE_POIDS_DOMAINE_NON_ACTIFS = {
    "poids": None,
    "statut": "DORMANT_NON_ACTIF_sans_revalidation",
    "note": "aucun poids par domaine, instrument agnostique",
}

def _cascade_fini(v):
    """Float fini ou None (cascade)."""
    try:
        v = float(v)
    except Exception:
        return None
    return v if math.isfinite(v) else None

def cascade_worker_budget(requested=None, n_tasks=1, payload_bytes=0):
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

def cascade_telemetry(events, path=None):
    """Télémétrie JSONL optionnelle ; retourne les événements tels quels."""
    rows = [{"t_unix": time.time(), **dict(e)} for e in events]
    if path:
        with open(path, "a", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return {"n_events": len(rows), "path": path, "events": rows}

def _cascade_scan(ctrl, Y, lo_frac=0.08, hi_frac=0.92):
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

def cascade_seuils(ctrl, Y, descriptive_bord=False):
    """Cascade 5 seuils : lecture de chaîne causale, jamais un verdict."""
    c = np.asarray(ctrl, dtype=float).ravel()
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    order = np.argsort(c, kind="stable")
    c, y = c[order], y[order]
    central = _cascade_scan(c, y)
    if central is None:
        return {"statut": "NON_EVALUABLE", "lecture": "chaine_causale_pas_verdict"}
    s = central["split_idx"]

    def sub(a, b):
        if b - a < 30:
            return None
        r = _cascade_scan(c[a:b], y[a:b])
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
    zones = [anti_bord_zone(z, len(c), descriptive_bord) for z in zones]
    return {"statut": "LECTURE", "zones": zones,
            "anti_bord_strict": True,
            "lecture_descriptive_bord": bool(descriptive_bord),
            "lecture": "chaine_causale_pas_verdict",
            "note": "seuils successifs possibles, aucun consensus exigé, "
                    "sélection multiple non corrigée, pas une prédiction ; "
                    "zone au bord = BORD_NON_EVALUABLE sans seuil rapporté "
                    "sauf lecture descriptive explicitement demandée"}

def cascade_bootstrap_ci(ctrl, Y, n_boot=200, seed=0, descriptive_bord=False):
    """Bootstrap par lignes appariées : intervalle du seuil central."""
    c = np.asarray(ctrl, dtype=float).ravel()
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    base = _cascade_scan(c, y)
    if base is None:
        return {"statut": "NON_EVALUABLE"}
    rng = np.random.default_rng(seed)
    ths, pcts, scores = [], [], []
    for _ in range(int(n_boot)):
        idx = rng.integers(0, len(c), len(c))
        r = _cascade_scan(c[idx], y[idx])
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
    return anti_bord_bootstrap(out, len(c), descriptive_bord)

def cascade_walk_forward(ctrl, Y, n_folds=5):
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
        train = _cascade_scan(c[:cut], y[:cut])
        if train is None:
            continue
        # Effet futur : écart standardisé test vs train, signe du train.
        mu, sd = y[:cut].mean(axis=0), y[:cut].std(axis=0)
        sd = np.where(sd > 0, sd, 1.0)
        effet = float(np.mean(((y[cut:].mean(axis=0) - mu) / sd)
                              * np.sign(train["cohen_d_par_famille"])))
        ab = anti_bord_seuil(cut, train["split_idx"])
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

def cascade_dual_zscore(header, mat, control):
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
            "correlation": _cascade_fini(np.corrcoef(zi, zc)[0, 1])
            if np.std(zi) > 0 and np.std(zc) > 0 else None}
    return {"diagnostic": "dual_zscore", "flux": out,
            "note": "zscore_control interprétable seulement si unités "
                    "compatibles avec le contrôle ; diagnostic, pas verdict"}

def _cascade_spearman(a, b):
    """Corrélation de Spearman (cascade)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 3 or np.std(a) == 0 or np.std(b) == 0:
        return None
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    return _cascade_fini(np.corrcoef(ra, rb)[0, 1])

def cascade_csd_redundancy(x, Y=None, n_windows=8):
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
    tendances = {"variance": _cascade_spearman(idx, var),
                 "lag1": _cascade_spearman(idx, lag1),
                 "skew": _cascade_spearman(idx, skew)}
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

def _cascade_plongement(x, m=4, tau=1, cap=90):
    """Plongement borné pour témoins cascade."""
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

def cascade_witness_estimators(x):
    """Estimateurs témoins v6.2 réels : DANCo, homologie H0, LZ, MF-DFA."""
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    out = {}
    # DANCo allégé : MLE voisins corrigé par angle, plongement déclaré m=4.
    mat = _cascade_plongement(x, m=4)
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
    mat3 = _cascade_plongement(x, m=3, cap=64)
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
                hom = _cascade_fini(np.polyfit(xs, ys, 1)[0])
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

def cascade_horizons(x, ctrl=None, Y=None, horizons=(1, 3, 6, 12)):
    """L1-L7 prospectif explicite : description gelée, prédiction non démontrée."""
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    ancres = ancres_c1_c8(x, n_null=0) if len(x) >= 30 else {}
    tension = ancres.get("vecteur_tension_c1_c8", {})
    cascade = cascade_seuils(ctrl, Y) if ctrl is not None and Y is not None else None
    par_h = {}
    for h in horizons:
        h = int(h)
        tail = x[-max(10, h * 5):] if len(x) else x
        slope = float(np.polyfit(np.arange(len(tail)), tail, 1)[0])\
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
            "poids_domaine": CASCADE_POIDS_DOMAINE_NON_ACTIFS,
            "note": "description par horizon, aucune prédiction revendiquée"}

def cascade_nulls(ctrl, Y, family_names=None, n_null=5, seed=0,
                  nulls=None, exchangeability="undeclared",
                  block_len=None, descriptive_bord=False):
    """Rangs C7/C8 du seuil central et du score maxsep contre nulls.

    Flux nulls générés sur l'axe trié, même scan que le réel.
    iaaft = C8, autres nuls = C7. Anti-bord strict : seuil central
    réel au bord => rangs et seuil masqués (sauf descriptif étiqueté).
    Rang du seuil : contre les seuils nulls évaluables anti-bord ;
    rang du score : contre tous les scores nulls valides. Aucun
    verdict, sélection multiple non corrigée, p de résolution
    1/(n_null+1). Graine dérivée séparée : les flux RNG historiques
    (ancres, garde m, bootstrap) ne sont pas déplacés.
    """
    kinds = parse_nulls_cascade(nulls, exchangeability=exchangeability)
    c = np.asarray(ctrl, dtype=float).ravel()
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    order = np.argsort(c, kind="stable")
    c, y = c[order], y[order]
    n = len(c)
    longueur = (longueur_bloc_defaut(n) if block_len is None
                else int(block_len))
    if "blocs" in kinds and not 1 <= longueur < n:
        raise ValueError(
            "longueur de bloc : 1 <= --block-len < n requis "
            "(%r, n=%d)" % (block_len, n))
    provenance = {
        "nulls": list(kinds),
        "nulls_defaut_sur": list(NULLS_CASCADE_DEFAUT),
        "permutation": ("explicite seulement, --exchangeability iid "
                        "déclaré" if "permutation" in kinds else
                        "absente de la sélection"),
        "echangeabilite_declaree": exchangeability,
        "echangeabilite_verifiee_empiriquement": False,
        "n_null_par_nul": int(n_null),
        "p_resolution": (1.0 / (int(n_null) + 1)
                         if int(n_null) > 0 else None),
        "seed": int(seed),
        "seed_flux_nulls": int(seed) + 7919,
        "familles": list(family_names) if family_names else None,
        "n": int(n), "n_familles": int(y.shape[1]),
        "axe": "contrôle trié croissant stable, flux réordonnés "
               "avec l'axe avant génération",
        "generation": {
            "blanc": "gaussien indépendant par famille, moyenne et "
                     "écart-type de la famille",
            "fbm_h05": "brownien H=0,5 indépendant par famille, "
                       "renormalisé moyenne/écart-type",
            "iaaft": "phases conjointes, marginales exactes et "
                     "spectres par famille gardés (C8)",
            "permutation": "lignes permutées conjointement, lien "
                           "à l'axe cassé (IID déclaré)",
            "blocs": "permutation circulaire par blocs conjointe, "
                     "ordre local intra-bloc gardé",
            "residus": "tendance lisse spline df4 par famille sur "
                       "l'axe normalisé + résidus permutés "
                       "conjointement"},
        "longueur_bloc": (longueur if "blocs" in kinds else None),
        "longueur_bloc_provenance": (
            "déclarée --block-len" if block_len is not None else
            "défaut max(5, round(n^(1/3))), bornée n//2"),
        "anti_bord": "groupe >= max(15, ceil(0,10 n)) des deux "
                     "côtés ; strict, masquage réel sauf descriptif",
        "note": "analyse seulement, aucun verdict de régime, "
                "sélection multiple des seuils non corrigée, "
                "référence 4 et T_log non démontrés"}
    base = {"statut": "NON_EVALUABLE", "provenance": provenance,
            "verdict_regime": None, "prediction": "NON_DEMONTREE"}
    if int(n_null) <= 0 or not kinds:
        base["statut"] = "SANS_TIRAGE"
        base["raison"] = ("--n-null 0 ou --nulls vide : aucun rang "
                          "calculé, jamais simulé")
        return base
    reel = _cascade_scan(c, y)
    if reel is None:
        base["raison"] = "scan central non évaluable (n ou axe)"
        return base
    ab = anti_bord_seuil(n, reel["split_idx"],
                         descriptive_bord=descriptive_bord)
    if not ab["evaluable"] and not descriptive_bord:
        base["statut"] = "BORD_NON_EVALUABLE"
        base["anti_bord"] = ab
        base["seuil_masque"] = "BORD_NON_EVALUABLE"
        base["raison"] = ("seuil central au bord : seuil, score et "
                          "rangs masqués, aucune lecture de rang")
        return base
    z = ((c - c.min()) / np.ptp(c) if np.ptp(c) > 0
         else np.arange(n, dtype=float) / max(n - 1, 1))
    rng = np.random.default_rng(int(seed) + 7919)
    par_nul = {}
    for kind in kinds:
        scores, pcts, controles = [], [], []
        n_bord = 0
        for _ in range(int(n_null)):
            y_nul = flux_nul(y, kind, rng, block_len=longueur, z=z)
            r = _cascade_scan(c, y_nul)
            if r is None:
                continue
            scores.append(r["score_maxsep_cohen"])
            if anti_bord_seuil(n, r["split_idx"])["evaluable"]:
                pcts.append(r["threshold_pct"])
                controles.append(r["threshold_control"])
            else:
                n_bord += 1
        rang_score = _rang_contre_nul(reel["score_maxsep_cohen"],
                                      scores)
        rang_score["p_empirique_sup"] = (
            float((1 + sum(1 for v in scores
                           if v >= reel["score_maxsep_cohen"]))
                  / (1 + len(scores))) if scores else None)
        par_nul[kind] = {
            "classe": "C8" if kind == "iaaft" else "C7",
            "n_tirages": int(n_null),
            "n_valides": len(scores),
            "n_seuils_nulls_bord": int(n_bord),
            "score_maxsep_cohen": rang_score,
            "seuil_central_pct": _rang_contre_nul(
                reel["threshold_pct"], pcts),
            "seuil_central_controle_mediane_nulls": (
                float(np.median(controles)) if controles else None)}
    out = {"statut": ("DESCRIPTIF_BORD" if not ab["evaluable"]
                      else "LECTURE"),
           "seuil_central_reel": {
               "threshold_control": reel["threshold_control"],
               "threshold_pct": reel["threshold_pct"],
               "score_maxsep_cohen": reel["score_maxsep_cohen"],
               "cohen_d_par_famille": reel["cohen_d_par_famille"]},
           "anti_bord": ab,
           "par_nul": par_nul,
           "provenance": provenance,
           "verdict_regime": None, "prediction": "NON_DEMONTREE",
           "note": "rang du score et du seuil contre chaque nul, "
                   "jamais moyennés entre nuls ni entre classes"}
    if not ab["evaluable"]:
        out["etiquette"] = "DESCRIPTIF_BORD"
    return out

def cascade_integration(header, mat, control=None, column=None, seed=0,
                       n_boot=200, n_null=5, horizons=(1, 3, 6, 12),
                       telemetry_path=None, requested_workers=None,
                       descriptive_bord=False, declared_families=None,
                       nulls=None, exchangeability="undeclared",
                       block_len=None):
    """Lecture v6.2 sous qualification, garde m et références C7/C8.

    nulls=None : défaut sûr iaaft,blanc,fbm_h05 sans permutation.
    La sélection gouverne ancres, garde m et rangs cascade ; la
    permutation brute exige exchangeability="iid" déclaré.
    """
    kinds = parse_nulls_cascade(nulls, exchangeability=exchangeability)
    if int(n_null) < 0:
        raise ValueError("cascade : n_null >= 0")
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    events = [{"event": "v62_start", "version": VERSION}]
    if control is not None:
        col = control
        agg = familles_agreger(header, mat, control,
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
    qualif = qualification(header, mat, column=col)
    out = {"version": VERSION, "qualification": qualif,
           "colonne": col, "controle": control,
           "worker_budget": cascade_worker_budget(
               requested=requested_workers, n_tasks=max(1, int(n_boot)),
               payload_bytes=int(mat.nbytes)),
           "verdict_regime": None}
    if not qualif.get("qualifie"):
        out["note"] = "non qualifié : instruments v6.2 non calculés"
        out["telemetry"] = cascade_telemetry(events, telemetry_path)
        return out
    out["familles_audit"] = (
        familles_obligatoires(header, control, declared_families)
        if control is not None else
        {"statut": "MONO_COLONNE", "familles_obligatoires": True})
    if (control is not None
            and not out["familles_audit"]["derives_regroupes"]
            and not descriptive_bord):
        out["statut"] = "FAMILLES_NON_REGROUPEES_REFUS"
        out["note"] = ("flux dérivés connus non regroupés : refus strict, "
                       "regrouper ou demander explicitement la lecture "
                       "descriptive étiquetée")
        out["telemetry"] = cascade_telemetry(events, telemetry_path)
        return out
    if control is not None and not out["familles_audit"]["derives_regroupes"]:
        out["etiquette_familles"] = "DESCRIPTIF_DERIVES_NON_REGROUPES"
    # Garde m + C7/C8 avant toute alerte seuil 4.
    # Garde m : seuls blanc/iaaft sont requis et calculés, dans
    # l'ordre historique ; une sélection sans l'un des deux laisse
    # l'alerte REFUSEE_SANS_C7, nommée, jamais complétée en silence.
    garde_kinds = tuple(k for k in ("blanc", "iaaft") if k in kinds)
    out["garde_m_et_alerte_seuil4"] = alerte_seuil4_gardee(
        x=x, n_null=int(n_null) if garde_kinds else 0,
        seed=int(seed), nulls=garde_kinds, block_len=block_len)
    out["ancres_c1_c8"] = ancres_c1_c8(
        x, n_null=int(n_null), seed=int(seed), nulls=kinds,
        block_len=block_len)
    out["cascade_nulls"] = cascade_nulls(
        ctrl, Y, family_names=agg.get("family_names"),
        n_null=int(n_null), seed=int(seed), nulls=kinds,
        exchangeability=exchangeability, block_len=block_len,
        descriptive_bord=descriptive_bord)
    out["cascade_5_seuils"] = cascade_seuils(
        ctrl, Y, descriptive_bord=descriptive_bord)
    out["grille_raffinee_centree"] = grille_raffinee(
        ctrl, Y, descriptive_bord=descriptive_bord)
    out["bootstrap_ci_seuil"] = cascade_bootstrap_ci(
        ctrl, Y, n_boot=int(n_boot), seed=int(seed),
        descriptive_bord=descriptive_bord)
    out["walk_forward"] = cascade_walk_forward(ctrl, Y)
    out["dual_zscore"] = cascade_dual_zscore(header, mat, col)\
        if control is not None else {
            "diagnostic": "dual_zscore", "statut": "SANS_CONTROLE_NOMME"}
    serie_flux = Y.mean(axis=1)
    out["csd_redondance"] = cascade_csd_redundancy(serie_flux, Y)
    out["estimateurs_temoins"] = cascade_witness_estimators(serie_flux)
    out["horizons_L1_L7"] = cascade_horizons(serie_flux, ctrl, Y, horizons)
    out["familles"] = agg.get("family_names")
    events.append({"event": "v62_done", "qualifie": True})
    out["telemetry"] = cascade_telemetry(events, telemetry_path)
    out["note"] = ("analyse seulement, cascade lecture pas verdict, "
                   "prédiction non démontrée, référence 4 non démontrée")
    return out

def route_cascade(argv=None):
    """Route canonique --cascade, contrat en gouvernance."""
    ap = argparse.ArgumentParser(
        description="Intégration v6.2 sous qualification, garde m, C7/C8")
    ap.add_argument("--input", required=True)
    ap.add_argument("--control")
    ap.add_argument("--column")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--n-boot", type=int, default=200)
    ap.add_argument("--n-null", type=int, default=5)
    ap.add_argument("--nulls", default="iaaft,blanc,fbm_h05",
                    help="nuls cascade séparés par virgules : blanc,"
                         "permutation,fbm_h05 (alias fbm),iaaft,blocs,"
                         "residus ; défaut sûr sans permutation, "
                         "permutation seulement avec "
                         "--exchangeability iid")
    ap.add_argument("--exchangeability", default="undeclared",
                    choices=["undeclared", "iid"])
    ap.add_argument("--block-len", type=int,
                    help="longueur des blocs circulaires (nul blocs) ; "
                         "défaut max(5, round(n^(1/3)))")
    ap.add_argument("--horizons", default="1,3,6,12")
    ap.add_argument("--telemetry")
    ap.add_argument("--workers", type=int)
    ap.add_argument("--families-json")
    ap.add_argument("--descriptive-bord", action="store_true",
                    help="lecture descriptive étiquetée des seuils au bord")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = charger_tableau(q.input)
    horizons = tuple(int(v) for v in q.horizons.split(",") if v.strip())
    try:
        out = cascade_integration(
            header, mat, control=q.control, column=q.column,
            seed=q.seed, n_boot=q.n_boot, n_null=q.n_null,
            horizons=horizons, telemetry_path=q.telemetry,
            requested_workers=q.workers,
            descriptive_bord=q.descriptive_bord,
            declared_families=(json.loads(q.families_json)
                               if q.families_json else None),
            nulls=q.nulls, exchangeability=q.exchangeability,
            block_len=q.block_len)
    except ValueError as exc:
        ap.error(str(exc))
    out["source"] = q.input
    emettre(out, q.output)
    return 0 if out["qualification"].get("qualifie") else 2

def cascade_autotest():
    """Autotest logiciel cascade, aucun verdict scientifique."""
    rng = np.random.default_rng(20261227)
    n = 240
    ctrl = np.linspace(0.0, 10.0, n)
    y = np.where(ctrl < 5.0, rng.normal(0, 0.3, n),
                 rng.normal(2.0, 0.3, n))[:, None]
    header, mat = ["ctrl", "flux"], np.column_stack([ctrl, y[:, 0]])
    out = cascade_integration(header, mat, control="ctrl", seed=3,
                             n_boot=30, n_null=2)
    temoins = out.get("estimateurs_temoins", {})
    cn = out.get("cascade_nulls", {})
    try:
        cascade_nulls(ctrl, y, n_null=2, nulls="permutation")
        perm_sans_iid_refusee = False
    except ValueError:
        perm_sans_iid_refusee = True
    blocs_residus = cascade_nulls(
        ctrl, y, n_null=3, seed=3, nulls="blocs,residus,fbm")
    bord_ctrl = np.linspace(0.0, 10.0, n)
    bord_y = np.where(bord_ctrl < 0.3, rng.normal(0, 0.3, n),
                      rng.normal(2.0, 0.3, n))[:, None]
    bord = cascade_nulls(bord_ctrl, bord_y, n_null=3, seed=3,
                         nulls="iaaft")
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
        "poids_non_actifs": "DORMANT" in out["horizons_L1_L7"]["poids_domaine"]["statut"],
        "pas_de_verdict": out["verdict_regime"] is None,
        "worker_budget": out["worker_budget"]["chosen"] >= 1,
        "nulls_defaut_sans_permutation": (
            cn.get("provenance", {}).get("nulls")
            == ["iaaft", "blanc", "fbm_h05"]
            and set(cn.get("par_nul", {}))
            == {"iaaft", "blanc", "fbm_h05"}),
        "rangs_c7_c8_cascade": (
            cn["par_nul"]["iaaft"]["classe"] == "C8"
            and cn["par_nul"]["blanc"]["classe"] == "C7"
            and cn["par_nul"]["iaaft"]["score_maxsep_cohen"]
            ["percentile_contre_nul"] is not None
            and cn["par_nul"]["iaaft"]["score_maxsep_cohen"]
            ["p_empirique_sup"] is not None),
        "permutation_sans_iid_refusee": perm_sans_iid_refusee,
        "blocs_residus_sans_iid": (
            blocs_residus["statut"] == "LECTURE"
            and set(blocs_residus["par_nul"])
            == {"blocs", "residus", "fbm_h05"}
            and blocs_residus["provenance"]["longueur_bloc"]
            == longueur_bloc_defaut(n)),
        "bord_masque_rangs": (
            bord["statut"] == "BORD_NON_EVALUABLE"
            and "par_nul" not in bord
            and "seuil_central_reel" not in bord),
    }
    return {"all_passed": all(tests.values()), "passed": sum(tests.values()),
            "total": len(tests), "checks": tests,
            "scope": "cascade_logiciel_seulement"}

def mono_diagnostic_reduit(x, ctrl=None, controle=None):
    """Résumé réduit d'une colonne et de son axe, avant les classes."""
    x = np.asarray(x, dtype=float).ravel()
    finite = np.isfinite(x)
    xf = x[finite]
    out = {
        "n": int(len(x)),
        "n_finis": int(np.count_nonzero(finite)),
        "constante": bool(len(xf) and np.ptp(xf) == 0),
        "moyenne": _cascade_fini(np.mean(xf)) if len(xf) else None,
        "mediane": _cascade_fini(np.median(xf)) if len(xf) else None,
        "ecart_type": (_cascade_fini(np.std(xf, ddof=1))
                       if len(xf) > 1 else None),
        "min": _cascade_fini(np.min(xf)) if len(xf) else None,
        "max": _cascade_fini(np.max(xf)) if len(xf) else None,
        "iqr": ([_cascade_fini(np.percentile(xf, 25)),
                 _cascade_fini(np.percentile(xf, 75))]
                if len(xf) else None),
        "lag1_ordre_lignes": None,
        "pente_par_ligne": None,
        "changement_lineaire_total_sur_ecart_type": None,
    }
    if len(xf) > 2 and np.std(xf) > 0:
        # Lag-1 et pente dans l'ordre fourni, sans prétendre un temps.
        if np.all(finite):
            out["lag1_ordre_lignes"] = _cascade_fini(
                np.corrcoef(x[:-1], x[1:])[0, 1])
            slope = float(np.polyfit(np.arange(len(x), dtype=float), x, 1)[0])
            out["pente_par_ligne"] = _cascade_fini(slope)
            out["changement_lineaire_total_sur_ecart_type"] =\
                _cascade_fini(slope * (len(x) - 1) / np.std(x))
    if ctrl is not None:
        c = np.asarray(ctrl, dtype=float).ravel()
        cf = c[np.isfinite(c)]
        out["axe"] = {
            "controle": controle,
            "n": int(len(c)),
            "n_finis": int(np.count_nonzero(np.isfinite(c))),
            "constant": bool(len(cf) and np.ptp(cf) == 0),
            "min": _cascade_fini(np.min(cf)) if len(cf) else None,
            "max": _cascade_fini(np.max(cf)) if len(cf) else None,
            "monotone_croissant": bool(len(c) > 1 and np.all(np.diff(c) >= 0)),
            "monotone_decroissant": bool(len(c) > 1 and np.all(np.diff(c) <= 0)),
            "fraction_valeurs_uniques": (
                _cascade_fini(len(np.unique(cf)) / len(cf))
                if len(cf) else None),
        }
    out["note"] = ("diagnostic réduit descriptif ; l'ordre des lignes "
                   "n'est un temps que si l'appelant le déclare ailleurs")
    return out

def _mono_lecture_reduite(cascade, bootstrap, ancres, garde):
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

def _mono_une_colonne(header, mat, column, ctrl, controle,
                         seed=0, n_boot=200, n_null=0,
                         descriptive_bord=False):
    """Une colonne : qualification, diagnostic réduit, instruments."""
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    x = mat[:, header.index(column)]
    ctrl = np.asarray(ctrl, dtype=float).ravel()
    # Qualification d'abord, avant tout instrument de cette colonne.
    qualif = qualification(header, mat, column=column)
    out = {
        "colonne": column,
        "controle": controle,
        "qualification": qualif,
        "diagnostic_reduit": mono_diagnostic_reduit(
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
        out["lecture_reduite"] = _mono_lecture_reduite(
            non_eval, non_eval, non_eval, non_eval)
        out["note"] = "colonne constante : lecture réduite seulement"
        return out
    # Garde m et ancres de la seule colonne ; C7/C8 si n_null > 0.
    out["garde_m_et_alerte_seuil4"] = alerte_seuil4_gardee(
        x=x, n_null=int(n_null), seed=int(seed))
    out["ancres_c1_c8"] = ancres_c1_c8(
        x, n_null=int(n_null), seed=int(seed))
    if out["diagnostic_reduit"]["axe"]["constant"]:
        non_eval = {"statut": "NON_EVALUABLE",
                    "raison": "contrôle constant : aucun axe de seuil"}
        out["cascade_individuelle_5_seuils"] = dict(non_eval)
        out["bootstrap_ci_seuil"] = dict(non_eval)
    else:
        # Y a une seule colonne : la cascade est individuelle par
        # construction, aucun flux n'est moyenné à un autre.
        out["cascade_individuelle_5_seuils"] = cascade_seuils(
            ctrl, x[:, None], descriptive_bord=descriptive_bord)
        out["grille_raffinee_centree"] = grille_raffinee(
            ctrl, x[:, None], descriptive_bord=descriptive_bord)
        out["bootstrap_ci_seuil"] = cascade_bootstrap_ci(
            ctrl, x[:, None], n_boot=int(n_boot), seed=int(seed),
            descriptive_bord=descriptive_bord)
    out["lecture_reduite"] = _mono_lecture_reduite(
        out["cascade_individuelle_5_seuils"], out["bootstrap_ci_seuil"],
        out["ancres_c1_c8"], out["garde_m_et_alerte_seuil4"])
    out["note"] = ("analyse descriptive d'une colonne ; cascade pas "
                   "verdict, référence 4 et T_log non démontrés, "
                   "aucune conclusion clinique")
    return out

def mono_colonne(header, mat, column=None, control=None,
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
        results[name] = _mono_une_colonne(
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
        "version": VERSION,
        "mode": "mono_feature",
        "diagnostic": "reduit_une_colonne_a_la_fois",
        "controle": controle,
        "colonne_principale": column,
        "resultat_principal": results[column],
        "comparaison_toutes_colonnes": comparaison,
        "familles_audit": familles_obligatoires(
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

def route_mono(argv=None):
    """Route canonique --mono, contrat en gouvernance."""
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
    header, mat = charger_tableau(q.input)
    try:
        out = mono_colonne(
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
    emettre(out, q.output)
    principal = out["resultat_principal"]
    return 0 if principal["qualification"].get("qualifie") else 2

def mono_autotest():
    """Autotest logiciel mono, aucun verdict scientifique."""
    rng = np.random.default_rng(20261227)
    n = 240
    ctrl = np.linspace(0.0, 10.0, n)
    flux = np.where(ctrl < 5.0, rng.normal(0.0, 0.3, n),
                    rng.normal(2.0, 0.3, n))
    flux_inv = np.where(ctrl < 5.0, rng.normal(2.0, 0.3, n),
                        rng.normal(0.0, 0.3, n))
    header = ["ctrl", "flux", "flux_inv", "constante"]
    mat = np.column_stack([ctrl, flux, flux_inv, np.ones(n)])
    out = mono_colonne(header, mat, column="flux", control="ctrl",
                          all_columns=True, seed=3, n_boot=30, n_null=0)
    principal = out["resultat_principal"]
    par_colonne = out["comparaison_toutes_colonnes"]["resultats_par_colonne"]
    central = principal["lecture_reduite"]["seuil_central"] or {}
    central_inv = (par_colonne["flux_inv"]["lecture_reduite"]
                   ["seuil_central"] or {})
    sans_controle = mono_colonne(
        header, mat, column="flux", seed=3, n_boot=10, n_null=0)
    court = mono_colonne(
        header, mat[:10], column="flux", control="ctrl",
        seed=3, n_boot=10, n_null=0)
    try:
        mono_colonne(header, mat, column="ctrl", control="ctrl")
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
            "scope": "mono_feature_logiciel_seulement"}
# Score de rang, jamais alarme — rang 0-100 par classe, anti-bord rang censuré.

RANG_TRAITS = (
    ("C2", "Higuchi", 1),
    ("C4", "lag1", -1),
    ("C6", "SampleEn", 1),
)

RANG_MIN_REFERENCE = 10

def _rang_fini(value):
    """Float fini ou None (rang)."""
    if isinstance(value, bool) or value is None:
        return None
    try:
        out = float(value)
    except (TypeError, ValueError):
        return None
    return out if math.isfinite(out) else None

def rang_traits(x):
    """Traits représentants C2/C4/C6 d'une période, moteur natif.

    Mêmes estimateurs que la batterie des ancres : higuchi_fd (C2),
    lag-1 de c4_ralentissement (C4), sample_entropy (C6).
    Série constante : aucun trait, nommé par des None.
    """
    x = np.asarray(x, dtype=float).ravel()
    x = np.asarray(x, dtype=float).ravel()
    if not np.isfinite(x).all():
        raise ValueError("non-finis refusés, aucun filtrage silencieux")
    if len(x) < 30 or np.ptp(x) == 0:
        return {"C2": None, "C4": None, "C6": None}
    return {
        "C2": _rang_fini(higuchi_fd(x)),
        "C4": _rang_fini(c4_ralentissement(x).get("lag1")),
        "C6": _rang_fini(sample_entropy(x)),
    }

def _rang_percentile(value, reference_values):
    """Percentile midrank 0-100 de value parmi les références finies."""
    refs = [float(v) for v in reference_values
            if _rang_fini(v) is not None]
    if value is None or not refs:
        return None
    below = sum(1 for v in refs if v < value)
    equal = sum(1 for v in refs if v == value)
    return 100.0 * (below + 0.5 * equal) / len(refs)

RANG_CLASSES = (
    ("C1", "moins_log_ratio_ecart_type"),
    ("C2", "Higuchi"),
    ("C3", "TwoNN"),
    ("C4", "lag1"),
    ("C5", "LevinaBickel"),
    ("C6", "SampleEn"),
    ("C7", "z_lag1_contre_permutations"),
    ("C8", "z_SampleEn_contre_IAAFT"),
)

def rang_classes_traits(x, seed=0, n_null=10):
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
    out = {cls: None for cls, _ in RANG_CLASSES}
    if len(x) < 30 or np.ptp(x) == 0:
        return out
    lag1 = c4_ralentissement(x).get("lag1")
    sampen = _rang_fini(sample_entropy(x))
    out.update({
        "C1": _rang_fini(c1_confinement(x).get(
            "moins_log_ratio_ecart_type")),
        "C2": _rang_fini(higuchi_fd(x)),
        "C3": _rang_fini(two_nn_series(x)),
        "C4": _rang_fini(lag1),
        "C5": _rang_fini(levina_bickel_series(x)),
        "C6": sampen,
    })
    if int(n_null) > 0:
        rng = np.random.default_rng(int(seed))
        if lag1 is not None:
            vals = []
            for _ in range(int(n_null)):
                v = c4_ralentissement(
                    rng.permutation(x)).get("lag1")
                if _rang_fini(v) is not None:
                    vals.append(float(v))
            if len(vals) > 1 and float(np.std(vals, ddof=1)) > 0:
                out["C7"] = float((lag1 - np.mean(vals))
                                  / np.std(vals, ddof=1))
        if sampen is not None:
            vals = []
            for _ in range(int(n_null)):
                v = _rang_fini(sample_entropy(
                    iaaft(x, rng, max_iter=50)))
                if v is not None:
                    vals.append(v)
            if len(vals) > 1 and float(np.std(vals, ddof=1)) > 0:
                out["C8"] = float((sampen - np.mean(vals))
                                  / np.std(vals, ddof=1))
    return out

def rang_par_classe(current_traits, reference_traits):
    """Rang percentile brut 0-100 de chaque classe C1-C8.

    Chaque classe seule contre la référence, jamais moyennée en
    verdict, aucun signe de risque imposé : percentile haut =
    valeur haute parmi les références, rien de plus. Fonction
    pure, la validation l'appelle telle quelle. Alarme None.
    """
    reference_traits = list(reference_traits)
    classes = {}
    for cls, champ in RANG_CLASSES:
        v = _rang_fini((current_traits or {}).get(cls))
        refs = [_rang_fini((t or {}).get(cls))
                for t in reference_traits]
        refs = [r for r in refs if r is not None]
        rang = (_rang_percentile(v, refs)
                if v is not None and len(refs) >= RANG_MIN_REFERENCE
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

def rang_score_traits(current_traits, reference_traits):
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
    for cls, champ, sens in RANG_TRAITS:
        vals = []
        for traits in reference_traits:
            v = _rang_fini((traits or {}).get(cls))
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
        for cls, champ, sens in RANG_TRAITS:
            cal = calibration[cls]
            v = _rang_fini((traits or {}).get(cls))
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
    for cls, champ, sens in RANG_TRAITS:
        v = _rang_fini((current_traits or {}).get(cls))
        cal = calibration[cls]
        traits_detail[cls] = {
            "champ": champ, "valeur": v, "sens_oriente": sens,
            "percentile_oriente_contre_reference": (
                _rang_percentile(sens * v, oriented_reference[cls])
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
            or len(reference_composites) < RANG_MIN_REFERENCE):
        return {
            "statut": "NON_EVALUABLE",
            "raison": ("composite courant absent ou moins de %d "
                       "composites de référence" % RANG_MIN_REFERENCE),
            "score_rang_0_100": None,
            "composite_z": current_composite,
            "n_composites_reference": len(reference_composites),
            "traits": traits_detail, "calibration_reference": calibration,
            "alarme": None, "verdict_regime": None,
        }
    rank = _rang_percentile(current_composite, reference_composites)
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

def _rang_window(n_current, n_reference, window, step, causal):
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
        if count >= RANG_MIN_REFERENCE:
            return w, s, count
    return None, (int(step) if step else None), 0

def rang_score(header, mat, column=None, reference_header=None,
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
    qualif = qualification(header, mat, column=column)
    qualif_ref = (None if causal else qualification(
        reference_header, reference_mat, column=ref_column))
    out = {
        "version": VERSION,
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

    w, s, n_ref_windows = _rang_window(
        len(x), 0 if causal else len(ref_x), window, step, causal)
    out["parametres"] = {
        "fenetre_demandee": int(window), "fenetre_effective": w,
        "pas": s, "seed": int(seed), "n_null_par_nul": int(n_null),
        "n_null_rang_c7_c8": int(n_null_rang),
        "adaptation_fenetre": (
            None if w == int(window) else
            "fenêtre réduite pour obtenir au moins %d fenêtres de "
            "référence" % RANG_MIN_REFERENCE),
    }
    if w is None:
        out["statut"] = "NON_EVALUABLE"
        out["note"] = ("série trop courte pour une période et au "
                       "moins %d fenêtres de référence"
                       % RANG_MIN_REFERENCE)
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
    ancres = ancres_c1_c8(current, n_null=int(n_null), seed=int(seed))
    out["ancres_c1_c8_periode_courante"] = ancres
    current_traits = {
        "C2": _rang_fini(
            ancres["classes"]["C2"]["champs"].get("Higuchi")),
        "C4": _rang_fini(
            ancres["classes"]["C4"]["champs"].get("lag1")),
        "C6": _rang_fini(
            ancres["classes"]["C6"]["champs"].get("SampleEn")),
    }
    reference_traits = [rang_traits(reference_series[a:a + w])
                        for a in starts]
    score = rang_score_traits(current_traits, reference_traits)
    out["score"] = score
    current_classes = rang_classes_traits(
        current, seed=int(seed), n_null=int(n_null_rang))
    reference_classes = [
        rang_classes_traits(reference_series[a:a + w],
                               seed=int(seed) + 1 + i,
                               n_null=int(n_null_rang))
        for i, a in enumerate(starts)]
    out["rang_par_classe_c1_c8"] = rang_par_classe(
        current_classes, reference_classes)
    out = anti_bord_rang(out, descriptive_bord)
    out["statut"] = out["score"]["statut"]
    out["note"] = (
        "score de rang composite et rang par classe C1-C8 : plus haut "
        "que X % des périodes de "
        "référence sur le composite C2/C4/C6 orienté ; jamais "
        "alarme, jamais régime, référence 4 et T_log non démontrés, "
        "aucune conclusion clinique, financière ou climatique")
    return out

def route_rang(argv=None):
    """Route canonique --rang, contrat en gouvernance."""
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
    header, mat = charger_tableau(q.input)
    ref_header = ref_mat = None
    if q.reference_input:
        ref_header, ref_mat = charger_tableau(q.reference_input)
    try:
        out = rang_score(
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
    emettre(out, q.output)
    return 0 if out.get("statut") in ("RANG", "RANG_CENSURE_SATURE") else 2

def rang_autotest():
    """Autotest logiciel rang, aucun verdict scientifique."""
    rng = np.random.default_rng(20261227)
    # Formule pure : haut orienté = rang haut, bas = rang bas.
    reference = [{"C2": 1.2 + 0.01 * i, "C4": 0.9 - 0.01 * i,
                  "C6": 0.5 + 0.02 * i} for i in range(20)]
    haut = rang_score_traits(
        {"C2": 1.9, "C4": 0.1, "C6": 1.5}, reference)
    bas = rang_score_traits(
        {"C2": 1.0, "C4": 0.99, "C6": 0.1}, reference)
    # Route causale : série longue, référence avant la période.
    n = 600
    t = np.arange(n)
    serie = np.sin(2.0 * np.pi * t / 25.0) + 0.3 * rng.normal(size=n)
    header = ["t", "flux"]
    mat = np.column_stack([t.astype(float), serie])
    causal = rang_score(header, mat, column="flux", window=120, step=10,
                     descriptive_bord=True)
    causal_strict = rang_score(header, mat, column="flux", window=120,
                            step=10)
    # Référence fournie : autre série, même longueur de période.
    autre = np.cumsum(rng.normal(size=n)) * 0.1\
        + np.sin(2.0 * np.pi * t / 40.0)
    fourni = rang_score(
        header, mat, column="flux",
        reference_header=header,
        reference_mat=np.column_stack([t.astype(float), autre]),
        window=120, step=10)
    classes_haut = rang_par_classe(
        {cls: 100.0 for cls, _ in RANG_CLASSES},
        [{cls: float(i) for cls, _ in RANG_CLASSES}
         for i in range(20)])
    classes_bas = rang_par_classe(
        {cls: -100.0 for cls, _ in RANG_CLASSES},
        [{cls: float(i) for cls, _ in RANG_CLASSES}
         for i in range(20)])
    court = rang_score(header, mat[:10], column="flux", window=120)
    constante = rang_score(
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
            "checks": tests, "scope": "rang_logiciel_seulement"}

def anti_bord_rang(out, descriptive_bord=False):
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
        rang <= ANTI_BORD_RANG_SATURATION
        or rang >= 100.0 - ANTI_BORD_RANG_SATURATION)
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
                % (100.0 - ANTI_BORD_RANG_SATURATION)
                if rang >= 100.0 - ANTI_BORD_RANG_SATURATION else
                "rang sature : en deca de %.0f, information censuree"
                % ANTI_BORD_RANG_SATURATION)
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
        sat = (r is not None and (r <= ANTI_BORD_RANG_SATURATION
                                  or r >= 100.0
                                  - ANTI_BORD_RANG_SATURATION))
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
# Anti-bord strict et grille raffinée — seuil/zone/bootstrap/hybride, familles obligatoires, protocole.

ANTI_BORD_MIN_FRAC = 0.10

ANTI_BORD_MIN_GROUPE = 15

ANTI_BORD_RANG_SATURATION = 2.0

def _anti_bord_min_groupe(n):
    """Groupe minimal anti-bord pour n lignes."""
    return int(max(ANTI_BORD_MIN_GROUPE,
                   math.ceil(ANTI_BORD_MIN_FRAC * int(n))))

def anti_bord_seuil(n, split_idx, ci_pct=None, descriptive_bord=False):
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
    min_groupe = _anti_bord_min_groupe(n)
    garde_pct = 100.0 * min_groupe / n
    pct = 100.0 * split_idx / n
    raisons = []
    if split_idx < min_groupe:
        raisons.append("groupe bas sous le minimum requis")
    if n - split_idx < min_groupe:
        raisons.append("groupe haut sous le minimum requis")
    ci = None
    if ci_pct is not None:
        try:
            lo, hi = float(ci_pct[0]), float(ci_pct[1])
            ci = [lo, hi]
            if lo <= garde_pct:
                raisons.append("CI bas dans la zone de garde")
            if hi >= 100.0 - garde_pct:
                raisons.append("CI haut dans la zone de garde")
        except (TypeError, ValueError, IndexError):
            raisons.append("CI illisible")
    evaluable = not raisons
    visible = evaluable or descriptive_bord
    return {
        "statut": "EVALUABLE" if evaluable else "BORD_NON_EVALUABLE",
        "evaluable": evaluable,
        "etiquette": ("DESCRIPTIF_BORD" if descriptive_bord
                      and not evaluable else None),
        "masquage_reel": not visible,
        "raisons": raisons,
        "n": n,
        "split_idx": split_idx if visible else None,
        "seuil_pct": pct if visible else None,
        "n_groupe_bas": split_idx if visible else None,
        "n_groupe_haut": (n - split_idx) if visible else None,
        "min_groupe_requis": min_groupe,
        "garde_pct": garde_pct,
        "distance_bord_bas_pct": pct if visible else None,
        "distance_bord_haut_pct": (100.0 - pct) if visible else None,
        "distance_bord_min_pct": (min(pct, 100.0 - pct)
                                  if visible else None),
        "distance_bord_min_n": (int(min(split_idx, n - split_idx))
                                if visible else None),
        "ci_pct": ci if visible else None,
        "regle": ("groupe >= max(15, ceil(0,10 n)) des deux côtés et "
                  "CI95 hors zone de garde ; strict, aucune exception "
                  "silencieuse"),
    }

def anti_bord_zone(zone, n, descriptive_bord=False):
    """Filtre une zone de cascade : seuil masqué si au bord."""
    zone = dict(zone)
    seuil = zone.get("seuil")
    if not seuil:
        zone["anti_bord"] = {"statut": "BORD_NON_EVALUABLE",
                             "evaluable": False,
                             "raison": "aucun seuil de zone",
                             "distance_bord_min_pct": None}
        return zone
    ab = anti_bord_seuil(n, seuil.get("split_idx"), descriptive_bord=descriptive_bord)
    zone["anti_bord"] = ab
    if not ab["evaluable"]:
        if descriptive_bord:
            zone["etiquette"] = "DESCRIPTIF_BORD"
            zone["seuil"] = dict(seuil, etiquette="DESCRIPTIF_BORD")
        else:
            zone["seuil"] = None
            zone["seuil_masque"] = "BORD_NON_EVALUABLE"
    return zone

def anti_bord_bootstrap(out, n, descriptive_bord=False):
    """Filtre bootstrap : seuil et CI masqués si bord ou CI en garde."""
    out = dict(out)
    base = out.get("seuil") or {}
    ci = (out.get("threshold_pct") or {}).get("ic95")
    ab = anti_bord_seuil(n, base.get("split_idx"), ci_pct=ci, descriptive_bord=descriptive_bord)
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

def anti_bord_hybride(y, threshold, groups=None, descriptive_bord=False):
    """Filtre hybride : seuil probabilité au bord, effectifs petits."""
    y = np.asarray(y, dtype=int).ravel()
    raisons = []
    if threshold is None or not np.isfinite(float(threshold)):
        raisons.append("seuil absent")
        threshold = None
    elif float(threshold) <= 0.02 or float(threshold) >= 0.98:
        raisons.append("seuil probabilité collé au bord [0,1]")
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
    visible = (not raisons) or descriptive_bord
    return {"statut": "EVALUABLE" if not raisons else "BORD_NON_EVALUABLE",
            "evaluable": not raisons, "raisons": raisons,
            "etiquette": ("DESCRIPTIF_BORD" if descriptive_bord
                          and raisons else None),
            "masquage_reel": not visible,
            "seuil": threshold if visible else None, "n": int(len(y)),
            "n_positifs": n_pos, "n_negatifs": n_neg,
            "distance_bord_seuil": (
                min(float(threshold), 1.0 - float(threshold))
                if threshold is not None and visible else None),
            "regle": "seuil dans (0,02 ; 0,98), classe minoritaire "
                     ">= 15, sous-groupe n >= 30 et positifs >= 10"}

def familles_obligatoires(header, control, declared=None):
    """Audit familles : dérivés connus présents doivent être regroupés."""
    names = [h for h in header if h != control]
    fams = familles_defaut(names, declared)
    groupes = []
    derives_regroupes = True
    for group in FAMILLES_DEFAUT_DECLAREES:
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

def _score_split(c, y, s):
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

def grille_raffinee(ctrl, Y, n_candidats=81, descriptive_bord=False):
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
    min_groupe = _anti_bord_min_groupe(n)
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
            r = _score_split(c, y, s)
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
        ab = anti_bord_seuil(n, r["split_idx"], descriptive_bord=descriptive_bord)
        if ab["evaluable"]:
            return dict(r, anti_bord=ab)
        if descriptive_bord:
            return dict(r, anti_bord=ab, etiquette="DESCRIPTIF_BORD")
        return {"seuil_masque": "BORD_NON_EVALUABLE", "anti_bord": ab}

    return {
        "statut": "LECTURE",
        "version": VERSION,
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

PROTOCOLE_EVENEMENT_GABARIT = {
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
    "instrument": {"version_monolithe": VERSION,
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

def route_protocole(argv=None):
    """Route canonique --protocole, contrat en gouvernance."""
    ap = argparse.ArgumentParser(
        description="Gabarit protocole : événement défini avant lecture")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    out = {"gabarit_protocole_evenement": PROTOCOLE_EVENEMENT_GABARIT,
           "note": "remplir et geler (hash) avant tout run ; un champ "
                   "None restant = protocole non gelé"}
    emettre(out, q.output)
    return 0

def anti_bord_autotest():
    """Autotest logiciel anti bord, aucun verdict scientifique."""
    rng = np.random.default_rng(20261227)
    n = 200
    ctrl = np.linspace(0.0, 10.0, n)
    # Marche centrale : évaluable, raffinée au moins aussi bonne.
    y = np.where(ctrl < 5.0, rng.normal(0, 0.3, n),
                 rng.normal(2.0, 0.3, n))[:, None]
    grille = grille_raffinee(ctrl, y)
    cascade = cascade_seuils(ctrl, y, descriptive_bord=False)
    # Marche au bord 4 % : strict masque, descriptif étiquette.
    y_bord = np.where(ctrl < 0.4, rng.normal(0, 0.3, n),
                      rng.normal(2.0, 0.3, n))[:, None]
    boot_strict = cascade_bootstrap_ci(ctrl, y_bord, n_boot=30, seed=1)
    boot_desc = cascade_bootstrap_ci(ctrl, y_bord, n_boot=30, seed=1,
                                    descriptive_bord=True)
    ab_petit = anti_bord_seuil(178, 15)
    ab_ci = anti_bord_seuil(200, 100, ci_pct=[5.0, 60.0])
    ab_ok = anti_bord_seuil(200, 100, ci_pct=[40.0, 60.0])
    fam_ok = familles_obligatoires(
        ["temperature", "m", "abs_m", "m2", "m4", "energy"], "temperature")
    fam_ko = familles_obligatoires(
        ["temperature", "m", "abs_m", "m2", "m4"], "temperature",
        declared=[["m"], ["abs_m"], ["m2"], ["m4"]])
    rang_sat = anti_bord_rang(
        {"score": {"score_rang_0_100": 99.5,
                   "n_composites_reference": 50, "statut": "RANG"},
         "rang_par_classe_c1_c8": {"classes": {
             "C6": {"rang_percentile_brut_0_100": 99.0},
             "C4": {"rang_percentile_brut_0_100": 50.0}}}})
    hyb_bord = anti_bord_hybride(
        np.array([0] * 50 + [1] * 50), 0.01)
    tests = {
        "groupe_trop_petit_masque": not ab_petit["evaluable"]
        and ab_petit["statut"] == "BORD_NON_EVALUABLE"
        and ab_petit["split_idx"] is None
        and ab_petit["seuil_pct"] is None
        and ab_petit["distance_bord_min_n"] is None
        and ab_petit["masquage_reel"] is True,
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
        "gabarit_evenement_avant": PROTOCOLE_EVENEMENT_GABARIT[
            "evenement"]["defini_avant_lecture_resultats"] is True,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests,
            "scope": "anti_bord_grille_logiciel_seulement"}
# Aiguillage bruit — bruité scan / lisse pics familles / abstention.

AIGUILLAGE_SEUIL_BRUIT = 0.04206727548990689

def _pic_deriv(x, v, w=5):
    """Pic de dérivée locale (aiguillage lisse)."""
    n = len(x)
    lo, hi = int(0.15 * n), int(0.85 * n)
    vs = np.convolve(np.asarray(v, float), np.ones(w) / w, mode="same")
    d = np.abs(np.gradient(vs, x))
    return lo + int(np.argmax(d[lo:hi]))

def _wmedian(vals, w):
    """Médiane pondérée (aiguillage)."""
    o = np.argsort(vals)
    v = np.array(vals)[o]
    w = np.array(w, float)[o]
    return float(v[np.searchsorted(np.cumsum(w), 0.5 * np.sum(w))])

def aiguillage_moteur(header, mat, control=None):
    """Aiguillage bruit : scan, pics familles, abstention."""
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
        qualif = qualification(header, mat, column=header[flux_idx[0]])
    except Exception as exc:
        return {"version": VERSION,
                "qualification": {"qualifie": False,
                                  "raisons": ["%s: %s" % (type(exc).__name__, exc)]},
                "statut": "NON_QUALIFIE", "estimation": None,
                "abstention": True, "raison": "qualification",
                "verdict_regime": None, "prediction": "NON_DEMONTREE"}
    base = {"version": VERSION,
            "qualification": qualif,
            "seuil_bruit": AIGUILLAGE_SEUIL_BRUIT,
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
    peaks = {k: float(ctrl[_pic_deriv(ctrl, v)]) for k, v in F.items()}
    fp, fstab = [], []
    for rep, members in fams:
        fp.append(float(np.median([peaks[m] for m in members])))
        st = []
        for m in members:
            pos = [(ctrl[_pic_deriv(ctrl, F[m], w)] - ctrl[0]) / rng_x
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
    est_pics = _wmedian(list(fp), scores)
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
    thr = AIGUILLAGE_SEUIL_BRUIT
    if thr / 1.5 <= nr <= thr * 1.5:
        return dict(base, statut="ABSTENTION", route="ambigu",
                    estimation=None, abstention=True,
                    raison="aiguillage_ambigu")
    if nr > thr:
        Y = np.column_stack([F[header[i]] for i in flux_idx])
        grille = grille_raffinee(ctrl, Y)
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

def route_aiguillage(argv=None):
    """Route canonique --aiguillage, contrat en gouvernance."""
    ap = argparse.ArgumentParser(
        description="Aiguillage bruit : scan si bruité, pics "
                    "familles si lisse, abstention si ambigu/opposé")
    ap.add_argument("--input", required=True)
    ap.add_argument("--control")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = charger_tableau(q.input)
    try:
        out = aiguillage(header, mat, control=q.control)
    except ValueError as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["provenance"] = ("fichier fourni par l'appelant ; nature des "
                         "lignes et de l'axe à déclarer par l'appelant")
    emettre(out, q.output)
    return 0 if out["qualification"].get("qualifie") else 2

def aiguillage_autotest():
    """Autotest logiciel aiguillage, aucun verdict scientifique."""
    rng = np.random.default_rng(20261227)
    x = np.linspace(0, 10, 400)
    y = 1 / (1 + np.exp(-2 * (x - 5.0)))
    lisse = aiguillage(["x", "y", "y2"],
                          np.column_stack([x, y, 2 * y]),
                          control="x")
    bruite = aiguillage(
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
        "seuil_calibre_ecrit": AIGUILLAGE_SEUIL_BRUIT > 0,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "aiguillage_logiciel_seulement"}
# Hybride supervisé explicite — non certifié, jamais diagnostic, décision humaine.

HYBRIDE_LABELS = {
    "statut": "NON_CERTIFIE",
    "usage": "PROTOTYPE_RECHERCHE_SUPERVISION_HUMAINE_OBLIGATOIRE",
    "diagnostic_automatise": False,
    "conclusion_clinique": None,
}

def _hybride_sigmoid(z):
    """Sigmoïde logistique."""
    z = np.clip(np.asarray(z, dtype=float), -60.0, 60.0)
    return 1.0 / (1.0 + np.exp(-z))

def _hybride_auc(y, p):
    """AUC rang de Mann-Whitney."""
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

def _hybride_metrics(y, p, threshold):
    """Métriques au seuil : rappel, précision, coûts."""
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
        "auc": _hybride_auc(y, p),
        "brier": float(np.mean((p - y) ** 2)) if len(y) else None,
        "ece_10_bins": float(ece), "calibration_bins": table,
        "seuil": float(threshold),
    }

def _hybride_stratified_folds(y, n_folds=5, seed=0):
    """Plis stratifiés déterministes par graine."""
    y = np.asarray(y, dtype=int).ravel()
    rng = np.random.default_rng(seed)
    folds = [[] for _ in range(int(n_folds))]
    for cls in (0, 1):
        idx = np.flatnonzero(y == cls)
        rng.shuffle(idx)
        for k, part in enumerate(np.array_split(idx, int(n_folds))):
            folds[k].extend(part.tolist())
    return [np.array(sorted(f), dtype=int) for f in folds]

def _hybride_fit_logistic(X, y, l2=1.0, max_iter=100):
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
        p = _hybride_sigmoid(Z @ w)
        grad = Z.T @ (p - y) + penalty @ w
        s = np.clip(p * (1.0 - p), 1e-9, None)
        hess = (Z.T * s) @ Z + penalty + np.eye(Z.shape[1]) * 1e-9
        step = np.linalg.solve(hess, grad)
        w -= step
        if np.max(np.abs(step)) < 1e-10:
            break
    return {"mu": mu, "sd": sd, "w": w, "l2": float(l2)}

def _hybride_predict_logit(model, X):
    """Logits du modèle logistique entraîné."""
    X = np.asarray(X, dtype=float)
    Z = np.column_stack([np.ones(len(X)), (X - model["mu"]) / model["sd"]])
    return Z @ model["w"]

def _hybride_fit_platt(logits, y):
    """Calibration de Platt sur logits."""
    z = np.asarray(logits, dtype=float).ravel()
    yy = np.asarray(y, dtype=float).ravel()
    a, b = 1.0, 0.0
    for _ in range(100):
        p = _hybride_sigmoid(a * z + b)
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

def _hybride_fit_isotonic(p, y):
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

def _hybride_calibrate(calibrator, logits):
    """Probabilité calibrée depuis un logit."""
    logits = np.asarray(logits, dtype=float)
    if calibrator is None or calibrator.get("methode") == "aucune":
        return _hybride_sigmoid(logits)
    if calibrator["methode"] == "platt":
        return _hybride_sigmoid(calibrator["a"] * logits + calibrator["b"])
    p = _hybride_sigmoid(logits)
    return np.interp(p, calibrator["x"], calibrator["y"])

def _hybride_choose_threshold(y, p, target_recall=0.98, cost_fn=20.0):
    """Seuil coût asymétrique : rappel cible d'abord, sinon coût minimal."""
    y = np.asarray(y, dtype=int).ravel()
    p = np.asarray(p, dtype=float).ravel()
    candidates = np.unique(np.concatenate([[0.0], p, [1.0]]))
    rows = []
    for t in candidates:
        m = _hybride_metrics(y, p, float(t))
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

def _hybride_audit(header, X, y, feature_names):
    """Couche 1 : qualification, dual zscore, dérive d'échelles."""
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=int).ravel()
    mat = np.column_stack([X, y.astype(float)])
    qual = qualification(list(feature_names) + ["label"], mat,
                            column=feature_names[0], order="unordered")
    dual = cascade_dual_zscore(list(feature_names) + ["label"], mat, "label")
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

def _hybride_subgroup_bias(y, p, threshold, groups):
    """Métriques par sous-groupe, descriptif."""
    if groups is None:
        return {"statut": "NON_EVALUE", "raison": "aucune colonne groupe fournie"}
    groups = np.asarray(groups).ravel()
    out = {}
    for g in sorted(set(groups.tolist()), key=str):
        m = groups == g
        met = _hybride_metrics(y[m], p[m], threshold)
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

def hybride_certification_checklist():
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

def hybride_decision_humaine(probability, threshold,
                                clinician_id=None, decision=None,
                                rationale=None):
    """Interface médecin : sortie en attente, jamais un diagnostic."""
    base = {"probabilite_modele": float(probability),
            "seuil": float(threshold),
            "drapeau_revue_humaine": bool(probability >= threshold),
            "diagnostic": None, "statut": "EN_ATTENTE_DECISION_HUMAINE",
            "etiquettes": dict(HYBRIDE_LABELS)}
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

def hybride_train(X, y, feature_names=None, groups=None, enabled=False,
                     l2=1.0, n_folds=5, seed=0, calibration="platt",
                     target_recall=0.98, cost_fn=20.0, n_boot=200,
                     descriptive_bord=False):
    """Couches 1+2 : audit puis logistique L2 calibrée, si activée."""
    if not enabled:
        return {"statut": "NON_ACTIVE_EXPLICITE_REQUIS", "active": False,
                "etiquettes": dict(HYBRIDE_LABELS),
                "note": "couche hybride non active par défaut ; cœur "
                        "C1-C8 agnostique inchangé"}
    if not math.isfinite(float(l2)) or float(l2) < 0:
        raise ValueError("l2 fini >= 0 requis")
    if not math.isfinite(float(target_recall)) or \
            not (0.0 < float(target_recall) <= 1.0):
        raise ValueError("target_recall dans (0,1] requis")
    if not math.isfinite(float(cost_fn)) or float(cost_fn) <= 0:
        raise ValueError("cost_fn fini > 0 requis")
    if int(n_folds) < 2 or int(n_boot) < 0:
        raise ValueError("n_folds >= 2 et n_boot >= 0 requis")
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=int).ravel()
    if X.ndim != 2 or len(X) != len(y) or len(y) < 40:
        raise ValueError("X 2D, y aligné, n>=40 requis")
    if set(np.unique(y)) != {0, 1} or not np.isfinite(X).all():
        raise ValueError("labels binaires 0/1 et X fini requis")
    feature_names = list(feature_names or
                         ["x%d" % j for j in range(X.shape[1])])
    audit = _hybride_audit(feature_names, X, y, feature_names)
    if not audit["qualification"].get("qualifie"):
        return {"statut": "REFUSE_QUALIFICATION", "active": True,
                "audit": audit, "etiquettes": dict(HYBRIDE_LABELS),
                "diagnostic": None}
    folds = _hybride_stratified_folds(y, n_folds=n_folds, seed=seed)
    oof_logits = np.empty(len(y))
    for test in folds:
        train = np.setdiff1d(np.arange(len(y)), test)
        model = _hybride_fit_logistic(X[train], y[train], l2=l2)
        oof_logits[test] = _hybride_predict_logit(model, X[test])
    if calibration == "platt":
        calibrator = _hybride_fit_platt(oof_logits, y)
    elif calibration == "isotonique":
        calibrator = _hybride_fit_isotonic(_hybride_sigmoid(oof_logits), y)
    elif calibration == "aucune":
        calibrator = {"methode": "aucune"}
    else:
        raise ValueError("calibration: platt, isotonique ou aucune")
    oof_p = _hybride_calibrate(calibrator, oof_logits)
    choice = _hybride_choose_threshold(y, oof_p, target_recall, cost_fn)
    threshold = choice["seuil"]
    final = _hybride_fit_logistic(X, y, l2=l2)
    # Bootstrap des métriques hors pli, lignes appariées.
    rng = np.random.default_rng(seed)
    boots = []
    for _ in range(int(n_boot)):
        idx = rng.integers(0, len(y), len(y))
        if len(np.unique(y[idx])) < 2:
            continue
        mm = _hybride_metrics(y[idx], oof_p[idx], threshold)
        boots.append([mm["auc"], mm["rappel_sensibilite"],
                      mm["specificite"]])
    boots = np.array([[np.nan if v is None else v for v in r]
                      for r in boots], dtype=float)
    def ci(col):
        v = boots[:, col][np.isfinite(boots[:, col])]
        return ([float(np.percentile(v, 2.5)),
                 float(np.percentile(v, 97.5))] if len(v) else None)
    # Walk-forward supervisé seulement si ordre fourni par l'appelant :
    # ici axe = score hors pli, lecture cascade descriptive sans fuite.
    wf = cascade_walk_forward(oof_p, X)
    boot_axis = cascade_bootstrap_ci(oof_p, X, n_boot=min(100, n_boot),
                                   seed=seed)
    anti_bord = anti_bord_hybride(y, threshold, groups=groups, descriptive_bord=descriptive_bord)
    if not anti_bord["evaluable"] and not descriptive_bord:
        return {"statut": "BORD_NON_EVALUABLE", "active": True,
                "anti_bord": anti_bord, "audit_couche1": audit,
                "choix_seuil": dict(choice, seuil=None,
                                    masquage_reel=True),
                "modele": None,
                "etiquettes": dict(HYBRIDE_LABELS),
                "diagnostic": None, "conclusion_clinique": None,
                "note": "seuil ou effectifs au bord : aucun modèle "
                        "rapporté sauf lecture descriptive explicite"}
    return {
        "statut": "ENTRAINE_PROTOTYPE_NON_CERTIFIE", "active": True,
        "anti_bord": anti_bord,
        "lecture_descriptive_bord": bool(
            descriptive_bord and not anti_bord["evaluable"]),
        "version": VERSION,
        "etiquettes": dict(HYBRIDE_LABELS),
        "audit_couche1": audit,
        "modele": {"type": "regression_logistique_L2_numpy",
                   "feature_names": feature_names,
                   "mu": final["mu"].tolist(), "sd": final["sd"].tolist(),
                   "w": final["w"].tolist(), "l2": float(l2),
                   "calibrator": calibrator, "seuil": threshold},
        "choix_seuil": choice,
        "validation_croisee_stratifiee": {
            "n_folds": int(n_folds), "seed": int(seed),
            "metriques_hors_pli": _hybride_metrics(y, oof_p, threshold),
            "bootstrap_ic95": {"auc": ci(0), "rappel": ci(1),
                               "specificite": ci(2)},
            "bootstrap_axe_v62": boot_axis, "walk_forward_v62": wf},
        "biais_sous_groupes": _hybride_subgroup_bias(
            y, oof_p, threshold, groups),
        "certification": hybride_certification_checklist(),
        "supervision": "decision_humaine_obligatoire",
        "diagnostic": None, "conclusion_clinique": None,
    }

def hybride_predict(trained, X, groups=None):
    """Probabilités + drapeaux de revue ; jamais un diagnostic."""
    if not trained.get("active") or "modele" not in trained:
        return {"statut": "NON_ACTIVE_OU_NON_ENTRAINE", "diagnostic": None,
                "etiquettes": dict(HYBRIDE_LABELS)}
    m = trained["modele"]
    model = {"mu": np.array(m["mu"]), "sd": np.array(m["sd"]),
             "w": np.array(m["w"])}
    logits = _hybride_predict_logit(model, np.asarray(X, dtype=float))
    p = _hybride_calibrate(m["calibrator"], logits)
    return {"statut": "EN_ATTENTE_DECISION_HUMAINE",
            "probabilites": p.tolist(), "seuil": m["seuil"],
            "drapeaux_revue_humaine": (p >= m["seuil"]).tolist(),
            "diagnostic": None, "etiquettes": dict(HYBRIDE_LABELS)}

def hybride_validation_multicentrique(cohorts, enabled=False, **kw):
    """Leave-one-center-out : cohorte externe jamais dans l'entraînement."""
    if not enabled:
        return {"statut": "NON_ACTIVE_EXPLICITE_REQUIS", "active": False,
                "etiquettes": dict(HYBRIDE_LABELS)}
    names = list(cohorts)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            xa, ya = np.asarray(cohorts[a][0], float), np.asarray(
                cohorts[a][1], float)
            xb, yb = np.asarray(cohorts[b][0], float), np.asarray(
                cohorts[b][1], float)
            if xa.shape == xb.shape and ya.shape == yb.shape and \
                    np.array_equal(xa, xb) and np.array_equal(ya, yb):
                raise ValueError(
                    "cohortes DEV/HELD identiques refusées : %r %r"
                    % (a, b))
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
        trained = hybride_train(Xtr, ytr, enabled=True, **kw)
        pred = hybride_predict(trained, Xte)
        p = np.array(pred["probabilites"])
        results[str(held)] = {
            "n_externe": int(len(yte)),
            "metriques_externes": _hybride_metrics(
                yte, p, trained["modele"]["seuil"]),
            "biais_sous_groupes": _hybride_subgroup_bias(
                yte, p, trained["modele"]["seuil"], gte),
            "cohorte_dans_entrainement": False,
            "independence": "NOT_ESTABLISHED_BY_DISTINCT_FILES"}
    return {"statut": "VALIDATION_EXTERNE_DESCRIPTIVE_NON_CERTIFIEE",
            "protocole": "leave-one-center-out, cohortes jamais mélangées "
                         "avec la cohorte testée, seuil figé hors cohorte",
            "par_centre": results,
            "certification": hybride_certification_checklist(),
            "diagnostic": None, "conclusion_clinique": None,
            "etiquettes": dict(HYBRIDE_LABELS)}

def route_hybride_moteur(argv=None):
    """Moteur hybride : inactif sans activation explicite."""
    ap = argparse.ArgumentParser(
        description="Hybride supervisé explicite, NON CERTIFIÉ, "
                    "supervision humaine obligatoire")
    ap.add_argument("--input", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--group")
    ap.add_argument("--center")
    ap.add_argument("--enable-hybride", action="store_true",
                    help="activation explicite requise")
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
        out = {"statut": "NON_ACTIVE_EXPLICITE_REQUIS", "active": False,
               "etiquettes": dict(HYBRIDE_LABELS),
               "note": "relancer avec --enable-hybride pour activer"}
        emettre(out, q.output)
        return 2
    header, mat = charger_tableau(q.input)
    li = header.index(q.label)
    gi = header.index(q.group) if q.group else None
    ci = header.index(q.center) if q.center else None
    feat = [j for j in range(len(header)) if j not in (li, gi, ci)]
    X, y = mat[:, feat], mat[:, li].astype(int)
    groups = mat[:, gi] if gi is not None else None
    out = hybride_train(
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
        out["validation_multicentrique"] =\
            hybride_validation_multicentrique(
                cohorts, enabled=True, l2=q.l2, n_folds=q.folds,
                seed=q.seed, calibration=q.calibration,
                target_recall=q.target_recall, cost_fn=q.cost_fn)
    out["source"] = q.input
    out["provenance"] = ("fichier fourni par l'appelant ; nature des "
                         "lignes à déclarer par l'appelant, aucune "
                         "donnée embarquée")
    emettre(out, q.output)
    return 0

def hybride_autotest():
    """Autotest logiciel hybride, aucun verdict scientifique."""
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
    inactif = hybride_train(X, y)
    trained = hybride_train(X, y, groups=groups, enabled=True,
                               n_boot=30)
    pred = hybride_predict(trained, X[:5])
    multi = hybride_validation_multicentrique(
        {"synthetique_A": cohort(160, 0.0),
         "synthetique_B": cohort(160, 0.25)},
        enabled=True, n_boot=10)
    attente = hybride_decision_humaine(0.9, 0.5)
    decide = hybride_decision_humaine(
        0.9, 0.5, clinician_id="clinicien-test",
        decision="revue_supplementaire", rationale="autotest synthétique")
    met = trained["validation_croisee_stratifiee"]["metriques_hors_pli"]
    tests = {
        "non_actif_par_defaut": inactif["statut"] == "NON_ACTIVE_EXPLICITE_REQUIS",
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
            "scope": "hybride_synthetique_logiciel_non_certifie"}

def route_hybride(argv=None):
    """Hybride explicite seulement : inactif sans --enable-hybride,
    jamais diagnostic."""
    import contextlib, io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = route_hybride_moteur(argv)
    texte = buf.getvalue()
    try:
        out = json.loads(texte)
    except Exception:
        sys.stdout.write(texte)
        return int(rc or 0)
    if isinstance(out, dict) and out.get("statut") == "NON_ACTIVE_EXPLICITE_REQUIS":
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
    emettre(out, output)
    return int(rc or 0)
# Rotation unifiée — rotations brutes, familles, cascades mono, qui mène/suit.

def _resume_axe(resultats, n, descriptive_bord=False):
    """Résumé rotation : seuil masqué si anti-bord strict échoue."""
    rows = {}
    for ctrl, r in resultats.items():
        split = r.get("split_idx")
        ab = anti_bord_seuil(n, split, descriptive_bord=descriptive_bord) if split is not None else {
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
            "split_idx": split if (ab["evaluable"] or descriptive_bord) else None,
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

def _ordre_cascades(cascades):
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

def rotation(header, mat, control, seed=20261227, n_null=39,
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
    qualif = qualification(header, mat, column=flux[0])
    out = {
        "version": VERSION,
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
        "par_controle": _resume_axe(
            brut["resultats"], n, descriptive_bord),
    }
    # 2. Rotations de familles, un vote par famille.
    agg = familles_agreger(header, mat, control, declared_families)
    fam_header = [control] + agg["family_names"]
    fam_mat = np.column_stack([agg["control_values"], agg["Y"]])
    fam = axe_externe((fam_header, fam_mat), control, seed=int(seed),
                      n_nulls=int(n_null), null_mode="permute",
                      rotations=True, jobs=1)
    out["rotations_familles"] = {
        "familles": agg["families"],
        "n_flux": agg["n_flux"], "n_familles": agg["n_families"],
        "n_null_par_controle": int(n_null),
        "par_controle": _resume_axe(
            fam["resultats"], n, descriptive_bord),
    }
    # Cascades de familles le long de l'axe cible, pour l'ordre.
    ctrl_vals = agg["control_values"]
    casc_fam = {}
    for j, nom in enumerate(agg["family_names"]):
        casc_fam[nom] = cascade_seuils(
            ctrl_vals, agg["Y"][:, [j]],
            descriptive_bord=descriptive_bord)
    # 3. Cascades mono, chaque flux seul le long de l'axe cible.
    mono = mono_colonne(header, mat, column=flux[0], control=control,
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
    out["aiguillage"] = aiguillage(header, mat, control=control)
    cible_brut = out["rotations_brutes"]["par_controle"].get(control, {})
    out["qui_mene_qui_suit"] = {
        "loupe_mono_cascades": _ordre_cascades(casc_mono),
        "loupe_familles_cascades": _ordre_cascades(casc_fam),
        "loupe_brute_axe_cible_top_fluxes": cible_brut.get("top_fluxes"),
        "lecture": ("ordre d'arrivée des seuils centraux évaluables "
                    "par loupe ; un flux qui mène sous une loupe peut "
                    "suivre sous une autre, c'est de l'information, "
                    "pas une contradiction à moyenner"),
    }
    out["statut"] = "LECTURE"
    return out

def route_rotation(argv=None):
    """Route canonique --rotation, contrat en gouvernance."""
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
    header, mat = charger_tableau(q.input)
    try:
        out = rotation(
            header, mat, q.control, seed=q.seed, n_null=q.n_null,
            n_boot=q.n_boot, descriptive_bord=q.descriptive_bord,
            declared_families=(json.loads(q.families_json)
                               if q.families_json else None))
    except ValueError as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["provenance"] = ("fichier fourni par l'appelant ; nature des "
                         "lignes et de l'axe à déclarer par l'appelant")
    emettre(out, q.output)
    return 0 if out["qualification"].get("qualifie") else 2

def rotation_autotest():
    """Autotest logiciel rotation, aucun verdict scientifique."""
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
    out = rotation(header, mat, "x", seed=3, n_null=9, n_boot=20)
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
# Zone d'instabilité et pas d'échantillonnage — 22 fenêtres, plancher calibré, multi-pas, point jamais seul.

ZONE_PAS_PLANCHER_LARGEUR_PTS = 5.0

ZONE_PAS_LARGEUR_MAX_ETROITE_PTS = 15.0

ZONE_PAS_TAILLES_FENETRES = (0.30, 0.50, 0.70, 0.85, 1.00)

ZONE_PAS_ROUTES_SEUILS = ("--axe", "--cascade", "--mono", "--rotation",
                    "--aiguillage")

ZONE_PAS_ROUTES_PAS = ("--qualification",) + ZONE_PAS_ROUTES_SEUILS

ZONE_PAS_FACTEURS_DEFAUT = (1, 2, 5, 10)

def _zone_pas_fenetres(n):
    """Grille gelée dev22/dev23 : 22 fenêtres déclarées."""
    out = []
    for taille in ZONE_PAS_TAILLES_FENETRES:
        departs, d = [], 0.0
        while d + taille <= 1.0 + 1e-9:
            departs.append(round(d, 10))
            d += 0.10
        final = round(1.0 - taille, 10)
        if all(abs(final - x) > 1e-9 for x in departs):
            departs.append(final)
        for dep in departs:
            debut = int(math.floor(dep * n))
            tn = n if taille == 1.00 else int(math.floor(taille * n))
            out.append((taille, dep, debut, min(n, debut + tn)))
    return out

def _zone_pas_stats_zone(positions, routes, abstentions, ctrl_lo, ctrl_hi):
    """Zone centrale 80 % + plancher de largeur calibré."""
    pos = [float(p) for p in positions if p is not None]
    base = {"n_fenetres": len(routes),
            "routes": {r: routes.count(r) for r in sorted(set(routes))},
            "taux_abstention": (sum(1 for a in abstentions if a)
                                / len(routes) if routes else None),
            "n_estimations_retenues": len(pos),
            "positions_pct": pos,
            "plancher_largeur_pts": ZONE_PAS_PLANCHER_LARGEUR_PTS}
    if len(pos) < 5:
        return dict(base, statut="NON_ESTIMABLE", mediane_pct=None,
                    zone80_brute_pct=None, largeur_brute_pts=None,
                    zone_rapportee_pct=None,
                    zone_rapportee_controle=None,
                    largeur_rapportee_pts=None, iqr_pct=None,
                    etendue_pct=None, histogramme_bins_10pct=None,
                    dispersion_multimodale_signalee=False)
    arr = np.array(pos, dtype=float)
    q10, q25, med, q75, q90 = np.percentile(arr, [10, 25, 50, 75, 90])
    lo, hi = float(q10), float(q90)
    if hi - lo < ZONE_PAS_PLANCHER_LARGEUR_PTS:
        lo = float(med) - ZONE_PAS_PLANCHER_LARGEUR_PTS / 2.0
        hi = float(med) + ZONE_PAS_PLANCHER_LARGEUR_PTS / 2.0
    lo, hi = max(0.0, lo), min(100.0, hi)
    bins = [0] * 10
    for p in pos:
        bins[min(9, max(0, int(p // 10)))] += 1
    multimodale = any(
        abs(i - j) * 10 >= 20 and bins[i] >= 0.20 * len(pos)
        and bins[j] >= 0.20 * len(pos)
        for i in range(10) for j in range(10))
    span = float(ctrl_hi - ctrl_lo)
    return dict(
        base, statut="ESTIMABLE", mediane_pct=float(med),
        zone80_brute_pct=[float(q10), float(q90)],
        largeur_brute_pts=float(q90 - q10),
        zone_rapportee_pct=[lo, hi],
        zone_rapportee_controle=[ctrl_lo + lo / 100.0 * span,
                                 ctrl_lo + hi / 100.0 * span],
        largeur_rapportee_pts=float(hi - lo),
        iqr_pct=[float(q25), float(q75)],
        etendue_pct=[float(arr.min()), float(arr.max())],
        histogramme_bins_10pct=bins,
        dispersion_multimodale_signalee=bool(multimodale))

def zone_instabilite(header, mat, control=None, flux=None):
    """Zone d'instabilité multi-fenêtres, point jamais seul.

    Globale : 22 fenêtres déclarées dev22. Locale conditionnelle :
    fenêtres où la référence complète est admissible anti-bord
    (analogue sans vérité de la zone admissible dev22, secondaire,
    étiquetée). Anti-bord strict sur chaque estimation retenue.
    """
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if mat.ndim == 1:
        mat = mat[:, None]
    if control is not None:
        ci = header.index(control)
        ctrl_brut = mat[:, ci]
        flux = flux or [h for h in header if h != control]
        controle_nom = control
    else:
        ctrl_brut = np.arange(len(mat), dtype=float)
        flux = flux or list(header)
        controle_nom = "index_ligne_declare"
    order = np.argsort(ctrl_brut, kind="stable")
    ctrl = ctrl_brut[order]
    cols = {h: mat[order, header.index(h)] for h in flux}
    n = len(ctrl)
    ctrl_lo, ctrl_hi = float(ctrl[0]), float(ctrl[-1])
    span = ctrl_hi - ctrl_lo
    entete = [controle_nom] + list(flux)

    def tableau(debut, fin):
        return np.column_stack(
            [ctrl[debut:fin]] + [cols[h][debut:fin] for h in flux])

    complet = aiguillage_moteur(entete, tableau(0, n),
                                    control=controle_nom)
    ref = complet.get("estimation")
    ref_source = "estimation_complete"
    if ref is None:
        Y = np.column_stack([cols[h] for h in flux])
        grille = grille_raffinee(ctrl, Y)
        meilleur = (grille.get("grille_uniforme") or {}).get(
            "meilleur") or {}
        ref = meilleur.get("threshold_control")
        ref_source = "scan_force_descriptif_complet"
    if ref is None:
        ref = complet.get("estimation_pics_familles")
        ref_source = "pics_familles_complet"
    ref_idx = (int(np.argmin(np.abs(ctrl - ref)))
               if ref is not None and span > 0 else None)
    lignes = []
    for taille, dep, debut, fin in _zone_pas_fenetres(n):
        n_w = fin - debut
        res = aiguillage_moteur(entete, tableau(debut, fin),
                                    control=controle_nom)
        est = res.get("estimation")
        retenue, raison_rejet = False, None
        if est is None or res.get("route") not in ("bruite_scan",
                                                   "lisse_pics"):
            raison_rejet = "abstention_ou_route_sans_estimation"
        elif res.get("route") == "bruite_scan":
            meilleur = ((res.get("scan") or {}).get("grille_uniforme")
                        or {}).get("meilleur") or {}
            split = meilleur.get("split_idx")
            if split is not None and anti_bord_seuil(
                    n_w, split)["evaluable"]:
                retenue = True
            else:
                raison_rejet = "anti_bord_strict_non_evaluable"
        else:
            lo = ctrl[debut + int(0.15 * n_w)]
            hi = ctrl[debut + int(0.85 * n_w)]
            if lo <= est <= hi:
                retenue = True
            else:
                raison_rejet = "anti_bord_pics_15_85"
        min_groupe = max(15, math.ceil(0.10 * n_w))
        locale = bool(ref_idx is not None
                      and debut + min_groupe <= ref_idx
                      <= fin - min_groupe)
        lignes.append({
            "taille_frac": taille, "depart_frac": dep,
            "debut_idx": debut, "fin_idx": fin, "n_fenetre": n_w,
            "route": res.get("route"),
            "abstention": bool(res.get("abstention")),
            "estimation": est if retenue else None,
            "estimation_masquee_anti_bord": bool(
                est is not None and not retenue),
            "position_pct": (100.0 * (est - ctrl_lo) / span
                             if retenue and est is not None
                             and span > 0 else None),
            "retenue_anti_bord_strict": retenue,
            "raison_non_retenue": raison_rejet,
            "fenetre_locale_admissible": locale,
            "noise_ratio": res.get("noise_ratio")})
    retenues = [l for l in lignes if l["retenue_anti_bord_strict"]]
    globale = _zone_pas_stats_zone(
        [l["position_pct"] for l in retenues],
        [l["route"] for l in lignes],
        [l["abstention"] for l in lignes], ctrl_lo, ctrl_hi)
    locales = [l for l in lignes if l["fenetre_locale_admissible"]]
    locale = _zone_pas_stats_zone(
        [l["position_pct"] for l in locales
         if l["retenue_anti_bord_strict"]],
        [l["route"] for l in locales],
        [l["abstention"] for l in locales], ctrl_lo, ctrl_hi)
    locale["conditionnelle"] = (
        "fenêtres où la référence complète est admissible "
        "anti-bord ; secondaire, ne remplace jamais la globale")
    par_taille = {}
    for taille in ZONE_PAS_TAILLES_FENETRES:
        ls = [l for l in lignes if l["taille_frac"] == taille]
        par_taille[str(taille)] = _zone_pas_stats_zone(
            [l["position_pct"] for l in ls
             if l["retenue_anti_bord_strict"]],
            [l["route"] for l in ls], [l["abstention"] for l in ls],
            ctrl_lo, ctrl_hi)
    largeur = globale.get("largeur_rapportee_pts")
    if globale["statut"] == "NON_ESTIMABLE":
        etiquette = "NON_ESTIMABLE"
    elif largeur is not None and largeur > ZONE_PAS_LARGEUR_MAX_ETROITE_PTS:
        etiquette = "ZONE_LARGE_NON_STABLE"
    else:
        etiquette = "ZONE_ETROITE_A_RAPPORTER_AVEC_POINT"
    return {
        "statut": globale["statut"], "etiquette": etiquette,
        "point_rapportable_seul": False,
        "abstention_rapport_point": etiquette in (
            "NON_ESTIMABLE", "ZONE_LARGE_NON_STABLE"),
        "regle_rapport": (
            "rapporter la zone avec le point, jamais le point seul ; "
            "si abstention_rapport_point, rapporter la zone seule"),
        "controle": controle_nom, "flux": list(flux), "n": int(n),
        "controle_min": ctrl_lo, "controle_max": ctrl_hi,
        "fenetres_declarees": {
            "tailles_frac": list(ZONE_PAS_TAILLES_FENETRES),
            "departs_pas_frac": 0.10, "n_fenetres": len(lignes),
            "source_grille": "dev22 stabilité scan, reprise telle quelle"},
        "reference_complete": (ref if ref_source
                               == "estimation_complete" else None),
        "reference_masquee": ref_source != "estimation_complete",
        "reference_source": ref_source,
        "route_complete": complet.get("route"),
        "estimation_complete": complet.get("estimation"),
        "globale": globale, "locale_conditionnelle": locale,
        "zones_par_taille": par_taille, "fenetres": lignes,
        "anti_bord_strict": True,
        "n_retenues_non_evaluables": 0,
        "verdict_regime": None, "prediction": "NON_DEMONTREE"}

def pas_echantillonnage(ctrl_values, declare=None,
                           controle_nom=None):
    """Pas déclaré vs observé : dégradation nommée, jamais deviné."""
    ctrl = np.sort(np.asarray(ctrl_values, dtype=float))
    ecarts = np.diff(ctrl)
    positifs = ecarts[ecarts > 0]
    observe = None
    if len(positifs):
        observe = {
            "mediane": float(np.median(positifs)),
            "min": float(positifs.min()), "max": float(positifs.max()),
            "regulier_max_sur_min_le_1p5": bool(
                positifs.max() / positifs.min() <= 1.5),
            "n_ecarts": int(len(ecarts)),
            "n_ecarts_nuls_ou_negatifs": int(len(ecarts)
                                             - len(positifs))}
    base = {"controle": controle_nom, "pas_observe_controle": observe,
            "declare": declare}
    if not declare:
        return dict(base, statut="PAS_NON_DECLARE",
                    degradation=("pas d'échantillonnage non déclaré : "
                                 "lecture descriptive au pas observé, "
                                 "déclarer --pas-valeur/--pas-unite/"
                                 "--pas-provenance"),
                    bloquant=False)
    valeur = float(declare["valeur"])
    ratio = (valeur / observe["mediane"]
             if observe and observe["mediane"] > 0 else None)
    base["ratio_declare_sur_observe_median"] = ratio
    if ratio is not None and 0.5 <= ratio <= 2.0:
        return dict(base, statut="DECLARE_COHERENT", degradation=None,
                    bloquant=False)
    return dict(base, statut="PAS_INCOHERENT_AVEC_CONTROLE",
                degradation=("pas déclaré incohérent avec le pas "
                             "observé médian du contrôle (ratio "
                             "hors [0,5 ; 2]) : lecture dégradée, "
                             "vérifier unité/axe"),
                bloquant=False)

def lecture_multi_pas(header, mat, control=None,
                         facteurs=ZONE_PAS_FACTEURS_DEFAUT, base=None):
    """Route/estimation selon sous-échantillonnage déclaré."""
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if mat.ndim == 1:
        mat = mat[:, None]
    if control is not None:
        ctrl = mat[:, header.index(control)]
        controle_nom = control
    else:
        ctrl = np.arange(len(mat), dtype=float)
        controle_nom = "index_ligne_declare"
    order = np.argsort(ctrl, kind="stable")
    mat_t, ctrl_t = mat[order], ctrl[order]
    ecarts = np.diff(ctrl_t)
    positifs = ecarts[ecarts > 0]
    pas_obs = float(np.median(positifs)) if len(positifs) else None
    span = float(ctrl_t[-1] - ctrl_t[0]) if len(ctrl_t) else 0.0
    lectures = []
    for facteur in facteurs:
        facteur = int(facteur)
        sous = mat_t[::facteur]
        entree = {"facteur": facteur, "n": int(len(sous)),
                  "pas_effectif_observe": (facteur * pas_obs
                                           if pas_obs else None)}
        if facteur == 1 and base is not None:
            res = base
        elif len(sous) < 30:
            lectures.append(dict(
                entree, statut="NON_QUALIFIE_SUPPORT", route=None,
                estimation=None, position_pct=None,
                raison="n < 30 après sous-échantillonnage, "
                       "jamais compté comme stable"))
            continue
        else:
            if control is not None:
                res = aiguillage_moteur(header, sous,
                                            control=control)
            else:
                res = aiguillage_moteur(
                    [controle_nom] + header,
                    np.column_stack([np.arange(len(mat_t),
                                               dtype=float)[::facteur],
                                     sous]),
                    control=controle_nom)
        est = res.get("estimation")
        lectures.append(dict(
            entree, statut=res.get("statut"), route=res.get("route"),
            estimation=est,
            position_pct=(100.0 * (est - ctrl_t[0]) / span
                          if est is not None and span > 0 else None),
            noise_ratio=res.get("noise_ratio"),
            abstention=res.get("abstention")))
    qualifiees = [l for l in lectures if l["route"] is not None
                  and l["statut"] != "NON_QUALIFIE_SUPPORT"]
    base_route = next((l["route"] for l in lectures
                       if l["facteur"] == 1), None)
    autres = [l for l in qualifiees if l["facteur"] > 1]
    if any(l["route"] != base_route for l in autres):
        stabilite = "SENSIBLE_AU_PAS"
    elif autres:
        stabilite = "STABLE_AU_PAS"
    else:
        stabilite = "INDETERMINE"
    positions = [l["position_pct"] for l in qualifiees
                 if l["position_pct"] is not None]
    return {
        "facteurs_declares": [int(f) for f in facteurs],
        "controle": controle_nom,
        "pas_observe_median": pas_obs,
        "lectures": lectures, "route_facteur_1": base_route,
        "stabilite_route": stabilite,
        "etiquette": ("ROUTE_SENSIBLE_AU_PAS : la route dépend du "
                      "pas d'échantillonnage, rapporter le pas avec "
                      "la route" if stabilite == "SENSIBLE_AU_PAS"
                      else None),
        "ecart_max_estimation_pts": (
            float(max(positions) - min(positions))
            if len(positions) >= 2 else None),
        "verdict_regime": None, "prediction": "NON_DEMONTREE"}

def aiguillage(header, mat, control=None,
                  sous_echantillonnages=ZONE_PAS_FACTEURS_DEFAUT,
                  pas_declare=None):
    """Aiguillage d'origine + zone + multi-pas + pas déclaré."""
    out = aiguillage_moteur(header, mat, control=control)
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if mat.ndim == 1:
        mat = mat[:, None]
    if control is not None:
        ctrl = mat[:, header.index(control)]
        controle_nom = control
    else:
        ctrl = np.arange(len(mat), dtype=float)
        controle_nom = "index_ligne_declare"
    out["pas_echantillonnage"] = pas_echantillonnage(
        ctrl, pas_declare, controle_nom)
    if out.get("statut") == "NON_QUALIFIE":
        out["zone_instabilite"] = {
            "statut": "NON_ESTIMABLE", "etiquette": "NON_ESTIMABLE",
            "raison": "qualification", "point_rapportable_seul": False,
            "abstention_rapport_point": True,
            "verdict_regime": None, "prediction": "NON_DEMONTREE"}
        out["lecture_multi_pas"] = {
            "facteurs_declares": [int(f) for f in sous_echantillonnages],
            "stabilite_route": "INDETERMINE",
            "raison": "qualification", "lectures": [],
            "verdict_regime": None, "prediction": "NON_DEMONTREE"}
        return out
    out["zone_instabilite"] = zone_instabilite(
        header, mat, control=control)
    out["lecture_multi_pas"] = lecture_multi_pas(
        header, mat, control=control,
        facteurs=sous_echantillonnages, base=out)
    return out

def _zone_pas_extraire_args(argv):
    """Retire les arguments zone/pas avant la route d'origine."""
    noms = ("--pas-valeur", "--pas-unite", "--pas-provenance",
            "--sous-echantillonnages", "--output", "--input",
            "--control", "--column")
    valeurs, reste, i = {}, [], 0
    while i < len(argv):
        a = argv[i]
        nom, eq, val = a.partition("=")
        if nom in noms and nom.startswith("--pas") or\
                nom == "--sous-echantillonnages":
            if not eq:
                if i + 1 >= len(argv):
                    return None, None, "valeur manquante pour %s" % nom
                val = argv[i + 1]
                i += 1
            valeurs[nom] = val
        else:
            reste.append(a)
            if nom in noms:
                if eq:
                    valeurs[nom] = val
                elif i + 1 < len(argv):
                    valeurs[nom] = argv[i + 1]
        i += 1
    return valeurs, reste, None

def _zone_pas_declare(valeurs):
    """(déclaré ou None, erreur ou None)."""
    presents = [k for k in ("--pas-valeur", "--pas-unite",
                            "--pas-provenance") if k in valeurs]
    if not presents:
        return None, None
    if len(presents) != 3:
        return None, ("pas incomplet : --pas-valeur, --pas-unite et "
                      "--pas-provenance sont requis ensemble")
    try:
        valeur = float(valeurs["--pas-valeur"])
    except ValueError:
        return None, "--pas-valeur illisible"
    if not math.isfinite(valeur) or valeur <= 0:
        return None, "--pas-valeur doit être fini et > 0"
    if not valeurs["--pas-unite"].strip() or\
            not valeurs["--pas-provenance"].strip():
        return None, "--pas-unite et --pas-provenance non vides requis"
    return {"valeur": valeur, "unite": valeurs["--pas-unite"],
            "provenance": valeurs["--pas-provenance"]}, None

def _zone_pas_facteurs(valeurs):
    """Facteurs multi-pas déclarés ou refus."""
    brut = valeurs.get("--sous-echantillonnages")
    if brut is None:
        return ZONE_PAS_FACTEURS_DEFAUT, None
    try:
        facteurs = tuple(sorted({int(x) for x in brut.split(",")
                                 if x.strip()}))
    except ValueError:
        return None, "--sous-echantillonnages : entiers séparés par ,"
    if not facteurs or facteurs[0] < 1 or 1 not in facteurs:
        return None, ("--sous-echantillonnages : facteurs entiers "
                      ">= 1 incluant 1")
    return facteurs, None

def _zone_pas_envelopper_route(route, fn):
    """Zone, pas et multi-pas autour d'une route seuil."""
    def wrapped(argv=None):
        argv = list(argv or [])
        if "-h" in argv or "--help" in argv:
            _, reste, _ = _zone_pas_extraire_args(argv)
            return int(fn(reste) or 0)
        valeurs, reste, erreur = _zone_pas_extraire_args(argv)
        output = None
        # --output reste dans reste pour la route ; on le relit ici.
        for j, a in enumerate(reste):
            if a == "--output" and j + 1 < len(reste):
                output = reste[j + 1]
            elif a.startswith("--output="):
                output = a.split("=", 1)[1]
        entrees = [valeurs.get("--input")]
        sorties = [output]
        for j, a in enumerate(reste):
            if a == "--telemetry" and j + 1 < len(reste):
                sorties.append(reste[j + 1])
            elif a.startswith("--telemetry="):
                sorties.append(a.split("=", 1)[1])
            elif a == "--reference-input" and j + 1 < len(reste):
                entrees.append(reste[j + 1])
            elif a.startswith("--reference-input="):
                entrees.append(a.split("=", 1)[1])
        raison_chemin = _raison_collision_chemins(entrees, sorties)
        if raison_chemin:
            emettre(injecter_gouvernance(
                {"statut": "REFUS", "raison": raison_chemin,
                 "route": route, "verdict_regime": None,
                 "prediction": "NON_DEMONTREE"}, route), None)
            return 2
        declare, erreur_pas = (None, erreur) if erreur else\
            _zone_pas_declare(valeurs)
        facteurs, erreur_fac = _zone_pas_facteurs(valeurs)
        erreur = erreur_pas or erreur_fac
        if erreur:
            emettre({"statut": "REFUS", "raison": erreur,
                       "route": route, "version": VERSION,
                       "schema_id": SCHEMA_ID,
                       "verdict_regime": None,
                       "prediction": "NON_DEMONTREE"}, output)
            return 2
        # Déléguer sans --output, capturer le JSON, injecter, réémettre.
        transmis, j = [], 0
        while j < len(reste):
            if reste[j] == "--output":
                j += 2
                continue
            if reste[j].startswith("--output="):
                j += 1
                continue
            transmis.append(reste[j])
            j += 1
        import contextlib, io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = fn(transmis)
        texte = buf.getvalue()
        try:
            out = json.loads(texte)
        except Exception:
            if texte:
                sys.stdout.write(texte)
            return int(rc or 0)
        if not isinstance(out, dict):
            sys.stdout.write(texte)
            return int(rc or 0)
        path = valeurs.get("--input")
        if path:
            try:
                header, mat = charger_tableau(path)
                header = list(header)
                mat = np.asarray(mat, dtype=float)
                control = valeurs.get("--control")
                column = valeurs.get("--column")
                if route == "--qualification":
                    controle_pas = (header[0]
                                    if header and header[0] != column
                                    else None)
                else:
                    controle_pas = control
                controle_connu = controle_pas in header
                ctrl = (mat[:, header.index(controle_pas)]
                        if controle_connu
                        else np.arange(len(mat), dtype=float))
                pas = pas_echantillonnage(
                    ctrl, declare,
                    controle_pas if controle_connu
                    else "index_ligne_declare")
                if controle_pas and not controle_connu:
                    pas["controle_demande_inconnu"] = controle_pas
                    pas["provenance"] = (
                        "controle demande inconnu : pas calcule sur "
                        "index de lignes, jamais etiquete du controle")
                out["pas_echantillonnage"] = pas
                for cle in ("qualification", "qualification_gouvernance"):
                    if isinstance(out.get(cle), dict):
                        out[cle] = dict(out[cle],
                                        pas_echantillonnage=pas)
                if route == "--qualification" and\
                        pas["statut"] != "DECLARE_COHERENT":
                    av = list(out.get("avertissements") or [])
                    av.append(pas["statut"].lower())
                    out["avertissements"] = av
                if route in ZONE_PAS_ROUTES_SEUILS:
                    qualifie = (out.get("qualification") or {}).get(
                        "qualifie")
                    if route == "--aiguillage":
                        if facteurs != ZONE_PAS_FACTEURS_DEFAUT and\
                                out.get("statut") != "NON_QUALIFIE":
                            out["lecture_multi_pas"] =\
                                lecture_multi_pas(
                                    header, mat, control=control,
                                    facteurs=facteurs, base=out)
                    elif qualifie is False or\
                            out.get("statut") == "NON_QUALIFIE":
                        out["zone_instabilite"] = {
                            "statut": "NON_ESTIMABLE",
                            "etiquette": "NON_ESTIMABLE",
                            "raison": "qualification",
                            "point_rapportable_seul": False,
                            "abstention_rapport_point": True,
                            "verdict_regime": None,
                            "prediction": "NON_DEMONTREE"}
                    else:
                        flux = ([column] if column and route in
                                ("--mono", "--cascade") else None)
                        out["zone_instabilite"] = zone_instabilite(
                            header, mat, control=control, flux=flux)
            except Exception as exc:
                out["zone_pas_erreur"] = "%s: %s" % (
                    type(exc).__name__, exc)
        emettre(out, output)
        return int(rc or 0)
    return wrapped

def zone_pas_autotest():
    """Autotest logiciel zone pas, aucun verdict scientifique."""
    rng = np.random.default_rng(20261228)
    n = 400
    x = np.arange(n, dtype=float)
    y = 1.0 / (1.0 + np.exp(-(x - 200.0) / 20.0))\
        + rng.normal(0, 0.005, n)
    out = aiguillage(["x", "y"], np.column_stack([x, y]),
                        control="x",
                        pas_declare={"valeur": 1.0, "unite": "pas",
                                     "provenance": "autotest"})
    zone = out["zone_instabilite"]
    multi = out["lecture_multi_pas"]
    pas_absent = pas_echantillonnage(x, None, "x")
    tests = {
        "zone_presente_point_jamais_seul":
            zone["point_rapportable_seul"] is False
            and zone["globale"]["n_fenetres"] == 22,
        "plancher_applique":
            zone["locale_conditionnelle"]["largeur_rapportee_pts"]
            is None or zone["locale_conditionnelle"][
                "largeur_rapportee_pts"] >= ZONE_PAS_PLANCHER_LARGEUR_PTS - 1e-9,
        "anti_bord_retenues": zone["n_retenues_non_evaluables"] == 0,
        "pas_declare_coherent":
            out["pas_echantillonnage"]["statut"] == "DECLARE_COHERENT",
        "pas_non_declare_degrade":
            pas_absent["statut"] == "PAS_NON_DECLARE"
            and pas_absent["bloquant"] is False,
        "multi_pas_facteurs": multi["facteurs_declares"] == [1, 2, 5, 10]
        and multi["stabilite_route"] in (
            "STABLE_AU_PAS", "SENSIBLE_AU_PAS", "INDETERMINE"),
        "jamais_regime": out["verdict_regime"] is None
        and out["prediction"] == "NON_DEMONTREE",
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "zone_pas_software_only"}
# Gouvernance des contrats — contrats exhaustifs, parse exact,
# qualification avant mesure, provenance des calibrations.
CALIBRATIONS_PROVENANCE = {'seuil_bruit_aiguillage': {'valeur': 0.04206727548990689, 'provenance': 'dev20, calibration A TFIM/sigmoide/Ising/sigmoide AR, 2026-12-27', 'domaine_validite': 'systemes dev20 ; pas universel, recalibrer hors domaine'}, 'anti_bord': {'valeur': 'groupe >= max(15, ceil(0,10 n)), rang (2,98)', 'provenance': 'choix gele 2026-12-27, non calibre population', 'domaine_validite': 'garde descriptive, pas un seuil physique'}, 'cassure_lag1': {'valeur': 0.2, 'provenance': 'dev7 cassure deux etages', 'domaine_validite': 'residus de cassure, pas universel'}, 'traits_rang': {'valeur': 'C2 Higuchi, C4 lag1, C6 SampleEn orientes', 'provenance': 'dev15 transfert, choix sur transfert mesure', 'domaine_validite': 'domaines dev15 ; rang, pas alarme'}, 'garde_m': {'valeur': 'balayage m + rang C7 exiges avant alerte seuil 4', 'provenance': 'dev8/dev9 artefact reconstruction', 'domaine_validite': 'estimateurs delay-embedding'}}
ARGS_GOUVERNANCE = {"--order": ("str", "undeclared"),
                    "--exchangeability": ("str", "undeclared")}
_NOMS_INDEX = ("step", "index", "t", "time", "temps")

# Contrat exhaustif par route canonique : arguments exacts
# (aucune abréviation), défauts effectifs, types de nuls
# internes, ordre, échangeabilité, schéma. Les arguments
# --order/--exchangeability sont acceptés par toutes les
# routes lisant un tableau.
CONTRATS_ROUTES = {
 '--aiguillage': {"schema": ('tlog-clean-aiguillage-v2', {'aiguillage': 'bruite scan / lisse pics familles / abstention'}), "args": {'--input': ('str', None), '--control': ('str', None), '--output': ('str', None), '--pas-valeur': ('float', None), '--pas-unite': ('str', None), '--pas-provenance': ('str', None), '--sous-echantillonnages': ('str', '1,2,5,10')}, "flags": (),
        "requis": ('--input',), "colonne": 'controle_optionnel_lignes_declarees', "ordre": 'axe_controle_ou_lignes',
        "nuls": 'aucun'},
 '--ancres': {"schema": ('tlog-clean-ancres-v1', CLASSES_C1_C8), "args": {'--input': ('str', None), '--column': ('str', None), '--n-null': ('int', 0), '--seed': ('int', 0), '--order': ('str', 'undeclared'), '--exchangeability': ('str', 'undeclared'), '--figures': ('str', None), '--output': ('str', None)}, "flags": (),
        "requis": ('--input',), "colonne": 'requise_si_ambigue', "ordre": 'temporel_degrade_si_undeclared',
        "nuls": 'ancres_c1_c8'},
 '--axe': {"schema": ('tlog-clean-axe-v2', {'LIEN': 'permutation axe', 'CASSURE': 'spline+permutation residus', 'REGIME': 'non etabli'}), "args": {'--input': ('str', None), '--control': ('str', None), '--seed': ('int', 20261227), '--figures': ('str', None), '--output': ('str', None), '--families-json': ('str', None), '--pas-valeur': ('float', None), '--pas-unite': ('str', None), '--pas-provenance': ('str', None)}, "flags": ('--no-lien', '--rotations-familles'),
        "requis": ('--input', '--control'), "colonne": 'controle_requis', "ordre": 'axe_controle',
        "nuls": 'axe_interne'},
 '--cascade': {"schema": ('tlog-clean-cascade-v3', CLASSES_C1_C8), "args": {'--input': ('str', None), '--control': ('str', None), '--column': ('str', None), '--seed': ('int', 0), '--n-boot': ('int', 200), '--n-null': ('int', 5), '--nulls': ('str', 'iaaft,blanc,fbm_h05'), '--exchangeability': ('str', 'undeclared'), '--block-len': ('int', None), '--horizons': ('str', '1,3,6,12'), '--telemetry': ('str', None), '--workers': ('int', None), '--families-json': ('str', None), '--figures': ('str', None), '--output': ('str', None), '--pas-valeur': ('float', None), '--pas-unite': ('str', None), '--pas-provenance': ('str', None)}, "flags": ('--descriptive-bord',),
        "requis": ('--input',), "colonne": 'controle_ou_colonne_requis_si_ambigue', "ordre": 'axe_controle_ou_lignes',
        "nuls": 'cascade'},
 '--cassure': {"schema": ('tlog-clean-cassure-v1', {'LIEN': 'permutation axe', 'CASSURE': 'deux etages spline/IAAFT', 'REGIME': 'non etabli'}), "args": {'--input': ('str', None), '--control': ('str', None), '--seed': ('int', 20261227), '--output': ('str', None)}, "flags": ('--no-lien',),
        "requis": ('--input', '--control'), "colonne": 'controle_requis', "ordre": 'axe_controle',
        "nuls": 'cassure_interne'},
 '--hybride': {"schema": ('tlog-clean-hybride-v1', {'hybride': 'supervise explicite, non certifie, jamais diagnostic'}), "args": {'--input': ('str', None), '--label': ('str', None), '--group': ('str', None), '--center': ('str', None), '--l2': ('float', 1.0), '--folds': ('int', 5), '--seed': ('int', 0), '--calibration': ('str', 'platt'), '--target-recall': ('float', 0.98), '--cost-fn': ('float', 20.0), '--output': ('str', None)}, "flags": ('--enable-hybride', '--descriptive-bord'),
        "requis": ('--input', '--label'), "colonne": 'label_requis', "ordre": 'transversal',
        "nuls": 'hybride'},
 '--mono': {"schema": ('tlog-clean-mono-v2', CLASSES_C1_C8), "args": {'--input': ('str', None), '--column': ('str', None), '--control': ('str', None), '--seed': ('int', 0), '--n-boot': ('int', 200), '--n-null': ('int', 0), '--figures': ('str', None), '--output': ('str', None), '--pas-valeur': ('float', None), '--pas-unite': ('str', None), '--pas-provenance': ('str', None)}, "flags": ('--all-columns', '--descriptive-bord'),
        "requis": ('--input',), "colonne": 'requise_si_ambigue', "ordre": 'axe_controle_ou_lignes',
        "nuls": 'mono'},
 '--evaluate-gates': {"schema": ('tlog-clean-evaluate-gates-v1', CLASSES_C1_C8), "args": {'--input': ('str', None), '--control': ('str', None), '--column': ('str', None), '--protocol': ('str', None), '--calibration': ('str', None), '--output': ('str', None)}, "flags": (),
        "requis": ('--input', '--protocol'), "colonne": 'controle_ou_colonne_requis_si_ambigue', "ordre": 'axe_controle_ou_lignes',
        "nuls": 'portes'},
 '--tlog-conditions': {"schema": ('tlog-clean-tlog-conditions-v2', {'conditions_tlog': 'operateur/axe D/multi-echelles declares ou calibration jeu A/B, refus sinon, jamais reference figee, statut calibre gradue hors echantillon si calibration externe'}), "args": {'--input': ('str', None), '--column': ('str', None), '--protocol': ('str', None), '--calibration': ('str', None), '--output': ('str', None)}, "flags": (),
        "requis": ('--input', '--protocol'), "colonne": 'controle_ou_colonne_requis_si_ambigue', "ordre": 'axe_declare_protocole',
        "nuls": 'conditions_tlog'},
 '--survie': {"schema": ('tlog-clean-survie-v1', {'survie': 'duree/evenement, censure a droite explicite, KM/log-rank/Cox propre, baselines, hors echantillon, non certifie jamais diagnostic'}), "args": {'--input': ('str', None), '--duree': ('str', None), '--evenement': ('str', None), '--groupe': ('str', None), '--id': ('str', None), '--covariables': ('str', None), '--horizon': ('float', None), '--tau': ('float', None), '--alpha': ('float', 0.05), '--folds': ('int', 5), '--n-perm': ('int', 0), '--seed': ('int', 0), '--output': ('str', None)}, "flags": ('--groupe-dans-cox',),
        "requis": ('--input', '--duree', '--evenement'), "colonne": 'survie_duree_evenement', "ordre": 'transversal_duree_evenement',
        "nuls": 'survie'},
 '--calibration-d': {"schema": ('tlog-clean-calibration-d-v2', {'calibration_d': 'formule soeur T_log, decoupage temporel/blocs declare, apprend R et s sur A, evalue et inverse D sur B, refus de fuite, domaine de validite nomme, jamais reference figee, statut calibre gradue hors echantillon seuils geles B'}), "args": {'--input': ('str', None), '--column': ('str', None), '--protocol': ('str', None), '--output': ('str', None)}, "flags": ('--enable-calibration-d',),
        "requis": ('--input', '--protocol'), "colonne": 'controle_ou_colonne_requis_si_ambigue', "ordre": 'decoupage_declare_protocole',
        "nuls": 'calibration_d'},
 '--multi-references': {"schema": ('tlog-clean-multi-references-v1', {'multi_references': 'flot couple deux observables, dc1/dc2 apprises separement sur A, evaluees sur B, refus non identifiable, statut calibre gradue hors echantillon seuils geles'}), "args": {'--input': ('str', None), '--column': ('str', None), '--protocol': ('str', None), '--output': ('str', None)}, "flags": ('--enable-multi-references',),
        "requis": ('--input', '--protocol'), "colonne": 'controle_ou_colonne_requis_si_ambigue', "ordre": 'decoupage_declare_protocole',
        "nuls": 'multi_references'},
 '--direction-rang': {"schema": ('tlog-clean-direction-rang-v1', {'direction_rang': 'd_erank/d_pr deux familles separees jamais moyennees, descriptif seulement, jamais verdict'}), "args": {'--input': ('str', None), '--columns': ('str', None), '--windows': ('int', 6), '--output': ('str', None)}, "flags": ('--enable-direction-rang',),
        "requis": ('--input',), "colonne": 'multivarie_declare', "ordre": 'lignes_ordonnees_declarees',
        "nuls": 'aucun'},
 '--protocole': {"schema": ('tlog-clean-protocole-v1', {'protocole': 'evenement defini avant lecture'}), "args": {'--output': ('str', None)}, "flags": (),
        "requis": (), "colonne": 'sans_tableau', "ordre": 'sans_objet',
        "nuls": 'aucun'},
 '--qualification': {"schema": ('tlog-clean-qualification-v2', {'qualification': 'avant mesure, un verdict + raisons'}), "args": {'--input': ('str', None), '--column': ('str', None), '--order': ('str', 'undeclared'), '--dt': ('float', None), '--clock-provenance': ('str', None), '--cutoff': ('int', None), '--theiler-samples': ('int', None), '--n-null': ('int', 0), '--seed': ('int', 0), '--alpha': ('float', 0.05), '--exchangeability': ('str', 'undeclared'), '--output': ('str', None), '--pas-valeur': ('float', None), '--pas-unite': ('str', None), '--pas-provenance': ('str', None)}, "flags": (),
        "requis": ('--input',), "colonne": 'requise_si_ambigue', "ordre": 'declare_par_appelant',
        "nuls": 'qualification'},
 '--rang': {"schema": ('tlog-clean-rang-v1', CLASSES_C1_C8), "args": {'--input': ('str', None), '--column': ('str', None), '--reference-input': ('str', None), '--reference-column': ('str', None), '--window': ('int', 240), '--step': ('int', None), '--seed': ('int', 0), '--n-null': ('int', 0), '--n-null-rang': ('int', 10), '--output': ('str', None)}, "flags": ('--descriptive-bord',),
        "requis": ('--input',), "colonne": 'requise_si_ambigue', "ordre": 'temporel_degrade_si_undeclared',
        "nuls": 'rang'},
 '--rotation': {"schema": ('tlog-clean-rotation-v2', CLASSES_C1_C8), "args": {'--input': ('str', None), '--control': ('str', None), '--seed': ('int', 20261227), '--n-null': ('int', 39), '--n-boot': ('int', 100), '--families-json': ('str', None), '--figures': ('str', None), '--output': ('str', None), '--pas-valeur': ('float', None), '--pas-unite': ('str', None), '--pas-provenance': ('str', None)}, "flags": ('--descriptive-bord',),
        "requis": ('--input', '--control'), "colonne": 'controle_requis', "ordre": 'axe_controle',
        "nuls": 'rotation'},
 '--verify': {"schema": ('tlog-clean-verify-v1', {'verify': 'sceau propre + routes canoniques + théorie'}), "args": {'--output': ('str', None)}, "flags": (),
        "requis": (), "colonne": 'sans_tableau', "ordre": 'sans_objet',
        "nuls": 'aucun'},
 '--capabilities': {"schema": ('tlog-clean-capabilities-v1', {'capabilities': 'carte routes et contrats'}), "args": {'--output': ('str', None)}, "flags": (),
        "requis": (), "colonne": 'sans_tableau', "ordre": 'sans_objet',
        "nuls": 'aucun'},
 '--selftest': {"schema": ('tlog-clean-selftest-v1', {'selftest': 'autotests logiciels seulement'}), "args": {'--output': ('str', None)}, "flags": (),
        "requis": (), "colonne": 'sans_tableau', "ordre": 'sans_objet',
        "nuls": 'aucun'},
 '--theory': {"schema": ('tlog-clean-theory-v1', CLASSES_C1_C8), "args": {'--output': ('str', None)}, "flags": (),
        "requis": (), "colonne": 'sans_tableau', "ordre": 'sans_objet',
        "nuls": 'aucun'},
 '--doctor': {"schema": ('tlog-clean-doctor-v1', {'doctor': 'environnement et version'}), "args": {'--output': ('str', None)}, "flags": (),
        "requis": (), "colonne": 'sans_tableau', "ordre": 'sans_objet',
        "nuls": 'aucun'},
 '--figures': {"schema": ('tlog-clean-figures-v2', {'figures': 'macro multi-JSON opt-in, aucun verdict agrege, statut calibration hors echantillon copie du JSON en sidecar/etiquette ; micro/meso via --figures DIR sur rotation/cascade/ancres/axe/mono, defaut OFF'}), "args": {'--inputs': ('str', None), '--output-dir': ('str', None), '--output': ('str', None)}, "flags": (),
        "requis": ('--inputs', '--output-dir'), "colonne": 'sans_tableau', "ordre": 'sans_objet',
        "nuls": 'aucun'},
}
# Arguments de gouvernance publiés dans le contrat de chaque route
# lisant un tableau : le contrat affiché est le contrat effectif.
for _c in CONTRATS_ROUTES.values():
    if "--input" in _c["args"]:
        for _k, _v in ARGS_GOUVERNANCE.items():
            _c["args"].setdefault(_k, _v)
_ENTREES_PROTEGEES = []


def sha256_fichier():
    """SHA-256 des octets de ce fichier."""
    return hashlib.sha256(
        pathlib.Path(__file__).read_bytes()).hexdigest()


def injecter_gouvernance(out, route, contrat_effectif=None):
    """Version, schéma, SHA et provenance sur chaque sortie route."""
    if not isinstance(out, dict):
        return out
    schema, classes = CONTRATS_ROUTES[route]["schema"]
    out = dict(out)
    out["version_moteur"] = out.get("version")
    out["version"] = VERSION
    out["version_monolithe"] = VERSION
    out["monolithe_sha256"] = sha256_fichier()
    out["schema_id"] = schema
    out["schema_classes"] = classes
    out["calibrations_provenance"] = CALIBRATIONS_PROVENANCE
    if contrat_effectif is not None:
        out["contrat_route_effectif"] = contrat_effectif
    return out


def parser_contrat(route, argv):
    """Parse exact, aucune abréviation.

    Retourne (valeurs, flags, argv_transmis, erreur). Les arguments
    de gouvernance sont retirés avant les routes qui ne les
    connaissent pas ; --order undeclared est injecté aux routes
    qui le connaissent sans déclaration de l'appelant.
    """
    contrat = CONTRATS_ROUTES[route]
    specs = dict(contrat["args"])
    # Arguments de gouvernance natifs seulement pour les moteurs
    # qui les déclarent ; sinon acceptés, enregistrés, retirés
    # avant le moteur. (Le contrat publié les liste partout.)
    natifs = set(specs)
    if route not in ("--ancres", "--qualification"):
        natifs.discard("--order")
    if route not in ("--ancres", "--qualification", "--cascade",
                     "--survie"):
        natifs.discard("--exchangeability")
    # --figures DIR : opt-in figures, enregistré au contrat,
    # jamais transmis au moteur de mesure (défaut OFF).
    natifs.discard("--figures")
    if "--input" in specs:
        for k, v in ARGS_GOUVERNANCE.items():
            specs.setdefault(k, v)
    flags_connus = set(contrat["flags"])
    valeurs = {k: v[1] for k, v in specs.items()}
    flags = set()
    transmis = []
    vus = set()
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("-h", "--help"):
            if "help" in vus:
                return valeurs, flags, transmis, \
                    "argument duplique refuse : --help"
            vus.add("help")
            flags.add("--help")
            transmis.append(a)
            i += 1
            continue
        if not a.startswith("--"):
            return valeurs, flags, transmis, \
                "argument positionnel refuse : %r" % (a,)
        nom, eq, val = a.partition("=")
        if nom in vus:
            return valeurs, flags, transmis, \
                "argument duplique refuse : %s" % nom
        vus.add(nom)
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
            if val.startswith("--"):
                return valeurs, flags, transmis, \
                    ("valeur manquante pour %s : %s est un argument, "
                     "pas une valeur" % (nom, val))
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
    if "--help" in flags:
        # Aide : aucun requis, aucune mesure ; les arguments
        # inconnus/dupliqués avant ou après ont déjà refusé.
        return valeurs, flags, transmis, None
    # Domaines bornés dans le contrat, jamais dans les moteurs.
    _bornes = {
        "--n-null": (0, None), "--n-null-rang": (0, None),
        "--n-boot": (0, None), "--window": (1, None),
        "--step": (1, None), "--workers": (1, None),
        "--folds": (2, None), "--cutoff": (0, None),
        "--theiler-samples": (0, None), "--l2": (0.0, None),
        "--target-recall": (0.0, 1.0), "--cost-fn": (0.0, None),
        "--alpha": (0.0, 1.0), "--dt": (0.0, None),
        "--pas-valeur": (0.0, None), "--seed": (0, None),
        "--block-len": (1, None), "--folds": (2, None),
        "--n-perm": (0, None), "--horizon": (0.0, None),
        "--windows": (3, 12),
        "--tau": (0.0, None),
    }
    for _nom, (_lo, _hi) in _bornes.items():
        _v = valeurs.get(_nom)
        if _v is None:
            continue
        if isinstance(_v, float) and not math.isfinite(_v):
            return valeurs, flags, transmis, \
                "valeur non finie refusee pour %s" % _nom
        _exclusif = _nom in ("--target-recall", "--alpha", "--dt",
                             "--pas-valeur", "--cost-fn",
                             "--horizon", "--tau")
        if _v < _lo or (_exclusif and _v == _lo) or \
                (_hi is not None and _v > _hi):
            return valeurs, flags, transmis, \
                "valeur hors domaine pour %s : %r" % (_nom, _v)
    if route == "--hybride" and valeurs.get("--calibration") \
            not in (None, "platt", "isotonique", "aucune"):
        return valeurs, flags, transmis, \
            "--calibration doit valoir platt, isotonique ou aucune"
    for _nom in ("--horizons", "--sous-echantillonnages"):
        _v = valeurs.get(_nom)
        if _v:
            try:
                _parts = [int(x) for x in str(_v).split(",") if x.strip()]
            except ValueError:
                _parts = []
            if not _parts or any(x <= 0 for x in _parts):
                return valeurs, flags, transmis, \
                    "%s : entiers positifs separes par virgules" % _nom
    for requis in contrat["requis"]:
        if valeurs.get(requis) is None:
            return valeurs, flags, transmis, \
                "argument requis absent : %s" % requis
    if valeurs.get("--order") not in (None, "undeclared",
                                      "ordered_time", "unordered"):
        return valeurs, flags, transmis, \
            "--order doit valoir undeclared, ordered_time ou unordered"
    if valeurs.get("--exchangeability") not in (None, "undeclared",
                                                "iid"):
        return valeurs, flags, transmis, \
            "--exchangeability doit valoir undeclared ou iid"
    if valeurs.get("--nulls") is not None:
        try:
            parse_nulls_cascade(valeurs["--nulls"])
        except ValueError as exc:
            return valeurs, flags, transmis, str(exc)
    if route in ("--ancres", "--qualification") \
            and "--order" not in argv and \
            not any(a.startswith("--order=") for a in argv):
        transmis.extend(["--order", "undeclared"])
    return valeurs, flags, transmis, None


def nuls_effectifs(route, valeurs, flags):
    """(n_max_par_type, types) réellement utilisés, défauts inclus."""
    mode = CONTRATS_ROUTES[route]["nuls"]
    if mode == "aucun":
        return 0, []
    if mode == "cassure_interne":
        # Étape 1 : blocs circulaires + permutation simple des
        # résidus (rapportée) ; étape 2 : IAAFT des résidus.
        kinds = ["iaaft", "permutation_blocs",
                 "permutation_simple_residus"]
        n = 99
        if "--no-lien" not in flags:
            kinds.append("permutation_lien")
            n = 200
        return n, kinds
    if mode == "axe_interne":
        kinds = ["permutation_residus"]
        n = 199
        if "--no-lien" not in flags:
            kinds.append("permutation_lien")
            n = 200
        if "--rotations-familles" in flags:
            kinds.append("permutation_rotations")
            n = 200
        return n, kinds
    if mode == "rotation":
        n = int(valeurs["--n-null"])
        return n, (["permutation_rotations_brutes",
                    "permutation_rotations_familles"] if n > 0 else [])
    if mode == "qualification":
        n = int(valeurs["--n-null"])
        return n, (["permutation"] if n > 0 else [])
    if mode == "portes":
        # Nuls déclarés dans le protocole préenregistré externe ;
        # illisible ici = aucun nul de gouvernance, le moteur
        # refuse ensuite nommément.
        try:
            protocole = json.loads(pathlib.Path(
                valeurs["--protocol"]).read_text(encoding="utf-8"))
            n = int(protocole.get("n_null", 39))
            kinds = list(parse_nulls_cascade(
                protocole.get("nulls", "iaaft,blocs,residus")))
            return n, (kinds if n > 0 else [])
        except Exception:
            return 0, []
    if mode == "conditions_tlog":
        # Garde m seulement si le protocole déclare une série.
        try:
            protocole = json.loads(pathlib.Path(
                valeurs["--protocol"]).read_text(encoding="utf-8"))
            cfg = protocole.get("tlog_conditions") or {}
            if (cfg.get("colonnes") or {}).get("serie"):
                return int(cfg.get("n_null_garde_m", 5)), \
                    ["blanc", "iaaft"]
            return 0, []
        except Exception:
            return 0, []
    if mode == "calibration_d":
        # Garde m seulement si le protocole déclare une série.
        try:
            protocole = json.loads(pathlib.Path(
                valeurs["--protocol"]).read_text(encoding="utf-8"))
            cfg = protocole.get("calibration_d") or {}
            if (cfg.get("colonnes") or {}).get("serie"):
                return int(cfg.get("n_null_garde_m", 5)), \
                    ["blanc", "iaaft"]
            return 0, []
        except Exception:
            return 0, []
    if mode == "multi_references":
        try:
            protocole = json.loads(pathlib.Path(
                valeurs["--protocol"]).read_text(encoding="utf-8"))
            cfg = protocole.get("multi_references") or {}
            if (cfg.get("colonnes") or {}).get("serie"):
                return int(cfg.get("n_null_garde_m", 5)), \
                    ["blanc", "iaaft"]
            return 0, []
        except Exception:
            return 0, []
    if mode == "survie":
        # Permutation des étiquettes de groupe seulement si
        # demandée ; la route exige alors IID déclaré, refus nommé.
        n = int(valeurs["--n-perm"])
        return n, (["permutation_etiquettes_groupe"]
                   if n > 0 else [])
    if mode == "cascade":
        n = int(valeurs["--n-null"])
        kinds = list(parse_nulls_cascade(valeurs.get("--nulls")))
        return n, (kinds if n > 0 else [])
    if mode in ("ancres_c1_c8", "mono"):
        n = int(valeurs["--n-null"])
        return n, (list(C7_NULLS) + list(C8_NULLS) if n > 0 else [])
    if mode == "hybride":
        return 0, ["bootstrap", "validation_croisee_melangee"]
    if mode == "rang":
        kinds, n = [], 0
        if int(valeurs["--n-null-rang"]) > 0:
            kinds += ["permutation", "iaaft"]
            n = max(n, int(valeurs["--n-null-rang"]))
        if int(valeurs["--n-null"]) > 0:
            kinds += list(C7_NULLS) + list(C8_NULLS)
            n = max(n, int(valeurs["--n-null"]))
        return n, sorted(set(kinds))
    raise AssertionError("mode de nuls sans contrat : %s" % mode)


def colonne_effective(route, valeurs, flags, header):
    """Colonne effective ou refus d'ambiguïté.

    Jamais le contrôle mesuré en silence : sans --column et
    plusieurs colonnes, refus, sauf première colonne index nommée
    (step/index/t/time/temps) avec une seule série.
    """
    mode = CONTRATS_ROUTES[route]["colonne"]
    if mode == "multivarie_declare":
        return (valeurs.get("--columns") or "").split(",")[0].strip() or header[0], None
    if mode == "survie_duree_evenement":
        return valeurs.get("--duree"), None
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
    if "--all-columns" in flags and not valeurs.get("--column"):
        cands = [h for h in header if h != valeurs.get("--control")]
        if cands:
            return cands[0], None
        return None, "aucune colonne hors controle"
    if valeurs.get("--column"):
        if valeurs["--column"] not in header:
            return None, "colonne inconnue : %r" % valeurs["--column"]
        if valeurs.get("--control") == valeurs["--column"]:
            return None, "colonne et controle identiques refuses"
        return valeurs["--column"], None
    if len(header) == 1:
        return header[0], None
    if header[0] in _NOMS_INDEX and len(header) == 2:
        return header[1], None
    return None, ("colonne ambigue : --column requis, la premiere "
                  "colonne (souvent l'axe/controle) n'est jamais "
                  "mesuree en silence")


def refus_contrat(route, raison, output, effectif=None):
    """Refus nommé, code 2, aucune mesure."""
    out = {"statut": "NON_QUALIFIE", "qualifie": False,
           "raison": raison, "route": route, "verdict_regime": None,
           "prediction": "NON_DEMONTREE"}
    emettre(injecter_gouvernance(out, route, effectif), output)
    return 2


def envelopper_contrat(route, fn):
    """Qualification avant mesure, contrat effectif, gouvernance."""
    def wrapped(argv=None):
        argv = list(argv or [])
        valeurs, flags, transmis, erreur = parser_contrat(route, argv)
        output = valeurs.get("--output")
        if erreur:
            # Refus de parse : stdout seulement, jamais le fichier
            # déclaré (règle unique, aucune écriture sans contrat).
            return refus_contrat(route, erreur, None)
        entrees = [valeurs.get("--input"),
                   valeurs.get("--reference-input")]
        sorties = [output, valeurs.get("--telemetry")]
        raison_chemin = _raison_collision_chemins(entrees, sorties)
        if raison_chemin:
            return refus_contrat(route, raison_chemin, None)
        if "--help" in flags:
            return int(fn(argv) or 0)
        n_null, kinds = nuls_effectifs(route, valeurs, flags)
        effectif = {
            "route": route,
            "schema_id": CONTRATS_ROUTES[route]["schema"][0],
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
        if route == "--survie":
            # CSV durée/événement à modalités texte possibles :
            # qualification survie avant mesure dans la route,
            # jamais le chargeur tout-numérique ni compaction.
            effectif["colonne_effective"] = valeurs.get("--duree")
            effectif["qualification"] = "survie_avant_mesure_route"
        if path and route != "--survie":
            try:
                header, mat = charger_tableau(path)
            except Exception as exc:
                return refus_contrat(
                    route, "%s: %s" % (type(exc).__name__, exc),
                    output, effectif)
            colonne, erreur_col = colonne_effective(
                route, valeurs, flags, list(header))
            if erreur_col:
                return refus_contrat(route, erreur_col, output, effectif)
            effectif["colonne_effective"] = colonne
            # Colonne résolue injectée si la route la connaît et
            # qu'elle n'était pas déclarée (index + une série, ou
            # contrôle lu comme colonne effective).
            if "--column" in CONTRATS_ROUTES[route]["args"] and \
                    not valeurs.get("--column") and colonne:
                transmis.extend(["--column", colonne])
                valeurs["--column"] = colonne
            permute = any(k in NULLS_PERMUTATION_BRUTE
                          for k in kinds)
            if permute and valeurs.get("--exchangeability") != "iid":
                remede = {
                    "--cascade": "--nulls sans permutation "
                                 "(defaut iaaft,blanc,fbm_h05) "
                                 "ou --n-null 0",
                    "--axe": "--no-lien (residus structures seuls)",
                    "--cassure": "--no-lien (blocs/residus/iaaft "
                                 "structures seuls)",
                    "--rang": "--n-null-rang 0 et --n-null 0",
                }.get(route, "--n-null 0")
                return refus_contrat(route, (
                    "nul permutation brute effectif (%s, n=%d) sans "
                    "echangeabilite IID declaree : declarer "
                    "--exchangeability iid si les lignes sont "
                    "echangeables, ou %s"
                    % (", ".join(kinds), n_null, remede)),
                    output, effectif)
            try:
                qualif = qualification(
                    header, mat, column=colonne,
                    order=valeurs.get("--order") or "undeclared",
                    n_null=min(int(n_null), 199),
                    seed=int(valeurs.get("--seed") or 0),
                    exchangeability=valeurs.get("--exchangeability")
                    or "undeclared",
                    null_kinds=kinds if kinds else [])
            except Exception as exc:
                return refus_contrat(
                    route, "%s: %s" % (type(exc).__name__, exc),
                    output, effectif)
            if not qualif.get("qualifie"):
                out = {"statut": "NON_QUALIFIE", "qualifie": False,
                       "qualification": qualif, "route": route,
                       "verdict_regime": None,
                       "prediction": "NON_DEMONTREE"}
                emettre(injecter_gouvernance(out, route, effectif),
                        output)
                return 2
        import contextlib, io
        buf, errbuf = io.StringIO(), io.StringIO()
        _ENTREES_PROTEGEES[:] = [v for v in entrees if v]
        try:
            with contextlib.redirect_stdout(buf), \
                    contextlib.redirect_stderr(errbuf):
                rc = fn(transmis)
        except SystemExit as exc:
            code = exc.code if isinstance(exc.code, int) else 2
            if code == 0:
                texte = buf.getvalue()
                if texte:
                    sys.stdout.write(texte)
                return 0
            return refus_contrat(
                route, "refus moteur gouverne : %s"
                % (errbuf.getvalue().strip().splitlines()[-1]
                   if errbuf.getvalue().strip() else code),
                output, effectif)
        except Exception as exc:
            return refus_contrat(
                route, "%s: %s" % (type(exc).__name__, exc),
                output, effectif)
        finally:
            _ENTREES_PROTEGEES[:] = []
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
            if effectif["ordre_declare"] == "unordered":
                out["ordre_non_ordonne"] = (
                    "degradation explicite : ordre unordered declare, "
                    "les lectures d'ordre (lag-1, tau, confinement, "
                    "rang causal, seuils le long de l'axe) sont "
                    "descriptives sans ordre declare")
            if effectif["ordre_declare"] == "undeclared" and \
                    CONTRATS_ROUTES[route]["ordre"].startswith(
                        "temporel"):
                out["ordre_non_declare"] = (
                    "degradation explicite : ordre undeclared, les "
                    "lectures temporelles (lag-1, tau, confinement, "
                    "rang causal) sont descriptives sans declaration "
                    "--order ordered_time")
            out = injecter_gouvernance(out, route, effectif)
            emettre(out, output)
            q = out.get("qualification") or {}
            if q.get("qualifie") is False or \
                    out.get("statut") == "NON_QUALIFIE":
                return 2
            return int(rc or 0)
        if texte:
            sys.stdout.write(texte)
        return int(rc or 0)
    return wrapped


def _parse_sortie(argv):
    """--output exact seulement, aucune abréviation."""
    output, i = None, 0
    while i < len(argv):
        a = argv[i]
        if output is not None and (a == "--output"
                                   or a.startswith("--output=")):
            return None, "argument duplique refuse : --output"
        if a == "--output" and i + 1 < len(argv):
            output = argv[i + 1]
            i += 2
        elif a.startswith("--output="):
            output = a.split("=", 1)[1]
            i += 1
        else:
            return None, "argument inconnu ou abreviation refusee : %s" % a
    return output, None


def _raison_collision_chemins(inputs, outputs):
    """Raison de collision entrée/sortie/source, ou None."""
    src = [pathlib.Path(v) for v in inputs if v is not None]
    src.append(pathlib.Path(__file__))
    dst = [pathlib.Path(v) for v in outputs if v is not None]
    def alias(a, b):
        try:
            return a.resolve() == b.resolve() or (
                a.exists() and b.exists() and os.path.samefile(a, b))
        except (OSError, RuntimeError):
            return True
    for i, v in enumerate(dst):
        if v.is_symlink() or (v.exists() and not v.is_file()):
            return "Sortie symbolique ou non-fichier refusée : " + str(v)
        if any(alias(v, q) for q in src + dst[:i]):
            return ("Entrées et sorties distinctes requises "
                    "(liens physiques inclus) : " + str(v))
    return None


def proteger_chemins(parser, inputs, outputs):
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


def emettre(o, output=None):
    """Émet JSON propre, stdout ou fichier protégé."""
    if output is not None:
        proteger_chemins(
            argparse.ArgumentParser(add_help=False),
            list(_ENTREES_PROTEGEES), [output]
        )
    if isinstance(o, (bytes, bytearray)):
        if output:
            pathlib.Path(output).write_bytes(o)
        else:
            sys.stdout.buffer.write(o)
    else:
        t = (
            json.dumps(
                nettoyer_json(o), ensure_ascii=False, indent=2, allow_nan=False
            )
            + "\n"
        )
        if output:
            pathlib.Path(output).write_text(t, encoding="utf-8")
        else:
            print(t, end="")


def garde_dev_held_identiques(dev_path, held_path):
    """Refuse DEV/HELD identiques ; distinct ne prouve pas indépendance."""
    a, b = pathlib.Path(dev_path), pathlib.Path(held_path)
    meme = False
    try:
        meme = a.samefile(b)
    except OSError:
        meme = False
    ha = hashlib.sha256(a.read_bytes()).hexdigest()
    hb = hashlib.sha256(b.read_bytes()).hexdigest()
    if meme or ha == hb:
        raise ValueError(
            "DEV et HELD identiques : séparation des fichiers requise")
    return {"dev_sha256": ha, "held_sha256": hb,
            "independence": "NOT_ESTABLISHED_BY_DISTINCT_FILES"}

def gouvernance_autotest():
    """Anti-décalage contrat/parseur/défauts/nulls, toutes routes.

    Lit les add_argument de ce fichier même (AST) et les compare au
    contrat publié : un décalage futur fait échouer --selftest.
    Aucun verdict scientifique, logiciel seulement.
    """
    import ast as _ast
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    natifs = {}
    for node in _ast.parse(src).body:
        if not (isinstance(node, _ast.FunctionDef)
                and node.name.startswith("route_")):
            continue
        args = {}
        for sub in _ast.walk(node):
            if not (isinstance(sub, _ast.Call)
                    and isinstance(sub.func, _ast.Attribute)
                    and sub.func.attr == "add_argument"
                    and sub.args
                    and isinstance(sub.args[0], _ast.Constant)):
                continue
            info = {"default": None, "flag": False,
                    "required": False, "type": "str"}
            for kw in sub.keywords:
                if kw.arg == "default":
                    try:
                        info["default"] = _ast.literal_eval(kw.value)
                    except Exception:
                        info["default"] = "<non-litteral>"
                elif kw.arg == "action" and isinstance(
                        kw.value, _ast.Constant):
                    info["flag"] = kw.value.value == "store_true"
                elif kw.arg == "required" and isinstance(
                        kw.value, _ast.Constant):
                    info["required"] = bool(kw.value.value)
                elif kw.arg == "type" and isinstance(
                        kw.value, _ast.Name):
                    info["type"] = kw.value.id
            args[sub.args[0].value] = info
        natifs[node.name] = args
    route_fn = {
        "--qualification": "route_qualification",
        "--ancres": "route_ancres", "--rang": "route_rang",
        "--axe": "route_axe", "--rotation": "route_rotation",
        "--cascade": "route_cascade", "--mono": "route_mono",
        "--evaluate-gates": "route_evaluate_gates",
        "--tlog-conditions": "route_tlog_conditions",
        "--cassure": "route_cassure",
        "--aiguillage": "route_aiguillage",
        "--hybride": "route_hybride_moteur",
        "--protocole": "route_protocole",
        "--figures": "route_figures",
        "--survie": "route_survie",
        "--calibration-d": "route_calibration_d",
        "--multi-references": "route_multi_references",
        "--direction-rang": "route_direction_rang"}
    zone_args = {"--pas-valeur", "--pas-unite", "--pas-provenance",
                 "--sous-echantillonnages", "--figures"}
    ecarts = []
    for route, contrat in CONTRATS_ROUTES.items():
        fn = route_fn.get(route)
        if fn is None:
            continue
        nargs = natifs.get(fn, {})
        for nom, info in nargs.items():
            if nom not in contrat["args"] \
                    and nom not in contrat["flags"]:
                ecarts.append("%s natif hors contrat %s" % (route, nom))
            elif info["flag"] != (nom in contrat["flags"]):
                ecarts.append("%s flag %s" % (route, nom))
            elif not info["flag"]:
                typ, defaut = contrat["args"][nom]
                if typ != info["type"] or defaut != info["default"]:
                    ecarts.append("%s defaut/type %s" % (route, nom))
            if info["required"] and nom not in contrat["requis"]:
                ecarts.append("%s requis %s" % (route, nom))
        for nom in contrat["args"]:
            if nom not in nargs and nom not in zone_args \
                    and nom not in ARGS_GOUVERNANCE:
                ecarts.append("%s contrat sans natif %s" % (route, nom))
        for nom in contrat["flags"]:
            if nom not in nargs:
                ecarts.append("%s flag sans natif %s" % (route, nom))

    def valeurs_defaut(route, **surcharge):
        v = {k: d for k, (_t, d) in CONTRATS_ROUTES[route]["args"].items()}
        for k, d in ARGS_GOUVERNANCE.items():
            v.setdefault(k, d[1])
        v.update(surcharge)
        return v

    def brut(route, flags=(), **surcharge):
        _n, kinds = nuls_effectifs(
            route, valeurs_defaut(route, **surcharge), set(flags))
        return kinds, any(k in NULLS_PERMUTATION_BRUTE for k in kinds)

    kinds_cascade, brut_cascade = brut("--cascade")
    _k, brut_cascade_perm = brut(
        "--cascade", **{"--nulls": "permutation"})
    _k, brut_axe_nolien = brut("--axe", flags=("--no-lien",))
    _k, brut_cassure_nolien = brut("--cassure", flags=("--no-lien",))
    kinds_cassure, _b = brut("--cassure", flags=("--no-lien",))
    _v, _f, transmis_cascade, err_cascade = parser_contrat(
        "--cascade", ["--input", "x.csv", "--control", "c",
                      "--exchangeability", "iid",
                      "--nulls", "blocs,residus"])
    _v, _f, transmis_axe, err_axe = parser_contrat(
        "--axe", ["--input", "x.csv", "--control", "c",
                  "--exchangeability", "iid"])
    erreurs = [parser_contrat("--cascade", argv)[3] for argv in (
        ["--input", "x.csv", "--inp", "y"],
        ["--input", "x.csv", "--input", "y.csv"],
        ["--input", "x.csv", "--seed", "-1"],
        ["--input", "x.csv", "--block-len", "0"],
        ["--input", "x.csv", "--nulls", "inconnu"],
        ["--input", "x.csv", "--exchangeability", "parfois"])]
    tests = {
        "contrats_sans_decalage_parseur": not ecarts,
        "cascade_defaut_sans_permutation_brute": (
            kinds_cascade == ["iaaft", "blanc", "fbm_h05"]
            and not brut_cascade),
        "cascade_permutation_explicite_brute": brut_cascade_perm,
        "axe_cassure_no_lien_structures_sans_iid": (
            not brut_axe_nolien and not brut_cassure_nolien
            and "permutation_simple_residus" in kinds_cassure),
        "routes_permutation_brute_nommes": (
            brut("--axe")[1] and brut("--cassure")[1]
            and brut("--rotation")[1] and brut("--rang")[1]
            and brut("--ancres", **{"--n-null": 2})[1]
            and brut("--mono", **{"--n-null": 2})[1]
            and brut("--qualification", **{"--n-null": 2})[1]
            and not brut("--ancres")[1]
            and not brut("--aiguillage")[1]),
        "transmission_gouvernance": (
            err_cascade is None and err_axe is None
            and "--exchangeability" in transmis_cascade
            and "--nulls" in transmis_cascade
            and "--exchangeability" not in transmis_axe),
        "refus_parse_exact": all(erreurs),
        "aide_sans_requis": parser_contrat(
            "--cascade", ["--help"])[3] is None,
        "calibration_portes_chemin": parser_contrat(
            "--evaluate-gates",
            ["--input", "x.csv", "--protocol", "p.json",
             "--calibration", "cal.json"])[3] is None,
        "survie_permutation_nommee": (
            brut("--survie", **{"--n-perm": 99})[0]
            == ["permutation_etiquettes_groupe"]
            and not brut("--survie")[0]),
        "capabilities_contrats_complets": (
            sorted(capacites()["contrats_routes"])
            == sorted(CONTRATS_ROUTES)),
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "ecarts": ecarts,
            "scope": "gouvernance_logiciel_seulement"}
# Portes verdict/prédiction opt-in — protocole préenregistré JSON,
# calibration externe, candidat seulement, routes prudentes inchangées.
# Agnostique : aucun nom de domaine dans le moteur ; le domaine est
# nommé par le protocole de l'appelant. Théorie C1-C8 dérivée :
# votes d'ancres sans moyenne, nuls sans IID, rejet nommé.

PORTES_REGIMES = ("saturation", "transition", "surge")

def _portes_lire_json(path, etiquette):
    """JSON externe lu tel quel, SHA-256 de provenance."""
    data = pathlib.Path(path).read_bytes()
    obj = json.loads(data.decode("utf-8"))
    if not isinstance(obj, dict):
        raise ValueError("%s : objet JSON requis" % etiquette)
    return obj, hashlib.sha256(data).hexdigest()

def _portes_correction(pvals, methode):
    """p ajustées Holm ou Benjamini-Hochberg, ordre d'origine."""
    p = [float(v) for v in pvals]
    m = len(p)
    if m == 0:
        return []
    ordre = sorted(range(m), key=lambda i: p[i])
    adj = [0.0] * m
    if methode == "holm":
        courant = 0.0
        for rang, i in enumerate(ordre):
            courant = max(courant, (m - rang) * p[i])
            adj[i] = min(1.0, courant)
    elif methode == "bh":
        courant = 1.0
        for rang in range(m - 1, -1, -1):
            i = ordre[rang]
            courant = min(courant, p[i] * m / (rang + 1))
            adj[i] = min(1.0, courant)
    else:
        raise ValueError("correction portes : holm ou bh requis")
    return adj

def _portes_votes(tension, regimes_calibration):
    """Vote par ancre C1-C6, sans moyenne ; chevauchement = abstention."""
    votes, detail = {}, {}
    for cls in ("C1", "C2", "C3", "C4", "C5", "C6"):
        valeur = tension.get(cls)
        candidats = []
        if isinstance(valeur, (int, float)) and np.isfinite(valeur):
            for regime in PORTES_REGIMES:
                bornes = (regimes_calibration.get(regime) or {}).get(cls)
                if not bornes:
                    continue
                lo, hi = bornes
                if (lo is None or valeur >= float(lo)) and \
                        (hi is None or valeur <= float(hi)):
                    candidats.append(regime)
        vote = candidats[0] if len(candidats) == 1 else None
        detail[cls] = {"valeur": valeur, "candidats": candidats,
                       "vote": vote}
        if vote:
            votes[vote] = votes.get(vote, 0) + 1
    total = sum(votes.values())
    meneur = max(votes, key=votes.get) if votes else None
    accord = (votes[meneur] / total) if meneur and total else None
    return {"votes": votes, "n_votes": total, "meneur": meneur,
            "accord": accord, "detail_par_ancre": detail,
            "aucune_moyenne": True}

def _portes_protection_pic(x, threshold_pct):
    """Protection rampes lisses (réparation 1, gelée 2026-12-28).

    R = médiane variance résidus (Savitzky-Golay 15/3, moyenne
    mobile 21) au seuil ±10 % n sur flancs 20-35 % ; tenue si
    R >= 2,0 et argmax variance à <= 15 % n du seuil. Une rampe
    sigmoïde lisse rejette les nuls mais n'a pas de pic de
    fluctuation : R la bloque. Adversarial hétéroscédastique
    construit peut passer (4/4 au banc) : candidat ≠ régime.
    """
    x = np.asarray(x, dtype=float).ravel()
    n = len(x)
    if threshold_pct is None or n < 60:
        return {"tenue": False, "R": None,
                "raison": "seuil ou n insuffisant"}
    k = int(round(float(threshold_pct) * n / 100.0))
    demi, fenetre, degre = 7, 15, 3
    t = np.arange(-demi, demi + 1, dtype=float)
    A = np.vstack([t ** j for j in range(degre + 1)]).T
    coef = np.linalg.pinv(A)[0]
    xp = np.pad(x, demi, mode="reflect")
    tendance = np.convolve(xp, coef[::-1], mode="valid")
    residus = x - tendance
    v = np.convolve(np.pad(residus ** 2, 10, mode="edge"),
                    np.ones(21) / 21, mode="valid")
    central = v[[i for i in range(n) if abs(i - k) <= 0.10 * n]]
    gauche = [i for i in range(n) if k - 0.35 * n <= i <= k - 0.20 * n]
    droite = [i for i in range(n) if k + 0.20 * n <= i <= k + 0.35 * n]
    if len(gauche) < 10 or len(droite) < 10:
        return {"tenue": False, "R": None, "k": k,
                "raison": "flancs < 10 points"}
    flancs = v[gauche + droite]
    R = float(np.median(central) / max(np.median(flancs), 1e-300))
    argmax_v = int(np.argmax(v))
    return {"tenue": bool(R >= 2.0 and abs(argmax_v - k) <= 0.15 * n),
            "R": R, "k": k, "argmax_v": argmax_v,
            "seuil_R": 2.0,
            "provenance": "réparation 1 gelée 2026-12-28, "
                          "sensibilité 20/24 FP 0/40 graines neuves"}

def _portes_stabilite(ctrl, Y, seed, block_len_base, n_null_stab):
    """Stabilité bloc (longueurs x0,5/x1/x2) et échelles (pas 1/2/5)."""
    c = np.asarray(ctrl, dtype=float).ravel()
    y = np.asarray(Y, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    order = np.argsort(c, kind="stable")
    c, y = c[order], y[order]
    n = len(c)
    echelles = {}
    for facteur in (1, 2, 5):
        idx = np.arange(0, n, facteur)
        r = _cascade_scan(c[idx], y[idx]) if len(idx) >= 30 else None
        echelles[str(facteur)] = (
            r["threshold_pct"] if r else None)
    vals = [v for v in echelles.values() if v is not None]
    dispersion_echelles = (float(max(vals) - min(vals))
                           if len(vals) >= 2 else None)
    blocs = {}
    for mult in (0.5, 1.0, 2.0):
        longueur = int(max(2, round(block_len_base * mult)))
        longueur = min(longueur, max(2, n // 2))
        rng = np.random.default_rng(int(seed) + 104729)
        pcts, scores = [], []
        for _ in range(int(n_null_stab)):
            y_nul = flux_nul(y, "blocs", rng, block_len=longueur)
            r = _cascade_scan(c, y_nul)
            if r:
                pcts.append(r["threshold_pct"])
                scores.append(r["score_maxsep_cohen"])
        blocs[str(mult)] = {
            "longueur_bloc": longueur,
            "seuil_pct_mediane_nulls": (
                float(np.median(pcts)) if pcts else None),
            "score_mediane_nulls": (
                float(np.median(scores)) if scores else None),
            "n_valides": len(pcts)}
    return {"echelles_pas": echelles,
            "dispersion_echelles_pct": dispersion_echelles,
            "blocs": blocs}

def _portes_prediction(x, cfg, seed):
    """Walk-forward causal contre persistance, AR1 et tendance.

    Événement : hausse de la moyenne future (horizon h) sur la
    moyenne passée (h) au-delà de delta_sd écarts-types passés.
    Probabilité candidate : logistique d'une pente récente
    normalisée, coefficients du protocole. Aucun futur dans les
    traits, les bases ni les seuils. Métriques : taux de faux
    positifs, rappel, Brier, avance (lead) médiane, IC bootstrap
    par blocs de la différence de Brier contre chaque baseline.
    """
    x = np.asarray(x, dtype=float).ravel()
    n = len(x)
    h = int(cfg.get("horizon", 5))
    delta_sd = float(cfg.get("delta_sd", 0.5))
    fenetre = int(cfg.get("fenetre", 20))
    seuil_alarme = float(cfg.get("seuil_alarme", 0.5))
    coef_pente = float(cfg.get("coef_pente", 2.0))
    coef_var = float(cfg.get("coef_variance", 0.5))
    debut = max(int(cfg.get("min_train", 60)), fenetre + h)
    pas = max(1, int(cfg.get("pas_origines", h)))
    origines = list(range(debut, n - h, pas))
    if len(origines) < 10:
        return {"statut": "NON_DEMONTREE",
                "raison": "origines walk-forward insuffisantes",
                "n_origines": len(origines)}

    def sigmoide(v):
        return float(1.0 / (1.0 + math.exp(-max(-30.0, min(30.0, v)))))

    y_true, probs = [], {"candidat": [], "persistance": [],
                         "ar1": [], "tendance": []}
    evenements_passes = []
    for t in origines:
        passe = x[:t + 1]
        sd = float(np.std(passe)) or 1.0
        evenement = float(
            np.mean(x[t + 1:t + h + 1]) - np.mean(x[t - h + 1:t + 1])
            > delta_sd * sd)
        recent = x[max(0, t - fenetre + 1):t + 1]
        pente = float(np.polyfit(np.arange(len(recent)), recent, 1)[0])
        pente_norm = pente * fenetre / sd
        var_ratio = float(np.var(recent) / (np.var(passe) or 1.0))
        probs["candidat"].append(sigmoide(
            coef_pente * pente_norm
            + coef_var * math.log(max(var_ratio, 1e-9))))
        taux_passe = (float(np.mean(evenements_passes))
                      if evenements_passes else 0.5)
        probs["persistance"].append(
            min(0.99, max(0.01, taux_passe)))
        xc = passe - np.mean(passe)
        phi = float(np.corrcoef(xc[:-1], xc[1:])[0, 1]) \
            if np.std(xc) > 0 else 0.0
        phi = max(-0.99, min(0.99, phi))
        prev_ar1 = float(np.mean(passe) + phi ** h * xc[-1])
        probs["ar1"].append(sigmoide(
            (prev_ar1 - np.mean(x[t - h + 1:t + 1]))
            / max(delta_sd * sd, 1e-12)))
        prev_tendance = float(x[t] + pente * h)
        probs["tendance"].append(sigmoide(
            (prev_tendance - np.mean(x[t - h + 1:t + 1]))
            / max(delta_sd * sd, 1e-12)))
        y_true.append(evenement)
        evenements_passes.append(evenement)
    y_arr = np.asarray(y_true, dtype=float)
    n_evenements = int(np.sum(y_arr))
    metriques = {}
    for nom, p in probs.items():
        p_arr = np.asarray(p, dtype=float)
        alarme = p_arr >= seuil_alarme
        tp = int(np.sum(alarme & (y_arr == 1)))
        fp = int(np.sum(alarme & (y_arr == 0)))
        fn = int(np.sum(~alarme & (y_arr == 1)))
        tn = int(np.sum(~alarme & (y_arr == 0)))
        metriques[nom] = {
            "brier": float(np.mean((p_arr - y_arr) ** 2)),
            "rappel": float(tp / (tp + fn)) if tp + fn else None,
            "taux_faux_positifs": float(fp / (fp + tn))
            if fp + tn else None,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn}
    # Avance : première alarme candidate avant chaque événement,
    # dans la fenêtre des origines précédentes (<= 3 horizons).
    avances = []
    alarmes = np.asarray(probs["candidat"]) >= seuil_alarme
    for i, ev in enumerate(y_true):
        if not ev:
            continue
        debut_fenetre = max(0, i - 3)
        candidates = [j for j in range(debut_fenetre, i + 1)
                      if alarmes[j]]
        if candidates:
            avances.append(int(origines[i] - origines[candidates[0]]))
    # IC bootstrap par blocs, différence de Brier candidat-baseline.
    rng = np.random.default_rng(int(seed) + 1299709)
    longueur_bloc = max(2, int(cfg.get("longueur_bloc_ic", 5)))
    n_boot = int(cfg.get("n_boot_ic", 200))
    ic = {}
    p_cand = np.asarray(probs["candidat"])
    for nom in ("persistance", "ar1", "tendance"):
        diff = (p_cand - y_arr) ** 2 \
            - (np.asarray(probs[nom]) - y_arr) ** 2
        tirages = []
        for _ in range(n_boot):
            idx = []
            while len(idx) < len(diff):
                depart = int(rng.integers(0, len(diff)))
                idx.extend((depart + np.arange(longueur_bloc))
                           % len(diff))
            tirages.append(float(np.mean(diff[np.asarray(
                idx[:len(diff)])])))
        ic[nom] = {"difference_brier": float(np.mean(diff)),
                   "ic95": [float(np.percentile(tirages, 2.5)),
                            float(np.percentile(tirages, 97.5))]}
    return {"n_origines": len(origines),
            "n_evenements": n_evenements,
            "horizon": h, "delta_sd": delta_sd,
            "metriques": metriques,
            "avance_mediane_pas": (float(np.median(avances))
                                   if avances else None),
            "n_evenements_detectes_avec_avance": len(avances),
            "ic_difference_brier": ic,
            "causal": "traits, bases et taux passés seulement, "
                      "aucun futur dans la décision à l'origine"}


def _portes_tlog(x_flux, cfg_tlog, calibration, garde_declaration,
                 domaine, seed):
    """T_log = (d - d_ref) * ln(n), d par classe, jamais moyenné.

    d_ref vient de la calibration externe (par classe) ou du
    protocole ; 4 n'est jamais figé : d_ref = 4 seulement sous
    hypothèse nommée explicitement dans le protocole. Pente de d
    contre ln(n) sur tailles croissantes (préfixes), IC jackknife
    des tailles. Signe : négatif saturation, proche de zéro
    transition, positif divergence. Garde artefact m obligatoire.
    Défaut : TLOG_NON_DEMONTRE.
    """
    base = {"statut": "TLOG_NON_DEMONTRE", "domaine_nomme": domaine,
            "formule": "T_log = (d - d_ref) * ln(n), par classe, "
                       "jamais moyenné",
            "aucune_moyenne_entre_classes": True,
            "verdict_regime": None}
    if not cfg_tlog or cfg_tlog.get("active") is not True:
        base["raison"] = "T_log non activé dans le protocole"
        return base
    d_ref_cal = ((calibration or {}).get("tlog") or {}).get("d_ref")
    d_ref_cfg = cfg_tlog.get("d_ref", d_ref_cal)
    if d_ref_cfg is None:
        base["raison"] = ("d_ref absent : calibration externe ou "
                          "protocole requis, jamais 4 figé")
        return base
    classes = ("C2", "C3", "C5", "C6")
    if isinstance(d_ref_cfg, dict):
        d_ref = {c: d_ref_cfg.get(c) for c in classes}
    else:
        d_ref = {c: float(d_ref_cfg) for c in classes}
    hypothese = cfg_tlog.get("hypothese_d_ref_nommee")
    if any(v is not None and float(v) == 4.0
           for v in d_ref.values()) and not hypothese:
        base["raison"] = ("d_ref = 4 refusé sans hypothèse nommée "
                          "testée dans le protocole")
        base["d_ref"] = d_ref
        return base
    if garde_declaration == "ARTEFACT_M_SUSPECT":
        base["raison"] = ("garde artefact m : d suit m, T_log "
                          "non démontré")
        base["d_ref"] = d_ref
        return base
    x = np.asarray(x_flux, dtype=float).ravel()
    fractions = cfg_tlog.get("fractions_tailles",
                             [0.3, 0.5, 0.7, 0.85, 1.0])
    tailles = sorted({max(30, int(round(float(f) * len(x))))
                      for f in fractions if 0 < float(f) <= 1})
    if len(x) not in tailles:
        tailles.append(len(x))
    epsilon = float(cfg_tlog.get(
        "epsilon", ((calibration or {}).get("tlog") or {}).get(
            "epsilon", 0.5)))
    par_classe = {}
    for cls in classes:
        points = []
        for taille in tailles:
            tension = ancres_c1_c8(
                x[:taille], n_null=0, seed=seed
            )["vecteur_tension_c1_c8"]
            d = tension.get(cls)
            if isinstance(d, (int, float)) and np.isfinite(d):
                points.append((taille, float(d)))
        if len(points) < 3 or d_ref.get(cls) is None:
            par_classe[cls] = {"statut": "NON_EVALUABLE",
                               "points": points,
                               "d_ref": d_ref.get(cls)}
            continue
        ln_n = np.log([p[0] for p in points])
        d_vals = np.asarray([p[1] for p in points])
        pente, ordonnee = np.polyfit(ln_n, d_vals, 1)
        # IC jackknife sur les tailles (pente et T_log plein).
        pentes_jk = []
        for i in range(len(points)):
            masque = [j for j in range(len(points)) if j != i]
            if len(masque) >= 2 and np.ptp(ln_n[masque]) > 0:
                pentes_jk.append(float(np.polyfit(
                    ln_n[masque], d_vals[masque], 1)[0]))
        if len(pentes_jk) >= 3:
            se = float(np.sqrt((len(pentes_jk) - 1)
                               * np.sum((np.asarray(pentes_jk)
                                         - np.mean(pentes_jk)) ** 2)))
            ic_pente = [float(pente - 1.96 * se),
                        float(pente + 1.96 * se)]
        else:
            ic_pente = None
        d_plein = points[-1][1] if points[-1][0] == len(x) \
            else float(d_vals[-1])
        t_log = float((d_plein - float(d_ref[cls]))
                      * math.log(len(x)))
        signe = ("saturation" if t_log < -epsilon else
                 "divergence" if t_log > epsilon else "transition")
        par_classe[cls] = {
            "d_plein": d_plein, "d_ref": float(d_ref[cls]),
            "n": int(len(x)), "ln_n": float(math.log(len(x))),
            "T_log": t_log, "signe": signe, "epsilon": epsilon,
            "pente_d_vs_ln_n": float(pente),
            "ic95_pente_jackknife_tailles": ic_pente,
            "points_tailles": [{"n": int(t), "d": float(d)}
                               for t, d in points]}
    signes = [v["signe"] for v in par_classe.values()
              if v.get("signe")]
    accord_min = float(cfg_tlog.get("accord_signes_min", 0.6))
    meneur = max(set(signes), key=signes.count) if signes else None
    accord = (signes.count(meneur) / len(signes)) if signes else None
    evalue = bool(len(signes) >= 3 and accord is not None
                  and accord >= accord_min)
    base.update({
        "statut": ("TLOG_EVALUE_DOMAINE_NOMME" if evalue
                   else "TLOG_NON_DEMONTRE"),
        "d_ref": d_ref,
        "d_ref_provenance": (
            "calibration externe" if d_ref_cal is not None
            and "d_ref" not in cfg_tlog else "protocole"),
        "hypothese_d_ref_nommee": hypothese,
        "par_classe": par_classe,
        "signes": signes, "signe_meneur": meneur,
        "accord_signes": accord,
        "aucune_moyenne_entre_classes": True,
        "garde_artefact_m": garde_declaration,
        "raison": ("signes concordants par classe, d_ref externe, "
                   "garde m passée, domaine nommé : %s" % domaine
                   if evalue else
                   "accord des signes insuffisant ou classes "
                   "non évaluables")})
    return base

def evaluate_gates(header, mat, control=None, column=None,
                   protocol=None, calibration=None,
                   protocol_sha256=None, calibration_sha256=None):
    """Portes opt-in : candidat ou abstention, prédiction évaluée.

    protocol : dict préenregistré (domaine nommé par l'appelant,
    critères de rejet, nuls sans IID, correction Holm/BH).
    calibration : dict externe optionnel (plages d'ancres par
    régime, provenance et domaine de validité requis).
    """
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if not isinstance(protocol, dict):
        raise ValueError("portes : protocole JSON requis")
    if protocol.get("preenregistre") is not True:
        raise ValueError(
            "portes : protocole préenregistré requis "
            "(\"preenregistre\": true), aucun critère après coup")
    domaine = protocol.get("domaine_nomme")
    if not domaine or not str(domaine).strip():
        raise ValueError(
            "portes : domaine_nomme requis dans le protocole "
            "(nommé par l'appelant, jamais par le moteur)")
    cfg_v = protocol.get("verdict") or {}
    cfg_p = protocol.get("prediction") or {}
    seed = int(protocol.get("seed", 0))
    n_null = int(protocol.get("n_null", 39))
    alpha = float(protocol.get("alpha", 0.05))
    correction = str(protocol.get("correction", "holm")).lower()
    kinds = parse_nulls_cascade(
        protocol.get("nulls", "iaaft,blocs,residus"))
    if "permutation" in kinds:
        raise ValueError(
            "portes : nuls sans IID seulement, permutation brute "
            "interdite dans cette route opt-in")
    regimes_cal = None
    calibration_provenance = None
    if calibration is not None:
        if not calibration.get("provenance") \
                or not calibration.get("domaine_validite"):
            raise ValueError(
                "calibration externe : provenance et "
                "domaine_validite requis")
        regimes_cal = calibration.get("regimes")
        calibration_provenance = {
            "calibration_id": calibration.get("calibration_id"),
            "provenance": calibration.get("provenance"),
            "domaine_validite": calibration.get("domaine_validite"),
            "sha256": calibration_sha256}
    if not regimes_cal:
        regimes_cal = cfg_v.get("regimes_calibration")
        calibration_provenance = {
            "source": "plages dans le protocole préenregistré",
            "sha256": protocol_sha256}
    if not regimes_cal:
        raise ValueError(
            "portes : calibration des régimes requise (externe "
            "ou plages du protocole)")
    if control is not None:
        agg = familles_agreger(header, mat, control)
        ctrl, Y = agg["control_values"], agg["Y"]
        familles = agg["family_names"]
        col_flux = column or next(
            h for h in header if h != control)
    else:
        col_flux = column or header[0]
        ctrl = np.arange(len(mat), dtype=float)
        Y = mat[:, [header.index(col_flux)]]
        familles = [col_flux]
    x_flux = mat[:, header.index(col_flux)]
    qualif = qualification(header, mat, column=col_flux)
    out = {"version": VERSION, "mode": "evaluate_gates_opt_in",
           "domaine_nomme": domaine,
           "protocole": {"protocol_id": protocol.get("protocol_id"),
                         "sha256": protocol_sha256,
                         "preenregistre": True},
           "calibration": calibration_provenance,
           "qualification": qualif,
           "controle": control, "colonne_flux": col_flux,
           "familles": familles,
           "verdict_regime": None,
           "verdict_regime_candidat": "abstention",
           "prediction": "NON_DEMONTREE",
           "note": "opt-in seulement ; les routes prudentes "
                   "gardent verdict_regime None et prédiction "
                   "NON_DEMONTREE par défaut"}
    if not qualif.get("qualifie"):
        out["raisons_rejet"] = ["non qualifié avant mesure"]
        return out
    raisons = []
    # Nuls cascade sans IID + correction multiple.
    cn = cascade_nulls(ctrl, Y, family_names=familles,
                       n_null=n_null, seed=seed, nulls=kinds)
    out["cascade_nulls"] = cn
    pvals, noms_p = [], []
    if cn.get("statut") != "LECTURE":
        raisons.append("seuil central non évaluable anti-bord "
                       "(%s)" % cn.get("statut"))
    else:
        for kind in kinds:
            p = cn["par_nul"][kind]["score_maxsep_cohen"][
                "p_empirique_sup"]
            if p is not None:
                pvals.append(p)
                noms_p.append(kind)
    p_adj = _portes_correction(pvals, correction)
    out["correction_multiple"] = {
        "methode": correction, "alpha": alpha,
        "p_brutes": dict(zip(noms_p, pvals)),
        "p_ajustees": dict(zip(noms_p, p_adj))}
    if p_adj and max(p_adj) > alpha:
        raisons.append(
            "score maxsep non rejeté contre tous les nuls après "
            "correction %s (p ajustée max %.4g > alpha %.4g)"
            % (correction, max(p_adj), alpha))
    if not p_adj:
        raisons.append("aucune p de nul calculable")
    # Ancres C1-C8 du flux, votes sans moyenne.
    ancres = ancres_c1_c8(x_flux, n_null=0, seed=seed)
    tension = ancres["vecteur_tension_c1_c8"]
    votes = _portes_votes(tension, regimes_cal)
    out["ancres_tension"] = tension
    out["votes_ancres"] = votes
    accord_min = float(cfg_v.get("accord_min", 0.6))
    votes_min = int(cfg_v.get("votes_min", 3))
    if votes["n_votes"] < votes_min:
        raisons.append("votes d'ancres insuffisants (%d < %d)"
                       % (votes["n_votes"], votes_min))
    if votes["accord"] is None or votes["accord"] < accord_min:
        raisons.append("accord multi-ancres insuffisant (%s < %.3g)"
                       % (votes["accord"], accord_min))
    # Garde m découplée (réparation 1 tenue 2026-12-28) : elle
    # bloque dimension/seuil-4/T_log seulement, jamais le candidat
    # transition, qui exige cascade+nuls+protection pic+stabilité.
    garde = alerte_seuil4_gardee(
        x=x_flux, n_null=int(cfg_v.get("n_null_garde_m", 5)),
        seed=seed, nulls=("blanc", "iaaft"))
    out["garde_m"] = {"statut": garde["statut"],
                      "declaration_statut":
                          garde["garde_m"]["statut"],
                      "decouplage": "bloque dimension/seuil-4/T_log "
                                    "seulement, pas le candidat"}
    seuil_pct = ((cn.get("seuil_central_reel") or {})
                 .get("threshold_pct"))
    protection = _portes_protection_pic(x_flux, seuil_pct)
    out["protection_pic"] = protection
    if votes["meneur"] == "transition" and cfg_v.get(
            "protection_pic_requise", True) and not protection["tenue"]:
        raisons.append(
            "protection pic de fluctuation non tenue (R=%s, "
            "rampe lisse non exclue)" % protection.get("R"))
    # Stabilité blocs et échelles.
    longueur_base = longueur_bloc_defaut(len(ctrl))
    stabilite = _portes_stabilite(
        ctrl, Y, seed, longueur_base,
        int(cfg_v.get("n_null_stabilite", 9)))
    out["stabilite"] = stabilite
    dispersion_max = float(cfg_v.get("dispersion_echelles_max_pct", 20.0))
    if stabilite["dispersion_echelles_pct"] is None \
            or stabilite["dispersion_echelles_pct"] > dispersion_max:
        raisons.append(
            "stabilité échelles rejetée : dispersion du seuil "
            "%s pts > %.3g" % (stabilite["dispersion_echelles_pct"],
                               dispersion_max))
    out["raisons_rejet"] = raisons
    if not raisons and votes["meneur"] in PORTES_REGIMES:
        out["verdict_regime_candidat"] = votes["meneur"]
    out["tlog"] = _portes_tlog(
        x_flux, protocol.get("tlog") or {}, calibration,
        garde["garde_m"]["statut"], domaine, seed)
    # Prédiction : défaut NON_DEMONTREE, jamais implicite.
    if cfg_p.get("active") is True:
        pred = _portes_prediction(x_flux, cfg_p, seed)
        out["prediction_detail"] = pred
        if pred.get("statut") == "NON_DEMONTREE" \
                or pred.get("n_evenements", 0) < int(
                    cfg_p.get("evenements_min", 5)):
            out["prediction"] = "NON_DEMONTREE"
            out["prediction_raison"] = (
                pred.get("raison")
                or "événements hors échantillon insuffisants")
        else:
            m = pred["metriques"]
            superieure = (
                all(m["candidat"]["brier"] < m[b]["brier"]
                    for b in ("persistance", "ar1", "tendance"))
                and all(pred["ic_difference_brier"][b]["ic95"][1] < 0
                        for b in ("persistance", "ar1", "tendance"))
                and (m["candidat"]["rappel"] or 0) >= float(
                    cfg_p.get("rappel_min", 0.5))
                and (m["candidat"]["taux_faux_positifs"] or 1) <= float(
                    cfg_p.get("taux_faux_positifs_max", 0.2)))
            out["prediction"] = (
                "EVALUEE_SUPERIEURE_HORS_ECHANTILLON" if superieure
                else "ECHEC_BASELINE")
            out["prediction_raison"] = (
                "Brier candidat inférieur à persistance/AR1/tendance "
                "avec IC95 de différence sous 0, rappel et faux "
                "positifs dans les bornes du protocole, domaine "
                "nommé : %s" % domaine if superieure else
                "au moins une baseline non battue au critère gelé "
                "(Brier, IC, rappel ou faux positifs)")
    else:
        out["prediction_raison"] = (
            "prédiction non activée dans le protocole : "
            "NON_DEMONTREE par défaut")
    return out

def route_evaluate_gates(argv=None):
    """Route canonique opt-in --evaluate-gates, contrat gouvernance."""
    ap = argparse.ArgumentParser(
        description="Portes verdict/prédiction opt-in, protocole "
                    "préenregistré JSON, calibration externe, "
                    "candidat ou abstention")
    ap.add_argument("--input", required=True)
    ap.add_argument("--control")
    ap.add_argument("--column")
    ap.add_argument("--protocol", required=True)
    ap.add_argument("--calibration")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = charger_tableau(q.input)
    try:
        protocol, protocol_sha = _portes_lire_json(
            q.protocol, "protocole")
        calibration, calibration_sha = (None, None)
        if q.calibration:
            calibration, calibration_sha = _portes_lire_json(
                q.calibration, "calibration")
        out = evaluate_gates(
            header, mat, control=q.control, column=q.column,
            protocol=protocol, calibration=calibration,
            protocol_sha256=protocol_sha,
            calibration_sha256=calibration_sha)
    except (ValueError, OSError) as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["provenance"] = (
        "fichier fourni par l'appelant ; protocole et calibration "
        "externes hachés, domaine nommé par le protocole, aucune "
        "donnée embarquée")
    emettre(out, q.output)
    return 0 if out["qualification"].get("qualifie") else 2

def portes_autotest():
    """Autotest logiciel portes, aucun verdict scientifique."""
    rng = np.random.default_rng(20261228)
    n = 240
    ctrl = np.linspace(0.0, 10.0, n)
    flux = np.where(ctrl < 5.0, rng.normal(0, 0.3, n),
                    rng.normal(2.0, 0.3, n))
    header, mat = ["ctrl", "flux"], np.column_stack([ctrl, flux])
    protocol = {
        "protocol_id": "autotest", "preenregistre": True,
        "domaine_nomme": "serie_synthetique_autotest",
        "seed": 3, "n_null": 9, "alpha": 0.2, "correction": "holm",
        "nulls": "iaaft,blocs,residus",
        "verdict": {"accord_min": 0.5, "votes_min": 2,
                    "dispersion_echelles_max_pct": 30.0,
                    "n_null_garde_m": 2, "n_null_stabilite": 3},
        "tlog": {"active": True,
                 "fractions_tailles": [0.4, 0.6, 0.8, 1.0]},
        "prediction": {"active": True, "horizon": 5,
                       "delta_sd": 0.5, "min_train": 60,
                       "evenements_min": 3, "n_boot_ic": 50}}
    calibration = {
        "calibration_id": "autotest",
        "provenance": "plages synthétiques autotest",
        "domaine_validite": "autotest logiciel seulement",
        "tlog": {"d_ref": {"C2": 1.5, "C3": 2.5, "C5": 2.5,
                           "C6": 1.0}, "epsilon": 0.5},
        "regimes": {
            "saturation": {"C2": [1.0, 1.4], "C4": [None, 1.0]},
            "transition": {"C2": [1.4, 1.8], "C3": [2.0, 4.5],
                           "C4": [1.0, None], "C5": [1.5, 4.5]},
            "surge": {"C1": [None, -0.5], "C3": [4.5, None]}}}
    out = evaluate_gates(header, mat, control="ctrl",
                         protocol=protocol, calibration=calibration)
    sans_protocole = False
    try:
        evaluate_gates(header, mat, control="ctrl",
                       protocol={"preenregistre": False})
    except ValueError:
        sans_protocole = True
    holm = _portes_correction([0.01, 0.04, 0.03], "holm")
    bh = _portes_correction([0.01, 0.04, 0.03], "bh")
    tests = {
        "candidat_ou_abstention": out["verdict_regime_candidat"]
        in PORTES_REGIMES + ("abstention",),
        "verdict_prudent_none": out["verdict_regime"] is None,
        "prediction_statut_nom": out["prediction"] in (
            "NON_DEMONTREE", "ECHEC_BASELINE",
            "EVALUEE_SUPERIEURE_HORS_ECHANTILLON"),
        "votes_sans_moyenne": out["votes_ancres"]["aucune_moyenne"]
        is True,
        "corrections_holm_bh": (
            abs(holm[0] - 0.03) < 1e-12 and abs(bh[0] - 0.03) < 1e-12
            and holm[1] >= bh[1]),
        "protocole_non_pre_enregistre_refuse": sans_protocole,
        "domaine_nomme_protocole": out["domaine_nomme"]
        == "serie_synthetique_autotest",
        "tlog_par_classe_sans_moyenne": (
            out["tlog"]["statut"] in ("TLOG_NON_DEMONTRE",
                                      "TLOG_EVALUE_DOMAINE_NOMME")
            and out["tlog"].get("aucune_moyenne_entre_classes")
            is True),
        "garde_m_decouplee_candidat": (
            "decouplage" in out["garde_m"]
            and not any("stabilité m rejetée" in r
                        for r in out["raisons_rejet"])),
        "protection_pic_rapportee": (
            "protection_pic" in out
            and "tenue" in out["protection_pic"]),
        "tlog_d_ref_4_sans_hypothese_refuse": _portes_tlog(
            flux, {"active": True, "d_ref": 4.0}, None,
            "D_NE_SUIT_PAS_M", "autotest", 3)["statut"]
        == "TLOG_NON_DEMONTRE",
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "portes_logiciel_seulement"}
# Figures opt-in --figures (défaut OFF) : micro/méso par route
# mesurée, macro multi-JSON par la route --figures. Spécification
# testée checkpoints/figures_auto/figures/RAPPORT_FIGURES_TEST.md,
# 7 règles dures : (1) JSON source, figure dérivée régénérable,
# sidecar avec SHA du JSON ; (2) zone ombrée, point en pointillés
# si abstention_rapport_point, jamais point seul ; (3) candidat
# seulement si verdict_regime issu des portes, sinon ABSTENTION /
# LECTURE explicites ; (4) score affiché sur chaque barre méso ;
# (5) ancres source nommée (colonne exacte), C7/C8 absents
# affichés absents ; (6) titre route/n/graine/version, « pas un
# verdict de régime » sauf portes ; (7) matplotlib absent = échec
# nommé, JSON quand même produit. Aucune valeur recalculée :
# seuils, zones, scores, ancres et étiquettes viennent du JSON
# mesuré seulement ; les courbes micro sont les lignes du CSV
# d'entrée déjà lu par la route (SHA au sidecar), sans annotation
# nouvelle. Anti-bord : une valeur masquée (seuil null /
# seuil_masque) n'est jamais tracée ni chiffrée, seulement nommée
# masquée. verdict_regime et prediction inchangés, jamais créés.
FIGURES_ROUTES = ("--rotation", "--cascade", "--ancres",
                  "--axe", "--mono")
FIGURES_SCHEMA = "tlog-figures-v2"
_FIGURES_COULEURS = {
    "ABSTENTION_POINT": "#7f7f7f", "LISSE_LECTURE": "#1f77b4",
    "LECTURE": "#2ca02c", "CANDIDAT_PORTES": "#006400",
    "LECTURE_SANS_SEUIL": "#9467bd",
    "LECTURE_ANCRES_SANS_SEUIL": "#9467bd",
}


class FiguresRefus(Exception):
    """Échec figures nommé, jamais de traceback pour l'appelant."""


def _figures_pyplot(importer=None):
    """(pyplot, version matplotlib) ou FiguresRefus nommé."""
    try:
        if importer is not None:
            return importer()
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        return plt, matplotlib.__version__
    except Exception as exc:
        raise FiguresRefus(
            "matplotlib absent ou illisible (%s: %s) : figures "
            "non produites, JSON mesuré inchangé"
            % (type(exc).__name__, exc))


def _figures_nombre(v):
    return float(v) if isinstance(v, (int, float)) \
        and not isinstance(v, bool) and math.isfinite(float(v)) \
        else None


def _figures_etiquette(out, abstention, point):
    """Étiquette de lecture ; candidat seulement via les portes."""
    if out.get("verdict_regime"):
        return "CANDIDAT_PORTES"
    aiguillage = out.get("aiguillage") or {}
    if abstention or aiguillage.get("abstention"):
        return "ABSTENTION_POINT"
    if "lisse" in str(aiguillage.get("route") or ""):
        return "LISSE_LECTURE"
    if point is None:
        return "LECTURE_SANS_SEUIL"
    return "LECTURE"


def _figures_barres_cascade(zones):
    """Barres/marqueurs depuis les zones cascade du JSON.

    Seuil masqué anti-bord (null) : entrée masquée sans valeur
    ni score, jamais tracée à une position.
    """
    barres = []
    for z in zones or []:
        if not isinstance(z, dict):
            continue
        seuil = z.get("seuil") if isinstance(z.get("seuil"), dict) \
            else None
        valeur = _figures_nombre(
            seuil.get("threshold_control")) if seuil else None
        anti = z.get("anti_bord") or {}
        barres.append({
            "nom": str(z.get("zone") or "zone"),
            "seuil_controle": valeur,
            "score": _figures_nombre(
                seuil.get("score_maxsep_cohen")) if seuil else None,
            "score_nom": "score_maxsep_cohen",
            "role": ("DESCRIPTIF_BORD"
                     if anti.get("etiquette") == "DESCRIPTIF_BORD"
                     else "cascade"),
            "masque": valeur is None,
            "masquage": z.get("seuil_masque") or (
                "BORD_NON_EVALUABLE" if valeur is None else None),
        })
    return barres


def _figures_ancres(section, source):
    if not isinstance(section, dict):
        return None
    vecteur = section.get("vecteur_tension_c1_c8")
    if not isinstance(vecteur, dict):
        return None
    return {"source": source,
            "vecteur": {"C%d" % i: _figures_nombre(vecteur.get("C%d" % i))
                        for i in range(1, 9)}}


def figures_extraire(route, out):
    """Valeurs affichables, du JSON mesuré seulement.

    Aucun recalcul : copie des champs présents, null = absent ou
    masqué, jamais complété.
    """
    contrat = (out.get("contrat_route_effectif") or {})
    args_eff = contrat.get("arguments_effectifs") or {}
    zone = out.get("zone_instabilite") \
        if isinstance(out.get("zone_instabilite"), dict) else {}
    globale = zone.get("globale") \
        if isinstance(zone.get("globale"), dict) else {}
    zone_ctrl = globale.get("zone_rapportee_controle")
    if not (isinstance(zone_ctrl, list) and len(zone_ctrl) == 2
            and all(_figures_nombre(v) is not None
                    for v in zone_ctrl)):
        zone_ctrl = None
    abstention = bool(zone.get("abstention_rapport_point"))
    point = None if zone.get("reference_masquee") else \
        _figures_nombre(zone.get("reference_complete"))
    controle = (zone.get("controle") or out.get("controle")
                or out.get("control")
                or out.get("axe_cible_controle")
                or args_eff.get("--control"))
    barres, ancres = [], None
    if route == "--rotation":
        qm = (out.get("qui_mene_qui_suit") or {}).get(
            "loupe_mono_cascades") or []
        for d in qm:
            if isinstance(d, dict):
                barres.append({
                    "nom": str(d.get("nom")), "seuil_controle":
                    _figures_nombre(d.get("seuil_controle")),
                    "score": _figures_nombre(d.get("score")),
                    "score_nom": "score",
                    "role": str(d.get("role") or ""),
                    "masque": _figures_nombre(
                        d.get("seuil_controle")) is None,
                    "masquage": None})
        if point is None:
            point = _figures_nombre(
                (out.get("aiguillage") or {}).get("estimation"))
    elif route == "--cascade":
        barres = _figures_barres_cascade(
            (out.get("cascade_5_seuils") or {}).get("zones"))
        colonne = out.get("colonne")
        source = ("section cascade, colonne %r" % (colonne,)
                  + (" (colonne contrôle, pas un flux)"
                     if colonne is not None
                     and colonne == out.get("controle") else ""))
        ancres = _figures_ancres(out.get("ancres_c1_c8"), source)
    elif route == "--mono":
        principal = out.get("resultat_principal") or {}
        comparaison = (out.get("comparaison_toutes_colonnes")
                       or {}).get("resultats_par_colonne") or {}
        if comparaison:
            for nom, res in comparaison.items():
                central = ((res or {}).get("lecture_reduite")
                           or {}).get("seuil_central") or {}
                valeur = _figures_nombre(central.get("seuil_controle"))
                barres.append({
                    "nom": str(nom), "seuil_controle": valeur,
                    "score": _figures_nombre(
                        central.get("score_maxsep_cohen")),
                    "score_nom": "score_maxsep_cohen",
                    "role": "mono central",
                    "masque": valeur is None,
                    "masquage": ("BORD_NON_EVALUABLE"
                                 if valeur is None else None)})
        else:
            barres = _figures_barres_cascade(
                (principal.get("cascade_individuelle_5_seuils")
                 or {}).get("zones"))
        ancres = _figures_ancres(
            principal.get("ancres_c1_c8"),
            "colonne %r" % (out.get("colonne_principale"),))
    elif route == "--ancres":
        ancres = _figures_ancres(
            out, "colonne %r" % (out.get("column"),))
    elif route == "--axe":
        for nom, score_nom in (("LIEN", "maxsep"),
                               ("CASSURE", "delta_bic")):
            section = out.get(nom) or {}
            valeur = _figures_nombre(section.get("threshold_control"))
            barres.append({
                "nom": nom, "seuil_controle": valeur,
                "score": _figures_nombre(section.get(score_nom)),
                "score_nom": score_nom,
                "role": str(section.get("decision") or ""),
                "masque": valeur is None, "masquage": None})
        if point is None:
            point = _figures_nombre(
                (out.get("LIEN") or {}).get("threshold_control"))
    etiquette = _figures_etiquette(out, abstention, point)
    if route == "--ancres" and etiquette == "LECTURE_SANS_SEUIL":
        etiquette = "LECTURE_ANCRES_SANS_SEUIL"
    return {
        "route": route,
        "n": out.get("n") or zone.get("n"),
        "graine": args_eff.get("--seed"),
        "controle": controle,
        "controle_min": _figures_nombre(zone.get("controle_min")),
        "controle_max": _figures_nombre(zone.get("controle_max")),
        "zone_controle": zone_ctrl,
        "zone_pct": globale.get("zone_rapportee_pct")
        if isinstance(globale.get("zone_rapportee_pct"), list)
        else None,
        "seuil_point_controle": point,
        "point_rapportable": bool(
            point is not None and not abstention
            and zone.get("point_rapportable_seul", True)),
        "abstention_rapport_point": abstention,
        "etiquette": etiquette,
        "verdict_regime": out.get("verdict_regime"),
        "prediction": out.get("prediction"),
        "statut_calibration_hors_echantillon": (
            out.get("statut_calibration_hors_echantillon")
            if out.get("statut_calibration_hors_echantillon")
            in STATUTS_CALIBRATION_HORS_ECHANTILLON else None),
        "barres_meso": barres,
        "ancres": ancres,
        "schema_id": out.get("schema_id"),
        "version_json": out.get("version"),
    }


def _figures_titre(niveau, ext):
    verdict = ("verdict issu des portes : %s"
               % (ext["verdict_regime"],)
               if ext["verdict_regime"]
               else "pas un verdict de régime")
    return ("%s %s — %s\nn=%s graine=%s version=%s ; %s ; "
            "prediction=%s"
            % (niveau, ext["route"], ext["etiquette"],
               ext["n"] if ext["n"] is not None else "absent",
               ext["graine"] if ext["graine"] is not None
               else "absente",
               ext["version_json"] or VERSION, verdict,
               ext["prediction"] if ext["prediction"] is not None
               else "absente du JSON"))


def _figures_rendre_micro(plt, ext, header, mat, chemin):
    fig, ax = plt.subplots(figsize=(10, 4.2), dpi=150)
    controle = ext["controle"]
    if controle in header:
        x = mat[:, header.index(controle)]
        flux = [h for h in header if h != controle]
        xlabel = "contrôle %s" % controle
    else:
        x = np.arange(len(mat), dtype=float)
        flux = list(header)
        xlabel = "index de ligne (aucun contrôle nommé)"
    traces = flux[:12]
    for nom in traces:
        ax.plot(x, mat[:, header.index(nom)], lw=0.9, label=nom)
    if len(flux) > len(traces):
        ax.text(0.01, 0.01,
                "+%d flux non tracés (voir CSV/JSON)"
                % (len(flux) - len(traces)),
                transform=ax.transAxes, fontsize=8)
    if ext["zone_controle"]:
        ax.axvspan(ext["zone_controle"][0], ext["zone_controle"][1],
                   color="#00ffff", alpha=0.25,
                   label="zone d'instabilité (JSON)")
    if ext["seuil_point_controle"] is not None:
        pointilles = not ext["point_rapportable"]
        ax.axvline(ext["seuil_point_controle"], color="#ff00ff",
                   lw=2.2, ls="--" if pointilles else "-",
                   label=("seuil estimation, pointillés = point "
                          "non rapportable" if pointilles
                          else "seuil estimation (avec zone)"))
    marques = [b for b in ext["barres_meso"]
               if b["seuil_controle"] is not None]
    for i, b in enumerate(marques):
        ax.plot([b["seuil_controle"]], [ax.get_ylim()[0]],
                marker="^", color="#ff7f00", ms=9, clip_on=False,
                label="seuil méso (JSON)" if i == 0 else None)
    masques = [b["nom"] for b in ext["barres_meso"] if b["masque"]]
    if masques:
        ax.text(0.99, 0.01,
                "masqué anti-bord, valeur non rapportée : %s"
                % ", ".join(masques),
                transform=ax.transAxes, fontsize=8, ha="right")
    if ext["controle_min"] is not None \
            and ext["controle_max"] is not None \
            and controle in header:
        ax.set_xlim(ext["controle_min"], ext["controle_max"])
    ax.set_xlabel(xlabel)
    ax.set_ylabel("flux (lignes du CSV d'entrée)")
    ax.set_title(_figures_titre("MICRO", ext), fontsize=10)
    ax.legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig(chemin)
    plt.close(fig)


def _figures_rendre_meso(plt, ext, chemin):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), dpi=150)
    visibles = [b for b in ext["barres_meso"]
                if b["seuil_controle"] is not None]
    masques = [b for b in ext["barres_meso"] if b["masque"]]
    if visibles:
        noms = [b["nom"] for b in visibles]
        axes[0].barh(noms, [b["seuil_controle"] for b in visibles],
                     color="#9467bd")
        for b in visibles:
            score = ("score absent du JSON" if b["score"] is None
                     else "%s=%.4g" % (b["score_nom"], b["score"]))
            axes[0].text(b["seuil_controle"], b["nom"],
                         " %s %s" % (b["role"], score),
                         va="center", fontsize=9)
    else:
        axes[0].text(0.5, 0.5,
                     "aucune barre mesurée dans le JSON\n"
                     "(abstention ou masquage)",
                     ha="center", va="center",
                     transform=axes[0].transAxes)
    if masques:
        axes[0].text(0.01, 0.01,
                     "masqué anti-bord, valeur non rapportée : %s"
                     % ", ".join(b["nom"] for b in masques),
                     transform=axes[0].transAxes, fontsize=8)
    if ext["controle_min"] is not None \
            and ext["controle_max"] is not None:
        axes[0].set_xlim(ext["controle_min"], ext["controle_max"])
    axes[0].set_xlabel("seuil contrôle (JSON, score sur chaque barre)")
    axes[0].set_title("méso : seuils et scores")
    ancres = ext["ancres"]
    if ancres:
        noms = ["C%d" % i for i in range(1, 9)]
        valeurs = [ancres["vecteur"][c] for c in noms]
        axes[1].bar(noms,
                    [v if v is not None else 0.0 for v in valeurs],
                    color="#8c564b")
        for nom, v in zip(noms, valeurs):
            axes[1].text(nom, v if v is not None else 0.0,
                         "absent" if v is None else "%.3g" % v,
                         ha="center", va="bottom", fontsize=8,
                         rotation=90 if v is None else 0)
        axes[1].set_title("ancres %s\n(non commensurable entre "
                          "classes ; absent = absent du JSON)"
                          % ancres["source"], fontsize=9)
    else:
        axes[1].text(0.5, 0.5,
                     "ancres absentes du JSON de cette route\n"
                     "(--ancres sur un flux nommé pour les lire)",
                     ha="center", va="center",
                     transform=axes[1].transAxes)
        axes[1].set_title("ancres : absentes")
    fig.suptitle(_figures_titre("MÉSO", ext), fontsize=10)
    fig.tight_layout()
    fig.savefig(chemin)
    plt.close(fig)


def _figures_rendre_macro(plt, lignes, chemin):
    fig, ax = plt.subplots(figsize=(10, 4.6), dpi=150)
    for i, ligne in enumerate(lignes):
        ext = ligne["extraction"]
        couleur = _FIGURES_COULEURS.get(ext["etiquette"], "#333333")
        ax.barh(i, 100, color=couleur, alpha=0.30)
        if ext["zone_pct"]:
            ax.barh(i, ext["zone_pct"][1] - ext["zone_pct"][0],
                    left=ext["zone_pct"][0], color="#00ffff",
                    alpha=0.55)
        point_pct = ligne.get("seuil_point_pct")
        if point_pct is not None:
            ax.plot([point_pct], [i], marker="|", color="#ff00ff",
                    ms=26, mew=3,
                    linestyle="--" if not ext["point_rapportable"]
                    else "-")
        etiquette = "%s %s" % (ext["route"], ext["etiquette"])
        if ext.get("statut_calibration_hors_echantillon"):
            etiquette += " | " + ext[
                "statut_calibration_hors_echantillon"]
        ax.text(101, i, etiquette, va="center", fontsize=9)
    ax.set_yticks(range(len(lignes)))
    ax.set_yticklabels([ligne["nom"] for ligne in lignes])
    ax.set_xlim(0, 100)
    ax.set_xlabel("position contrôle % (zone cyan, seuil magenta ; "
                  "sans zone = absente du JSON)")
    ax.set_title("MACRO multi-JSON — aucun candidat sans portes, "
                 "abstentions explicites\nversion=%s ; pas un "
                 "verdict agrégé" % VERSION, fontsize=10)
    fig.tight_layout()
    fig.savefig(chemin)
    plt.close(fig)


def _figures_sha256_octets(data):
    return hashlib.sha256(data).hexdigest()


def _figures_ecrire_sidecar(chemin, sidecar):
    pathlib.Path(chemin).write_text(
        json.dumps(sidecar, ensure_ascii=False, indent=2,
                   allow_nan=False) + "\n", encoding="utf-8")


def _figures_valider_dossier(dossier, proteges, creer=True):
    """Dossier figures sûr ou FiguresRefus ; créé si absent."""
    d = pathlib.Path(dossier)
    if d.is_symlink() or (d.exists() and not d.is_dir()):
        raise FiguresRefus(
            "dossier --figures symbolique ou non-dossier refusé : %s"
            % dossier)
    cibles = [d / nom for nom in
              ("micro.png", "meso.png", "macro.png")]
    for cible in cibles:
        if cible.is_symlink():
            raise FiguresRefus(
                "cible figures symbolique refusée : %s" % cible)
        for protege in proteges:
            if protege and cible.resolve() == \
                    pathlib.Path(protege).resolve():
                raise FiguresRefus(
                    "cible figures = entrée/sortie refusée : %s"
                    % cible)
    if d.resolve() == pathlib.Path(__file__).resolve().parent \
            and any(c.resolve() == pathlib.Path(__file__).resolve()
                    for c in cibles):
        raise FiguresRefus("cible figures = source refusée")
    if creer:
        d.mkdir(parents=True, exist_ok=True)
    return d


def _figures_generer_route(route, out, json_octets, json_chemin,
                           input_chemin, dossier, importer=None):
    """Micro+méso+sidecar depuis le JSON mesuré ; dict sidecar."""
    plt, version_mpl = _figures_pyplot(importer)
    dossier.mkdir(parents=True, exist_ok=True)
    header, mat = charger_tableau(input_chemin)
    ext = figures_extraire(route, out)
    suffixe = "%s_%s" % (route.lstrip("-"),
                         _figures_stem(input_chemin))
    micro = dossier / ("micro_%s.png" % suffixe)
    meso = dossier / ("meso_%s.png" % suffixe)
    for cible in (micro, meso):
        if cible.is_symlink():
            raise FiguresRefus(
                "cible figures symbolique refusée : %s" % cible)
    _figures_rendre_micro(plt, ext, list(header),
                          np.asarray(mat, dtype=float), micro)
    _figures_rendre_meso(plt, ext, meso)
    sidecar = {
        "schema_id": FIGURES_SCHEMA, "type": "micro_meso",
        "route": route, "version": VERSION,
        "monolithe_sha256": sha256_fichier(),
        "matplotlib_version": version_mpl,
        "json_source": {
            "chemin": json_chemin,
            "sha256": _figures_sha256_octets(json_octets),
            "schema_id": out.get("schema_id")},
        "csv_entree": {
            "chemin": input_chemin,
            "sha256": _figures_sha256_octets(
                pathlib.Path(input_chemin).read_bytes()),
            "role": "courbes micro seulement ; seuils, zones, "
                    "scores, ancres et étiquette du JSON mesuré"},
        "figures": [
            {"fichier": micro.name, "type": "micro",
             "sha256": _figures_sha256_octets(micro.read_bytes())},
            {"fichier": meso.name, "type": "meso",
             "sha256": _figures_sha256_octets(meso.read_bytes())}],
        "valeurs_affichees": ext,
        "verdict_regime": out.get("verdict_regime"),
        "prediction": out.get("prediction"),
        "statut_calibration_hors_echantillon": ext[
            "statut_calibration_hors_echantillon"],
        "regles": [
            "figure dérivée du JSON, régénérable, ne remplace "
            "jamais le JSON",
            "point en pointillés si point non rapportable, "
            "jamais point seul",
            "candidat seulement si verdict_regime issu des portes",
            "score affiché sur chaque barre méso",
            "ancres source nommée, C7/C8 absents affichés absents",
            "valeur masquée anti-bord jamais tracée ni chiffrée",
            "statut calibration hors échantillon copié du JSON "
            "source, jamais recalculé ; absent = null"],
    }
    chemin_sidecar = dossier / ("figures_%s.json" % suffixe)
    if chemin_sidecar.is_symlink():
        raise FiguresRefus(
            "sidecar figures symbolique refusé : %s" % chemin_sidecar)
    _figures_ecrire_sidecar(chemin_sidecar, sidecar)
    sidecar["sidecar_fichier"] = chemin_sidecar.name
    return sidecar


def _figures_stem(chemin):
    """Stem d'entrée assaini pour noms de figures distincts."""
    stem = pathlib.Path(chemin or "sans_entree").stem
    propre = "".join(c if c.isalnum() or c in "-_" else "_"
                     for c in stem)
    return propre or "sans_entree"


def _figures_extraire_arg(argv, nom):
    """(valeur, occurrences) pour un argument exact --nom."""
    valeurs, i = [], 0
    while i < len(argv):
        a = argv[i]
        if a == nom and i + 1 < len(argv):
            valeurs.append(argv[i + 1])
            i += 1
        elif a.startswith(nom + "="):
            valeurs.append(a.split("=", 1)[1])
        i += 1
    return (valeurs[0] if valeurs else None), len(valeurs)


def figures_envelopper_route(route, fn):
    """Opt-in --figures DIR autour d'une route mesurée.

    Sans --figures : délégation intacte, sorties inchangées.
    Avec : JSON produit d'abord, figures ensuite ; échec figures
    nommé sur stderr, code 2, JSON intact, aucun traceback.
    """
    def wrapped(argv=None):
        argv = list(argv or [])
        dossier, n_fig = _figures_extraire_arg(argv, "--figures")
        if n_fig == 0:
            return fn(argv)
        if n_fig > 1 or dossier is None:
            return fn(argv)  # le contrat refuse doublon/forme
        input_chemin, _ = _figures_extraire_arg(argv, "--input")
        output, _ = _figures_extraire_arg(argv, "--output")
        telemetry, _ = _figures_extraire_arg(argv, "--telemetry")
        try:
            dossier_path = _figures_valider_dossier(
                dossier, [input_chemin, output, telemetry,
                          str(pathlib.Path(__file__))],
                creer=False)
            suffixe = "%s_%s" % (route.lstrip("-"),
                                 _figures_stem(input_chemin))
            for nom in ("micro_%s.png" % suffixe,
                        "meso_%s.png" % suffixe,
                        "figures_%s.json" % suffixe):
                cible = dossier_path / nom
                for protege in (input_chemin, output, telemetry):
                    if protege and cible.resolve() == \
                            pathlib.Path(protege).resolve():
                        raise FiguresRefus(
                            "cible figures = entrée/sortie "
                            "refusée : %s" % cible)
        except FiguresRefus as exc:
            emettre(injecter_gouvernance(
                {"statut": "REFUS", "raison": str(exc),
                 "route": route, "verdict_regime": None,
                 "prediction": "NON_DEMONTREE"}, route), None)
            return 2
        if output:
            rc = int(fn(argv) or 0)
            if rc != 0:
                sys.stderr.write(json.dumps(
                    {"statut": "FIGURES_NON_PRODUITES",
                     "raison": "route rc=%d, pas de JSON mesuré "
                               "qualifié" % rc,
                     "route": route}, ensure_ascii=False) + "\n")
                return rc
            json_octets = pathlib.Path(output).read_bytes()
        else:
            import contextlib, io
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = int(fn(argv) or 0)
            texte = buf.getvalue()
            sys.stdout.write(texte)
            if rc != 0:
                sys.stderr.write(json.dumps(
                    {"statut": "FIGURES_NON_PRODUITES",
                     "raison": "route rc=%d, pas de JSON mesuré "
                               "qualifié" % rc,
                     "route": route}, ensure_ascii=False) + "\n")
                return rc
            json_octets = texte.encode("utf-8")
        try:
            out = json.loads(json_octets.decode("utf-8"))
            if not isinstance(out, dict):
                raise FiguresRefus("JSON mesuré illisible")
            _figures_generer_route(
                route, out, json_octets, output, input_chemin,
                dossier_path)
        except Exception as exc:
            raison = str(exc) if isinstance(exc, FiguresRefus) \
                else "figures non produites (%s: %s), JSON mesuré "\
                     "inchangé" % (type(exc).__name__, exc)
            sys.stderr.write(json.dumps(
                {"statut": "REFUS_FIGURES", "raison": raison,
                 "route": route,
                 "json_produit": output or "stdout"},
                ensure_ascii=False) + "\n")
            return 2
        return rc
    return wrapped


def route_figures(argv=None):
    """Route canonique --figures : macro multi-JSON seulement.

    Lit des JSON mesurés déjà produits, aucune mesure nouvelle,
    aucun verdict agrégé. Micro/méso : --figures DIR opt-in sur
    --rotation/--cascade/--ancres/--axe/--mono.
    """
    ap = argparse.ArgumentParser(
        description="Macro figures depuis JSON mesurés, opt-in",
        allow_abbrev=False)
    ap.add_argument("--inputs", required=True,
                    help="JSON mesurés séparés par virgules")
    ap.add_argument("--output-dir", required=True)
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    chemins = [c.strip() for c in q.inputs.split(",") if c.strip()]
    if not chemins:
        raise ValueError("--inputs : au moins un JSON mesuré requis")
    resolus = [str(pathlib.Path(c).resolve()) for c in chemins]
    if len(set(resolus)) != len(resolus):
        raise ValueError("--inputs : JSON dupliqué refusé")
    plt, version_mpl = _figures_pyplot()
    dossier = _figures_valider_dossier(
        q.output_dir, chemins + [q.output,
                                 str(pathlib.Path(__file__))])
    for nom in ("macro.png", "figures_macro.json"):
        cible = dossier / nom
        for protege in chemins + [q.output]:
            if protege and cible.resolve() == \
                    pathlib.Path(protege).resolve():
                raise ValueError(
                    "cible figures = entrée/sortie refusée : %s"
                    % cible)
    lignes, sources = [], []
    for chemin in chemins:
        octets = pathlib.Path(chemin).read_bytes()
        out = json.loads(octets.decode("utf-8"))
        if not isinstance(out, dict):
            raise ValueError("JSON mesuré illisible : %s" % chemin)
        route = (out.get("contrat_route_effectif") or {}).get(
            "route") or "route_absente_du_json"
        ext = figures_extraire(route, out)
        point_pct = None
        if ext["seuil_point_controle"] is not None \
                and ext["controle_min"] is not None \
                and ext["controle_max"] is not None \
                and ext["controle_max"] > ext["controle_min"]:
            point_pct = 100.0 * (
                ext["seuil_point_controle"] - ext["controle_min"]
            ) / (ext["controle_max"] - ext["controle_min"])
        lignes.append({"nom": pathlib.Path(chemin).stem,
                       "extraction": ext,
                       "seuil_point_pct": point_pct})
        sources.append({
            "chemin": chemin,
            "sha256": _figures_sha256_octets(octets),
            "route": route, "schema_id": out.get("schema_id"),
            "etiquette": ext["etiquette"],
            "verdict_regime": out.get("verdict_regime"),
            "prediction": out.get("prediction"),
            "statut_calibration_hors_echantillon": ext[
                "statut_calibration_hors_echantillon"]})
    macro = dossier / "macro.png"
    if macro.is_symlink():
        raise ValueError("cible figures symbolique refusée : %s"
                         % macro)
    _figures_rendre_macro(plt, lignes, macro)
    sidecar = {
        "schema_id": FIGURES_SCHEMA, "type": "macro",
        "route": "--figures", "version": VERSION,
        "monolithe_sha256": sha256_fichier(),
        "matplotlib_version": version_mpl,
        "json_sources": sources,
        "figures": [{"fichier": macro.name, "type": "macro",
                     "sha256": _figures_sha256_octets(
                         macro.read_bytes())}],
        "lignes": lignes,
        "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
        "note": "aucun verdict agrégé ; verdict_regime et "
                "prediction par source inchangés ci-dessus ; "
                "figure dérivée, ne remplace jamais les JSON",
    }
    chemin_sidecar = dossier / "figures_macro.json"
    if chemin_sidecar.is_symlink():
        raise ValueError("sidecar figures symbolique refusé : %s"
                         % chemin_sidecar)
    _figures_ecrire_sidecar(chemin_sidecar, sidecar)
    emettre({"statut": "OK", "type": "macro",
             "figures": sidecar["figures"],
             "sidecar": chemin_sidecar.name,
             "json_sources": sources,
             "verdict_regime": None,
             "prediction": "NON_DEMONTREE",
             "note": sidecar["note"]}, q.output)
    return 0


def figures_autotest():
    """Autotest figures : extraction, masquage, refus, rendu."""
    import tempfile
    out = {
        "version": VERSION, "n": 400, "verdict_regime": None,
        "prediction": "NON_DEMONTREE",
        "aiguillage": {"route": "bruite_scan", "estimation": 12.03,
                       "abstention": True},
        "zone_instabilite": {
            "controle": "x", "controle_min": 0.0,
            "controle_max": 100.0, "n": 400,
            "abstention_rapport_point": True,
            "point_rapportable_seul": False,
            "reference_complete": 12.03,
            "reference_masquee": False,
            "globale": {"zone_rapportee_controle": [12.03, 79.70],
                        "zone_rapportee_pct": [12.03, 79.70]}},
        "qui_mene_qui_suit": {"loupe_mono_cascades": [
            {"nom": "flux_A", "seuil_controle": 40.10,
             "score": 4.28, "role": "mene"},
            {"nom": "flux_C", "seuil_controle": 10.53,
             "score": 0.40, "role": "mene"}]},
        "contrat_route_effectif": {
            "route": "--rotation",
            "arguments_effectifs": {"--seed": 20261228}},
    }
    ext = figures_extraire("--rotation", out)
    cascade_out = {
        "version": VERSION, "colonne": "x", "controle": "x",
        "verdict_regime": None,
        "cascade_5_seuils": {"zones": [
            {"zone": "avant", "seuil": None,
             "seuil_masque": "BORD_NON_EVALUABLE"},
            {"zone": "central",
             "seuil": {"threshold_control": 40.10,
                       "score_maxsep_cohen": 2.0}}]},
        "ancres_c1_c8": {"vecteur_tension_c1_c8": {
            "C1": 0.4, "C2": 1.1, "C3": 1.6, "C4": 3.9,
            "C5": 6.0, "C6": 0.9, "C7": None, "C8": None}},
    }
    ext_c = figures_extraire("--cascade", cascade_out)
    candidat = figures_extraire(
        "--rotation", dict(out, verdict_regime="transition"))
    ext_gradue = figures_extraire(
        "--calibration-d",
        dict(out, statut_calibration_hors_echantillon=
             "CALIBREE_FRAGILE"))
    refus_mpl = False
    try:
        _figures_pyplot(importer=lambda: (_ for _ in ()).throw(
            ImportError("simulé")))
    except FiguresRefus as exc:
        refus_mpl = "matplotlib absent" in str(exc)
    rendu = False
    try:
        plt, _v = _figures_pyplot()
        with tempfile.TemporaryDirectory() as tmp:
            chemin = pathlib.Path(tmp) / "meso.png"
            _figures_rendre_meso(plt, ext_c, chemin)
            rendu = chemin.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
    except FiguresRefus:
        rendu = refus_mpl  # absent : refus nommé = comportement
    tests = {
        "abstention_pointilles": (
            ext["etiquette"] == "ABSTENTION_POINT"
            and ext["point_rapportable"] is False
            and ext["zone_controle"] == [12.03, 79.70]),
        "score_sur_chaque_barre": all(
            b["score"] is not None for b in ext["barres_meso"]),
        "masque_sans_valeur": (
            ext_c["barres_meso"][0]["masque"] is True
            and ext_c["barres_meso"][0]["seuil_controle"] is None
            and ext_c["barres_meso"][0]["score"] is None),
        "ancres_source_nommee_c7_c8_absents": (
            "colonne contrôle" in ext_c["ancres"]["source"]
            and ext_c["ancres"]["vecteur"]["C7"] is None
            and ext_c["ancres"]["vecteur"]["C8"] is None),
        "candidat_seulement_portes": (
            ext["etiquette"] != "CANDIDAT_PORTES"
            and candidat["etiquette"] == "CANDIDAT_PORTES"),
        "verdict_prediction_inchanges": (
            ext["verdict_regime"] is None
            and ext["prediction"] == "NON_DEMONTREE"),
        "statut_gradue_copie_absent_null": (
            ext_gradue["statut_calibration_hors_echantillon"]
            == "CALIBREE_FRAGILE"
            and ext["statut_calibration_hors_echantillon"]
            is None),
        "matplotlib_absent_refus_nomme": refus_mpl,
        "rendu_png_ou_refus_nomme": rendu,
        "refus_abreviation_doublon_hors_route": (
            parser_contrat("--rotation",
                           ["--input", "x.csv", "--control", "x",
                            "--fig", "d"])[3] is not None
            and parser_contrat("--rotation",
                               ["--input", "x.csv", "--control", "x",
                                "--figures", "d",
                                "--figures", "e"])[3] is not None
            and parser_contrat("--rang",
                               ["--input", "x.csv",
                                "--figures", "d"])[3] is not None
            and parser_contrat("--figures",
                               ["--inputs", "a.json",
                                "--output-dir", "d"])[3] is None),
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests,
            "scope": "figures_logiciel_seulement"}
# Conditions T_log opt-in — référence de mécanisme déclarée ou
# calibration externe jeu A / jeu B, jamais de référence figée.
# Statut de calibration hors échantillon gradué (chantier B,
# protocole gelé checkpoints/d_multivarie_statut/PROTOCOLE_B_GELE.md,
# SHA-256 359b782b…) : CALIBREE_VALIDEE_HORS_ECHANTILLON /
# CALIBREE_FRAGILE / NON_VALIDEE, seuils constants du code non
# surchargeables par le protocole, tous les critères sans moyenne.
# Validée/fragile ne sont ni une loi, ni la référence 4, ni un
# régime, ni une prédiction : stabilité hors échantillon, domaine
# nommé seulement. verdict_regime None, prediction NON_DEMONTREE.
# Agnostique : aucun nom de domaine dans le moteur ; l'opérateur,
# l'axe dimension d'espace, les échelles et le domaine sont
# déclarés par le protocole préenregistré de l'appelant.
# Modèle de flot : ln u = c_condition + s·(R−D)·ln b, correction
# non linéaire optionnelle du/dlnb = s(R−D)u − a·u². Tension par
# D : s·(D−R)·ln(b_max/b_min), signe seulement, aucun régime.

CONDITIONS_TLOG_SEUILS_DEFAUT = {
    "min_dimensions": 3,
    "min_echelles": 4,
    "span_ln_b_min": 1.0,
    "tolerance_reference": 0.05,
    "tolerance_pente_s": 0.10,
    "s_abs_min": 0.2,
    "rmse_ratio_libre_pentes_libres_max": 2.0,
    "rmse_ratio_fixe_libre_max": 2.0,
}


def _conditions_ols(X, y):
    """Moindres carrés, RMSE sur y."""
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    residus = y - X @ coef
    return coef, float(np.sqrt(np.mean(residus ** 2)))


def _conditions_design_groupes(groupes):
    """Indicatrice par condition (intercept de trajectoire)."""
    uniques = sorted(set(groupes.tolist()))
    index = {g: i for i, g in enumerate(uniques)}
    X = np.zeros((len(groupes), len(uniques)))
    for i, g in enumerate(groupes):
        X[i, index[g]] = 1.0
    return X, uniques


def _conditions_pred_non_lineaire(params_c, R, s, a, D, ln_b, groupes,
                                  uniques):
    """ln u prédit, correction −a·u², intercept par condition."""
    index = {g: i for i, g in enumerate(uniques)}
    c = np.asarray([params_c[index[g]] for g in groupes], dtype=float)
    k = s * (R - D)
    u0 = np.exp(np.clip(c, -50.0, 50.0))
    with np.errstate(over="ignore", invalid="ignore",
                      divide="ignore"):
        e = np.exp(np.clip(k * ln_b, -50.0, 50.0))
        denom = np.where(
            np.abs(k) > 1e-12,
            1.0 + a * u0 * (e - 1.0) / np.where(
                np.abs(k) > 1e-12, k, 1.0),
            1.0 + a * u0 * ln_b)
        pred = c + k * ln_b - np.log(denom)
    return pred


def _conditions_nelder_mead(fonction, x0, pas, max_iter=4000):
    """Nelder-Mead minimal, déterministe, sans dépendance nouvelle."""
    x0 = np.asarray(x0, dtype=float)
    n = len(x0)
    simplex = [x0.copy()]
    for i in range(n):
        point = x0.copy()
        point[i] += pas[i]
        simplex.append(point)
    valeurs = [float(fonction(p)) for p in simplex]
    for _ in range(int(max_iter)):
        ordre = np.argsort(valeurs)
        simplex = [simplex[i] for i in ordre]
        valeurs = [valeurs[i] for i in ordre]
        if np.max(np.abs(np.asarray(simplex[1:])
                         - simplex[0])) < 1e-10:
            break
        centroide = np.mean(simplex[:-1], axis=0)
        reflete = centroide + (centroide - simplex[-1])
        v_reflete = float(fonction(reflete))
        if v_reflete < valeurs[0]:
            expans = centroide + 2.0 * (centroide - simplex[-1])
            v_expans = float(fonction(expans))
            if v_expans < v_reflete:
                simplex[-1], valeurs[-1] = expans, v_expans
            else:
                simplex[-1], valeurs[-1] = reflete, v_reflete
        elif v_reflete < valeurs[-2]:
            simplex[-1], valeurs[-1] = reflete, v_reflete
        else:
            contracte = centroide + 0.5 * (simplex[-1] - centroide)
            v_contracte = float(fonction(contracte))
            if v_contracte < valeurs[-1]:
                simplex[-1], valeurs[-1] = contracte, v_contracte
            else:
                for i in range(1, n + 1):
                    simplex[i] = simplex[0] + 0.5 * (
                        simplex[i] - simplex[0])
                    valeurs[i] = float(fonction(simplex[i]))
    ordre = np.argsort(valeurs)
    return simplex[ordre[0]], float(valeurs[ordre[0]])


def conditions_tlog_ajuster(D, ln_b, ln_u, groupes, correction=False,
                            R_fixe=None, s_fixe=None, a_fixe=None):
    """Ajuste le flot, libre ou référence/pente fixées.

    Retourne R, s, a éventuel, RMSE sur ln u. Libre linéaire :
    ln u = c + alpha·ln b + beta·D·ln b, s=−beta, R=alpha/s ;
    s proche de 0 = référence non identifiable (leurre sans axe).
    """
    D = np.asarray(D, dtype=float)
    ln_b = np.asarray(ln_b, dtype=float)
    y = np.asarray(ln_u, dtype=float)
    groupes = np.asarray(groupes)
    Xg, uniques = _conditions_design_groupes(groupes)
    if not correction:
        if R_fixe is None or s_fixe is None:
            X = np.column_stack([Xg, ln_b, D * ln_b])
            coef, rmse = _conditions_ols(X, y)
            alpha, beta = float(coef[-2]), float(coef[-1])
            s = -beta
            R = float(alpha / s) if abs(s) > 1e-12 else None
            return {"R": R, "s": float(s), "a": None, "rmse": rmse,
                    "alpha": alpha, "beta": beta,
                    "n_groupes": len(uniques)}
        offset = float(s_fixe) * (float(R_fixe) - D) * ln_b
        _coef, rmse = _conditions_ols(Xg, y - offset)
        return {"R": float(R_fixe), "s": float(s_fixe), "a": None,
                "rmse": rmse, "n_groupes": len(uniques)}
    # Non linéaire : R, s, log a et intercepts par condition.
    libre_lin = conditions_tlog_ajuster(D, ln_b, y, groupes)
    R0 = float(R_fixe if R_fixe is not None
               else (libre_lin["R"] if libre_lin["R"] is not None
                     else float(np.median(D))))
    s0 = float(s_fixe if s_fixe is not None else libre_lin["s"])
    if abs(s0) < 0.05:
        s0 = 0.05 if s0 >= 0 else -0.05
    a0 = float(a_fixe) if a_fixe is not None else 1.0
    c0 = []
    for g in uniques:
        masque = groupes == g
        c0.append(float(np.mean(
            y[masque] - s0 * (R0 - D[masque]) * ln_b[masque])))
    noms, x0, pas = [], [], []
    if R_fixe is None:
        noms.append("R"); x0.append(R0); pas.append(0.1)
    if s_fixe is None:
        noms.append("s"); x0.append(s0); pas.append(0.05)
    if a_fixe is None:
        noms.append("log_a"); x0.append(math.log(max(a0, 1e-9)))
        pas.append(0.2)
    noms += ["c"] * len(uniques)
    x0 += c0
    pas += [0.1] * len(uniques)

    def objectif(params):
        valeurs = {"R": R0, "s": s0, "log_a": math.log(max(a0, 1e-9))}
        c = []
        for nom, valeur in zip(noms, params):
            if nom == "c":
                c.append(float(valeur))
            else:
                valeurs[nom] = float(valeur)
        a = math.exp(max(-20.0, min(20.0, valeurs["log_a"])))
        pred = _conditions_pred_non_lineaire(
            c, valeurs["R"], valeurs["s"], a, D, ln_b, groupes,
            uniques)
        if not np.isfinite(pred).all():
            return 1e100
        return float(np.mean((y - pred) ** 2))

    params, mse = _conditions_nelder_mead(objectif, x0, pas)
    valeurs = {"R": R0, "s": s0, "log_a": math.log(max(a0, 1e-9))}
    for nom, valeur in zip(noms, params):
        if nom != "c":
            valeurs[nom] = float(valeur)
    return {"R": float(valeurs["R"]), "s": float(valeurs["s"]),
            "a": float(math.exp(max(-20.0, min(
                20.0, valeurs["log_a"])))),
            "rmse": float(math.sqrt(max(mse, 0.0))),
            "n_groupes": len(uniques)}


def _conditions_pentes_libres(D, ln_b, y, groupes):
    """RMSE pentes libres par D : garde-fou anti-leurre S80-D."""
    Xg, _uniques = _conditions_design_groupes(groupes)
    colonnes = [Xg]
    for d in sorted(set(D.tolist())):
        colonnes.append(((D == d) * ln_b)[:, None])
    X = np.column_stack(colonnes)
    _coef, rmse = _conditions_ols(X, y)
    return rmse


STATUTS_CALIBRATION_HORS_ECHANTILLON = (
    "CALIBREE_VALIDEE_HORS_ECHANTILLON", "CALIBREE_FRAGILE",
    "NON_VALIDEE")
# Seuils gelés chantier B (protocole ci-dessus, avant campagne) :
# conventions de lecture, pas des constantes physiques.
SEUILS_CALIBRATION_HORS_ECHANTILLON = {
    "validee": {
        "r2_test_ln_u_min": 0.90, "r2_test_D_min": 0.90,
        "mae_D_max": 0.10, "reduction_mae_vs_nul_min": 0.50,
        "reduction_mae_vs_reference_min": 0.30,
        "largeur_ic95_bootstrap_R_max": 0.50,
        "largeur_ic95_bootstrap_mae_D_max": 0.20,
        "taux_identifiabilite_bootstrap_R_min": 0.90,
        "trajectoires_test_min": 5},
    "fragile": {
        "r2_test_ln_u_min": 0.50, "r2_test_D_min": 0.50,
        "mae_D_max": 0.30, "reduction_mae_vs_nul_min": 0.20,
        "reduction_mae_vs_reference_min": 0.10,
        "largeur_ic95_bootstrap_R_max": 2.00,
        "largeur_ic95_bootstrap_mae_D_max": 0.60,
        "taux_identifiabilite_bootstrap_R_min": 0.70,
        "trajectoires_test_min": 3},
    "n_boot": 200,
    "provenance": "protocole gelé chantier B 2026-12-28, "
                  "checkpoints/d_multivarie_statut/"
                  "PROTOCOLE_B_GELE.md SHA-256 359b782b0b8d4202"
                  "215dd44e4ec7de284ff3adaae16bd660d02ed5025f11"
                  "9157 ; constantes du code, non surchargeables "
                  "par le protocole de l'appelant",
}


def _bloc_calibration_non_validee(raison, zero_fuite=False):
    """Bloc gradué NON_VALIDEE, métriques nulles nommées."""
    return {
        "statut": "NON_VALIDEE",
        "seuils_geles": SEUILS_CALIBRATION_HORS_ECHANTILLON,
        "zero_fuite_etabli": bool(zero_fuite),
        "metriques": None, "criteres": None,
        "raisons": [raison],
        "note": "non validée hors échantillon ; verdict_regime "
                "None et prediction NON_DEMONTREE inchangés, "
                "aucune loi ni référence 4 affirmée"}


def _bootstrap_R_grappes(D, ln_b, ln_u, groupes, s_abs_min, seed,
                         n_boot=200):
    """IC95 bootstrap de R, grappes conditions rééchantillonnées."""
    uniques = sorted(set(groupes.tolist()))
    rng = np.random.default_rng(int(seed))
    valeurs = []
    for _ in range(int(n_boot)):
        tirages = rng.choice(len(uniques), size=len(uniques),
                             replace=True)
        idx, grp = [], []
        for rang, t in enumerate(tirages):
            masque = np.where(groupes == uniques[t])[0]
            idx.extend(masque.tolist())
            grp.extend([float(rang)] * len(masque))
        idx = np.asarray(idx)
        if len(set(D[idx].tolist())) < 3:
            continue
        essai = conditions_tlog_ajuster(
            D[idx], ln_b[idx], ln_u[idx], np.asarray(grp))
        if essai["R"] is not None and math.isfinite(essai["R"]) \
                and abs(essai["s"]) >= float(s_abs_min):
            valeurs.append(float(essai["R"]))
    taux = len(valeurs) / float(n_boot) if n_boot else 0.0
    if len(valeurs) < 20:
        return {"ic95_R_bootstrap": None, "largeur_ic95_R": None,
                "taux_identifiabilite": float(taux),
                "n_boot": int(n_boot),
                "n_identifiables": len(valeurs),
                "raison": "bootstrap R insuffisant : %d "
                          "rééchantillons identifiables < 20"
                          % len(valeurs)}
    bas, haut = np.percentile(valeurs, [2.5, 97.5])
    return {"ic95_R_bootstrap": [float(bas), float(haut)],
            "largeur_ic95_R": float(haut - bas),
            "taux_identifiabilite": float(taux),
            "n_boot": int(n_boot),
            "n_identifiables": len(valeurs)}


def _trajectoires_inversion_D(D, ln_b, ln_u, groupes, R_cal, s_cal,
                              min_echelles, span_ln_b_min, b=None):
    """D_estimé par trajectoire (condition, D déclaré constant)."""
    trajectoires = []
    if R_cal is None or not s_cal:
        return trajectoires
    for cond, d_decl in sorted(set(zip(groupes.tolist(),
                                       D.tolist()))):
        masque = (groupes == cond) & (D == d_decl)
        x = ln_b[masque]
        n_ech = len(set((b[masque] if b is not None
                         else x).tolist()))
        if n_ech < int(min_echelles) or float(
                x.max() - x.min()) < float(span_ln_b_min):
            trajectoires.append({
                "condition": float(cond),
                "D_declare": float(d_decl), "D_estime": None,
                "raison": "échelles ou span ln b insuffisants"})
            continue
        X = np.column_stack([np.ones(int(masque.sum())), x])
        coef, rmse_traj = _conditions_ols(X, ln_u[masque])
        pente = float(coef[1])
        d_est = float(R_cal - pente / s_cal)
        trajectoires.append({
            "condition": float(cond), "D_declare": float(d_decl),
            "D_estime": d_est, "erreur": float(d_est - d_decl),
            "pente_trajectoire": pente,
            "rmse_trajectoire": rmse_traj,
            "n": int(masque.sum())})
    return trajectoires


def statut_calibration_hors_echantillon(
        tenu, zero_fuite, R_cal, s_cal, D_test, ln_b_test,
        ln_u_test, groupes_test, trajectoires, D_nul_moyenne,
        rmse_fixe_test, bootstrap_R, seed, source):
    """Statut gradué gelé B : tous les critères, aucune moyenne.

    Intercepts de B réajustés (nuisance) : le R² teste la structure
    de pente s(R-D), pas la prédiction absolue de u. Seuils :
    SEUILS_CALIBRATION_HORS_ECHANTILLON, non surchargeables.
    """
    if not zero_fuite:
        return _bloc_calibration_non_validee(
            "zéro fuite non établi (refus fuite/découpage ou "
            "séparation A/B non prouvée) : jamais validée")
    if not tenu:
        return _bloc_calibration_non_validee(
            "statut existant non tenu aux garde-fous du protocole "
            ": le gradué ne peut pas valider ce que le tenu refuse",
            zero_fuite=True)
    if R_cal is None or not s_cal or rmse_fixe_test is None:
        return _bloc_calibration_non_validee(
            "R/s calibrés ou ajustement fixé test indisponibles "
            "(référence non identifiable)", zero_fuite=True)
    evaluees = [t for t in trajectoires
                if t.get("erreur") is not None]
    if not evaluees:
        return _bloc_calibration_non_validee(
            "aucune trajectoire test évaluable pour l'inversion D",
            zero_fuite=True)
    erreurs = np.asarray([abs(t["erreur"]) for t in evaluees])
    mae_D = float(np.mean(erreurs))
    d_decl = np.asarray([t["D_declare"] for t in evaluees])
    d_est = np.asarray([t["D_estime"] for t in evaluees])
    ss_tot_D = float(np.sum((d_decl - np.mean(d_decl)) ** 2))
    r2_D = (float(1.0 - np.sum((d_decl - d_est) ** 2) / ss_tot_D)
            if ss_tot_D > 0 else None)
    mae_nul = float(np.mean(np.abs(d_decl - float(D_nul_moyenne))))
    mae_ref = float(np.mean(np.abs(d_decl - float(R_cal))))
    # R² ln u test contre nul intercept seul par condition.
    ss_nul = 0.0
    for g in sorted(set(groupes_test.tolist())):
        y = ln_u_test[groupes_test == g]
        ss_nul += float(np.sum((y - np.mean(y)) ** 2))
    ss_modele = float(len(ln_u_test) * float(rmse_fixe_test) ** 2)
    r2_ln_u = float(1.0 - ss_modele / ss_nul) if ss_nul > 0 else None
    # IC95 bootstrap de mae_D, trajectoires rééchantillonnées.
    rng = np.random.default_rng(int(seed) + 1)
    n_boot = int(SEUILS_CALIBRATION_HORS_ECHANTILLON["n_boot"])
    tirages = rng.choice(len(erreurs), size=(n_boot, len(erreurs)),
                         replace=True)
    maes = np.mean(erreurs[tirages], axis=1)
    bas, haut = np.percentile(maes, [2.5, 97.5])
    metriques = {
        "source_calibration": source,
        "r2_test_ln_u": r2_ln_u,
        "r2_test_D": r2_D,
        "mae_D": mae_D,
        "mae_D_nul_moyenne_D_plan": mae_nul,
        "D_nul_moyenne_plan": float(D_nul_moyenne),
        "mae_D_reference_R_calibre": mae_ref,
        "reduction_mae_vs_nul": (
            float(1.0 - mae_D / mae_nul) if mae_nul > 0 else None),
        "reduction_mae_vs_reference": (
            float(1.0 - mae_D / mae_ref) if mae_ref > 0 else None),
        "ic95_bootstrap_R": bootstrap_R.get("ic95_R_bootstrap"),
        "largeur_ic95_bootstrap_R": bootstrap_R.get(
            "largeur_ic95_R"),
        "taux_identifiabilite_bootstrap_R": bootstrap_R.get(
            "taux_identifiabilite"),
        "bootstrap_R_detail": bootstrap_R,
        "ic95_bootstrap_mae_D": [float(bas), float(haut)],
        "largeur_ic95_bootstrap_mae_D": float(haut - bas),
        "trajectoires_test_evaluables": len(evaluees),
        "n_test": int(len(ln_u_test)),
        "unite_mae_D": "unités D déclarées du domaine nommé "
                       "(axe de moment p si D = p)",
        "intercepts_test": "réajustés par condition (nuisance "
                           "déclarée) ; R² = structure de pente, "
                           "pas prédiction absolue de u",
    }
    seuils_v = SEUILS_CALIBRATION_HORS_ECHANTILLON["validee"]
    seuils_f = SEUILS_CALIBRATION_HORS_ECHANTILLON["fragile"]
    specs = [
        ("r2_test_ln_u", r2_ln_u, ">=", "r2_test_ln_u_min"),
        ("r2_test_D", r2_D, ">=", "r2_test_D_min"),
        ("mae_D", mae_D, "<=", "mae_D_max"),
        ("reduction_mae_vs_nul",
         metriques["reduction_mae_vs_nul"], ">=",
         "reduction_mae_vs_nul_min"),
        ("reduction_mae_vs_reference",
         metriques["reduction_mae_vs_reference"], ">=",
         "reduction_mae_vs_reference_min"),
        ("largeur_ic95_bootstrap_R",
         metriques["largeur_ic95_bootstrap_R"], "<=",
         "largeur_ic95_bootstrap_R_max"),
        ("largeur_ic95_bootstrap_mae_D",
         metriques["largeur_ic95_bootstrap_mae_D"], "<=",
         "largeur_ic95_bootstrap_mae_D_max"),
        ("taux_identifiabilite_bootstrap_R",
         metriques["taux_identifiabilite_bootstrap_R"], ">=",
         "taux_identifiabilite_bootstrap_R_min"),
        ("trajectoires_test_evaluables", len(evaluees), ">=",
         "trajectoires_test_min"),
    ]
    criteres, manques_v, manques_f = {}, [], []
    for nom, valeur, sens, cle in specs:
        if valeur is None or not math.isfinite(float(valeur)):
            verdict = "INDISPONIBLE"
            manques_v.append(nom)
            manques_f.append(nom)
        else:
            ok_v = (float(valeur) >= seuils_v[cle] if sens == ">="
                    else float(valeur) <= seuils_v[cle])
            ok_f = (float(valeur) >= seuils_f[cle] if sens == ">="
                    else float(valeur) <= seuils_f[cle])
            verdict = ("VALIDEE" if ok_v else
                       "FRAGILE" if ok_f else "ECHEC")
            if not ok_v:
                manques_v.append(nom)
            if not ok_f:
                manques_f.append(nom)
        criteres[nom] = {
            "valeur": (float(valeur) if valeur is not None
                       else None),
            "sens": sens, "seuil_validee": seuils_v[cle],
            "seuil_fragile": seuils_f[cle], "verdict": verdict}
    if not manques_v:
        statut = "CALIBREE_VALIDEE_HORS_ECHANTILLON"
        raisons = ["tous les critères gelés validée passés, zéro "
                   "fuite, tenu existant : stabilité hors "
                   "échantillon dans le domaine nommé seulement"]
    elif not manques_f:
        statut = "CALIBREE_FRAGILE"
        raisons = ["tenue et zéro fuite, planchers fragiles "
                   "passés, critères validée manqués : %s"
                   % ", ".join(manques_v)]
    else:
        statut = "NON_VALIDEE"
        raisons = ["planchers fragiles manqués ou métriques "
                   "indisponibles : %s" % ", ".join(manques_f)]
    return {
        "statut": statut,
        "seuils_geles": SEUILS_CALIBRATION_HORS_ECHANTILLON,
        "zero_fuite_etabli": True, "tenu_existant": True,
        "metriques": metriques, "criteres": criteres,
        "criteres_validee_manques": manques_v,
        "criteres_fragile_manques": manques_f,
        "raisons": raisons,
        "note": "statut gradué hors échantillon, domaine nommé "
                "seulement ; ni loi, ni référence 4, ni régime, "
                "ni prédiction supérieure ; verdict_regime None, "
                "prediction NON_DEMONTREE inchangés"}


def _conditions_operateur(cfg):
    """(R, s, description) de l'opérateur déclaré, ou (None, raison)."""
    op = cfg.get("operateur")
    if not isinstance(op, dict):
        return None, "opérateur/interaction non déclaré"
    if not str(op.get("provenance") or "").strip():
        return None, "opérateur sans provenance déclarée"
    if op.get("type") == "puissance":
        try:
            p = float(op.get("ordre"))
        except (TypeError, ValueError):
            return None, "ordre d'opérateur illisible"
        if not math.isfinite(p) or p <= 2.0:
            return None, "ordre d'opérateur puissance requis > 2"
        R = 2.0 * p / (p - 2.0)
        s = (p - 2.0) / 2.0
        return ({"R": R, "s": s, "type": "puissance", "ordre": p,
                 "provenance": op["provenance"],
                 "formule": "R=2p/(p-2), s=(p-2)/2, exposant "
                            "s(R-D) ; aucune référence figée"},
                None)
    if op.get("reference") is not None:
        try:
            R = float(op["reference"])
            s = float(op.get("pente_s", 1.0))
        except (TypeError, ValueError):
            return None, "référence/pente d'opérateur illisible"
        if not (math.isfinite(R) and math.isfinite(s) and s != 0):
            return None, "référence/pente d'opérateur non finie"
        return ({"R": R, "s": s, "type": "reference_declaree",
                 "provenance": op["provenance"]}, None)
    return None, "opérateur sans type puissance ni référence déclarée"


def _conditions_calibration(calibration, input_sha256):
    """(référence calibrée, raison d'invalidité) — jeu A ≠ jeu B."""
    if not isinstance(calibration, dict):
        return None, "calibration externe absente"
    if not str(calibration.get("provenance") or "").strip() \
            or not str(calibration.get("domaine_validite")
                       or "").strip():
        return None, ("calibration sans provenance ou domaine de "
                      "validité")
    jeu_a = calibration.get("jeu_A") or {}
    sha_a = jeu_a.get("sha256") if isinstance(jeu_a, dict) else None
    if not sha_a:
        return None, "calibration sans SHA du jeu A d'apprentissage"
    if input_sha256 and str(sha_a) == str(input_sha256):
        return None, ("jeu A de calibration identique au jeu B "
                      "testé (même SHA) : séparation requise")
    bloc = calibration.get("tlog_conditions") \
        or calibration.get("tlog") or {}
    if not isinstance(bloc, dict):
        return None, "calibration sans bloc de référence"
    R = bloc.get("reference", bloc.get("d_ref"))
    s = bloc.get("pente_s", bloc.get("s", 1.0))
    if isinstance(R, dict):
        return None, ("référence calibrée par classe non applicable "
                      "au flot : référence scalaire requise")
    try:
        R, s = float(R), float(s)
        a = float(bloc["a"]) if bloc.get("a") is not None else None
    except (TypeError, ValueError):
        return None, "référence calibrée illisible"
    if not (math.isfinite(R) and math.isfinite(s) and s != 0):
        return None, "référence calibrée non finie"
    return ({"R": R, "s": s, "a": a,
             "provenance": calibration["provenance"],
             "domaine_validite": calibration["domaine_validite"],
             "jeu_A": jeu_a,
             "separation": "SHA jeu A distinct du jeu B ; distinct "
                           "ne prouve pas indépendance"}, None)


def conditions_tlog(header, mat, protocol=None, calibration=None,
                    protocol_sha256=None, calibration_sha256=None,
                    input_sha256=None, column=None, seed=0):
    """T_log sous conditions déclarées, ou calibré, ou refus nommé.

    Aucun domaine codé : opérateur, axe D, échelles b, observable
    et domaine viennent du protocole préenregistré de l'appelant.
    """
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if not isinstance(protocol, dict) \
            or protocol.get("preenregistre") is not True:
        raise ValueError(
            "conditions T_log : protocole préenregistré requis")
    domaine = protocol.get("domaine_nomme")
    if not domaine or not str(domaine).strip():
        raise ValueError(
            "conditions T_log : domaine_nomme requis (nommé par "
            "l'appelant, jamais par le moteur)")
    cfg = protocol.get("tlog_conditions")
    base = {"version": VERSION, "mode": "tlog_conditions_opt_in",
            "domaine_nomme": domaine,
            "protocole": {"protocol_id": protocol.get("protocol_id"),
                          "sha256": protocol_sha256,
                          "preenregistre": True},
            "formule": "ln u = c_condition + s(R-D) ln b ; tension "
                       "par D = s(D-R) ln(b_max/b_min), signe "
                       "seulement",
            "verdict_regime": None, "prediction": "NON_DEMONTREE",
            "tension_par_dimension": None,
            "statut_calibration_hors_echantillon": "NON_VALIDEE",
            "calibration_hors_echantillon":
                _bloc_calibration_non_validee(
                    "évaluation hors échantillon non établie"),
            "note": "référence de mécanisme déclaré ou calibration "
                    "externe jeu A/jeu B ; jamais de référence "
                    "figée, candidat conditionnel, pas un régime"}
    raisons = []
    if not isinstance(cfg, dict) or cfg.get("active") is not True:
        raisons.append("conditions T_log non activées/déclarées "
                       "dans le protocole")
        cfg = cfg if isinstance(cfg, dict) else {}
    colonnes = cfg.get("colonnes") or {}
    noms = {cle: colonnes.get(cle) for cle in
            ("dimension_espace", "echelle_b", "observable",
             "condition", "serie")}
    for cle in ("dimension_espace", "echelle_b", "observable"):
        if not noms[cle]:
            raisons.append("colonne %s non déclarée" % cle)
        elif noms[cle] not in header:
            raisons.append("colonne %s déclarée absente du tableau : "
                           "%r" % (cle, noms[cle]))
    for cle in ("condition", "serie"):
        if noms[cle] and noms[cle] not in header:
            raisons.append("colonne %s déclarée absente : %r"
                           % (cle, noms[cle]))
    if column and noms["observable"] and column != noms["observable"]:
        raise ValueError(
            "--column %r différent de l'observable déclaré %r"
            % (column, noms["observable"]))
    seuils = dict(CONDITIONS_TLOG_SEUILS_DEFAUT)
    seuils.update(cfg.get("seuils") or {})
    base["seuils_protocole"] = seuils
    base["colonnes_declarees"] = noms
    operateur, raison_op = _conditions_operateur(cfg)
    calibre, raison_cal = _conditions_calibration(
        calibration, input_sha256)
    mode = str(cfg.get("mode", "auto")).lower()
    if mode not in ("auto", "mecanisme", "calibration"):
        raisons.append("mode inconnu : %r" % mode)
    source = None
    if mode == "mecanisme":
        source = ("mecanisme", operateur) if operateur else None
    elif mode == "calibration":
        source = ("calibration", calibre) if calibre else None
    elif operateur:
        source = ("mecanisme", operateur)
    elif calibre:
        source = ("calibration", calibre)
    if source is None:
        raisons.append("référence absente : %s ; %s"
                       % (raison_op, raison_cal))
    if raisons:
        base["calibration_hors_echantillon"] = \
            _bloc_calibration_non_validee(
                "refus conditions absentes ou séparation A/B "
                "non établie : " + " ; ".join(raisons))
        base.update({"statut": "REFUSE_CONDITIONS_ABSENTES",
                     "raisons_refus": raisons,
                     "operateur_declare": operateur,
                     "calibration_valide": calibre is not None})
        return base
    D = mat[:, header.index(noms["dimension_espace"])]
    b = mat[:, header.index(noms["echelle_b"])]
    u = mat[:, header.index(noms["observable"])]
    groupes = (mat[:, header.index(noms["condition"])]
               if noms["condition"] else D.copy())
    conditions = {
        "operateur_ou_calibration": source[0],
        "axe_dimension_espace": {
            "colonne": noms["dimension_espace"],
            "valeurs_distinctes": sorted(set(D.tolist())),
            "n_distinctes": len(set(D.tolist()))},
        "multi_echelles_b": {
            "colonne": noms["echelle_b"],
            "valeurs_distinctes": sorted(set(b.tolist())),
            "n_distinctes": len(set(b.tolist())),
            "span_ln_b": float(np.log(b.max() / b.min()))
            if (b > 0).all() else None},
        "observable": noms["observable"],
        "condition": noms["condition"],
    }
    base["conditions_declarees"] = conditions
    defauts = []
    if not (np.isfinite(D).all() and np.isfinite(b).all()
            and np.isfinite(u).all()):
        defauts.append("valeurs non finies dans D, b ou observable")
    if (b <= 0).any():
        defauts.append("échelles b <= 0 : ln b non défini")
    if (u <= 0).any():
        defauts.append("observable <= 0 : ln u non défini")
    if conditions["axe_dimension_espace"]["n_distinctes"] \
            < int(seuils["min_dimensions"]):
        defauts.append(
            "axe dimension d'espace insuffisant : %d valeurs "
            "distinctes < %d (sans axe, seul R-D existe)"
            % (conditions["axe_dimension_espace"]["n_distinctes"],
               int(seuils["min_dimensions"])))
    if conditions["multi_echelles_b"]["n_distinctes"] \
            < int(seuils["min_echelles"]):
        defauts.append("multi-échelles insuffisantes : %d < %d"
                       % (conditions["multi_echelles_b"]
                          ["n_distinctes"],
                          int(seuils["min_echelles"])))
    span = conditions["multi_echelles_b"]["span_ln_b"]
    if span is None or span < float(seuils["span_ln_b_min"]):
        defauts.append("span ln b insuffisant : %s < %.3g"
                       % (span, float(seuils["span_ln_b_min"])))
    base["qualification"] = qualification(
        header, mat, column=noms["observable"])
    if not base["qualification"].get("qualifie"):
        defauts.append("non qualifié avant mesure")
    # Garde m : obligatoire si une série (d par embedding) est
    # déclarée ; sinon nommée non applicable, d n'étant pas estimé.
    if noms["serie"]:
        garde = alerte_seuil4_gardee(
            x=mat[:, header.index(noms["serie"])],
            n_null=int(cfg.get("n_null_garde_m", 5)),
            seed=int(protocol.get("seed", seed)),
            nulls=("blanc", "iaaft"))
        base["garde_m"] = {
            "applicable": True, "colonne_serie": noms["serie"],
            "statut": garde["statut"],
            "declaration_statut": garde["garde_m"]["statut"]}
        if garde["garde_m"]["statut"] != "D_NE_SUIT_PAS_M":
            # Conditions déclarées mais bloquées par la garde :
            # NON_DEMONTRE, pas un refus de conditions absentes.
            base["calibration_hors_echantillon"] = \
                _bloc_calibration_non_validee(
                    "garde m bloque : gradué non établi")
            base.update({
                "statut": "TLOG_NON_DEMONTRE",
                "source_reference": source[0],
                "echecs": ["garde artefact m : %s, T_log bloqué"
                           % garde["garde_m"]["statut"]],
                "raison": "garde m bloque la lecture T_log"})
            return base
    else:
        base["garde_m"] = {
            "applicable": False,
            "statut": "NON_APPLICABLE_OBSERVABLE_FLOT_DECLARE",
            "raison": "aucune série déclarée, d n'est pas estimé "
                      "par reconstruction ; déclarer colonnes.serie "
                      "pour appliquer la garde m"}
    if defauts:
        base["calibration_hors_echantillon"] = \
            _bloc_calibration_non_validee(
                "refus conditions : " + " ; ".join(defauts))
        base.update({"statut": "REFUSE_CONDITIONS_ABSENTES",
                     "raisons_refus": defauts,
                     "source_reference": source[0]})
        return base
    ln_b, ln_u = np.log(b), np.log(u)
    correction = bool((cfg.get("correction_non_lineaire") or {})
                      .get("active"))
    a_declare = (cfg.get("correction_non_lineaire") or {}).get("a")
    ref = source[1]
    libre = conditions_tlog_ajuster(
        D, ln_b, ln_u, groupes, correction=correction)
    fixe = conditions_tlog_ajuster(
        D, ln_b, ln_u, groupes, correction=correction,
        R_fixe=ref["R"], s_fixe=ref["s"],
        a_fixe=(ref.get("a") if ref.get("a") is not None
                else a_declare))
    rmse_pentes = _conditions_pentes_libres(D, ln_b, ln_u, groupes)
    ratio_libre = libre["rmse"] / max(rmse_pentes, 1e-300)
    ratio_fixe = fixe["rmse"] / max(libre["rmse"], 1e-300)
    # Jackknife par condition de R libre (linéaire seulement).
    ic_R = None
    if not correction and libre["R"] is not None:
        valeurs = []
        for g in sorted(set(groupes.tolist())):
            masque = groupes != g
            if len(set(D[masque].tolist())) >= 3:
                essai = conditions_tlog_ajuster(
                    D[masque], ln_b[masque], ln_u[masque],
                    groupes[masque])
                if essai["R"] is not None \
                        and abs(essai["s"]) >= float(
                            seuils["s_abs_min"]):
                    valeurs.append(essai["R"])
        if len(valeurs) >= 4:
            m = len(valeurs)
            se = float(np.sqrt((m - 1) * np.sum(
                (np.asarray(valeurs) - np.mean(valeurs)) ** 2)))
            ic_R = [float(libre["R"] - 1.96 * se),
                    float(libre["R"] + 1.96 * se)]
    if abs(libre["s"]) < float(seuils["s_abs_min"]):
        libre = dict(libre, R=None, R_non_identifiable=True)
    echecs = []
    if libre["R"] is None or abs(libre["s"]) < float(
            seuils["s_abs_min"]):
        echecs.append(
            "pente s libre %.4g sous le plancher %.3g : référence "
            "non identifiable, leurre sans axe possible"
            % (libre["s"], float(seuils["s_abs_min"])))
    elif abs(libre["R"] - ref["R"]) > float(
            seuils["tolerance_reference"]):
        echecs.append("R libre %.4f hors tolérance %.3g de la "
                      "référence déclarée/calibrée %.4f"
                      % (libre["R"],
                         float(seuils["tolerance_reference"]),
                         ref["R"]))
    if abs(libre["s"] - ref["s"]) > float(seuils["tolerance_pente_s"]):
        echecs.append("pente s libre %.4f hors tolérance %.3g de "
                      "%.4f" % (libre["s"],
                                float(seuils["tolerance_pente_s"]),
                                ref["s"]))
    if ratio_libre > float(
            seuils["rmse_ratio_libre_pentes_libres_max"]):
        echecs.append(
            "RMSE libre %.4f = %.2f fois les pentes libres par D "
            "(max %.3g) : le flot ne suit pas s(R-D)"
            % (libre["rmse"], ratio_libre,
               float(seuils["rmse_ratio_libre_pentes_libres_max"])))
    if ratio_fixe > float(seuils["rmse_ratio_fixe_libre_max"]):
        echecs.append("RMSE référence fixée %.2f fois le libre "
                      "(max %.3g)" % (ratio_fixe, float(
                          seuils["rmse_ratio_fixe_libre_max"])))
    tenu = not echecs
    base.update({
        "statut": (("TLOG_CONDITIONS_TENUES_MECANISME"
                    if source[0] == "mecanisme" else
                    "TLOG_EVALUE_CALIBRE_DOMAINE_NOMME")
                   if tenu else "TLOG_NON_DEMONTRE"),
        "source_reference": source[0],
        "reference_declaree_ou_calibree": ref,
        "calibration_sha256": calibration_sha256,
        "correction_non_lineaire": correction,
        "ajustement_libre": libre,
        "ajustement_reference_fixee": fixe,
        "rmse_pentes_libres_par_D": rmse_pentes,
        "rmse_ratio_libre_pentes_libres": float(ratio_libre),
        "rmse_ratio_fixe_libre": float(ratio_fixe),
        "ic95_R_jackknife_conditions": ic_R,
        "echecs": echecs,
        "n_lignes": int(len(D)),
    })
    if tenu:
        base["tension_par_dimension"] = {
            str(d): {
                "D": float(d),
                "tension": float(ref["s"] * (d - ref["R"]) * span),
                "signe": ("saturation" if d < ref["R"] else
                          "divergence" if d > ref["R"] else
                          "transition"),
                "ln_b_span": float(span)}
            for d in sorted(set(D.tolist()))}
        base["raison"] = (
            "conditions déclarées tenues, référence %s, garde-fous "
            "passés ; tension conditionnelle au mécanisme/"
            "calibration nommé, pas une loi universelle"
            % source[0])
    else:
        base["raison"] = ("conditions déclarées mais flot non "
                          "conforme aux garde-fous gelés : "
                          "T_log non démontré")
    # Statut gradué B : calibration externe seulement. Mécanisme
    # déclaré = pas une calibration hors échantillon, nommé.
    if source[0] != "calibration":
        bloc_gradue = _bloc_calibration_non_validee(
            "source mécanisme déclaré : référence déclarée, pas "
            "calibrée hors échantillon ; utiliser une calibration "
            "externe jeu A/jeu B ou --calibration-d")
    elif correction:
        bloc_gradue = _bloc_calibration_non_validee(
            "correction non linéaire active : inversion D par "
            "pente linéaire non applicable, gradué non établi",
            zero_fuite=True)
    else:
        graine = int(protocol.get("seed", seed)) + 20261228
        trajectoires = _trajectoires_inversion_D(
            D, ln_b, ln_u, groupes, ref["R"], ref["s"],
            seuils["min_echelles"], seuils["span_ln_b_min"], b=b)
        base["D_estime_trajectoires"] = trajectoires
        bloc_gradue = statut_calibration_hors_echantillon(
            tenu=tenu, zero_fuite=True, R_cal=ref["R"],
            s_cal=ref["s"], D_test=D, ln_b_test=ln_b,
            ln_u_test=ln_u, groupes_test=groupes,
            trajectoires=trajectoires,
            D_nul_moyenne=float(np.mean(
                sorted(set(D.tolist())))),
            rmse_fixe_test=fixe["rmse"],
            bootstrap_R=_bootstrap_R_grappes(
                D, ln_b, ln_u, groupes, seuils["s_abs_min"],
                graine,
                n_boot=SEUILS_CALIBRATION_HORS_ECHANTILLON[
                    "n_boot"]),
            seed=graine,
            source="calibration externe jeu A (SHA distinct du "
                   "jeu B exigé), évaluée jeu B ; bootstrap R "
                   "sur conditions B, lignes A non fournies")
    base["calibration_hors_echantillon"] = bloc_gradue
    base["statut_calibration_hors_echantillon"] = bloc_gradue[
        "statut"]
    return base


def route_tlog_conditions(argv=None):
    """Route opt-in --tlog-conditions, protocole JSON requis."""
    ap = argparse.ArgumentParser(
        description="Conditions T_log : opérateur/axe D/"
                    "multi-échelles déclarés ou calibration "
                    "externe jeu A/jeu B, refus sinon",
        allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column")
    ap.add_argument("--protocol", required=True)
    ap.add_argument("--calibration")
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    header, mat = charger_tableau(q.input)
    try:
        protocol, protocol_sha = _portes_lire_json(
            q.protocol, "protocole")
        calibration, calibration_sha = (None, None)
        if q.calibration:
            calibration, calibration_sha = _portes_lire_json(
                q.calibration, "calibration")
        input_sha = hashlib.sha256(
            pathlib.Path(q.input).read_bytes()).hexdigest()
        out = conditions_tlog(
            header, mat, protocol=protocol,
            calibration=calibration, protocol_sha256=protocol_sha,
            calibration_sha256=calibration_sha,
            input_sha256=input_sha, column=q.column)
    except (ValueError, OSError) as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["input_sha256"] = input_sha
    out["provenance"] = (
        "fichier fourni par l'appelant ; protocole et calibration "
        "externes hachés, opérateur/axe/échelles/domaine déclarés "
        "par l'appelant, aucune donnée ni référence embarquée")
    emettre(out, q.output)
    if out.get("statut") == "REFUSE_CONDITIONS_ABSENTES":
        return 2
    q_qualif = out.get("qualification") or {}
    return 0 if q_qualif.get("qualifie", True) else 2


def conditions_tlog_autotest():
    """Autotest logiciel conditions T_log, aucun verdict scientifique."""
    rng = np.random.default_rng(20261228)
    Ds = [2.0, 3.0, 3.5, 4.0, 4.5, 5.0]
    bs = [1.0, 2.0, 4.0, 8.0, 16.0, 32.0]
    lignes, cond = [], 0
    for D in Ds:
        for u0 in (0.05, 0.8):
            cond += 1
            for b in bs:
                u = u0 * b ** (4.0 - D) * float(
                    np.exp(rng.normal(0, 0.02)))
                lignes.append([D, b, u, cond])
    mat = np.asarray(lignes, dtype=float)
    header = ["D", "b", "u", "condition"]
    protocole = {
        "protocol_id": "autotest", "preenregistre": True,
        "domaine_nomme": "flot_synthetique_autotest", "seed": 3,
        "tlog_conditions": {
            "active": True, "mode": "auto",
            "colonnes": {"dimension_espace": "D", "echelle_b": "b",
                         "observable": "u", "condition": "condition"},
            "operateur": {"type": "puissance", "ordre": 4,
                          "provenance": "autotest logiciel"},
            "seuils": {"tolerance_reference": 0.05,
                       "tolerance_pente_s": 0.10}}}
    tenu = conditions_tlog(header, mat, protocol=protocole,
                           input_sha256="b" * 64, column="u")
    sans = json.loads(json.dumps(protocole))
    del sans["tlog_conditions"]["operateur"]
    refuse = conditions_tlog(header, mat, protocol=sans,
                             input_sha256="b" * 64, column="u")
    calibration = {
        "provenance": "autotest jeu A", "domaine_validite": "autotest",
        "jeu_A": {"id": "A", "sha256": "a" * 64},
        "tlog_conditions": {"reference": 4.0, "pente_s": 1.0}}
    calibre = conditions_tlog(header, mat, protocol=sans,
                              calibration=calibration,
                              input_sha256="b" * 64, column="u")
    meme_jeu = conditions_tlog(
        header, mat, protocol=sans, calibration=calibration,
        input_sha256="a" * 64, column="u")
    leurre_mat = mat.copy()
    leurre_mat[:, 2] = 0.2 * leurre_mat[:, 1] ** 0.3
    leurre = conditions_tlog(header, leurre_mat, protocol=protocole,
                             input_sha256="c" * 64, column="u")
    tests = {
        "mecanisme_tenu": tenu["statut"]
        == "TLOG_CONDITIONS_TENUES_MECANISME",
        "reference_retrouvee": abs(
            tenu["ajustement_libre"]["R"] - 4.0) <= 0.05,
        "refus_sans_conditions_ni_calibration": (
            refuse["statut"] == "REFUSE_CONDITIONS_ABSENTES"
            and refuse["tension_par_dimension"] is None),
        "calibre_hors_conditions": calibre["statut"]
        == "TLOG_EVALUE_CALIBRE_DOMAINE_NOMME",
        "meme_jeu_A_B_refuse": meme_jeu["statut"]
        == "REFUSE_CONDITIONS_ABSENTES",
        "leurre_sans_reference_non_demontre": leurre["statut"]
        == "TLOG_NON_DEMONTRE",
        "garde_m_non_applicable_nommee": tenu["garde_m"]["statut"]
        == "NON_APPLICABLE_OBSERVABLE_FLOT_DECLARE",
        "verdict_prudent_none": tenu["verdict_regime"] is None,
        "gradue_calibre_validee": calibre[
            "statut_calibration_hors_echantillon"]
        == "CALIBREE_VALIDEE_HORS_ECHANTILLON",
        "gradue_mecanisme_non_validee": tenu[
            "statut_calibration_hors_echantillon"] == "NON_VALIDEE",
        "gradue_meme_jeu_non_validee": meme_jeu[
            "statut_calibration_hors_echantillon"] == "NON_VALIDEE",
        "gradue_verrous": (
            calibre["verdict_regime"] is None
            and calibre["prediction"] == "NON_DEMONTREE"
            and "loi" not in calibre
            and "reference4" not in calibre),
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests,
            "scope": "conditions_tlog_logiciel_seulement"}
# Survie opt-in --survie — durée/événement, censure à droite.
# Réécriture propre depuis la spécification durée/événement
# (protocole gelé checkpoints/survie/PROTOCOLE_GELE_SURVIE.md),
# aucun code externe copié, aucun domaine, aucune constante
# calibrée : Kaplan-Meier, log-rank, Cox propre numpy (Efron),
# baselines KM global / exponentielle constante, métriques hors
# échantillon. Descriptif, non certifié, jamais diagnostic,
# verdict_regime None, prediction NON_DEMONTREE toujours ici.

SURVIE_N_MIN = 30
SURVIE_N_MAX = 20000
SURVIE_EVENEMENTS_MIN = 5
SURVIE_GROUPE_N_MIN = 10
SURVIE_GROUPE_FRAC_MIN = 0.05
SURVIE_EVENEMENTS_PAR_PARAMETRE = 10
SURVIE_PARAMETRES_MAX = 20


def _survie_gammaincc(a, x):
    """Gamma régularisée supérieure Q(a,x), série / fraction continue."""
    if x < 0 or a <= 0:
        return None
    if x == 0:
        return 1.0
    gln = math.lgamma(a)
    if x < a + 1.0:
        ap, somme, delta = a, 1.0 / a, 1.0 / a
        for _ in range(1000):
            ap += 1.0
            delta *= x / ap
            somme += delta
            if abs(delta) < abs(somme) * 1e-15:
                break
        return max(0.0, min(1.0, 1.0 - somme * math.exp(
            -x + a * math.log(x) - gln)))
    tiny = 1e-300
    b, c, d = x + 1.0 - a, 1.0 / tiny, 1.0 / (x + 1.0 - a)
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-15:
            break
    return max(0.0, min(1.0, math.exp(-x + a * math.log(x) - gln) * h))


def _survie_chi2_sf(x, df):
    """Survie chi2 asymptotique, nommée comme approximation."""
    if x is None or df <= 0:
        return None
    return _survie_gammaincc(df / 2.0, max(0.0, x) / 2.0)


def _survie_z(alpha):
    """Quantile normal bilatéral au niveau alpha déclaré."""
    from statistics import NormalDist
    return float(NormalDist().inv_cdf(1.0 - alpha / 2.0))


def _survie_km(durees, evenements, alpha=0.05):
    """Kaplan-Meier : table, médiane, jalons, fonction S(t)."""
    t = np.asarray(durees, dtype=float)
    e = np.asarray(evenements, dtype=int)
    temps_evt = np.sort(np.unique(t[e == 1]))
    z = _survie_z(alpha)
    table, survie, var_somme = [], 1.0, 0.0
    for tt in temps_evt:
        a_risque = int(np.sum(t >= tt))
        d = int(np.sum((t == tt) & (e == 1)))
        c = int(np.sum((t == tt) & (e == 0)))
        if a_risque > d:
            var_somme += d / (a_risque * (a_risque - d))
        survie *= 1.0 - d / a_risque
        if 0.0 < survie < 1.0 and var_somme > 0:
            sigma = math.sqrt(var_somme) / abs(math.log(survie))
            bas = survie ** math.exp(z * sigma)
            haut = survie ** math.exp(-z * sigma)
        elif survie == 0.0:
            bas, haut = 0.0, None
        else:
            bas, haut = survie, survie
        table.append({
            "temps": float(tt), "a_risque": a_risque,
            "evenements": d, "censures": c, "survie": float(survie),
            "ic_bas": _fini_ou_none(bas), "ic_haut": _fini_ou_none(haut),
            "queue_fragile_moins_10_a_risque": bool(a_risque < 10)})
    mediane = next((r["temps"] for r in table if r["survie"] <= 0.5),
                   None)

    def s_a(x):
        """S(x) en escalier, None au-delà du suivi maximal."""
        if x > float(np.max(t)):
            return None
        s = 1.0
        for r in table:
            if r["temps"] <= x:
                s = r["survie"]
            else:
                break
        return float(s)

    jalons = []
    if len(temps_evt):
        for q in (0.25, 0.5, 0.75):
            tq = float(np.quantile(t[e == 1], q))
            jalons.append({
                "quantile_durees_evenement": q, "temps": tq,
                "survie": s_a(tq),
                "a_risque": int(np.sum(t >= tq)),
                "queue_fragile_moins_10_a_risque":
                    bool(np.sum(t >= tq) < 10)})
    return {"table": table, "mediane": mediane,
            "mediane_statut": ("atteinte" if mediane is not None else
                               "non_atteinte_dans_le_suivi_observe"),
            "jalons_quantiles_evenement": jalons,
            "n": int(len(t)), "evenements": int(np.sum(e)),
            "censures": int(np.sum(1 - e)),
            "suivi_max": float(np.max(t)) if len(t) else None,
            "_s_a": s_a}


def _survie_rmst(km, tau):
    """Aire sous KM jusqu'à tau, sans extrapolation."""
    if tau is None or tau > km["suivi_max"]:
        return None
    aire, t_prec, s_prec = 0.0, 0.0, 1.0
    for r in km["table"]:
        if r["temps"] > tau:
            break
        aire += s_prec * (r["temps"] - t_prec)
        t_prec, s_prec = r["temps"], r["survie"]
    return float(aire + s_prec * (tau - t_prec))


def _survie_logrank(durees, evenements, groupes):
    """Log-rank k groupes : chi2 asymptotique, aucun verdict codé."""
    t = np.asarray(durees, dtype=float)
    e = np.asarray(evenements, dtype=int)
    modalites = sorted(set(groupes))
    k = len(modalites)
    idx = np.array([modalites.index(g) for g in groupes])
    temps_evt = np.sort(np.unique(t[e == 1]))
    n_g = np.zeros((k, len(temps_evt)))
    d_g = np.zeros((k, len(temps_evt)))
    for j in range(k):
        t_g = np.sort(t[idx == j])
        n_g[j] = len(t_g) - np.searchsorted(t_g, temps_evt,
                                            side="left")
        evt_g = t[(idx == j) & (e == 1)]
        pos = np.searchsorted(temps_evt, evt_g)
        np.add.at(d_g[j], pos, 1.0)
    n_r = n_g.sum(axis=0)
    d = d_g.sum(axis=0)
    valide = (n_r > 1) & (d > 0)
    n_g, d_g, n_r, d = n_g[:, valide], d_g[:, valide], \
        n_r[valide], d[valide]
    u = np.sum(d_g - d[None, :] * n_g / n_r[None, :], axis=1)
    facteur = d * (n_r - d) / (n_r ** 2 * (n_r - 1))
    v = np.diag(np.sum(facteur[None, :] * n_r[None, :] * n_g,
                       axis=1)) \
        - (n_g * facteur[None, :]) @ n_g.T
    u_red, v_red = u[:-1], v[:-1, :-1]
    try:
        chi2 = float(u_red @ np.linalg.solve(v_red, u_red))
    except np.linalg.LinAlgError:
        return None
    if not math.isfinite(chi2) or chi2 < 0:
        return None
    return {"statistique_chi2": chi2, "degres_liberte": k - 1,
            "p_asymptotique": _survie_chi2_sf(chi2, k - 1),
            "observes_moins_attendus": {
                modalites[j]: float(u[j]) for j in range(k)},
            "lecture": "association seulement, pas causalite, "
                       "aucun verdict d'effet au seuil"}


def _survie_cox(durees, evenements, X, noms, alpha=0.05):
    """Cox PH propre numpy : Newton, Efron, Breslow, Schoenfeld.

    Retourne dict ou None (abstention nommée par l'appelant).
    X standardisé en interne, coefficients par unité d'origine.
    """
    t = np.asarray(durees, dtype=float)
    e = np.asarray(evenements, dtype=int)
    X = np.asarray(X, dtype=float)
    n, p = X.shape
    moyennes, ecarts = X.mean(axis=0), X.std(axis=0)
    if np.any(ecarts <= 0) or not np.isfinite(X).all():
        return None
    Z = (X - moyennes) / ecarts
    ordre = np.argsort(-t, kind="stable")
    t_s, e_s, Z_s = t[ordre], e[ordre], Z[ordre]
    temps_evt = np.sort(np.unique(t[e == 1]))[::-1]
    # Bornes des ensembles à risque dans l'ordre décroissant.
    bornes = {float(tt): int(np.sum(t >= tt)) for tt in temps_evt}
    morts = {float(tt): np.flatnonzero((t_s == tt) & (e_s == 1))
             for tt in temps_evt}

    def loglik_grad_hess(beta):
        eta = np.clip(Z_s @ beta, -60.0, 60.0)
        w = np.exp(eta)
        cw = np.cumsum(w)
        cwx = np.cumsum(w[:, None] * Z_s, axis=0)
        cwxx = np.cumsum(w[:, None, None] * Z_s[:, :, None]
                         * Z_s[:, None, :], axis=0)
        ll, grad, hess = 0.0, np.zeros(p), np.zeros((p, p))
        for tt in temps_evt:
            b = bornes[float(tt)] - 1
            dm = morts[float(tt)]
            d = len(dm)
            ll += float(np.sum(eta[dm]))
            grad += np.sum(Z_s[dm], axis=0)
            w_d = float(np.sum(w[dm]))
            wx_d = np.sum(w[dm, None] * Z_s[dm], axis=0)
            wxx_d = np.sum(w[dm, None, None] * Z_s[dm, :, None]
                           * Z_s[dm, None, :], axis=0)
            for l in range(d):
                frac = l / d
                denom = cw[b] - frac * w_d
                moy = (cwx[b] - frac * wx_d) / denom
                cov = (cwxx[b] - frac * wxx_d) / denom \
                    - np.outer(moy, moy)
                ll -= math.log(denom)
                grad -= moy
                hess -= cov
        return ll, grad, hess

    beta = np.zeros(p)
    ll, grad, hess = loglik_grad_hess(beta)
    converge = False
    for _ in range(100):
        try:
            pas = np.linalg.solve(-hess, grad)
        except np.linalg.LinAlgError:
            return None
        if not np.isfinite(pas).all():
            return None
        facteur = 1.0
        for _ in range(50):
            candidat = beta + facteur * pas
            if np.max(np.abs(candidat)) > 20.0:
                return None  # séparation probable, abstention
            ll_c, grad_c, hess_c = loglik_grad_hess(candidat)
            if math.isfinite(ll_c) and ll_c >= ll - 1e-9:
                break
            facteur /= 2.0
        else:
            return None
        delta = np.max(np.abs(candidat - beta))
        beta, ll, grad, hess = candidat, ll_c, grad_c, hess_c
        # Gradient somme sur les evenements : plateau flottant
        # ~1e-6 observe, seuil 1e-4 + pas beta standardise 1e-8.
        if delta < 1e-8 and np.max(np.abs(grad)) < 1e-4:
            converge = True
            break
    if not converge:
        return None
    try:
        cov_beta = np.linalg.inv(-hess)
    except np.linalg.LinAlgError:
        return None
    se_std = np.sqrt(np.maximum(np.diag(cov_beta), 0.0))
    z = _survie_z(alpha)
    parametres = []
    for j, nom in enumerate(noms):
        b_orig = float(beta[j] / ecarts[j])
        se_orig = float(se_std[j] / ecarts[j])
        parametres.append({
            "parametre": nom, "beta_par_unite_origine": b_orig,
            "erreur_type": se_orig,
            "rapport_risque": float(math.exp(b_orig)),
            "ic_bas": float(math.exp(b_orig - z * se_orig)),
            "ic_haut": float(math.exp(b_orig + z * se_orig)),
            "z_wald": _fini_ou_none(b_orig / se_orig)
            if se_orig > 0 else None})
    # Hazard de base de Breslow (covariables à leur moyenne).
    eta = np.clip(Z @ beta, -60.0, 60.0)
    w = np.exp(eta)
    base, cumul = [], 0.0
    for tt in np.sort(np.unique(t[e == 1])):
        d = int(np.sum((t == tt) & (e == 1)))
        denom = float(np.sum(w[t >= tt]))
        cumul += d / denom
        base.append({"temps": float(tt),
                     "hazard_cumule_base": float(cumul),
                     "survie_base_moyenne_covariables":
                         float(math.exp(-cumul))})
    # Schoenfeld mis à l'échelle, approximation nommée.
    residus, temps_res = [], []
    for tt in np.sort(np.unique(t[e == 1])):
        risque = t >= tt
        moy = np.sum(w[risque, None] * Z[risque], axis=0) \
            / np.sum(w[risque])
        for i in np.flatnonzero((t == tt) & (e == 1)):
            residus.append(Z[i] - moy)
            temps_res.append(tt)
    residus = np.asarray(residus)
    m = len(residus)
    echelles = beta[None, :] + m * (residus @ cov_beta.T)
    rangs = np.argsort(np.argsort(temps_res)).astype(float)
    tests_ph, chi2_global = [], 0.0
    for j, nom in enumerate(noms):
        if np.std(echelles[:, j]) == 0:
            rho, chi2_j = 0.0, 0.0
        else:
            rho = float(np.corrcoef(echelles[:, j], rangs)[0, 1])
            chi2_j = float((m - 1) * rho ** 2)
        chi2_global += chi2_j
        tests_ph.append({"parametre": nom,
                         "correlation_rang_temps": rho,
                         "chi2_approx": chi2_j,
                         "p_approx": _survie_chi2_sf(chi2_j, 1)})
    p_global = _survie_chi2_sf(chi2_global, p)
    return {"parametres": parametres, "log_vraisemblance_partielle":
            float(ll), "n": int(n), "evenements": int(np.sum(e)),
            "egalites": "Efron", "hazard_base": "Breslow",
            "table_base": base,
            "schoenfeld": {
                "par_parametre": tests_ph,
                "chi2_global_approx": float(chi2_global),
                "degres_liberte": p, "p_global_approx": p_global,
                "methode": "residus de Schoenfeld mis a l'echelle, "
                           "correlation au rang du temps, "
                           "approximation chi2 nommee"},
            "risques_proportionnels_non_tenus_au_seuil_declare":
                bool(p_global is not None and p_global < alpha),
            "_beta_std": beta, "_moyennes": moyennes,
            "_ecarts": ecarts, "_base": base}


def _survie_risque_et_survie(cox, X, horizon):
    """Risque relatif et S(horizon|x) depuis un Cox entraîné."""
    X = np.asarray(X, dtype=float)
    Z = (X - cox["_moyennes"]) / cox["_ecarts"]
    eta = np.clip(Z @ cox["_beta_std"], -60.0, 60.0)
    risque = np.exp(eta)
    h0 = 0.0
    for r in cox["_base"]:
        if r["temps"] <= horizon:
            h0 = r["hazard_cumule_base"]
        else:
            break
    return risque, np.exp(-h0 * risque)


def _survie_concordance(durees, evenements, risques, seed=0):
    """Concordance de Harrell, définition des paires nommée."""
    t = np.asarray(durees, dtype=float)
    e = np.asarray(evenements, dtype=int)
    r = np.asarray(risques, dtype=float)
    n = len(t)
    if n <= 4000:
        evt = np.flatnonzero(e == 1)
        score, total = 0.0, 0
        for debut in range(0, len(evt), 256):
            bloc = evt[debut:debut + 256]
            comparable = t[None, :] > t[bloc, None]
            score += float(np.sum(comparable
                                  & (r[bloc, None] > r[None, :])))
            score += 0.5 * float(np.sum(comparable
                                        & (r[bloc, None]
                                           == r[None, :])))
            total += int(np.sum(comparable))
        if not total:
            return None, 0
        return float(score / total), total
    rng = np.random.default_rng(seed)
    evt = np.flatnonzero(e == 1)
    paires = []
    for _ in range(2000000):
        i = int(rng.choice(evt))
        j = int(rng.integers(0, n))
        if t[j] > t[i]:
            paires.append((i, j))
    if not paires:
        return None, 0
    score = 0.0
    for i, j in paires:
        score += 1.0 if r[i] > r[j] else 0.5 if r[i] == r[j] else 0.0
    return float(score / len(paires)), len(paires)


def _survie_brier_ipcw(t_test, e_test, s_pred, km_censure_train,
                       horizon):
    """Brier IPCW (Graf) à l'horizon, G estimé sur l'apprentissage."""
    def g_a(x, strict=False):
        s = 1.0
        for r in km_censure_train["table"]:
            if r["temps"] < x or (not strict and r["temps"] <= x):
                s = r["survie"]
            else:
                break
        return s
    g_h = g_a(horizon)
    if g_h < 0.05:
        return None
    total = 0.0
    for ti, ei, si in zip(t_test, e_test, s_pred):
        if ti <= horizon and ei == 1:
            g = g_a(ti, strict=True)
            if g < 0.05:
                return None
            total += (0.0 - si) ** 2 / g
        elif ti > horizon:
            total += (1.0 - si) ** 2 / g_h
        # censuré avant horizon : terme IPCW nul, dénominateur n
    return float(total / len(t_test))


def _survie_qualifier(header, lignes, duree, evenement, groupe,
                      id_col, covariables):
    """Qualification avant mesure : raisons ou données parsées."""
    raisons = []
    roles = [duree, evenement] + ([groupe] if groupe else []) \
        + ([id_col] if id_col else []) + list(covariables)
    if len(set(roles)) != len(roles):
        raisons.append("colonnes_declarees_reutilisees_pour_deux_roles")
    for col in roles:
        if col not in header:
            raisons.append("colonne_declaree_absente:%s" % col)
    if raisons:
        return raisons, None
    idx = {c: header.index(c) for c in roles}
    n = len(lignes)
    if n < SURVIE_N_MIN:
        raisons.append("n_inferieur_au_minimum:%d<%d"
                       % (n, SURVIE_N_MIN))
    if n > SURVIE_N_MAX:
        raisons.append("n_superieur_au_maximum_calcul:%d>%d"
                       % (n, SURVIE_N_MAX))
    durees, evenements, groupes, ids = [], [], [], []
    X = [[] for _ in covariables]
    vus_id, lignes_vues, doublons_lignes = set(), set(), 0
    for num, ligne in enumerate(lignes, start=2):
        if not ligne or all(not c.strip() for c in ligne):
            raisons.append("ligne_vide_non_compactee:%d" % num)
            continue
        if len(ligne) != len(header):
            raisons.append("colonnes_incoherentes_ligne:%d" % num)
            continue
        cellules = {c: ligne[idx[c]].strip() for c in roles}
        if any(v == "" for v in cellules.values()):
            raisons.append("cellule_requise_vide_ligne:%d" % num)
            continue
        cle = tuple(cellules[c] for c in roles)
        if cle in lignes_vues:
            doublons_lignes += 1
        lignes_vues.add(cle)
        try:
            d = float(cellules[duree])
            if not math.isfinite(d):
                raise ValueError
        except ValueError:
            raisons.append("duree_non_numerique_ou_non_finie_ligne:%d"
                           % num)
            continue
        if d < 0:
            raisons.append("duree_negative_ligne:%d" % num)
            continue
        try:
            ev = float(cellules[evenement])
        except ValueError:
            ev = None
        if ev not in (0.0, 1.0):
            raisons.append("evenement_hors_0_1_ligne:%d" % num)
            continue
        if id_col:
            if cellules[id_col] in vus_id:
                raisons.append("doublon_id:%s" % cellules[id_col])
                continue
            vus_id.add(cellules[id_col])
            ids.append(cellules[id_col])
        cov_ok = True
        for j, col in enumerate(covariables):
            try:
                v = float(cellules[col])
                if not math.isfinite(v):
                    raise ValueError
            except ValueError:
                raisons.append(
                    "covariable_non_numerique_ou_non_finie:%s_ligne:%d"
                    % (col, num))
                cov_ok = False
                break
            X[j].append(v)
        if not cov_ok:
            for j in range(len(covariables)):
                if len(X[j]) > len(durees):
                    X[j].pop()
            continue
        durees.append(d)
        evenements.append(int(ev))
        if groupe:
            groupes.append(cellules[groupe])
    if raisons:
        return sorted(set(raisons))[:50], None
    durees = np.asarray(durees, dtype=float)
    evenements = np.asarray(evenements, dtype=int)
    if int(np.sum(evenements)) < SURVIE_EVENEMENTS_MIN:
        raisons.append("evenements_inferieurs_au_minimum:%d<%d"
                       % (int(np.sum(evenements)),
                          SURVIE_EVENEMENTS_MIN))
    for j, col in enumerate(covariables):
        if float(np.std(X[j])) == 0.0:
            raisons.append("covariable_constante_refusee:%s" % col)
    modalites = sorted(set(groupes)) if groupe else []
    if groupe and len(modalites) < 2:
        raisons.append("groupe_moins_de_2_modalites")
    if raisons:
        return raisons, None
    details = {
        "n": int(n), "evenements": int(np.sum(evenements)),
        "censures_droite": int(np.sum(1 - evenements)),
        "taux_censure": float(np.mean(1 - evenements)),
        "durees_zero": int(np.sum(durees == 0)),
        "doublons_lignes_exactes_declares": int(doublons_lignes),
        "doublons_individus": ("verifies_par_id_aucun"
                               if id_col else
                               "non_verifiables_sans_id_declare"),
        "modalites_groupe": modalites,
        "censure": "a_droite_explicite_evenement_0",
        "hypothese_censure_independante":
            "declaree_non_verifiable_par_la_route",
        "hors_perimetre": ["censure_gauche_intervalle",
                           "risques_concurrents", "entree_tardive",
                           "evenements_recurrents"]}
    data = {"durees": durees, "evenements": evenements,
            "groupes": groupes if groupe else None,
            "X_cov": (np.asarray(X, dtype=float).T
                      if covariables else None),
            "details": details}
    return [], data


def _survie_matrice_modele(data, covariables, groupe_dans_cox,
                           modalites_ref=None):
    """Matrice Cox : covariables + indicatrices groupe si demandé."""
    blocs, noms = [], []
    if data["X_cov"] is not None:
        blocs.append(data["X_cov"])
        noms.extend(covariables)
    reference = None
    if groupe_dans_cox and data["groupes"] is not None:
        modalites = modalites_ref or sorted(set(data["groupes"]))
        reference = modalites[0]
        for mod in modalites[1:]:
            blocs.append(np.array(
                [1.0 if g == mod else 0.0
                 for g in data["groupes"]])[:, None])
            noms.append("groupe[%s vs %s]" % (mod, reference))
    if not blocs:
        return None, [], reference
    return np.hstack(blocs), noms, reference


def _survie_analyser(data, covariables=(), groupe_dans_cox=False,
                     alpha=0.05, horizon=None, tau=None, folds=5,
                     n_perm=0, seed=0, exchangeability="undeclared"):
    """Analyse descriptive complète depuis données qualifiées."""
    t, e = data["durees"], data["evenements"]
    groupes = data["groupes"]
    n = len(t)
    km_global = _survie_km(t, e, alpha)
    tau_eff = float(tau) if tau is not None else float(
        np.max(t[e == 1]))
    sortie = {
        "version": VERSION, "route": "--survie",
        "statut": "SURVIE_DESCRIPTIVE_NON_CERTIFIEE",
        "certification": "NON_CERTIFIE", "diagnostic": None,
        "verdict_regime": None, "prediction": "NON_DEMONTREE",
        "prediction_raison": "aucune porte hors echantillon a "
                             "domaine nomme dans cette route",
        "qualification": {"qualifie": True, **data["details"]},
        "alpha_intervalles": alpha,
        "kaplan_meier_global": {
            k: v for k, v in km_global.items() if not k.startswith("_")},
        "rmst": {"tau": tau_eff,
                 "tau_source": ("declare" if tau is not None else
                                "plus_grand_temps_evenement_observe"),
                 "valeur": _survie_rmst(km_global, tau_eff)},
        "baseline_exponentielle_constante": {
            "hazard": float(np.sum(e) / np.sum(t)) if np.sum(t) > 0
            else None,
            "lecture": "evenements_par_personne_temps, baseline "
                       "simple, pas un modele retenu"},
    }
    # Groupes : KM par modalité, anti-bord nommé.
    seuil_groupe = max(SURVIE_GROUPE_N_MIN,
                       int(math.ceil(SURVIE_GROUPE_FRAC_MIN * n)))
    groupes_qualifies = True
    if groupes is not None:
        par_groupe = {}
        for mod in sorted(set(groupes)):
            m = np.array([g == mod for g in groupes])
            km_g = _survie_km(t[m], e[m], alpha)
            petit = bool(np.sum(m) < seuil_groupe
                         or np.sum(e[m]) < SURVIE_EVENEMENTS_MIN)
            groupes_qualifies = groupes_qualifies and not petit
            par_groupe[mod] = {
                "n": int(np.sum(m)),
                "evenements": int(np.sum(e[m])),
                "petit_groupe_anti_bord": petit,
                "seuil_anti_bord_n": seuil_groupe,
                "kaplan_meier": {k: v for k, v in km_g.items()
                                 if not k.startswith("_")},
                "rmst_tau_commun": _survie_rmst(km_g, tau_eff)}
        sortie["par_groupe"] = par_groupe
        if groupes_qualifies:
            lr = _survie_logrank(t, e, groupes)
            if lr is None:
                sortie["logrank"] = {
                    "statut": "ABSTENTION_LOG_RANK_NON_ESTIMABLE"}
            else:
                if n_perm > 0:
                    if exchangeability != "iid":
                        lr["permutation"] = {
                            "statut": "NON_CALCULEE_SANS_IID_DECLARE"}
                    else:
                        rng = np.random.default_rng(seed)
                        etiquettes = np.asarray(groupes)
                        depasse = 0
                        for _ in range(n_perm):
                            perm = rng.permutation(etiquettes)
                            lr_p = _survie_logrank(
                                t, e, list(perm))
                            if lr_p and lr_p["statistique_chi2"] \
                                    >= lr["statistique_chi2"]:
                                depasse += 1
                        lr["permutation"] = {
                            "n_perm": int(n_perm), "seed": int(seed),
                            "p_permutation": (1 + depasse)
                            / (1 + n_perm),
                            "echangeabilite": "iid_declaree"}
                sortie["logrank"] = {"statut": "CALCULE", **lr}
        else:
            sortie["logrank"] = {
                "statut": "ABSTENTION_PETIT_GROUPE_ANTI_BORD",
                "seuil_anti_bord_n": seuil_groupe,
                "lecture": "KM par groupe descriptif etiquete, "
                           "aucun test sur groupe trop petit"}
    # Cox seulement si paramètres demandés explicitement.
    X, noms, reference = _survie_matrice_modele(
        data, list(covariables),
        groupe_dans_cox and groupes_qualifies)
    cox = None
    if groupe_dans_cox and groupes is not None \
            and not groupes_qualifies:
        sortie["cox"] = {
            "statut": "ABSTENTION_PETIT_GROUPE_ANTI_BORD"}
    elif X is None:
        sortie["cox"] = {
            "statut": "NON_DEMANDE",
            "lecture": "aucune covariable declaree et groupe non "
                       "entre dans Cox sans --groupe-dans-cox"}
    elif X.shape[1] > SURVIE_PARAMETRES_MAX:
        sortie["cox"] = {"statut": "ABSTENTION_TROP_DE_PARAMETRES",
                         "parametres": int(X.shape[1])}
    elif int(np.sum(e)) < SURVIE_EVENEMENTS_PAR_PARAMETRE * X.shape[1]:
        sortie["cox"] = {
            "statut": "ABSTENTION_EVENEMENTS_PAR_PARAMETRE",
            "evenements": int(np.sum(e)),
            "parametres": int(X.shape[1]),
            "garde": "evenements >= 10 par parametre, garde "
                     "descriptive classique, provenance nommee, "
                     "pas une constante de domaine"}
    else:
        cox = _survie_cox(t, e, X, noms, alpha)
        if cox is None:
            sortie["cox"] = {
                "statut": "ABSTENTION_COX_NON_CONVERGE_OU_SEPARATION"}
        else:
            sortie["cox"] = {
                "statut": "CALCULE",
                "reference_groupe": reference,
                **{k: v for k, v in cox.items()
                   if not k.startswith("_")},
                "lecture": "rapports de risque descriptifs, non "
                           "certifies, jamais diagnostic ; si "
                           "risques proportionnels non tenus, "
                           "moyenne temporelle descriptive"}
    # Hors échantillon : plis stratifiés événement.
    sortie["hors_echantillon"] = _survie_hors_echantillon(
        data, list(covariables),
        groupe_dans_cox and groupes_qualifies, alpha, horizon,
        folds, seed)
    return sortie


def _survie_hors_echantillon(data, covariables, groupe_dans_cox,
                             alpha, horizon, folds, seed):
    """Concordance + Brier IPCW modèle vs baselines, mêmes plis."""
    t, e = data["durees"], data["evenements"]
    n = len(t)
    rng = np.random.default_rng(seed)
    plis = [[] for _ in range(folds)]
    for classe in (0, 1):
        idx = np.flatnonzero(e == classe)
        rng.shuffle(idx)
        for k, part in enumerate(np.array_split(idx, folds)):
            plis[k].extend(part.tolist())
    risques_oos = np.full(n, np.nan)
    brier = {"modele_cox": [], "baseline_km_global": [],
             "baseline_exponentielle": []}
    poids = []
    horizons, plis_ok, abstentions = [], 0, []
    for k in range(folds):
        test = np.array(sorted(plis[k]), dtype=int)
        train = np.array([i for i in range(n) if i not in set(plis[k])],
                         dtype=int)
        if not len(test) or np.sum(e[train]) < SURVIE_EVENEMENTS_MIN:
            abstentions.append("pli_%d_sans_evenements" % k)
            continue
        h = float(horizon) if horizon is not None else float(
            np.median(t[train][e[train] == 1]))
        horizons.append(h)
        km_train = _survie_km(t[train], e[train], alpha)
        km_cens = _survie_km(t[train], 1 - e[train], alpha)
        s_base = km_train["_s_a"](h)
        lam = np.sum(e[train]) / np.sum(t[train]) \
            if np.sum(t[train]) > 0 else None
        s_exp = float(math.exp(-lam * h)) if lam else None
        if s_base is None or s_exp is None:
            abstentions.append("pli_%d_horizon_hors_support" % k)
            continue
        b_km = _survie_brier_ipcw(
            t[test], e[test], np.full(len(test), s_base), km_cens, h)
        b_exp = _survie_brier_ipcw(
            t[test], e[test], np.full(len(test), s_exp), km_cens, h)
        if b_km is None or b_exp is None:
            abstentions.append("pli_%d_brier_queue_censure" % k)
            continue
        # Modèle du pli, entraîné sur l'apprentissage seulement.
        sous = {"durees": t[train], "evenements": e[train],
                "groupes": ([data["groupes"][i] for i in train]
                            if data["groupes"] else None),
                "X_cov": (data["X_cov"][train]
                          if data["X_cov"] is not None else None)}
        modalites = sorted(set(data["groupes"])) \
            if data["groupes"] else None
        X_train, noms, _ = _survie_matrice_modele(
            sous, covariables, groupe_dans_cox, modalites)
        b_mod = None
        if X_train is not None and int(np.sum(e[train])) >= \
                SURVIE_EVENEMENTS_PAR_PARAMETRE * X_train.shape[1]:
            cox = _survie_cox(t[train], e[train], X_train, noms,
                              alpha)
            if cox is not None:
                sous_test = {
                    "groupes": ([data["groupes"][i] for i in test]
                                if data["groupes"] else None),
                    "X_cov": (data["X_cov"][test]
                              if data["X_cov"] is not None else None)}
                X_test, _, _ = _survie_matrice_modele(
                    sous_test, covariables, groupe_dans_cox,
                    modalites)
                risque, s_pred = _survie_risque_et_survie(
                    cox, X_test, h)
                risques_oos[test] = risque
                b_mod = _survie_brier_ipcw(
                    t[test], e[test], s_pred, km_cens, h)
        brier["baseline_km_global"].append(b_km * len(test))
        brier["baseline_exponentielle"].append(b_exp * len(test))
        if b_mod is not None:
            brier["modele_cox"].append(b_mod * len(test))
        poids.append(len(test))
        plis_ok += 1
    if not plis_ok:
        return {"statut": "ABSTENTION_AUCUN_PLI_ESTIMABLE",
                "abstentions": abstentions,
                "prediction": "NON_DEMONTREE"}
    total_poids = float(sum(poids))
    resultat = {
        "statut": "CALCULE", "plis": int(folds),
        "plis_estimes": plis_ok, "abstentions": abstentions,
        "seed": int(seed), "stratification": "evenement",
        "horizon": (float(horizon) if horizon is not None else None),
        "horizon_source": ("declare" if horizon is not None else
                           "mediane_durees_evenement_pli_"
                           "apprentissage_sans_fuite"),
        "horizons_par_pli": horizons,
        "brier_ipcw": {
            "baseline_km_global":
                float(sum(brier["baseline_km_global"]) / total_poids),
            "baseline_exponentielle":
                float(sum(brier["baseline_exponentielle"])
                      / total_poids),
            "modele_cox": (float(sum(brier["modele_cox"])
                                 / total_poids)
                           if len(brier["modele_cox"]) == plis_ok
                           else None),
            "lecture": "plus bas meilleur, meme horizon memes "
                       "plis, G de censure sur apprentissage"},
        "prediction": "NON_DEMONTREE"}
    masque = np.isfinite(risques_oos)
    if np.sum(masque) >= SURVIE_N_MIN and np.sum(e[masque]) >= 5:
        conc, paires = _survie_concordance(
            t[masque], e[masque], risques_oos[masque], seed)
        resultat["concordance_harrell_hors_echantillon"] = {
            "valeur": conc, "paires_comparables": paires,
            "definition_paires": "i evenement, duree_j > duree_i, "
                                 "egalite de risque compte 0,5",
            "n_avec_risque": int(np.sum(masque))}
    else:
        resultat["concordance_harrell_hors_echantillon"] = {
            "valeur": None,
            "statut": "NON_APPLICABLE_SANS_MODELE_A_RISQUE"}
    return resultat


def route_survie(argv=None):
    """Route opt-in --survie, contrat en gouvernance."""
    ap = argparse.ArgumentParser(
        description="Survie duree/evenement opt-in : KM, log-rank, "
                    "Cox propre, baselines, hors echantillon ; "
                    "descriptif non certifie, jamais diagnostic",
        allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--duree", required=True)
    ap.add_argument("--evenement", required=True)
    ap.add_argument("--groupe")
    ap.add_argument("--id")
    ap.add_argument("--covariables")
    ap.add_argument("--groupe-dans-cox", action="store_true")
    ap.add_argument("--horizon", type=float)
    ap.add_argument("--tau", type=float)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--n-perm", type=int, default=0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--exchangeability", default="undeclared",
                    choices=["undeclared", "iid"])
    ap.add_argument("--output")
    q = ap.parse_args(argv)
    covariables = [c.strip() for c in q.covariables.split(",")
                   if c.strip()] if q.covariables else []
    refus = []
    if not (0.0 < q.alpha < 1.0):
        refus.append("alpha_hors_0_1")
    if not (2 <= q.folds <= 20):
        refus.append("folds_hors_2_20")
    if not (0 <= q.n_perm <= 100000):
        refus.append("n_perm_hors_0_100000")
    if q.n_perm > 0 and q.exchangeability != "iid":
        refus.append("permutation_sans_echangeabilite_iid_declaree")
    if q.groupe_dans_cox and not q.groupe:
        refus.append("groupe_dans_cox_sans_groupe_declare")
    try:
        with open(q.input, newline="", encoding="utf-8-sig") as f:
            lignes = list(csv.reader(f, strict=True))
    except (OSError, UnicodeDecodeError, csv.Error) as exc:
        refus.append("lecture_csv:%s" % exc)
        lignes = []
    header, corps = (lignes[0], lignes[1:]) if lignes else ([], [])
    if lignes and (not header or not all(h.strip() for h in header)
                   or len(set(header)) != len(header)):
        refus.append("entete_duplique_vide_ou_invalide")
    if len(lignes) < 2:
        refus.append("csv_trop_court")
    data = None
    if not refus:
        raisons, data = _survie_qualifier(
            header, corps, q.duree, q.evenement, q.groupe, q.id,
            covariables)
        refus.extend(raisons)
    if data is not None:
        suivi_max = float(np.max(data["durees"]))
        if q.horizon is not None and q.horizon > suivi_max:
            refus.append("horizon_hors_support_observe")
        if q.tau is not None and q.tau > suivi_max:
            refus.append("tau_hors_support_observe")
    input_sha = None
    try:
        input_sha = hashlib.sha256(
            pathlib.Path(q.input).read_bytes()).hexdigest()
    except OSError:
        pass
    if refus:
        out = {"version": VERSION, "route": "--survie",
               "statut": "NON_QUALIFIE", "qualifie": False,
               "qualification": {"qualifie": False,
                                 "raisons": refus},
               "raisons": refus, "source": q.input,
               "input_sha256": input_sha,
               "verdict_regime": None,
               "prediction": "NON_DEMONTREE",
               "diagnostic": None, "certification": "NON_CERTIFIE"}
        emettre(out, q.output)
        return 2
    out = _survie_analyser(
        data, covariables=covariables,
        groupe_dans_cox=q.groupe_dans_cox, alpha=q.alpha,
        horizon=q.horizon, tau=q.tau, folds=q.folds,
        n_perm=q.n_perm, seed=q.seed,
        exchangeability=q.exchangeability)
    out["source"] = q.input
    out["input_sha256"] = input_sha
    out["colonnes_declarees"] = {
        "duree": q.duree, "evenement": q.evenement,
        "groupe": q.groupe, "id": q.id,
        "covariables": covariables,
        "groupe_dans_cox": bool(q.groupe_dans_cox)}
    out["provenance"] = (
        "fichier fourni par l'appelant, hache ; nature des lignes "
        "et unite de duree a declarer par l'appelant, aucune "
        "donnee ni constante de domaine embarquee ; censure a "
        "droite explicite, hypothese d'independance declaree non "
        "verifiable")
    emettre(out, q.output)
    return 0


def survie_autotest():
    """Autotest logiciel survie, aucun verdict scientifique."""
    km = _survie_km([1, 2, 2, 3, 4, 5, 5, 6],
                    [1, 1, 0, 1, 0, 1, 1, 0])
    s = [r["survie"] for r in km["table"]]
    rng = np.random.default_rng(20261228)
    n = 300
    groupe = np.array(["a"] * 150 + ["b"] * 150)
    taux = np.where(groupe == "a", 0.03, 0.01)
    t_evt = rng.exponential(1.0 / taux)
    t_cens = rng.uniform(0, 120, n)
    durees = np.minimum(t_evt, t_cens)
    evenements = (t_evt <= t_cens).astype(int)
    data = {"durees": durees, "evenements": evenements,
            "groupes": list(groupe), "X_cov": None,
            "details": {"n": n}}
    out = _survie_analyser(data, groupe_dans_cox=True, folds=5,
                           seed=0)
    hr = out["cox"]["parametres"][0]["rapport_risque"] \
        if out["cox"]["statut"] == "CALCULE" else None
    raisons, _ = _survie_qualifier(
        ["id", "d", "e"], [["1", "5", "1"], ["1", "6", "0"]],
        "d", "e", None, "id", [])
    tests = {
        "km_main_exact": bool(
            len(s) == 4 and abs(s[0] - 0.875) < 1e-12
            and abs(s[1] - 0.75) < 1e-12
            and abs(s[2] - 0.6) < 1e-12
            and abs(s[3] - 0.2) < 1e-12
            and km["mediane"] == 5.0),
        "cox_hr_direction": bool(hr is not None and 0.15 < hr < 0.6),
        "logrank_calcule": out["logrank"]["statut"] == "CALCULE",
        "hors_echantillon_present":
            out["hors_echantillon"]["statut"] == "CALCULE",
        "doublon_id_refuse": any("doublon_id" in r for r in raisons),
        "verdict_prudent": out["verdict_regime"] is None
        and out["prediction"] == "NON_DEMONTREE"
        and out["diagnostic"] is None,
        "chi2_sf_connu": abs(_survie_chi2_sf(3.8414588, 1)
                             - 0.05) < 1e-6,
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests, "scope": "survie_logiciel_seulement"}
# Calibration auto de D opt-in — le code calibre lui-même la
# référence de dimension, formule sœur de T_log, sans
# calibration externe fournie et sans référence figée.
# Tension : T_log(D,b) = s·(D−R)·ln b.
# Flot : ln u = c_condition + s·(R−D)·ln b.
# Calibration inverse sur le bloc A déclaré seulement :
# ln u = c + alpha·ln b + beta·D·ln b, s = −beta, R = alpha/s.
# Inversion sur le bloc B jamais vu : D_estimé = R_A −
# pente_trajectoire/s_A. Découpage temporel/blocs déclaré par
# le protocole préenregistré ; le code fait le découpage, il ne
# choisit ni les blocs, ni le domaine, ni les seuils.
# Agnostique : aucun nom de domaine, aucun 4 codé ; R est la
# dimension où la tension s'annule, apprise par domaine nommé.
# Statut gradué B (voir 20_conditions_tlog.py, protocole gelé
# PROTOCOLE_B_GELE.md) : validée/fragile/non validée hors
# échantillon sur B, bootstrap R sur grappes conditions de A ;
# fuite ou refus = NON_VALIDEE. Verrous inchangés.

CALIBRATION_D_SEUILS_DEFAUT = {
    "min_dimensions": 3,
    "min_echelles": 4,
    "span_ln_b_min": 1.0,
    "tolerance_reference": 0.05,
    "tolerance_pente_s": 0.10,
    "s_abs_min": 0.2,
    "rmse_ratio_libre_pentes_libres_max": 2.0,
    "rmse_ratio_fixe_libre_max": 2.0,
    "erreur_D_moyenne_max": None,
}


def _calibration_d_hash_lignes(lignes):
    """SHA canonique d'un bloc, lignes déclarées triées."""
    texte = "\n".join(sorted(repr(tuple(ligne)) for ligne in lignes))
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def _calibration_d_jackknife_R(D, ln_b, ln_u, groupes, s_abs_min):
    """IC95 jackknife de R par condition, linéaire seulement."""
    libre = conditions_tlog_ajuster(D, ln_b, ln_u, groupes)
    if libre["R"] is None or abs(libre["s"]) < s_abs_min:
        return None
    valeurs = []
    for g in sorted(set(groupes.tolist())):
        masque = groupes != g
        if len(set(D[masque].tolist())) >= 3:
            essai = conditions_tlog_ajuster(
                D[masque], ln_b[masque], ln_u[masque],
                groupes[masque])
            if essai["R"] is not None \
                    and abs(essai["s"]) >= s_abs_min:
                valeurs.append(essai["R"])
    if len(valeurs) < 4:
        return None
    m = len(valeurs)
    se = float(np.sqrt((m - 1) * np.sum(
        (np.asarray(valeurs) - np.mean(valeurs)) ** 2)))
    return [float(libre["R"] - 1.96 * se),
            float(libre["R"] + 1.96 * se)]


def calibration_d(header, mat, protocol=None, protocol_sha256=None,
                  input_sha256=None, column=None, seed=0,
                  explicite=False):
    """Calibration auto de D/R, découpage déclaré, refus de fuite.

    Opt-in explicite requis. Le bloc A apprend (R, s), le bloc B
    jamais vu évalue ; l'ajustement libre sur B est un garde-fou
    d'évaluation, il ne réajuste jamais la calibration.
    """
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if not isinstance(protocol, dict) \
            or protocol.get("preenregistre") is not True:
        raise ValueError(
            "calibration D : protocole préenregistré requis")
    domaine = protocol.get("domaine_nomme")
    if not domaine or not str(domaine).strip():
        raise ValueError(
            "calibration D : domaine_nomme requis (nommé par "
            "l'appelant, jamais par le moteur)")
    cfg = protocol.get("calibration_d")
    cfg = cfg if isinstance(cfg, dict) else {}
    base = {
        "version": VERSION, "mode": "calibration_d_opt_in",
        "domaine_nomme": domaine,
        "protocole": {"protocol_id": protocol.get("protocol_id"),
                      "sha256": protocol_sha256,
                      "preenregistre": True},
        "formule": "T_log(D,b) = s(D-R) ln b ; calibration "
                   "inverse sur A : ln u = c + alpha ln b + "
                   "beta D ln b, s = -beta, R = alpha/s ; "
                   "inversion sur B : D_estime = R_A - "
                   "pente_trajectoire/s_A",
        "verdict_regime": None, "prediction": "NON_DEMONTREE",
        "calibration": None, "tension_par_dimension": None,
        "statut_calibration_hors_echantillon": "NON_VALIDEE",
        "calibration_hors_echantillon":
            _bloc_calibration_non_validee(
                "évaluation hors échantillon non établie"),
        "note": "référence apprise sur le bloc A déclaré, "
                "évaluée sur le bloc B jamais vu, domaine "
                "nommé seulement ; jamais de référence figée, "
                "calibration tenue n'est ni un régime ni une "
                "prédiction supérieure"}
    raisons = []
    if not explicite:
        raisons.append(
            "opt-in explicite absent : --enable-calibration-d "
            "requis, la calibration auto ne démarre jamais seule")
    if cfg.get("active") is not True:
        raisons.append("calibration_d non activée/déclarée "
                       "dans le protocole")
    for cle in ("reference", "d_ref", "R", "pente_s", "s",
                "operateur"):
        if cfg.get(cle) is not None:
            raisons.append(
                "réponse fournie dans le protocole (%s) : la "
                "calibration auto doit apprendre R et s sur A, "
                "pas les recevoir" % cle)
    colonnes = cfg.get("colonnes") or {}
    noms = {cle: colonnes.get(cle) for cle in
            ("dimension", "echelle_b", "observable", "condition",
             "bloc", "serie")}
    for cle in ("dimension", "echelle_b", "observable", "bloc"):
        if not noms[cle]:
            raisons.append("colonne %s non déclarée" % cle)
        elif noms[cle] not in header:
            raisons.append("colonne %s déclarée absente du "
                           "tableau : %r" % (cle, noms[cle]))
    for cle in ("condition", "serie"):
        if noms[cle] and noms[cle] not in header:
            raisons.append("colonne %s déclarée absente : %r"
                           % (cle, noms[cle]))
    if column and noms["observable"] and column != noms["observable"]:
        raise ValueError(
            "--column %r différent de l'observable déclaré %r"
            % (column, noms["observable"]))
    seuils = dict(CALIBRATION_D_SEUILS_DEFAUT)
    seuils.update(cfg.get("seuils") or {})
    if seuils.get("erreur_D_moyenne_max") is None:
        seuils["erreur_D_moyenne_max"] = float(
            seuils["tolerance_reference"])
    base["seuils_protocole"] = seuils
    base["colonnes_declarees"] = noms
    decoupage = cfg.get("decoupage")
    decoupage = decoupage if isinstance(decoupage, dict) else {}
    type_dec = str(decoupage.get("type") or "").lower()
    blocs_a = decoupage.get("blocs_apprentissage")
    blocs_b = decoupage.get("blocs_test")
    if type_dec not in ("temporel", "blocs"):
        raisons.append("découpage non déclaré ou type inconnu : "
                       "%r (temporel ou blocs requis)"
                       % decoupage.get("type"))
    if not isinstance(blocs_a, list) or not blocs_a \
            or not isinstance(blocs_b, list) or not blocs_b:
        raisons.append("blocs d'apprentissage/test non déclarés "
                       "explicitement")
        blocs_a, blocs_b = [], []
    try:
        blocs_a = [float(v) for v in blocs_a]
        blocs_b = [float(v) for v in blocs_b]
    except (TypeError, ValueError):
        raisons.append("blocs déclarés illisibles")
        blocs_a, blocs_b = [], []
    if set(blocs_a) & set(blocs_b):
        raisons.append("blocs A et B recouvrants : %s, jamais le "
                       "même jeu des deux côtés"
                       % sorted(set(blocs_a) & set(blocs_b)))
    embargo = decoupage.get("embargo", 0)
    try:
        embargo = float(embargo)
    except (TypeError, ValueError):
        raisons.append("embargo illisible")
        embargo = 0.0
    if type_dec == "temporel" and blocs_a and blocs_b:
        if max(blocs_a) >= min(blocs_b):
            raisons.append(
                "découpage temporel non croissant : max A %g >= "
                "min B %g, le test ne précède jamais "
                "l'apprentissage" % (max(blocs_a), min(blocs_b)))
        elif min(blocs_b) - max(blocs_a) <= embargo:
            raisons.append(
                "embargo temporel violé : écart B-A %g <= "
                "embargo déclaré %g"
                % (min(blocs_b) - max(blocs_a), embargo))
    base["decoupage_declare"] = {
        "type": type_dec or None,
        "colonne_bloc": noms["bloc"],
        "blocs_apprentissage_A": blocs_a,
        "blocs_test_B": blocs_b,
        "embargo": embargo,
        "conditions_partagees_autorisees": bool(
            decoupage.get("conditions_partagees_autorisees")),
        "provenance": decoupage.get("provenance")}
    if raisons:
        base["calibration_hors_echantillon"] = \
            _bloc_calibration_non_validee(
                "refus fuite/découpage : " + " ; ".join(raisons))
        base.update({"statut": "REFUSE_FUITE_OU_DECOUPAGE",
                     "raisons_refus": raisons})
        return base
    D = mat[:, header.index(noms["dimension"])]
    b = mat[:, header.index(noms["echelle_b"])]
    u = mat[:, header.index(noms["observable"])]
    bloc = mat[:, header.index(noms["bloc"])]
    groupes = (mat[:, header.index(noms["condition"])]
               if noms["condition"] else D.copy())
    masque_a = np.isin(bloc, blocs_a)
    masque_b = np.isin(bloc, blocs_b)
    defauts = []
    if not (masque_a | masque_b).all():
        defauts.append(
            "lignes non assignées par le découpage déclaré : "
            "blocs présents %s, aucun abandon silencieux"
            % sorted(set(bloc[~(masque_a | masque_b)].tolist())))
    if not masque_a.any() or not masque_b.any():
        defauts.append("bloc A ou B vide après découpage déclaré")
    for etiquette, masque in (("A", masque_a), ("B", masque_b)):
        if not masque.any():
            continue
        if not (np.isfinite(D[masque]).all()
                and np.isfinite(b[masque]).all()
                and np.isfinite(u[masque]).all()):
            defauts.append("valeurs non finies dans le bloc %s"
                           % etiquette)
        if (b[masque] <= 0).any():
            defauts.append("échelles b <= 0 dans le bloc %s"
                           % etiquette)
        if (u[masque] <= 0).any():
            defauts.append("observable <= 0 dans le bloc %s"
                           % etiquette)
        n_dim = len(set(D[masque].tolist()))
        n_ech = len(set(b[masque].tolist()))
        span = (float(np.log(b[masque].max() / b[masque].min()))
                if (b[masque] > 0).all() else None)
        if n_dim < int(seuils["min_dimensions"]):
            defauts.append(
                "bloc %s : axe dimension insuffisant, %d "
                "valeurs distinctes < %d (sans axe, seul R-D "
                "existe)" % (etiquette, n_dim,
                             int(seuils["min_dimensions"])))
        if n_ech < int(seuils["min_echelles"]):
            defauts.append("bloc %s : multi-échelles "
                           "insuffisantes, %d < %d"
                           % (etiquette, n_ech,
                              int(seuils["min_echelles"])))
        if span is None or span < float(seuils["span_ln_b_min"]):
            defauts.append("bloc %s : span ln b insuffisant, "
                           "%s < %.3g" % (etiquette, span,
                                          float(seuils[
                                              "span_ln_b_min"])))
    # Fuite : lignes identiques, contenu identique, conditions
    # partagées non autorisées. Distinct ne prouve pas
    # indépendance, nommé dans la sortie.
    # Identité de mesure (D, b, u) seulement : renommer la
    # condition ne doit pas masquer une ligne dupliquée.
    cols_lignes = [D, b, u]
    lignes_a = [tuple(float(c[i]) for c in cols_lignes)
                for i in np.where(masque_a)[0]]
    lignes_b = [tuple(float(c[i]) for c in cols_lignes)
                for i in np.where(masque_b)[0]]
    sha_a = _calibration_d_hash_lignes(lignes_a)
    sha_b = _calibration_d_hash_lignes(lignes_b)
    communes = set(lignes_a) & set(lignes_b)
    if communes:
        defauts.append(
            "fuite : %d ligne(s) identique(s) entre A et B, "
            "jamais le même jeu des deux côtés" % len(communes))
    if sha_a == sha_b:
        defauts.append("fuite : contenu A identique au contenu B "
                       "(même SHA canonique)")
    if noms["condition"] and not decoupage.get(
            "conditions_partagees_autorisees"):
        partagees = (set(groupes[masque_a].tolist())
                     & set(groupes[masque_b].tolist()))
        if partagees:
            defauts.append(
                "fuite possible : conditions partagées entre A "
                "et B %s sans autorisation déclarée"
                % sorted(partagees))
    base["qualification"] = qualification(
        header, mat, column=noms["observable"])
    if not base["qualification"].get("qualifie"):
        defauts.append("non qualifié avant mesure")
    # Garde m : obligatoire si série déclarée, sur le bloc test.
    if noms["serie"]:
        garde = alerte_seuil4_gardee(
            x=mat[masque_b, header.index(noms["serie"])],
            n_null=int(cfg.get("n_null_garde_m", 5)),
            seed=int(protocol.get("seed", seed)),
            nulls=("blanc", "iaaft"))
        base["garde_m"] = {
            "applicable": True, "colonne_serie": noms["serie"],
            "bloc": "B_test",
            "statut": garde["statut"],
            "declaration_statut": garde["garde_m"]["statut"]}
        if garde["garde_m"]["statut"] != "D_NE_SUIT_PAS_M":
            base["calibration_hors_echantillon"] = \
                _bloc_calibration_non_validee(
                    "garde m bloque : gradué non établi")
            base.update({
                "statut": "CALIBRATION_D_NON_DEMONTREE",
                "echecs": ["garde artefact m : %s, calibration "
                           "D bloquée"
                           % garde["garde_m"]["statut"]],
                "raison": "garde m bloque la calibration D"})
            return base
    else:
        base["garde_m"] = {
            "applicable": False,
            "statut": "NON_APPLICABLE_OBSERVABLE_FLOT_DECLARE",
            "raison": "aucune série déclarée, d n'est pas "
                      "estimé par reconstruction ; déclarer "
                      "colonnes.serie pour appliquer la garde m"}
    if defauts:
        base["calibration_hors_echantillon"] = \
            _bloc_calibration_non_validee(
                "refus fuite/découpage : " + " ; ".join(defauts))
        base.update({"statut": "REFUSE_FUITE_OU_DECOUPAGE",
                     "raisons_refus": defauts,
                     "sha_canonique_A": sha_a,
                     "sha_canonique_B": sha_b})
        return base
    ln_b, ln_u = np.log(b), np.log(u)
    appris = conditions_tlog_ajuster(
        D[masque_a], ln_b[masque_a], ln_u[masque_a],
        groupes[masque_a])
    libre_b = conditions_tlog_ajuster(
        D[masque_b], ln_b[masque_b], ln_u[masque_b],
        groupes[masque_b])
    rmse_pentes_a = _conditions_pentes_libres(
        D[masque_a], ln_b[masque_a], ln_u[masque_a],
        groupes[masque_a])
    rmse_pentes_b = _conditions_pentes_libres(
        D[masque_b], ln_b[masque_b], ln_u[masque_b],
        groupes[masque_b])
    s_abs_min = float(seuils["s_abs_min"])
    echecs = []
    if abs(appris["s"]) < s_abs_min:
        echecs.append(
            "pente s apprise sur A %.4g sous le plancher %.3g : "
            "référence non identifiable dès l'apprentissage, "
            "leurre sans axe possible" % (appris["s"], s_abs_min))
    if abs(libre_b["s"]) < s_abs_min:
        echecs.append(
            "pente s libre sur B %.4g sous le plancher %.3g : "
            "référence non identifiable sur le test"
            % (libre_b["s"], s_abs_min))
    ratio_a = appris["rmse"] / max(rmse_pentes_a, 1e-300)
    if ratio_a > float(
            seuils["rmse_ratio_libre_pentes_libres_max"]):
        echecs.append(
            "RMSE apprentissage A %.4f = %.2f fois les pentes "
            "libres par D (max %.3g) : le flot A ne suit pas "
            "s(R-D)" % (appris["rmse"], ratio_a, float(seuils[
                "rmse_ratio_libre_pentes_libres_max"])))
    ratio_b = libre_b["rmse"] / max(rmse_pentes_b, 1e-300)
    if ratio_b > float(
            seuils["rmse_ratio_libre_pentes_libres_max"]):
        echecs.append(
            "RMSE libre B %.4f = %.2f fois les pentes libres "
            "par D (max %.3g) : le flot B ne suit pas s(R-D)"
            % (libre_b["rmse"], ratio_b, float(seuils[
                "rmse_ratio_libre_pentes_libres_max"])))
    fixe_b = None
    ratio_fixe = None
    if abs(appris["s"]) >= s_abs_min and appris["R"] is not None:
        fixe_b = conditions_tlog_ajuster(
            D[masque_b], ln_b[masque_b], ln_u[masque_b],
            groupes[masque_b], R_fixe=appris["R"],
            s_fixe=appris["s"])
        ratio_fixe = fixe_b["rmse"] / max(libre_b["rmse"], 1e-300)
        if ratio_fixe > float(seuils["rmse_ratio_fixe_libre_max"]):
            echecs.append(
                "RMSE calibration A fixée sur B %.2f fois le "
                "libre B (max %.3g)"
                % (ratio_fixe, float(
                    seuils["rmse_ratio_fixe_libre_max"])))
        if libre_b["R"] is not None and abs(
                libre_b["R"] - appris["R"]) > float(
                seuils["tolerance_reference"]):
            echecs.append(
                "R libre B %.4f hors tolérance %.3g de R "
                "calibré sur A %.4f"
                % (libre_b["R"],
                   float(seuils["tolerance_reference"]),
                   appris["R"]))
        if abs(libre_b["s"] - appris["s"]) > float(
                seuils["tolerance_pente_s"]):
            echecs.append(
                "pente s libre B %.4f hors tolérance %.3g de s "
                "calibré sur A %.4f"
                % (libre_b["s"],
                   float(seuils["tolerance_pente_s"]),
                   appris["s"]))
    # Inversion D par trajectoire B : pente sur ln b à D déclaré
    # constant, D_estimé = R_A − pente/s_A.
    trajectoires = []
    if abs(appris["s"]) >= s_abs_min and appris["R"] is not None:
        cles = sorted(set(zip(groupes[masque_b].tolist(),
                              D[masque_b].tolist())))
        for cond, d_decl in cles:
            masque = masque_b & (groupes == cond) & (D == d_decl)
            if len(set(b[masque].tolist())) < int(
                    seuils["min_echelles"]):
                trajectoires.append({
                    "condition": float(cond),
                    "D_declare": float(d_decl),
                    "D_estime": None,
                    "raison": "échelles insuffisantes"})
                continue
            x = ln_b[masque]
            if float(x.max() - x.min()) < float(
                    seuils["span_ln_b_min"]):
                trajectoires.append({
                    "condition": float(cond),
                    "D_declare": float(d_decl),
                    "D_estime": None,
                    "raison": "span ln b insuffisant"})
                continue
            X = np.column_stack([np.ones(int(masque.sum())), x])
            coef, rmse_traj = _conditions_ols(X, ln_u[masque])
            pente = float(coef[1])
            d_est = float(appris["R"] - pente / appris["s"])
            trajectoires.append({
                "condition": float(cond),
                "D_declare": float(d_decl),
                "D_estime": d_est,
                "erreur": float(d_est - d_decl),
                "pente_trajectoire": pente,
                "rmse_trajectoire": rmse_traj,
                "n": int(masque.sum())})
    erreurs = [abs(t["erreur"]) for t in trajectoires
               if t.get("erreur") is not None]
    erreur_moyenne = float(np.mean(erreurs)) if erreurs else None
    if not erreurs:
        echecs.append("aucune trajectoire B évaluable pour "
                      "l'inversion D")
    elif erreur_moyenne > float(seuils["erreur_D_moyenne_max"]):
        echecs.append(
            "erreur D moyenne sur B %.4f > %.3g déclarée"
            % (erreur_moyenne,
               float(seuils["erreur_D_moyenne_max"])))
    tenu = not echecs
    span_b = float(ln_b[masque_b].max() - ln_b[masque_b].min())
    domaine_validite = {
        "domaine_nomme": domaine,
        "decoupage": base["decoupage_declare"],
        "plage_D_apprentissage": [
            float(D[masque_a].min()), float(D[masque_a].max())],
        "plage_b_apprentissage": [
            float(b[masque_a].min()), float(b[masque_a].max())],
        "n_apprentissage_A": int(masque_a.sum()),
        "n_test_B": int(masque_b.sum()),
        "sha_canonique_A": sha_a,
        "sha_canonique_B": sha_b,
        "separation": "blocs déclarés disjoints, SHA canoniques "
                      "distincts ; distinct ne prouve pas "
                      "indépendance",
        "portee": "domaine nommé et construction constante "
                  "seulement ; transfert entre domaines non "
                  "démontré par cette route"}
    base.update({
        "statut": ("CALIBRATION_D_TENUE_DOMAINE_NOMME" if tenu
                   else "CALIBRATION_D_NON_DEMONTREE"),
        "calibration": {
            "R_calibre_A": (float(appris["R"])
                            if abs(appris["s"]) >= s_abs_min
                            and appris["R"] is not None else None),
            "s_calibre_A": float(appris["s"]),
            "ic95_R_jackknife_conditions_A":
                _calibration_d_jackknife_R(
                    D[masque_a], ln_b[masque_a], ln_u[masque_a],
                    groupes[masque_a], s_abs_min),
            "appris_sur": "bloc A déclaré seulement",
            "evalue_sur": "bloc B jamais vu, ajustement libre "
                          "garde-fou seulement",
            "domaine_validite": domaine_validite},
        "ajustement_apprentissage_A": appris,
        "ajustement_libre_B_garde_fou": (
            dict(libre_b, R=None, R_non_identifiable=True)
            if abs(libre_b["s"]) < s_abs_min else libre_b),
        "ajustement_calibration_fixee_B": fixe_b,
        "rmse_ratio_A_pentes_libres": float(ratio_a),
        "rmse_ratio_B_pentes_libres": float(ratio_b),
        "rmse_ratio_fixe_libre_B": (float(ratio_fixe)
                                    if ratio_fixe is not None
                                    else None),
        "D_estime_trajectoires_B": trajectoires,
        "erreur_D_moyenne_B": erreur_moyenne,
        "erreur_D_max_B": (float(max(erreurs)) if erreurs
                           else None),
        "echecs": echecs,
        "n_lignes": int(len(D))})
    if tenu:
        base["tension_par_dimension"] = {
            str(d): {
                "D": float(d),
                "tension": float(appris["s"]
                                 * (d - appris["R"]) * span_b),
                "signe": ("saturation" if d < appris["R"] else
                          "divergence" if d > appris["R"] else
                          "transition"),
                "ln_b_span_B": span_b}
            for d in sorted(set(D[masque_b].tolist()))}
        base["raison"] = (
            "calibration apprise sur A tenue sur B jamais vu, "
            "inversion D dans la tolérance déclarée ; "
            "procédure universelle, référence du domaine "
            "nommé seulement")
    else:
        base["raison"] = (
            "calibration apprise sur A non tenue sur B aux "
            "garde-fous gelés : D calibré non démontré ici")
    # Statut gradué B : métriques sur B jamais vu, bootstrap R
    # sur grappes conditions de A, zéro fuite déjà établi ici
    # (SHA A/B distincts, aucune ligne identique, refus sinon).
    graine = int(protocol.get("seed", seed)) + 20261228
    bloc_gradue = statut_calibration_hors_echantillon(
        tenu=tenu, zero_fuite=True,
        R_cal=(float(appris["R"]) if appris["R"] is not None
               and abs(appris["s"]) >= s_abs_min else None),
        s_cal=float(appris["s"]), D_test=D[masque_b],
        ln_b_test=ln_b[masque_b], ln_u_test=ln_u[masque_b],
        groupes_test=groupes[masque_b],
        trajectoires=trajectoires,
        D_nul_moyenne=float(np.mean(
            sorted(set(D[masque_a].tolist())))),
        rmse_fixe_test=(fixe_b["rmse"] if fixe_b else None),
        bootstrap_R=_bootstrap_R_grappes(
            D[masque_a], ln_b[masque_a], ln_u[masque_a],
            groupes[masque_a], s_abs_min, graine,
            n_boot=SEUILS_CALIBRATION_HORS_ECHANTILLON["n_boot"]),
        seed=graine,
        source="calibration apprise bloc A déclaré, évaluée "
               "bloc B jamais vu ; bootstrap R sur conditions A")
    base["calibration_hors_echantillon"] = bloc_gradue
    base["statut_calibration_hors_echantillon"] = bloc_gradue[
        "statut"]
    return base


def route_calibration_d(argv=None):
    """Route opt-in --calibration-d, protocole JSON requis."""
    ap = argparse.ArgumentParser(
        description="Calibration auto de D : formule sœur de "
                    "T_log, découpage temporel/blocs déclaré, "
                    "apprend R et s sur A, évalue sur B, "
                    "refus de fuite",
        allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column")
    ap.add_argument("--protocol", required=True)
    ap.add_argument("--output")
    ap.add_argument("--enable-calibration-d", action="store_true")
    q = ap.parse_args(argv)
    header, mat = charger_tableau(q.input)
    try:
        protocol, protocol_sha = _portes_lire_json(
            q.protocol, "protocole")
        input_sha = hashlib.sha256(
            pathlib.Path(q.input).read_bytes()).hexdigest()
        out = calibration_d(
            header, mat, protocol=protocol,
            protocol_sha256=protocol_sha,
            input_sha256=input_sha, column=q.column,
            explicite=bool(q.enable_calibration_d))
    except (ValueError, OSError) as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["input_sha256"] = input_sha
    out["provenance"] = (
        "fichier fourni par l'appelant ; protocole externe "
        "haché, découpage/domaine/seuils déclarés par "
        "l'appelant, calibration apprise par le code sur le "
        "bloc A déclaré, aucune donnée ni référence embarquée")
    emettre(out, q.output)
    if str(out.get("statut", "")).startswith("REFUSE"):
        return 2
    q_qualif = out.get("qualification") or {}
    return 0 if q_qualif.get("qualifie", True) else 2


def calibration_d_autotest():
    """Autotest logiciel calibration D, aucun verdict scientifique."""
    rng = np.random.default_rng(20261228)

    def table(R, s, leurre=False):
        lignes, cond = [], 0
        for bloc, u0s in ((0.0, (0.05, 0.8)), (1.0, (0.1, 0.5))):
            for D in (2.0, 3.0, 3.5, 4.0, 4.5, 5.0):
                for u0 in u0s:
                    cond += 1
                    for b in (1.0, 2.0, 4.0, 8.0, 16.0, 32.0):
                        exposant = 0.3 if leurre else s * (R - D)
                        u = u0 * b ** exposant * float(
                            np.exp(rng.normal(0, 0.02)))
                        lignes.append([D, b, u, cond, bloc])
        return np.asarray(lignes, dtype=float)

    header = ["D", "b", "u", "condition", "bloc"]
    protocole = {
        "protocol_id": "autotest", "preenregistre": True,
        "domaine_nomme": "flot_synthetique_autotest", "seed": 3,
        "calibration_d": {
            "active": True,
            "colonnes": {"dimension": "D", "echelle_b": "b",
                         "observable": "u",
                         "condition": "condition", "bloc": "bloc"},
            "decoupage": {"type": "temporel",
                          "blocs_apprentissage": [0],
                          "blocs_test": [1],
                          "provenance": "autotest logiciel"},
            "seuils": {"tolerance_reference": 0.05,
                       "tolerance_pente_s": 0.10}}}
    quartique = calibration_d(
        header, table(4.0, 1.0), protocol=protocole,
        input_sha256="b" * 64, column="u", explicite=True)
    sextique = calibration_d(
        header, table(3.0, 2.0), protocol=protocole,
        input_sha256="b" * 64, column="u", explicite=True)
    leurre = calibration_d(
        header, table(4.0, 1.0, leurre=True), protocol=protocole,
        input_sha256="b" * 64, column="u", explicite=True)
    sans_optin = calibration_d(
        header, table(4.0, 1.0), protocol=protocole,
        input_sha256="b" * 64, column="u", explicite=False)
    recouvrement = json.loads(json.dumps(protocole))
    recouvrement["calibration_d"]["decoupage"][
        "blocs_test"] = [0, 1]
    fuite_blocs = calibration_d(
        header, table(4.0, 1.0), protocol=recouvrement,
        input_sha256="b" * 64, column="u", explicite=True)
    reponse = json.loads(json.dumps(protocole))
    reponse["calibration_d"]["reference"] = 4.0
    fuite_reponse = calibration_d(
        header, table(4.0, 1.0), protocol=reponse,
        input_sha256="b" * 64, column="u", explicite=True)
    mat_dup = table(4.0, 1.0)
    lignes_a = mat_dup[mat_dup[:, 4] == 0.0].copy()
    lignes_b = lignes_a.copy()
    lignes_b[:, 3] += 100.0
    lignes_b[:, 4] = 1.0
    fuite_lignes = calibration_d(
        header, np.vstack([lignes_a, lignes_b]),
        protocol=protocole, input_sha256="b" * 64, column="u",
        explicite=True)
    # Fragile logiciel : dérive R A->B de +0,15 (pente B +0,15)
    # et bruit B sigma 0,20, tolérance protocole élargie nommée ;
    # tenu existant mais mae_D > 0,10 gelé validée.
    mat_fragile = table(4.0, 1.0)
    masque_b = mat_fragile[:, 4] == 1.0
    mat_fragile[masque_b, 2] *= (
        mat_fragile[masque_b, 1] ** 0.15
        * np.exp(rng.normal(0, 0.20, int(masque_b.sum()))))
    protocole_fragile = json.loads(json.dumps(protocole))
    protocole_fragile["calibration_d"]["seuils"][
        "tolerance_reference"] = 0.25
    fragile = calibration_d(
        header, mat_fragile, protocol=protocole_fragile,
        input_sha256="b" * 64, column="u", explicite=True)
    tests = {
        "lignes_dupliquees_renommees_refusees":
            fuite_lignes["statut"] == "REFUSE_FUITE_OU_DECOUPAGE",
        "quartique_tenu_R_appris": (
            quartique["statut"]
            == "CALIBRATION_D_TENUE_DOMAINE_NOMME"
            and abs(quartique["calibration"]["R_calibre_A"]
                    - 4.0) <= 0.05),
        "sextique_R_appris_3": (
            sextique["statut"]
            == "CALIBRATION_D_TENUE_DOMAINE_NOMME"
            and abs(sextique["calibration"]["R_calibre_A"]
                    - 3.0) <= 0.05),
        "inversion_D_dans_tolerance": (
            quartique["erreur_D_moyenne_B"] is not None
            and quartique["erreur_D_moyenne_B"] <= 0.05),
        "leurre_sans_reference_non_demontre": (
            leurre["statut"] == "CALIBRATION_D_NON_DEMONTREE"
            and leurre["calibration"]["R_calibre_A"] is None),
        "sans_optin_refuse": sans_optin["statut"]
        == "REFUSE_FUITE_OU_DECOUPAGE",
        "blocs_recouvrants_refuses": fuite_blocs["statut"]
        == "REFUSE_FUITE_OU_DECOUPAGE",
        "reponse_fournie_refusee": fuite_reponse["statut"]
        == "REFUSE_FUITE_OU_DECOUPAGE",
        "domaine_validite_sortie": bool(
            quartique["calibration"]["domaine_validite"][
                "sha_canonique_A"]
            != quartique["calibration"]["domaine_validite"][
                "sha_canonique_B"]),
        "verdict_prudent_none": quartique["verdict_regime"] is None,
        "gradue_quartique_validee": quartique[
            "statut_calibration_hors_echantillon"]
        == "CALIBREE_VALIDEE_HORS_ECHANTILLON",
        "gradue_sextique_validee_sans_forcer_4": sextique[
            "statut_calibration_hors_echantillon"]
        == "CALIBREE_VALIDEE_HORS_ECHANTILLON",
        "gradue_fragile_derive": (
            fragile["statut"]
            == "CALIBRATION_D_TENUE_DOMAINE_NOMME"
            and fragile["statut_calibration_hors_echantillon"]
            == "CALIBREE_FRAGILE"),
        "gradue_leurre_non_validee": leurre[
            "statut_calibration_hors_echantillon"] == "NON_VALIDEE",
        "gradue_fuite_non_validee": (
            fuite_lignes["statut_calibration_hors_echantillon"]
            == "NON_VALIDEE"
            and fuite_blocs[
                "statut_calibration_hors_echantillon"]
            == "NON_VALIDEE"),
        "gradue_verrous": (
            quartique["prediction"] == "NON_DEMONTREE"
            and "loi" not in quartique
            and "reference4" not in quartique),
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests,
            "scope": "calibration_d_logiciel_seulement"}
# Calibration séparée à deux références opt-in — forme normale
# couplée à deux observables, aucune référence figée.
#   d ln u/dl = s1(dc1-D) - a*u - b*v
#   d ln v/dl = s2(dc2-D) - c*v - d*u ,  l = ln b
# dc1 et dc2 sont apprises séparément sur le bloc A déclaré,
# évaluées sur le bloc B jamais vu (ancres initiales observées
# de chaque trajectoire B, points d'ancre exclus des métriques).
# Refus nommé si une observable est identiquement nulle, si
# l'axe D ou les échelles ne permettent pas l'identification,
# ou si la jacobienne rend dc1/dc2 non identifiables : les
# valeurs sont alors null, jamais inventées. Découpage,
# domaine et seuils de tenue déclarés au protocole
# préenregistré ; statut gradué hors échantillon à seuils
# gelés ci-dessous, non surchargeables. Agnostique : aucun nom
# de domaine, aucun 4 codé ; observables sans dimension ou
# normalisées par l'appelant, provenance nommée.

MULTI_REFERENCES_SEUILS_DEFAUT = {
    "min_dimensions": 3,
    "min_echelles": 4,
    "span_ln_b_min": 1.0,
    "s_abs_min": 0.05,
    "mae_log_test_max": 0.15,
    "reduction_mae_vs_persistance_min": 0.20,
    "ic95_largeur_dc_max": 1.0,
    "condition_jacobienne_max": 1.0e6,
}
# Seuils gradués gelés 2026-12-28 (multi-références), avant
# tout test réel de cette route ; jamais déplacés après lecture.
SEUILS_MULTI_REFERENCES_GRADUE = {
    "validee": {"mae_log_test_max": 0.05, "r2_log_test_min": 0.90,
                "reduction_mae_vs_persistance_min": 0.50,
                "ic95_largeur_dc_max": 0.30},
    "fragile": {"mae_log_test_max": 0.15, "r2_log_test_min": 0.50,
                "reduction_mae_vs_persistance_min": 0.20,
                "ic95_largeur_dc_max": 1.0},
}
_MULTI_NOMS = ("dc1", "dc2", "s1", "s2", "a", "b", "c", "d")
_MULTI_BORNES = ((-2.0, 10.0), (-2.0, 10.0), (-5.0, 5.0),
                 (-5.0, 5.0), (-5.0, 5.0), (-5.0, 5.0),
                 (-5.0, 5.0), (-5.0, 5.0))


def _multi_trajectoires(D, b, u, v, groupes):
    """Trajectoires (condition, D) triées par b, ancre = min b."""
    trajectoires = []
    for cond, dval in sorted(set(zip(groupes.tolist(),
                                     D.tolist()))):
        masque = (groupes == cond) & (D == dval)
        idx = np.where(masque)[0]
        ordre = idx[np.argsort(b[idx])]
        trajectoires.append({
            "condition": float(cond), "D": float(dval),
            "b": b[ordre], "u": u[ordre], "v": v[ordre],
            "ln_b": np.log(b[ordre])})
    return trajectoires


def _multi_predire(params, trajectoires):
    """RK4 vectorisé en (ln u, ln v), ancre observée au min b.

    Trajectoires regroupées par grille ln_b exacte ; retourne
    liste de tableaux (n,2) de log prédits, ancre incluse
    (résidu nul par construction, exclue des métriques).
    """
    dc1, dc2, s1, s2, a, bcoef, c, dcoef = params
    sorties = [None] * len(trajectoires)
    groupes = {}
    for i, traj in enumerate(trajectoires):
        groupes.setdefault(tuple(traj["ln_b"].tolist()), []).append(i)
    for ln_b_tuple, indices in groupes.items():
        ln_b = np.asarray(ln_b_tuple)
        dvals = np.array([trajectoires[i]["D"] for i in indices])
        y = np.array([[np.log(trajectoires[i]["u"][0]),
                       np.log(trajectoires[i]["v"][0])]
                      for i in indices], dtype=float)
        pred = np.empty((len(indices), len(ln_b), 2))
        pred[:, 0, :] = y

        def rhs(yy):
            yc = np.clip(yy, -50.0, 50.0)
            uu, vv = np.exp(yc[:, 0]), np.exp(yc[:, 1])
            return np.column_stack([
                s1 * (dc1 - dvals) - a * uu - bcoef * vv,
                s2 * (dc2 - dvals) - c * vv - dcoef * uu])

        for k in range(1, len(ln_b)):
            dl = float(ln_b[k] - ln_b[k - 1])
            pas = max(1, int(np.ceil(abs(dl) / 0.05)))
            h = dl / pas
            for _ in range(pas):
                k1 = rhs(y)
                k2 = rhs(y + 0.5 * h * k1)
                k3 = rhs(y + 0.5 * h * k2)
                k4 = rhs(y + h * k3)
                y = np.clip(y + (h / 6.0) * (k1 + 2 * k2 + 2 * k3
                                             + k4), -50.0, 50.0)
            pred[:, k, :] = y
        for j, i in enumerate(indices):
            sorties[i] = pred[j]
    return sorties


def _multi_residus(params, trajectoires):
    """Résidus log hors ancre, pénalité de bornes incluse à part."""
    morceaux = []
    for traj, pred in zip(trajectoires,
                          _multi_predire(params, trajectoires)):
        obs = np.column_stack([np.log(traj["u"][1:]),
                               np.log(traj["v"][1:])])
        morceaux.append((pred[1:] - obs).ravel())
    return np.concatenate(morceaux) if morceaux else np.zeros(0)


def _multi_ajuster(trajectoires):
    """Nelder-Mead déterministe, départ générique, bornes pénalisées."""
    def objectif(params):
        residus = _multi_residus(params, trajectoires)
        penalite = 0.0
        for val, (lo, hi) in zip(params, _MULTI_BORNES):
            if val < lo:
                penalite += 1000.0 * (lo - val) ** 2
            elif val > hi:
                penalite += 1000.0 * (val - hi) ** 2
        return float(np.sum(residus ** 2) + penalite)

    x0 = np.array([3.5, 3.5, 1.0, 1.0, 0.5, 0.5, 0.5, 0.5])
    pas = np.array([0.5, 0.5, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25])
    params, _cout = _conditions_nelder_mead(
        objectif, x0, pas, max_iter=1800)
    # Redémarrage local déterministe depuis l'optimum trouvé.
    params, _cout = _conditions_nelder_mead(
        objectif, params, pas / 4.0, max_iter=1200)
    params = np.clip(params, [b[0] for b in _MULTI_BORNES],
                     [b[1] for b in _MULTI_BORNES])
    residus = _multi_residus(params, trajectoires)
    # Jacobienne numérique centrale et covariance descriptive.
    jac = np.empty((len(residus), len(params)))
    for j in range(len(params)):
        h = 1e-5 * max(1.0, abs(params[j]))
        plus = params.copy(); plus[j] += h
        moins = params.copy(); moins[j] -= h
        jac[:, j] = (_multi_residus(plus, trajectoires)
                     - _multi_residus(moins, trajectoires)) / (2 * h)
    sing = np.linalg.svd(jac, compute_uv=False)
    condition = float(sing[0] / sing[-1]) if sing[-1] > 0 else None
    dof = max(1, len(residus) - len(params))
    s2 = float(np.sum(residus ** 2) / dof)
    try:
        cov = s2 * np.linalg.pinv(jac.T @ jac)
        se = np.sqrt(np.maximum(np.diag(cov), 0.0))
    except np.linalg.LinAlgError:
        se = np.full(len(params), np.inf)
    return {
        "params": {nom: float(val)
                   for nom, val in zip(_MULTI_NOMS, params)},
        "se": {nom: float(val)
               for nom, val in zip(_MULTI_NOMS, se)},
        "ic95": {nom: [float(val - 1.96 * err),
                       float(val + 1.96 * err)]
                 for nom, val, err in zip(_MULTI_NOMS, params, se)},
        "sigma_residuel": float(np.sqrt(s2)),
        "mae_log": float(np.mean(np.abs(residus))),
        "rmse_log": float(np.sqrt(np.mean(residus ** 2))),
        "n_residus": int(len(residus)),
        "condition_jacobienne": condition,
    }


def _multi_metriques(params, trajectoires):
    """MAE/R2 log hors ancre contre persistance de l'ancre."""
    erreurs, obs_tous, pred_tous, base_tous = [], [], [], []
    erreurs_u, erreurs_v = [], []
    for traj, pred in zip(trajectoires,
                          _multi_predire(params, trajectoires)):
        obs = np.column_stack([np.log(traj["u"][1:]),
                               np.log(traj["v"][1:])])
        ancre = np.array([np.log(traj["u"][0]),
                          np.log(traj["v"][0])])
        base = np.tile(ancre, (len(obs), 1))
        erreurs.append(np.abs(pred[1:] - obs).ravel())
        erreurs_u.append(np.abs(pred[1:, 0] - obs[:, 0]))
        erreurs_v.append(np.abs(pred[1:, 1] - obs[:, 1]))
        obs_tous.append(obs.ravel())
        pred_tous.append(pred[1:].ravel())
        base_tous.append(base.ravel())
    err = np.concatenate(erreurs)
    obs = np.concatenate(obs_tous)
    pred = np.concatenate(pred_tous)
    base = np.concatenate(base_tous)
    mae = float(np.mean(err))
    mae_base = float(np.mean(np.abs(obs - base)))
    ss_res = float(np.sum((obs - pred) ** 2))
    ss_tot = float(np.sum((obs - np.mean(obs)) ** 2))
    return {
        "mae_log": mae,
        "mae_log_u": float(np.mean(np.concatenate(erreurs_u))),
        "mae_log_v": float(np.mean(np.concatenate(erreurs_v))),
        "mae_log_persistance_ancre": mae_base,
        "reduction_mae_vs_persistance": (
            float(1.0 - mae / mae_base) if mae_base > 0 else None),
        "r2_log": float(1.0 - ss_res / ss_tot) if ss_tot > 0 else None,
        "max_abs_log": float(np.max(err)),
        "n_points_hors_ancre": int(len(err) // 2),
    }


def multi_references(header, mat, protocol=None,
                     protocol_sha256=None, input_sha256=None,
                     column=None, seed=0, explicite=False):
    """Calibration séparée deux références, opt-in explicite.

    Apprend (dc1, dc2, s1, s2, a, b, c, d) sur le bloc A déclaré,
    évalue sur B jamais vu. Refus nommé si non identifiable.
    """
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if not isinstance(protocol, dict) \
            or protocol.get("preenregistre") is not True:
        raise ValueError(
            "multi-références : protocole préenregistré requis")
    domaine = protocol.get("domaine_nomme")
    if not domaine or not str(domaine).strip():
        raise ValueError(
            "multi-références : domaine_nomme requis (nommé par "
            "l'appelant, jamais par le moteur)")
    cfg = protocol.get("multi_references")
    cfg = cfg if isinstance(cfg, dict) else {}
    base = {
        "version": VERSION, "mode": "multi_references_opt_in",
        "domaine_nomme": domaine,
        "protocole": {"protocol_id": protocol.get("protocol_id"),
                      "sha256": protocol_sha256,
                      "preenregistre": True},
        "formule": "d ln u/dl = s1(dc1-D)-a*u-b*v ; "
                   "d ln v/dl = s2(dc2-D)-c*v-d*u ; l=ln b ; "
                   "dc1/dc2 apprises séparément sur A, "
                   "évaluées sur B jamais vu",
        "verdict_regime": None, "prediction": "NON_DEMONTREE",
        "calibration": None,
        "statut_calibration_hors_echantillon": "NON_VALIDEE",
        "calibration_hors_echantillon": {
            "statut": "NON_VALIDEE",
            "seuils_geles": SEUILS_MULTI_REFERENCES_GRADUE,
            "zero_fuite_etabli": False, "metriques": None,
            "raisons": ["évaluation hors échantillon non établie"],
            "note": "ni loi, ni référence 4, ni régime, ni "
                    "prédiction supérieure"},
        "note": "références apprises sur le bloc A déclaré, "
                "évaluées sur B jamais vu, domaine nommé "
                "seulement ; jamais de référence figée"}
    raisons = []
    if not explicite:
        raisons.append(
            "opt-in explicite absent : "
            "--enable-multi-references requis")
    if cfg.get("active") is not True:
        raisons.append("multi_references non activée/déclarée "
                       "dans le protocole")
    for cle in ("reference", "references", "dc1", "dc2", "d_ref",
                "R", "s1", "s2", "operateur"):
        if cfg.get(cle) is not None:
            raisons.append(
                "réponse fournie dans le protocole (%s) : les "
                "références doivent être apprises sur A" % cle)
    colonnes = cfg.get("colonnes") or {}
    noms = {cle: colonnes.get(cle) for cle in
            ("dimension", "echelle_b", "observable_u",
             "observable_v", "condition", "bloc", "serie")}
    for cle in ("dimension", "echelle_b", "observable_u",
                "observable_v", "bloc"):
        if not noms[cle]:
            raisons.append("colonne %s non déclarée" % cle)
        elif noms[cle] not in header:
            raisons.append("colonne %s déclarée absente : %r"
                           % (cle, noms[cle]))
    for cle in ("condition", "serie"):
        if noms[cle] and noms[cle] not in header:
            raisons.append("colonne %s déclarée absente : %r"
                           % (cle, noms[cle]))
    if noms["observable_u"] and noms["observable_u"] == \
            noms["observable_v"]:
        raisons.append("observable_u et observable_v identiques : "
                       "deux observables distinctes requises")
    if column and noms["observable_u"] and \
            column != noms["observable_u"]:
        raise ValueError(
            "--column %r différent de l'observable_u déclaré %r"
            % (column, noms["observable_u"]))
    seuils = dict(MULTI_REFERENCES_SEUILS_DEFAUT)
    seuils.update(cfg.get("seuils") or {})
    base["seuils_protocole"] = seuils
    base["colonnes_declarees"] = noms
    base["normalisation_declaree"] = cfg.get("normalisation")
    decoupage = cfg.get("decoupage")
    decoupage = decoupage if isinstance(decoupage, dict) else {}
    type_dec = str(decoupage.get("type") or "").lower()
    blocs_a = decoupage.get("blocs_apprentissage")
    blocs_b = decoupage.get("blocs_test")
    if type_dec not in ("temporel", "blocs"):
        raisons.append("découpage non déclaré ou type inconnu : "
                       "%r (temporel ou blocs requis)"
                       % decoupage.get("type"))
    if not isinstance(blocs_a, list) or not blocs_a \
            or not isinstance(blocs_b, list) or not blocs_b:
        raisons.append("blocs d'apprentissage/test non déclarés")
        blocs_a, blocs_b = [], []
    try:
        blocs_a = [float(v) for v in blocs_a]
        blocs_b = [float(v) for v in blocs_b]
    except (TypeError, ValueError):
        raisons.append("blocs déclarés illisibles")
        blocs_a, blocs_b = [], []
    if set(blocs_a) & set(blocs_b):
        raisons.append("blocs A et B recouvrants : jamais le "
                       "même jeu des deux côtés")
    embargo = decoupage.get("embargo", 0)
    try:
        embargo = float(embargo)
    except (TypeError, ValueError):
        raisons.append("embargo illisible")
        embargo = 0.0
    if type_dec == "temporel" and blocs_a and blocs_b:
        if max(blocs_a) >= min(blocs_b):
            raisons.append("découpage temporel non croissant")
        elif min(blocs_b) - max(blocs_a) <= embargo:
            raisons.append("embargo temporel violé")
    base["decoupage_declare"] = {
        "type": type_dec or None, "colonne_bloc": noms["bloc"],
        "blocs_apprentissage_A": blocs_a,
        "blocs_test_B": blocs_b, "embargo": embargo,
        "conditions_partagees_autorisees": bool(
            decoupage.get("conditions_partagees_autorisees")),
        "provenance": decoupage.get("provenance")}
    if raisons:
        base["calibration_hors_echantillon"]["raisons"] = [
            "refus fuite/découpage : " + " ; ".join(raisons)]
        base.update({"statut": "REFUSE_FUITE_OU_DECOUPAGE",
                     "raisons_refus": raisons})
        return base
    D = mat[:, header.index(noms["dimension"])]
    b = mat[:, header.index(noms["echelle_b"])]
    u = mat[:, header.index(noms["observable_u"])]
    v = mat[:, header.index(noms["observable_v"])]
    bloc = mat[:, header.index(noms["bloc"])]
    groupes = (mat[:, header.index(noms["condition"])]
               if noms["condition"] else D.copy())
    masque_a = np.isin(bloc, blocs_a)
    masque_b = np.isin(bloc, blocs_b)
    base["qualification"] = qualification(
        header, mat, column=noms["observable_u"])
    # Non-identifiabilité structurelle avant tout ajustement :
    # observable identiquement nulle sur A (aucune sensibilité
    # à sa référence ni à ses couplages de sortie).
    for etiquette, obs, dc in (("u", u, "dc1"), ("v", v, "dc2")):
        if masque_a.any() and np.max(np.abs(obs[masque_a])) == 0.0:
            base["calibration"] = {
                "dc1": None, "dc2": None,
                "raison": "observable %s identiquement nulle "
                          "sur A : %s non identifiable, refusée, "
                          "pas inventée" % (etiquette, dc)}
            base["calibration_hors_echantillon"]["raisons"] = [
                "non identifiable : observable %s nulle sur A"
                % etiquette]
            base.update({
                "statut": "REFUSE_NON_IDENTIFIABLE",
                "raisons_refus": [
                    "observable %s identiquement nulle sur le "
                    "bloc A : %s et ses couplages refusés nommés"
                    % (etiquette, dc)]})
            return base
    defauts = []
    if not (masque_a | masque_b).all():
        defauts.append("lignes non assignées par le découpage "
                       "déclaré, aucun abandon silencieux")
    if not masque_a.any() or not masque_b.any():
        defauts.append("bloc A ou B vide après découpage")
    for etiquette, masque in (("A", masque_a), ("B", masque_b)):
        if not masque.any():
            continue
        for nom_obs, obs in (("u", u), ("v", v)):
            if not np.isfinite(obs[masque]).all():
                defauts.append("observable %s non finie bloc %s"
                               % (nom_obs, etiquette))
            elif (obs[masque] <= 0).any():
                defauts.append(
                    "observable %s <= 0 bloc %s : flot en log "
                    "non défini, refus nommé"
                    % (nom_obs, etiquette))
        if not np.isfinite(D[masque]).all() \
                or not np.isfinite(b[masque]).all():
            defauts.append("D ou b non fini bloc %s" % etiquette)
        elif (b[masque] <= 0).any():
            defauts.append("échelles b <= 0 bloc %s" % etiquette)
        n_dim = len(set(D[masque].tolist()))
        n_ech = len(set(b[masque].tolist()))
        span = (float(np.log(b[masque].max() / b[masque].min()))
                if (b[masque] > 0).all() else None)
        if n_dim < int(seuils["min_dimensions"]):
            defauts.append(
                "bloc %s : axe D insuffisant, %d valeurs < %d "
                "(sans axe, dc1/dc2 non identifiables)"
                % (etiquette, n_dim, int(seuils["min_dimensions"])))
        if n_ech < int(seuils["min_echelles"]):
            defauts.append("bloc %s : échelles insuffisantes %d < %d"
                           % (etiquette, n_ech,
                              int(seuils["min_echelles"])))
        if span is None or span < float(seuils["span_ln_b_min"]):
            defauts.append("bloc %s : span ln b insuffisant"
                           % etiquette)
    lignes_a = [tuple(float(c[i]) for c in (D, b, u, v))
                for i in np.where(masque_a)[0]]
    lignes_b = [tuple(float(c[i]) for c in (D, b, u, v))
                for i in np.where(masque_b)[0]]
    sha_a = _calibration_d_hash_lignes(lignes_a)
    sha_b = _calibration_d_hash_lignes(lignes_b)
    if set(lignes_a) & set(lignes_b):
        defauts.append("fuite : ligne(s) identique(s) A/B")
    if sha_a == sha_b:
        defauts.append("fuite : contenu A identique au contenu B")
    if noms["condition"] and not decoupage.get(
            "conditions_partagees_autorisees"):
        partagees = (set(groupes[masque_a].tolist())
                     & set(groupes[masque_b].tolist()))
        if partagees:
            defauts.append(
                "fuite possible : conditions partagées A/B %s "
                "sans autorisation déclarée" % sorted(partagees))
    if not base["qualification"].get("qualifie"):
        defauts.append("non qualifié avant mesure")
    if noms["serie"]:
        garde = alerte_seuil4_gardee(
            x=mat[masque_b, header.index(noms["serie"])],
            n_null=int(cfg.get("n_null_garde_m", 5)),
            seed=int(protocol.get("seed", seed)),
            nulls=("blanc", "iaaft"))
        base["garde_m"] = {
            "applicable": True, "colonne_serie": noms["serie"],
            "bloc": "B_test", "statut": garde["statut"],
            "declaration_statut": garde["garde_m"]["statut"]}
        if garde["garde_m"]["statut"] != "D_NE_SUIT_PAS_M":
            base.update({
                "statut": "MULTI_REFERENCES_NON_DEMONTREE",
                "echecs": ["garde artefact m : %s"
                           % garde["garde_m"]["statut"]]})
            return base
    else:
        base["garde_m"] = {
            "applicable": False,
            "statut": "NON_APPLICABLE_OBSERVABLES_FLOT_DECLAREES",
            "raison": "aucune série déclarée ; déclarer "
                      "colonnes.serie pour la garde m"}
    if defauts:
        base["calibration_hors_echantillon"]["raisons"] = [
            "refus fuite/découpage : " + " ; ".join(defauts)]
        base.update({"statut": "REFUSE_FUITE_OU_DECOUPAGE",
                     "raisons_refus": defauts,
                     "sha_canonique_A": sha_a,
                     "sha_canonique_B": sha_b})
        return base
    traj_a = _multi_trajectoires(
        D[masque_a], b[masque_a], u[masque_a], v[masque_a],
        groupes[masque_a])
    traj_b = _multi_trajectoires(
        D[masque_b], b[masque_b], u[masque_b], v[masque_b],
        groupes[masque_b])
    ajuste = _multi_ajuster(traj_a)
    params = [ajuste["params"][nom] for nom in _MULTI_NOMS]
    metriques_a = _multi_metriques(params, traj_a)
    metriques_b = _multi_metriques(params, traj_b)
    largeurs = {dc: float(ajuste["ic95"][dc][1]
                          - ajuste["ic95"][dc][0])
                for dc in ("dc1", "dc2")}
    # Identifiabilité après ajustement : pentes nulles, IC trop
    # larges ou jacobienne quasi singulière = refus des dc.
    non_id = []
    for s_nom in ("s1", "s2"):
        if abs(ajuste["params"][s_nom]) < float(seuils["s_abs_min"]):
            non_id.append(
                "pente %s %.4g sous le plancher %.3g : référence "
                "associée non identifiable"
                % (s_nom, ajuste["params"][s_nom],
                   float(seuils["s_abs_min"])))
    for dc in ("dc1", "dc2"):
        if largeurs[dc] > float(seuils["ic95_largeur_dc_max"]):
            non_id.append(
                "IC95 %s largeur %.3f > %.3g : non identifiable "
                "aux seuils déclarés"
                % (dc, largeurs[dc],
                   float(seuils["ic95_largeur_dc_max"])))
    cond_jac = ajuste["condition_jacobienne"]
    if cond_jac is None or cond_jac > float(
            seuils["condition_jacobienne_max"]):
        non_id.append("jacobienne quasi singulière, condition %s"
                      % cond_jac)
    domaine_validite = {
        "domaine_nomme": domaine,
        "decoupage": base["decoupage_declare"],
        "plage_D_apprentissage": [float(D[masque_a].min()),
                                  float(D[masque_a].max())],
        "plage_b_apprentissage": [float(b[masque_a].min()),
                                  float(b[masque_a].max())],
        "n_apprentissage_A": int(masque_a.sum()),
        "n_test_B": int(masque_b.sum()),
        "sha_canonique_A": sha_a, "sha_canonique_B": sha_b,
        "separation": "blocs déclarés disjoints, SHA distincts ; "
                      "distinct ne prouve pas indépendance",
        "portee": "domaine nommé et construction constante "
                  "seulement ; transfert non démontré"}
    if non_id:
        base["calibration"] = {
            "dc1": None, "dc2": None,
            "ic95_largeurs_dc": largeurs,
            "condition_jacobienne": cond_jac,
            "raison": "non identifiable aux seuils déclarés : "
                      + " ; ".join(non_id)}
        base["calibration_hors_echantillon"] = {
            "statut": "NON_VALIDEE",
            "seuils_geles": SEUILS_MULTI_REFERENCES_GRADUE,
            "zero_fuite_etabli": True,
            "metriques": metriques_b, "criteres": None,
            "raisons": non_id,
            "note": "références refusées, pas inventées"}
        base.update({"statut": "REFUSE_NON_IDENTIFIABLE",
                     "raisons_refus": non_id,
                     "ajustement_apprentissage_A": {
                         "mae_log": ajuste["mae_log"],
                         "sigma_residuel":
                             ajuste["sigma_residuel"],
                         "n_residus": ajuste["n_residus"]},
                     "metriques_test_B": metriques_b,
                     "domaine_validite": domaine_validite})
        return base
    echecs = []
    if metriques_b["mae_log"] > float(seuils["mae_log_test_max"]):
        echecs.append("MAE log test B %.4f > %.3g déclarée"
                      % (metriques_b["mae_log"],
                         float(seuils["mae_log_test_max"])))
    reduction = metriques_b["reduction_mae_vs_persistance"]
    if reduction is None or reduction < float(
            seuils["reduction_mae_vs_persistance_min"]):
        echecs.append(
            "réduction MAE vs persistance %s < %.3g déclarée"
            % (reduction,
               float(seuils["reduction_mae_vs_persistance_min"])))
    tenu = not echecs
    # Statut gradué gelé, zéro fuite établi ci-dessus.
    def _gradue(niveau):
        s = SEUILS_MULTI_REFERENCES_GRADUE[niveau]
        return (tenu and metriques_b["mae_log"]
                <= s["mae_log_test_max"]
                and (metriques_b["r2_log"] or -1)
                >= s["r2_log_test_min"]
                and (reduction or -1)
                >= s["reduction_mae_vs_persistance_min"]
                and max(largeurs.values())
                <= s["ic95_largeur_dc_max"])
    if _gradue("validee"):
        statut_gradue = "CALIBREE_VALIDEE_HORS_ECHANTILLON"
    elif _gradue("fragile"):
        statut_gradue = "CALIBREE_FRAGILE"
    else:
        statut_gradue = "NON_VALIDEE"
    base.update({
        "statut": ("MULTI_REFERENCES_TENUE_DOMAINE_NOMME" if tenu
                   else "MULTI_REFERENCES_NON_DEMONTREE"),
        "calibration": {
            "dc1": ajuste["params"]["dc1"],
            "dc2": ajuste["params"]["dc2"],
            "s1": ajuste["params"]["s1"],
            "s2": ajuste["params"]["s2"],
            "couplages": {nom: ajuste["params"][nom]
                          for nom in ("a", "b", "c", "d")},
            "ic95": ajuste["ic95"],
            "ic95_largeurs_dc": largeurs,
            "appris_sur": "bloc A déclaré seulement",
            "evalue_sur": "bloc B jamais vu, ancres initiales "
                          "observées exclues des métriques",
            "domaine_validite": domaine_validite},
        "ajustement_apprentissage_A": ajuste,
        "metriques_apprentissage_A": metriques_a,
        "metriques_test_B": metriques_b,
        "echecs": echecs,
        "n_lignes": int(len(D)),
        "raison": ("deux références apprises sur A tenues sur B "
                   "jamais vu aux seuils déclarés ; procédure "
                   "universelle, références du domaine nommé "
                   "seulement" if tenu else
                   "deux références apprises sur A non tenues "
                   "sur B aux seuils déclarés")})
    base["statut_calibration_hors_echantillon"] = statut_gradue
    base["calibration_hors_echantillon"] = {
        "statut": statut_gradue,
        "seuils_geles": SEUILS_MULTI_REFERENCES_GRADUE,
        "zero_fuite_etabli": True,
        "metriques": {
            "mae_log_test": metriques_b["mae_log"],
            "r2_log_test": metriques_b["r2_log"],
            "reduction_mae_vs_persistance": reduction,
            "ic95_largeurs_dc": largeurs},
        "criteres": {
            "tenu_protocole": tenu,
            "validee": _gradue("validee"),
            "fragile": _gradue("fragile")},
        "raisons": echecs,
        "note": "statut empirique gradué hors échantillon ; "
                "verdict_regime None et prediction "
                "NON_DEMONTREE inchangés, aucune loi ni "
                "référence 4 affirmée"}
    return base


def route_multi_references(argv=None):
    """Route opt-in --multi-references, protocole JSON requis."""
    ap = argparse.ArgumentParser(
        description="Calibration séparée deux références : flot "
                    "couplé deux observables, apprend dc1/dc2 "
                    "sur A, évalue sur B, refus non identifiable",
        allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--column")
    ap.add_argument("--protocol", required=True)
    ap.add_argument("--output")
    ap.add_argument("--enable-multi-references",
                    action="store_true")
    q = ap.parse_args(argv)
    header, mat = charger_tableau(q.input)
    try:
        protocol, protocol_sha = _portes_lire_json(
            q.protocol, "protocole")
        input_sha = hashlib.sha256(
            pathlib.Path(q.input).read_bytes()).hexdigest()
        out = multi_references(
            header, mat, protocol=protocol,
            protocol_sha256=protocol_sha,
            input_sha256=input_sha, column=q.column,
            explicite=bool(q.enable_multi_references))
    except (ValueError, OSError) as exc:
        ap.error(str(exc))
    out["source"] = q.input
    out["input_sha256"] = input_sha
    out["provenance"] = (
        "fichier fourni par l'appelant ; protocole externe "
        "haché, découpage/domaine/seuils déclarés par "
        "l'appelant, références apprises par le code sur le "
        "bloc A déclaré, aucune donnée ni référence embarquée")
    emettre(out, q.output)
    if str(out.get("statut", "")).startswith("REFUSE"):
        return 2
    q_qualif = out.get("qualification") or {}
    return 0 if q_qualif.get("qualifie", True) else 2


def multi_references_autotest():
    """Autotest logiciel multi-références, aucun verdict scientifique."""
    rng = np.random.default_rng(20261228)
    params_vrais = [4.0, 3.0, 1.0, 1.0, 1.0, 0.7, 1.0, 0.4]

    def table(leurre=False, v_nul=False):
        lignes, cond = [], 0
        for bloc, inits in ((0.0, ((0.3, 0.2), (0.1, 0.4),
                                   (0.5, 0.05))),
                            (1.0, ((0.2, 0.3), (0.4, 0.1)))):
            for u0, v0 in inits:
                cond += 1
                for dval in (1.0, 2.0, 3.0, 4.0, 5.0, 6.0):
                    bs = np.array([1., 2., 4., 8., 16., 32.])
                    traj = [{"condition": float(cond), "D": dval,
                             "b": bs, "u": np.full(6, u0),
                             "v": np.full(6, v0),
                             "ln_b": np.log(bs)}]
                    if leurre:
                        uu = u0 * bs ** 0.3
                        vv = v0 * bs ** -0.2
                    else:
                        pred = _multi_predire(params_vrais, traj)[0]
                        uu, vv = np.exp(pred[:, 0]), np.exp(pred[:, 1])
                    uu = uu * np.exp(rng.normal(0, 0.02, 6))
                    vv = vv * np.exp(rng.normal(0, 0.02, 6))
                    if v_nul:
                        vv = np.zeros(6)
                    for k in range(6):
                        lignes.append([dval, bs[k], uu[k], vv[k],
                                       cond, bloc])
        return np.asarray(lignes, dtype=float)

    header = ["D", "b", "u", "v", "condition", "bloc"]
    protocole = {
        "protocol_id": "autotest", "preenregistre": True,
        "domaine_nomme": "flot_couple_synthetique_autotest",
        "seed": 3,
        "multi_references": {
            "active": True,
            "colonnes": {"dimension": "D", "echelle_b": "b",
                         "observable_u": "u", "observable_v": "v",
                         "condition": "condition", "bloc": "bloc"},
            "decoupage": {"type": "temporel",
                          "blocs_apprentissage": [0],
                          "blocs_test": [1],
                          "provenance": "autotest logiciel"}}}
    tenu = multi_references(
        header, table(), protocol=protocole,
        input_sha256="b" * 64, column="u", explicite=True)
    leurre = multi_references(
        header, table(leurre=True), protocol=protocole,
        input_sha256="b" * 64, column="u", explicite=True)
    v_nul = multi_references(
        header, table(v_nul=True), protocol=protocole,
        input_sha256="b" * 64, column="u", explicite=True)
    sans_optin = multi_references(
        header, table(), protocol=protocole,
        input_sha256="b" * 64, column="u", explicite=False)
    recouvrement = json.loads(json.dumps(protocole))
    recouvrement["multi_references"]["decoupage"][
        "blocs_test"] = [0, 1]
    fuite = multi_references(
        header, table(), protocol=recouvrement,
        input_sha256="b" * 64, column="u", explicite=True)
    reponse = json.loads(json.dumps(protocole))
    reponse["multi_references"]["dc1"] = 4.0
    fuite_reponse = multi_references(
        header, table(), protocol=reponse,
        input_sha256="b" * 64, column="u", explicite=True)
    tests = {
        "deux_references_retrouvees": (
            tenu["statut"]
            == "MULTI_REFERENCES_TENUE_DOMAINE_NOMME"
            and abs(tenu["calibration"]["dc1"] - 4.0) <= 0.15
            and abs(tenu["calibration"]["dc2"] - 3.0) <= 0.15),
        "gradue_validee": tenu[
            "statut_calibration_hors_echantillon"]
        == "CALIBREE_VALIDEE_HORS_ECHANTILLON",
        "leurre_sans_reference_refuse_ou_non_valide": (
            leurre["statut"] in ("REFUSE_NON_IDENTIFIABLE",
                                 "MULTI_REFERENCES_NON_DEMONTREE")
            and leurre["statut_calibration_hors_echantillon"]
            == "NON_VALIDEE"),
        "v_nul_non_identifiable_refuse": (
            v_nul["statut"] == "REFUSE_NON_IDENTIFIABLE"
            and v_nul["calibration"]["dc2"] is None),
        "sans_optin_refuse": sans_optin["statut"]
        == "REFUSE_FUITE_OU_DECOUPAGE",
        "blocs_recouvrants_refuses": fuite["statut"]
        == "REFUSE_FUITE_OU_DECOUPAGE",
        "reponse_fournie_refusee": fuite_reponse["statut"]
        == "REFUSE_FUITE_OU_DECOUPAGE",
        "verrous": (tenu["verdict_regime"] is None
                    and tenu["prediction"] == "NON_DEMONTREE"),
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests,
            "scope": "multi_references_logiciel_seulement"}
# Direction du rang effectif opt-in — candidate V4.8.0
# (d_erank / d_pr) testée 2026-12-29 protocole gelé
# aa18d806… : signe confinement/divergence tenu 72/72 par
# famille sur systèmes réservés forts. Réécriture propre,
# formules spectrales publiques, aucun code externe copié.
# Lecture descriptive seulement : deux familles, un vote
# chacune, jamais moyennées, jamais verdict régime.
# Delta = moyenne dernier tiers de fenêtres - premier tiers.
# Étiquette par famille : expansion si delta >= 0.15,
# compression si delta <= -0.15, neutre sinon (bande V4.8.0).
# Lien théorie : C1 confinement contre C5 dynamique-
# complexité, en mouvement ; aucun lien démontré avec la
# référence 4 ni T_log loi.

DIRECTION_RANG_BANDE_NEUTRE = 0.15


def _direction_erank_pr(X):
    """Rang effectif (entropie spectrale) et ratio de
    participation d'un nuage, colonnes standardisées."""
    X = np.asarray(X, dtype=float)
    ecarts = np.std(X, axis=0)
    if np.any(ecarts <= 1e-12):
        return None, None
    Xs = (X - np.mean(X, axis=0)) / ecarts
    svals = np.linalg.svd(Xs, compute_uv=False)
    lam = svals * svals
    total = float(np.sum(lam))
    if total <= 1e-15:
        return None, None
    p_i = lam / total
    p_pos = p_i[p_i > 1e-15]
    erank = float(math.exp(-np.sum(p_pos * np.log(p_pos))))
    pr = float(total * total / np.sum(lam * lam))
    return erank, pr


def _direction_etiquette(delta):
    if delta is None:
        return "ABSTENTION"
    if delta >= DIRECTION_RANG_BANDE_NEUTRE:
        return "EXPANSION"
    if delta <= -DIRECTION_RANG_BANDE_NEUTRE:
        return "COMPRESSION"
    return "NEUTRE"


def direction_rang(header, mat, columns=None, windows=6,
                   explicite=False, input_sha256=None):
    """Direction descriptive d_erank/d_pr, opt-in explicite.

    Refus nommé sans opt-in, moins de 3 colonnes, moins de
    30 lignes par fenêtre, colonne constante ou non finie.
    Familles rapportées séparément, jamais moyennées.
    """
    base = {"mode": "direction_rang_opt_in",
            "verdict_regime": None,
            "prediction": "NON_DEMONTREE",
            "lecture": "descriptive seulement, jamais verdict",
            "input_sha256": input_sha256,
            "provenance_candidate": (
                "candidate V4.8.0 d_erank/d_pr, testée "
                "2026-12-29 protocole gelé aa18d806…, signe "
                "tenu sur systèmes réservés forts ; "
                "généralisation faible/non testée nommée")}
    if not explicite:
        base.update({"statut": "REFUSE_SANS_OPTIN",
                     "raison": "--enable-direction-rang requis, "
                               "jamais automatique"})
        return base
    header = list(header)
    mat = np.asarray(mat, dtype=float)
    if columns:
        noms = [c.strip() for c in str(columns).split(",")
                if c.strip()]
        inconnues = [c for c in noms if c not in header]
        if inconnues:
            base.update({"statut": "REFUSE_COLONNES",
                         "raison": "colonnes inconnues : %r"
                                   % (inconnues,)})
            return base
    else:
        noms = [h for h in header if h not in _NOMS_INDEX]
    if len(noms) < 3:
        base.update({"statut": "REFUSE_COLONNES",
                     "raison": "au moins 3 colonnes flux requises, "
                               "%d déclarées" % len(noms)})
        return base
    if len(set(noms)) != len(noms):
        base.update({"statut": "REFUSE_COLONNES",
                     "raison": "colonnes dupliquées refusées"})
        return base
    idx = [header.index(c) for c in noms]
    X = mat[:, idx]
    windows = int(windows)
    if windows < 3 or windows > 12:
        base.update({"statut": "REFUSE_FENETRES",
                     "raison": "fenêtres entre 3 et 12 requises"})
        return base
    if len(X) < 30 * windows:
        base.update({"statut": "REFUSE_SUPPORT",
                     "raison": "au moins 30 lignes par fenêtre "
                               "requises : n=%d, fenêtres=%d"
                               % (len(X), windows)})
        return base
    if not np.all(np.isfinite(X)):
        base.update({"statut": "REFUSE_NON_FINIS",
                     "raison": "valeurs non finies refusées, "
                               "jamais compactées"})
        return base
    if np.any(np.std(X, axis=0) <= 1e-12):
        base.update({"statut": "REFUSE_CONSTANTE",
                     "raison": "colonne constante refusée"})
        return base
    fenetres = np.array_split(X, windows)
    eranks, prs = [], []
    for fen in fenetres:
        er, pr = _direction_erank_pr(fen)
        if er is None:
            base.update({"statut": "REFUSE_DEGENERE",
                         "raison": "fenêtre dégénérée refusée"})
            return base
        eranks.append(er)
        prs.append(pr)
    k = max(1, windows // 3)
    delta_er = float(np.mean(eranks[-k:]) - np.mean(eranks[:k]))
    delta_pr = float(np.mean(prs[-k:]) - np.mean(prs[:k]))
    fam_er = {"delta": delta_er,
              "etiquette": _direction_etiquette(delta_er),
              "trajectoire": [float(v) for v in eranks]}
    fam_pr = {"delta": delta_pr,
              "etiquette": _direction_etiquette(delta_pr),
              "trajectoire": [float(v) for v in prs]}
    base.update({
        "statut": "DIRECTION_RANG_DESCRIPTIVE",
        "colonnes": noms, "n_lignes": int(len(X)),
        "n_fenetres": windows,
        "familles": {"d_erank": fam_er, "d_pr": fam_pr},
        "accord_familles": bool(
            fam_er["etiquette"] == fam_pr["etiquette"]),
        "jamais_moyennees": True,
        "bande_neutre": DIRECTION_RANG_BANDE_NEUTRE,
        "lien_theorie": (
            "C1 confinement contre C5 dynamique-complexité "
            "en mouvement ; aucun lien démontré référence 4 "
            "ni T_log loi"),
        "limites": (
            "signe tenu 2026-12-29 sur systèmes réservés "
            "forts seulement ; systèmes faibles, réel et "
            "transfert non démontrés")})
    return base


def route_direction_rang(argv=None):
    """Route opt-in --direction-rang, lecture descriptive."""
    ap = argparse.ArgumentParser(
        description="Direction du rang effectif d_erank/d_pr : "
                    "deux familles séparées, jamais moyennées, "
                    "descriptif seulement",
        allow_abbrev=False)
    ap.add_argument("--input", required=True)
    ap.add_argument("--columns")
    ap.add_argument("--windows", type=int, default=6)
    ap.add_argument("--output")
    ap.add_argument("--enable-direction-rang",
                    action="store_true")
    q = ap.parse_args(argv)
    header, mat = charger_tableau(q.input)
    input_sha = hashlib.sha256(
        pathlib.Path(q.input).read_bytes()).hexdigest()
    out = direction_rang(
        header, mat, columns=q.columns, windows=q.windows,
        explicite=bool(q.enable_direction_rang),
        input_sha256=input_sha)
    out["source"] = q.input
    out["provenance"] = (
        "fichier fourni par l'appelant ; colonnes flux "
        "déclarées ou toutes hors index ; aucune donnée "
        "embarquée")
    emettre(out, q.output)
    return 2 if str(out.get("statut", "")).startswith(
        "REFUSE") else 0


def direction_rang_autotest():
    """Autotest logiciel direction, aucun verdict scientifique."""
    rng = np.random.default_rng(20261229)
    n, p = 600, 6
    facteur = rng.normal(0, 1, n)[:, None]
    charge_monte = np.linspace(.15, 2.2, n)[:, None]
    X_comp = charge_monte * facteur + rng.normal(0, 1, (n, p))
    charge_desc = np.linspace(2.2, .15, n)[:, None]
    X_exp = charge_desc * facteur + rng.normal(0, 1, (n, p))
    header = ["f%d" % j for j in range(p)]
    comp = direction_rang(header, X_comp, explicite=True)
    exp = direction_rang(header, X_exp, explicite=True)
    sans = direction_rang(header, X_comp, explicite=False)
    court = direction_rang(header, X_comp[:60], explicite=True)
    tests = {
        "compression_signe_negatif_deux_familles": (
            comp["familles"]["d_erank"]["delta"] < 0
            and comp["familles"]["d_pr"]["delta"] < 0
            and comp["familles"]["d_erank"]["etiquette"]
            == "COMPRESSION"),
        "expansion_signe_positif_deux_familles": (
            exp["familles"]["d_erank"]["delta"] > 0
            and exp["familles"]["d_pr"]["delta"] > 0
            and exp["familles"]["d_pr"]["etiquette"]
            == "EXPANSION"),
        "sans_optin_refuse": sans["statut"]
        == "REFUSE_SANS_OPTIN",
        "support_court_refuse": court["statut"]
        == "REFUSE_SUPPORT",
        "jamais_moyennees_verrous": (
            comp["jamais_moyennees"] is True
            and comp["verdict_regime"] is None
            and comp["prediction"] == "NON_DEMONTREE"),
    }
    return {"all_passed": all(tests.values()),
            "passed": sum(tests.values()), "total": len(tests),
            "checks": tests,
            "scope": "direction_rang_logiciel_seulement"}
# Routes canoniques et gouvernance de sortie.
# Routes canoniques par métier. Une porte par tâche, aucun alias :
# les noms anciens sont documentés comme correspondance d'archive,
# ils ne sont pas des commandes de ce fichier.
ROUTES_PAR_METIER = {
    "lecture": {
        "--qualification": "qualification unique avant mesure, "
                           "pas d'échantillonnage déclaré",
        "--ancres": "classes C1-C8, champs et rangs, théorie embarquée",
        "--rang": "score de rang 0-100 par classe, jamais alarme",
    },
    "seuils": {
        "--axe": "trois verdicts lien/cassure/régime le long d'un axe, "
                 "zone d'instabilité multi-fenêtres, jamais point seul",
        "--rotation": "rotations brutes + familles + cascades mono, "
                      "zone d'instabilité multi-fenêtres, "
                      "jamais point seul",
        "--cascade": "cascade 5 seuils, bootstrap, walk-forward, CSD, "
                     "rangs C7/C8 du seuil central contre nulls "
                     "sélectionnés (--nulls, défaut sûr "
                     "iaaft,blanc,fbm_h05 sans permutation ; "
                     "permutation seulement --exchangeability iid ; "
                     "blocs/residus sans iid), zone d'instabilité "
                     "multi-fenêtres, jamais point seul",
        "--mono": "une colonne à la fois, cascade individuelle, "
                  "zone d'instabilité multi-fenêtres, jamais point seul",
        "--cassure": "cassure deux étages contre tendance lisse",
        "--aiguillage": "bruité scan / lisse pics familles / "
                        "abstention, zone multi-fenêtres, "
                        "lecture multi-pas",
    },
    "nulls": {
        "--ancres": "C7 nulls simples, C8 IAAFT seul si --n-null > 0",
        "--rang": "rang contre référence, C7/C8 par classe",
        "--cascade": "rangs C7 (blanc/fbm_h05/blocs/residus/"
                     "permutation iid) et C8 (iaaft seul) du seuil "
                     "central et du score maxsep contre flux nulls",
    },
    "portes_opt_in": {
        "--evaluate-gates": "portes verdict/prédiction opt-in : "
                            "protocole préenregistré JSON, "
                            "calibration externe, candidat "
                            "saturation/transition/surge ou "
                            "abstention, prédiction évaluée "
                            "hors échantillon ou NON_DEMONTREE",
    },
    "conditions_tlog_opt_in": {
        "--tlog-conditions": "T_log sous conditions déclarées : "
                             "opérateur/interaction, axe dimension "
                             "d'espace, multi-échelles b, référence "
                             "du mécanisme ou calibration externe "
                             "jeu A/jeu B, garde m si série "
                             "déclarée, refus si conditions "
                             "absentes et pas de calibration, "
                             "jamais de référence figée, statut "
                             "gradué hors échantillon si "
                             "calibration externe",
    },
    "figures_opt_in": {
        "--figures": "macro multi-JSON (--inputs a.json,b.json "
                     "--output-dir DIR), aucun verdict agrégé ; "
                     "--figures DIR opt-in défaut OFF sur "
                     "--rotation/--cascade/--ancres/--axe/--mono "
                     "écrit micro+méso PNG + sidecar SHA depuis "
                     "le JSON mesuré, sorties inchangées sans flag",
    },
    "survie_opt_in": {
        "--survie": "duree/evenement opt-in : censure a droite "
                    "explicite, qualification avant mesure, "
                    "Kaplan-Meier, log-rank, Cox propre numpy, "
                    "baselines KM global/exponentielle, "
                    "concordance et Brier IPCW hors echantillon, "
                    "non certifie, jamais diagnostic, "
                    "prediction NON_DEMONTREE",
    },
    "calibration_d_opt_in": {
        "--calibration-d": "calibration auto de D opt-in "
                           "explicite (--enable-calibration-d) : "
                           "formule sœur de T_log, découpage "
                           "temporel/blocs déclaré au protocole "
                           "préenregistré, apprend R et s sur le "
                           "bloc A, évalue sur B jamais vu et "
                           "inverse D par trajectoire, refus de "
                           "fuite, domaine de validité nommé, "
                           "jamais de référence figée, statut "
                           "gradué validée/fragile/non validée "
                           "hors échantillon (seuils gelés B)",
    },
    "multi_references_opt_in": {
        "--multi-references": "calibration séparée deux "
                              "références opt-in explicite "
                              "(--enable-multi-references) : "
                              "flot couplé deux observables, "
                              "dc1/dc2 apprises séparément sur "
                              "le bloc A déclaré, évaluées sur "
                              "B jamais vu, refus non "
                              "identifiable nommé, statut "
                              "gradué validée/fragile/non "
                              "validée hors échantillon",
    },
    "direction_rang_opt_in": {
        "--direction-rang": "direction du rang effectif "
                            "opt-in explicite "
                            "(--enable-direction-rang) : "
                            "d_erank/d_pr deux familles "
                            "séparées jamais moyennées, "
                            "descriptif seulement, jamais "
                            "verdict régime",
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
ROUTES_CANONIQUES = sorted(
    {r for groupe in ROUTES_PAR_METIER.values() for r in groupe})
# Correspondance documentée vers l'archive, pas des commandes ici.
CORRESPONDANCE_ARCHIVE = {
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
COMMANDES_EXCLUES_ARCHIVE = [
    "--private-ancres (legacy C1-C5)", "--private-ancres-c1c7",
    "--private-ancres-calibrees", "--private-c5 (dans --ancres)",
    "--private-cassure-v3", "--private-f3-scores",
    "--private-garde-m (dans --mono/--ancres)", "--verify-legacy",
    "--f3", "--blackbox", "--loupe", "--multiaxis",
    "--periodic-exploratory", "--s55-axis", "--s55-spectrum",
    "--s57-multiflux", "--qualified-battery", "--qualified-growth",
    "--prospective", "--mode voie1/voie2/nuage/axe natif",
]

FONCTIONS_ROUTES = {
    "--qualification": route_qualification,
    "--ancres": route_ancres,
    "--rang": route_rang,
    "--axe": route_axe,
    "--rotation": route_rotation,
    "--cascade": route_cascade,
    "--mono": route_mono,
    "--cassure": route_cassure,
    "--aiguillage": route_aiguillage,
    "--hybride": route_hybride,
    "--protocole": route_protocole,
    "--evaluate-gates": route_evaluate_gates,
    "--tlog-conditions": route_tlog_conditions,
    "--figures": route_figures,
    "--survie": route_survie,
    "--calibration-d": route_calibration_d,
    "--multi-references": route_multi_references,
    "--direction-rang": route_direction_rang,
}
# Contrat d'abord, zone/pas ensuite : qualification avant mesure,
# puis zone d'instabilité et pas déclaré sur les routes concernées.
ROUTES = {}
for _route, _fn in FONCTIONS_ROUTES.items():
    _enveloppee = envelopper_contrat(_route, _fn)
    if _route in ZONE_PAS_ROUTES_PAS:
        _enveloppee = _zone_pas_envelopper_route(_route, _enveloppee)
    if _route in FIGURES_ROUTES:
        _enveloppee = figures_envelopper_route(_route, _enveloppee)
    ROUTES[_route] = _enveloppee

AUTOTESTS = {
    "rotation": rotation_autotest,
    "qualification": qualification_autotest,
    "ancres_c1_c8": ancres_c1_c8_autotest,
    "rang": rang_autotest,
    "axe": axe_autotest,
    "cascade": cascade_autotest,
    "mono": mono_autotest,
    "cassure": cassure_autotest,
    "aiguillage": aiguillage_autotest,
    "hybride": hybride_autotest,
    "anti_bord": anti_bord_autotest,
    "garde_m": garde_m_autotest,
    "zone_pas": zone_pas_autotest,
    "exact4_temoin_dormant": exact4_temoin_autotest,
    "gouvernance_anti_decalage": gouvernance_autotest,
    "portes": portes_autotest,
    "figures": figures_autotest,
    "conditions_tlog": conditions_tlog_autotest,
    "survie": survie_autotest,
    "calibration_d": calibration_d_autotest,
    "multi_references": multi_references_autotest,
    "direction_rang": direction_rang_autotest,
}


def verifier():
    """Sceau, routes canoniques, contrats, théorie embarquée."""
    import re
    here = pathlib.Path(__file__).read_bytes()
    m = re.search(rb"(?m)^SCEAU_SHA256 = '([0-9a-f]{64})'$", here)
    seal_ok = False
    if m:
        a, b = m.span(1)
        got = hashlib.sha256(here[:a] + b"0" * 64 + here[b:]).hexdigest()
        seal_ok = got == m.group(1).decode() == SCEAU_SHA256
    routes_ok = sorted(ROUTES_CANONIQUES) == sorted(
        list(FONCTIONS_ROUTES) + ["--verify", "--capabilities",
                                  "--selftest", "--theory",
                                  "--doctor"])
    contrats_ok = sorted(CONTRATS_ROUTES) == sorted(ROUTES_CANONIQUES)
    theorie_ok = hashlib.sha256(
        THEORIE_C1_C8.encode("utf-8")).hexdigest() == THEORIE_C1_C8_SHA256
    zone_ok = all(r in ROUTES for r in ZONE_PAS_ROUTES_PAS)
    survie_ok = ("--survie" in ROUTES
                 and "--survie" in CONTRATS_ROUTES)
    calibration_d_ok = ("--calibration-d" in ROUTES
                        and "--calibration-d" in CONTRATS_ROUTES)
    multi_references_ok = ("--multi-references" in ROUTES
                           and "--multi-references"
                           in CONTRATS_ROUTES)
    direction_rang_ok = ("--direction-rang" in ROUTES
                         and "--direction-rang"
                         in CONTRATS_ROUTES)
    figures_ok = ("--figures" in ROUTES and all(
        "--figures" in CONTRATS_ROUTES[r]["args"]
        for r in FIGURES_ROUTES))
    ok = bool(seal_ok and routes_ok and contrats_ok and theorie_ok
              and zone_ok and figures_ok and survie_ok
              and calibration_d_ok and multi_references_ok
              and direction_rang_ok)
    return {
        "version": VERSION, "schema_id": SCHEMA_ID,
        "monolithe_sha256": hashlib.sha256(here).hexdigest(),
        "seal_verified": seal_ok,
        "routes_canoniques": ROUTES_CANONIQUES,
        "aucune_commande_dormante": routes_ok,
        "contrats_exhaustifs": contrats_ok,
        "theorie_c1_c8_verifiee": theorie_ok,
        "theorie_sha256": THEORIE_C1_C8_SHA256,
        "modules_presents": list(MODULES_PRESENTS),
        "archive_intacte_nommee": (
            "TLog_Private_Next_Monolith.py, version "
            "3.13.0-private-gouvernance-section37, SHA-256 "
            "a17b6068c162633587f92816f8f61c42cdc0a1a8ca2f563d466aa4e6e5"
            "b02b2f"),
        "verdict": "PROPRE_VERIFIE" if ok else "NON_VERIFIE",
        "scope": "intégrité des octets et registre des routes, "
                 "pas authenticité ni science",
        "verdict_regime": None, "prediction": "NON_DEMONTREE",
        "zone_pas_present": zone_ok,
        "figures_opt_in_present": figures_ok,
        "survie_opt_in_present": survie_ok,
        "calibration_d_opt_in_present": calibration_d_ok,
        "multi_references_opt_in_present": multi_references_ok,
        "direction_rang_opt_in_present": direction_rang_ok,
    }


def capacites():
    """Carte des routes, contrats, calibrations, zone et pas."""
    return {
        "version": VERSION, "schema_id": SCHEMA_ID,
        "monolithe_sha256": sha256_fichier(),
        "routes_par_metier": ROUTES_PAR_METIER,
        "routes_canoniques": ROUTES_CANONIQUES,
        "contrats_routes": {
            r: {"schema_id": c["schema"][0],
                "schema_classes": c["schema"][1],
                "ordre": c["ordre"], "nuls": c["nuls"],
                "arguments": sorted(c["args"]),
                "flags": list(c["flags"])}
            for r, c in sorted(CONTRATS_ROUTES.items())},
        "allow_abbrev": False, "ordre_defaut": "undeclared",
        "correspondance_archive_documentee_pas_commandes":
            CORRESPONDANCE_ARCHIVE,
        "commandes_exclues_nommes_dans_archive":
            COMMANDES_EXCLUES_ARCHIVE,
        "hybride": "option explicite --enable-hybride seulement, "
                   "non certifié, jamais diagnostic",
        "classes": CLASSES_C1_C8,
        "theorie_sha256": THEORIE_C1_C8_SHA256,
        "calibrations_provenance": CALIBRATIONS_PROVENANCE,
        "portes_evaluate_gates": {
            "opt_in": True,
            "protocole": "JSON préenregistré requis, domaine "
                         "nommé par l'appelant, haché",
            "calibration": "externe optionnelle, provenance et "
                           "domaine de validité requis",
            "verdict_candidat": ["saturation", "transition",
                                 "surge", "abstention"],
            "rejet": "nuls sans IID, correction Holm/BH, accord "
                     "multi-ancres sans moyenne, stabilité "
                     "m/bloc/échelles",
            "prediction": ["NON_DEMONTREE", "ECHEC_BASELINE",
                           "EVALUEE_SUPERIEURE_HORS_ECHANTILLON"],
            "defaut_routes_prudentes": "inchangé, verdict None"},
        "conditions_tlog_opt_in": {
            "opt_in": True,
            "conditions": "opérateur/interaction déclaré avec "
                          "provenance, axe dimension d'espace, "
                          "multi-échelles b, observable, "
                          "protocole préenregistré, domaine nommé",
            "reference": "mécanisme déclaré (puissance p : "
                         "R=2p/(p-2), s=(p-2)/2) ou calibration "
                         "externe apprise jeu A, testée jeu B, "
                         "SHA distincts requis",
            "refus": "REFUSE_CONDITIONS_ABSENTES si conditions "
                     "incomplètes et calibration absente/invalide",
            "garde_m": "série déclarée : garde m obligatoire ; "
                       "sinon non applicable nommée",
            "garde_fous": "s libre plancher, R libre contre "
                          "référence, RMSE contre pentes libres "
                          "par D (leurres sans référence rejetés)",
            "statut_gradue_hors_echantillon": (
                "calibration externe seulement : "
                "CALIBREE_VALIDEE_HORS_ECHANTILLON / "
                "CALIBREE_FRAGILE / NON_VALIDEE, seuils gelés B "
                "(R2 test, réduction MAE vs nul/référence, "
                "largeurs IC95 bootstrap, zéro fuite) ; "
                "mécanisme déclaré = NON_VALIDEE nommé"),
            "defaut_routes_prudentes": "inchangé, verdict None"},
        "figures_opt_in": {
            "defaut": "OFF, sorties existantes inchangées sans flag",
            "micro_meso": "--figures DIR sur --rotation/--cascade/"
                          "--ancres/--axe/--mono : micro+méso PNG "
                          "+ sidecar figures_<route>_<entree>.json avec "
                          "SHA du JSON source",
            "macro": "route --figures --inputs a.json,b.json "
                     "--output-dir DIR : macro.png + sidecar, "
                     "aucun verdict agrégé",
            "source": "seuils/zones/scores/ancres/étiquette du "
                      "JSON mesuré seulement, aucune valeur "
                      "recalculée ; courbes micro = CSV d'entrée",
            "regles": "zone ombrée, point pointillés si non "
                      "rapportable, score sur chaque barre méso, "
                      "ancres source nommée, C7/C8 absents "
                      "affichés absents, masqué anti-bord jamais "
                      "tracé ni chiffré, candidat seulement si "
                      "verdict_regime issu des portes",
            "matplotlib_absent": "échec nommé REFUS_FIGURES, "
                                 "JSON quand même produit, "
                                 "aucun traceback"},
        "survie_opt_in": {
            "opt_in": True,
            "entrees": "--input --duree --evenement declares, "
                       "--groupe/--id/--covariables optionnels, "
                       "groupe dans Cox seulement "
                       "--groupe-dans-cox explicite",
            "censure": "a droite explicite (evenement 0), "
                       "hypothese independance declaree non "
                       "verifiable, hors perimetre nommes",
            "qualification": "avant mesure dans la route : "
                             "doublons id, non-finis, durees "
                             "negatives, evenement hors {0,1}, "
                             "covariable constante, ligne vide "
                             "jamais compactee refuses",
            "mesures": "Kaplan-Meier, log-rank asymptotique et "
                       "permutation si IID declare, Cox propre "
                       "numpy Efron/Breslow/Schoenfeld, "
                       "baselines KM global et exponentielle",
            "hors_echantillon": "plis stratifies evenement, "
                                "concordance Harrell, Brier "
                                "IPCW modele vs baselines",
            "anti_bord": "petits groupes et evenements par "
                         "parametre en abstention nommee, aucune "
                         "extrapolation hors support",
            "verdict": "descriptif non certifie, jamais "
                       "diagnostic, verdict_regime null, "
                       "prediction NON_DEMONTREE toujours ici"},
        "calibration_d_opt_in": {
            "opt_in": True,
            "explicite": "--enable-calibration-d requis, jamais "
                         "automatique sans déclaration",
            "formule": "T_log(D,b)=s(D-R)ln b ; calibration "
                       "inverse sur A ln u=c+alpha ln b+beta D "
                       "ln b, s=-beta, R=alpha/s ; inversion "
                       "B D_estime=R_A-pente/s_A",
            "decoupage": "temporel ou blocs déclaré au "
                         "protocole préenregistré, blocs A/B "
                         "explicites, embargo optionnel ; le "
                         "code fait le découpage, il ne choisit "
                         "ni blocs, ni domaine, ni seuils",
            "refus_fuite": "blocs recouvrants, lignes non "
                           "assignées ou identiques A/B, "
                           "contenu A=B, temporel inversé, "
                           "embargo violé, conditions partagées "
                           "non autorisées, réponse fournie",
            "identifiabilite": "plancher |s| contrôlé sur A "
                               "et sur B libre",
            "domaine_validite": "domaine nommé, découpage, "
                                "plages D/b de A, SHA "
                                "canoniques A/B distincts ; "
                                "transfert non démontré",
            "statut_gradue_hors_echantillon": (
                "CALIBREE_VALIDEE_HORS_ECHANTILLON / "
                "CALIBREE_FRAGILE / NON_VALIDEE, seuils gelés B "
                "non surchargeables : R2 test ln u et D, mae_D, "
                "réduction MAE vs nul et vs référence, "
                "largeurs IC95 bootstrap R (grappes A) et "
                "mae_D, zéro fuite ; fuite/refus = NON_VALIDEE ; "
                "ni loi, ni référence 4, ni régime, ni "
                "prédiction"),
            "defaut_routes_prudentes": "inchangé, verdict None"},
        "multi_references_opt_in": {
            "opt_in": True,
            "explicite": "--enable-multi-references requis, "
                         "jamais automatique sans déclaration",
            "formule": "d ln u/dl=s1(dc1-D)-a*u-b*v ; "
                       "d ln v/dl=s2(dc2-D)-c*v-d*u ; l=ln b",
            "decoupage": "temporel ou blocs déclaré au "
                         "protocole préenregistré, blocs A/B "
                         "explicites ; dc1/dc2 apprises sur A, "
                         "évaluées sur B jamais vu, ancres "
                         "initiales exclues des métriques",
            "refus_non_identifiable": "observable "
                                      "identiquement nulle, "
                                      "axe D/échelles "
                                      "insuffisants, pente "
                                      "sous plancher, IC95 dc "
                                      "trop larges, jacobienne "
                                      "quasi singulière : dc "
                                      "null, jamais inventées",
            "statut_gradue_hors_echantillon": (
                "CALIBREE_VALIDEE_HORS_ECHANTILLON / "
                "CALIBREE_FRAGILE / NON_VALIDEE, seuils gelés "
                "2026-12-28 non surchargeables (MAE log test, "
                "R2 log, réduction vs persistance, largeurs "
                "IC95 dc, zéro fuite) ; ni loi, ni référence "
                "4, ni régime, ni prédiction"),
            "defaut_routes_prudentes": "inchangé, verdict None"},
        "direction_rang_opt_in": {
            "opt_in": True,
            "explicite": "--enable-direction-rang requis, "
                         "jamais automatique sans déclaration",
            "familles": "d_erank et d_pr séparées, un vote "
                        "chacune, jamais moyennées",
            "lecture": "delta dernier tiers moins premier "
                       "tiers de fenêtres, bande neutre 0.15, "
                       "descriptif seulement",
            "provenance": "candidate V4.8.0 testée 2026-12-29 "
                          "protocole gelé, signe tenu "
                          "systèmes réservés forts ; réel et "
                          "transfert non démontrés",
            "defaut_routes_prudentes": "inchangé, verdict None"},
        "cascade_nulls": {
            "nulls_autorises": list(NULLS_CASCADE_AUTORISES),
            "alias": dict(NULLS_CASCADE_ALIAS),
            "defaut_sur_sans_permutation":
                list(NULLS_CASCADE_DEFAUT),
            "permutation": "explicite seulement avec "
                           "--exchangeability iid déclaré",
            "blocs": "permutation circulaire par blocs, longueur "
                     "--block-len ou max(5, round(n^(1/3)))",
            "residus": "tendance lisse spline df4 + résidus "
                       "permutés conjointement",
            "classes": "iaaft=C8, autres=C7, jamais moyennés",
            "anti_bord": "seuil central au bord : rangs masqués "
                         "sauf --descriptive-bord étiqueté"},
        "verdict_regime": None, "prediction": "NON_DEMONTREE",
        "note": ("aucune commande dormante ; référence 4, T_log et "
                 "prédiction non démontrés"),
        "zone_instabilite_et_pas": {
            "routes_zone": list(ZONE_PAS_ROUTES_SEUILS),
            "routes_pas": list(ZONE_PAS_ROUTES_PAS),
            "fenetres_declarees": {
                "tailles_frac": list(ZONE_PAS_TAILLES_FENETRES),
                "departs_pas_frac": 0.10, "n_fenetres": 22},
            "plancher_largeur_pts": ZONE_PAS_PLANCHER_LARGEUR_PTS,
            "plancher_provenance": (
                "calibration synthétique dev23, graines distinctes de "
                "la validation, couverture S2 locale 19/20, S1 20/20 ; "
                "checkpoints/dev23_zone_pas/calibration_plancher.json"),
            "etiquette_zone_large_pts":
                ZONE_PAS_LARGEUR_MAX_ETROITE_PTS,
            "point_rapportable_seul": False,
            "facteurs_multi_pas_defaut": list(ZONE_PAS_FACTEURS_DEFAUT),
            "pas_non_declare": "dégradation nommée PAS_NON_DECLARE, "
                               "non bloquant",
            "protocole_sha256": (
                "934169d9f1632794c59b8b8a3056ec48a39b43172f7c741c897a"
                "2466f0cca5da"),
            "note": ("analyse seulement ; référence 4, T_log, régime, "
                     "prédiction non démontrés")},
    }


def autotests():
    """Autotests logiciels seulement, aucun verdict scientifique."""
    tests = {}
    for nom, fn in AUTOTESTS.items():
        try:
            res = fn()
            tests[nom] = bool(res.get("all_passed")) \
                if isinstance(res, dict) else bool(res)
        except Exception as exc:
            tests[nom] = False
            tests[nom + "_erreur"] = "%s: %s" % (type(exc).__name__, exc)
    ver = verifier()
    tests["verify_propre"] = ver["verdict"] == "PROPRE_VERIFIE"
    tests["aucune_commande_dormante"] = \
        sorted(ROUTES) == sorted(FONCTIONS_ROUTES)
    ok = all(v for v in tests.values() if isinstance(v, bool))
    return {"version": VERSION, "schema_id": SCHEMA_ID,
            "monolithe_sha256": sha256_fichier(),
            "all_passed": ok,
            "passed": sum(1 for v in tests.values() if v is True),
            "total": sum(1 for v in tests.values()
                         if isinstance(v, bool)),
            "checks": tests,
            "scope": "software contracts only; no scientific "
                     "model acceptance"}


def main(argv=None):
    """Dispatch : routes canoniques seulement, rien d'autre."""
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args in (["-h"], ["--help"]):
        print("TLog Universel Propre %s\nRoutes canoniques :\n%s"
              % (VERSION, "\n".join(
                  "  %s : %s" % (r, d)
                  for groupe in ROUTES_PAR_METIER.values()
                  for r, d in groupe.items())))
        return 0
    route = args[0]
    if route in ROUTES:
        return int(ROUTES[route](args[1:]) or 0)
    if route in ("--verify", "--capabilities", "--selftest",
                 "--theory", "--doctor"):
        output, erreur = _parse_sortie(args[1:])
        if erreur:
            emettre(injecter_gouvernance(
                {"statut": "REFUS", "raison": erreur,
                 "route": route, "verdict_regime": None,
                 "prediction": "NON_DEMONTREE"}, route), None)
            return 2
        raison_chemin = _raison_collision_chemins([], [output])
        if raison_chemin:
            emettre(injecter_gouvernance(
                {"statut": "REFUS", "raison": raison_chemin,
                 "route": route, "verdict_regime": None,
                 "prediction": "NON_DEMONTREE"}, route), None)
            return 2
        if route == "--verify":
            out = verifier()
            emettre(out, output)
            return 0 if out["verdict"] == "PROPRE_VERIFIE" else 2
        if route == "--capabilities":
            emettre(capacites(), output)
            return 0
        if route == "--selftest":
            out = autotests()
            emettre(out, output)
            return 0 if out["all_passed"] else 1
        if route == "--theory":
            emettre({"version": VERSION, "schema_id": SCHEMA_ID,
                     "monolithe_sha256": sha256_fichier(),
                     "theorie_sha256": THEORIE_C1_C8_SHA256,
                     "theorie_c1_c8": THEORIE_C1_C8}, output)
            return 0
        import platform
        emettre({"version": VERSION, "schema_id": SCHEMA_ID,
                 "python": platform.python_version(),
                 "numpy": np.__version__,
                 "routes_canoniques": ROUTES_CANONIQUES,
                 "monolithe_sha256": sha256_fichier()}, output)
        return 0
    emettre({
        "statut": "REFUS", "raison": "commande inconnue ou dormante "
        "exclue : %s" % route,
        "routes_canoniques": ROUTES_CANONIQUES,
        "archive": "anciennes routes dans "
                   "TLog_Private_Next_Monolith.py intact",
        "version": VERSION, "schema_id": SCHEMA_ID,
        "monolithe_sha256": sha256_fichier(),
        "verdict_regime": None, "prediction": "NON_DEMONTREE"}, None)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
