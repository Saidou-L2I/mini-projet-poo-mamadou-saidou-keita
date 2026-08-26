# Mini-projet POO — Une médiathèque en Python

## Description

Ce projet consiste à programmer la gestion d'une petite médiathèque en Python avec des livres, des DVD, des adhérents et des emprunts.

Le projet met en œuvre les principaux concepts de la programmation orientée objet : abstraction, encapsulation, héritage et polymorphisme.

## Structure du projet

```text
mini-projet-poo-mamadou-saidou-keita/
│
├── README.md
├── .gitignore
├── requirements.txt
├── main.py
│
├── mediatheque/
│   ├── __init__.py
│   ├── documents.py
│   ├── adherent.py
│   ├── mediatheque.py
│   └── erreurs.py
│
└── tests/
    └── test_mediatheque.py
```

## Installation

Créer un environnement virtuel Python :

```bash
python -m venv .venv
```

Activer l'environnement virtuel sous Windows :

```powershell
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```bash
python -m pip install -r requirements.txt
```

## Lancer la démonstration

Depuis la racine du projet :

```bash
python main.py
```

La démonstration présente notamment la création de documents, l'inscription d'un adhérent, un emprunt, la gestion d'un document déjà emprunté et l'affichage polymorphe des documents disponibles.

## Lancer les tests

```bash
python -m pytest -q
```

Les tests vérifient les différentes fonctionnalités du projet.

## Auteur

## Auteurs

- Mamadou Saidou Keita
- Serigne Saliou Mbacké