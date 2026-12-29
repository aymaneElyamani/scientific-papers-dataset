"<div align="center">

# Scientific Papers to Dataset

**Extraction automatique des métadonnées et du contenu textuel d'articles scientifiques**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![PyPDF2](https://img.shields.io/badge/PyPDF2-3.x-red)](https://pypdf2.readthedocs.io/)

</div>

## Plan du README

- [Présentation](#présentation)
- [Structure du dépôt](#structure-du-dépôt)
- [Dataset généré](#dataset-généré)
- [Pipeline d'extraction](#pipeline-dextraction)
  - [Inventaire](#inventaire)
  - [Lecture des PDF](#lecture-des-pdf)
  - [Détection de l'éditeur](#détection-de-léditeur)
  - [Extraction des métadonnées](#extraction-des-métadonnées)
- [Installation](#installation)
  - [Sous Windows — PowerShell](#sous-windows--powershell)
  - [Sous Linux ou macOS](#sous-linux-ou-macos)
- [Utilisation](#utilisation)
- [Audit manuel et évaluation](#audit-manuel-et-évaluation)
- [Limites connues](#limites-connues)
- [Pistes d'amélioration](#pistes-damélioration)

## Présentation

Ce projet transforme un corpus d'articles scientifiques au format PDF en un
jeu de données structuré au format CSV. Le traitement est principalement
réalisé dans un notebook Jupyter avec **PyPDF2**, des expressions régulières
Python et des règles adaptées aux mises en page de plusieurs éditeurs.

Le pipeline couvre les étapes suivantes :

1. inventaire des fichiers PDF du corpus ;
2. lecture des pages, du texte et des métadonnées PDF ;
3. détection de l'éditeur ;
4. extraction du titre, du journal, des auteurs et des affiliations ;
5. extraction de l'auteur correspondant, de son email, de l'année, du DOI,
   des mots-clés et de l'abstract ;
6. construction d'un tableau pandas ;
7. export vers un fichier CSV ;
8. audit manuel et analyse de la qualité des résultats.

Le corpus fourni contient **12 articles PDF**, répartis entre :

| Éditeur | Nombre d'articles |
|---|---:|
| Elsevier | 4 |
| IEEE | 2 |
| MDPI | 2 |
| Springer | 2 |
| Taylor & Francis | 2 |
| **Total** | **12** |

## Structure du dépôt

```text
scientific-papers-dataset/
├── papers/                              # Corpus PDF source
│   ├── Elsevier/
│   ├── IEEE/
│   ├── MDPI/
│   ├── Springer/
│   └── Taylor&Francis/
├── scientific_papers/
│   ├── notebook/
│   │   └── scientific_papers.ipynb     # Pipeline d'extraction complet
│   └── output/
│       └── papers_dataset.csv           # Jeu de données généré
├── TP_Scientific_Papers_to_Dataset.pdf # Énoncé du travail pratique
├── requirements.txt                     # Dépendances principales
└── README.md
```

## Dataset généré

Le fichier [papers_dataset.csv](scientific_papers/output/papers_dataset.csv)
contient une ligne par article.

| Colonne | Description |
|---|---|
| `source_file` | Chemin relatif du PDF depuis le dossier `papers/` |
| `title` | Titre de l'article |
| `journal` | Nom de la revue ou de la conférence |
| `publisher` | Éditeur détecté : Elsevier, IEEE, MDPI, Springer ou Taylor & Francis |
| `authors` | Liste textuelle des auteurs |
| `affiliations` | Adresses et affiliations associées aux auteurs |
| `corresponding_author` | Auteur correspondant |
| `corresponding_email` | Adresse électronique correspondante |
| `abstract` | Résumé extrait du début de l'article |
| `year` | Année de publication |
| `doi` | Digital Object Identifier |
| `keywords` | Mots-clés de l'article |
| `raw_text` | Texte complet extrait page par page |
| `extraction_notes` | Avertissements ou erreurs rencontrés pendant l'extraction |

Les champs `raw_text` et `extraction_notes` servent principalement au contrôle
et au diagnostic. Ils ne représentent pas des métadonnées bibliographiques
classiques.

## Pipeline d'extraction

### Inventaire

Le notebook parcourt récursivement `papers/` à la recherche des fichiers PDF.
Pour chaque fichier, il conserve son chemin relatif et son éditeur, puis
effectue un premier bilan du corpus.

### Lecture des PDF

Pour chaque PDF, `PyPDF2.PdfReader` ouvre le document et permet de :

- compter le nombre de pages ;
- extraire le texte page par page ;
- lire les métadonnées intégrées lorsqu'elles sont disponibles ;
- détecter les PDF protégés ou illisibles ;
- ajouter une note explicative en cas d'échec.

Les fichiers sont évalués avec les statuts suivants :

- `OK` : texte extractible obtenu ;
- `Encrypted` : PDF chiffré ;
- `No text extracted` : aucune chaîne textuelle n'a pu être extraite ;
- `Unreadable` : erreur de lecture ou format incompatible.

> Un PDF peut être consultable mais ne pas contenir de texte exploitable
> (par exemple lorsqu'il s'agit d'une numérisation). Dans ce cas, une étape
> OCR serait nécessaire.

### Détection de l'éditeur

La fonction de détection combine le chemin du fichier et le contenu PDF. Les
indices utilisés comprennent, selon les cas, les logos, les noms de revue,
les termes propres à un éditeur et les domaines ou DOI caractéristiques.

### Extraction des métadonnées

Les fonctions du notebook recherchent les champs à partir de la première page
et, pour certains champs, du texte complet :

- **Titre** : repérage dans la zone de début du PDF ;
- **Auteurs et affiliations** : extraction depuis les blocs bibliographiques ;
- **Auteur correspondant** : recherche associée aux mentions d'auteur
  correspondant ;
- **Email** : expression régulière pour les adresses électroniques ;
- **Année** : priorité aux mentions de publication, au copyright puis au DOI ;
- **DOI** : priorité à la première page et au texte principal, avec rejet des
  DOI tronqués ;
- **Mots-clés** : détection des sections de mots-clés selon chaque mise en page ;
- **Abstract** : recherche étendue pour gérer plusieurs formulations de titre
  de section.

Les règles sont spécifiques aux formats observés dans le corpus : elles sont
plus transparentes qu'un modèle externe, mais peuvent échouer sur une nouvelle
mise en page.

## Installation

### Prérequis

- Windows, Linux ou macOS ;
- Python 3.10 ou supérieur recommandé ;
- Jupyter Notebook ou JupyterLab ;
- environ 1 Go d'espace disque recommandé si un environnement virtuel complet
  est créé.

### Sous Windows — PowerShell

Depuis la racine du dépôt :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pandas jupyter
```

Si l'installation active un environnement virtuel existant mais que
`Activate.ps1` est bloqué par la politique PowerShell, exécuter :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Sous Linux ou macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pandas jupyter
```

La seule dépendance déclarée dans `requirements.txt` est actuellement
`PyPDF2>=3.0,<4.0`. Pandas et Jupyter sont nécessaires pour exécuter le
notebook complet.

## Utilisation

1. Placer les articles PDF dans les sous-dossiers correspondant à leur éditeur
   sous `papers/`.
2. Activer l'environnement virtuel.
3. Lancer Jupyter :

```bash
jupyter notebook
```

4. Ouvrir
   [scientific_papers/notebook/scientific_papers.ipynb](scientific_papers/notebook/scientific_papers.ipynb).
5. Exécuter les cellules du début à la fin avec **Restart & Run All**.
6. Vérifier le résultat dans
   [scientific_papers/output/papers_dataset.csv](scientific_papers/output/papers_dataset.csv).

Le notebook doit être lancé depuis son environnement Jupyter afin que les
chemins relatifs vers `../../papers` et `../output` soient résolus
correctement.

## Audit manuel et évaluation

Un audit manuel porte sur cinq articles représentant chacun un éditeur
(Elsevier, IEEE, MDPI, Springer et Taylor & Francis). Les valeurs extraites ont
été comparées aux PDF d'origine.

Cet audit a permis notamment de corriger :

- une année incorrecte causée par la première année rencontrée dans la page ;
- des DOI incomplets ou issus de la bibliographie ;
- des mots-clés placés différemment selon les éditeurs ;
- des correspondances du titre ou du journal affectées par la mise en page ;
- les expressions régulières utilisées pour l'abstract.

Les corrections de vérité terrain utilisées pour l'évaluation ne sont pas
exportées dans le fichier CSV. L'unique jeu de données distribué reste
`papers_dataset.csv`.

## Limites connues

- Les résultats dépendent fortement de la qualité du texte extrait par PyPDF2.
- Les expressions régulières ne sont pas robustes à toutes les mises en page.
- Les métadonnées PDF intégrées peuvent être absentes ou incorrectes.
- Les PDF scannés ou composés uniquement d'images nécessitent une OCR.
- Les PDF chiffrés peuvent empêcher toute lecture.
- Une revue humaine reste nécessaire pour les données utilisées dans une
  analyse scientifique.

## Pistes d'amélioration

Les étapes suivantes permettraient d'améliorer la robustesse du projet :

- OCR avec Tesseract pour les PDF scannés ;
- normalisation linguistique et détection des sections avec spaCy ;
- extraction structurée avec des modèles NLP ou des LLM ;
- validation de la structure des DOI, emails et années ;
- tests unitaires sur des échantillons représentatifs ;
- stockage sous plusieurs formats, comme JSON ou JSONL ;
- séparation complète entre les fonctions Python réutilisables et le notebook ;
- comparaison automatisée avec des annotations de référence."
