# Cahier des Charges - Projet random_list_app

**Version :** 1.0
**Date :** 04/10/2025

---

## 1. Vision et Périmètre du Projet

### 1.1. Vision

*   **Pitch :** Une application de bureau simple pour mélanger une liste d'éléments fournis par l'utilisateur et sauvegarder le résultat.
*   **Objectif Principal (Le "Pourquoi") :** L'objectif de ce projet est de prendre une application existante simple et de la mettre aux normes d'un projet d'ingénierie logicielle robuste. Il sert de cas pratique pour l'application des principes de notre manifeste, en se concentrant sur l'amélioration des tests, la documentation, et la mise en place d'une intégration continue.

### 1.2. Périmètre Fonctionnel (Le "Quoi")

*   **Fonctionnalités Clés (MVP) :**
    *   `[x]` En tant qu'utilisateur, je peux saisir une liste d'éléments dans un champ de texte.
    *   `[x]` En tant qu'utilisateur, je peux cliquer sur un bouton pour déclencher le mélange de la liste.
    *   `[x]` En tant qu'utilisateur, je peux voir le résultat de la liste mélangée dans l'interface.
    *   `[✅]` En tant qu'utilisateur, je peux cliquer sur un bouton pour sauvegarder la liste mélangée dans un fichier texte.
*   **Fonctionnalités Futures (Post-MVP) :**
    *   `[ ]` Permettre de choisir le séparateur (virgule, espace, point-virgule).
    *   `[ ]` Charger une liste depuis un fichier.

---

## 2. Exigences d'Architecture et de Conception (ARC)

### 2.1. Principes Généraux

*   **ARC-01 (Architecture en Couches) :** L'application doit respecter une architecture en couches logiques (Présentation, Logique Métier, Accès aux Données) pour garantir la **Séparation des Préoccupations**, en suivant le pattern **Modèle-Vue-Contrôleur (MVC)**.
*   **ARC-02 (Principes SOLID) :** Le code doit adhérer aux principes de conception SOLID, avec une attention particulière au **Principe de Responsabilité Unique (SRP)**.
*   **ARC-03 (Design Patterns) :** Les Design Patterns pertinents doivent être utilisés à bon escient.

### 2.2. Application au Projet

*   **Stack Technologique :**
    *   **Langage :** Python 3
    *   **Interface Graphique :** Tkinter
    *   **Tests :** Pytest
*   **Architecture Concrète :**
    *   **Modèle :** Le module `logic.py` contient les données et les règles métier (`clean_entry`, `shuffle_list`).
    *   **Vue :** Les méthodes de création et de disposition des widgets dans `main.py`.
    *   **Contrôleur :** La méthode `_on_shuffle_click` dans `main.py` qui orchestre les interactions.

---

## 3. Exigences du Cycle de Vie et de la Méthodologie (SDLC)

*   **SDLC-01 (Agilité) :** Le projet est géré via un backlog de produit (`roadmap.md`) avec des User Stories.
*   **SDLC-02 (Gestion de Version) :** Le code est géré avec Git, en utilisant des messages de commit sémantiques. Un `.gitignore` est en place.
*   **SDLC-03 (Documentation) :** Le projet inclut un `README.md` et un document d'architecture (`architecture.md`).
*   **SDLC-04 (Conception Préalable) :** Pour chaque tâche technique, un algorithme en langage naturel doit être défini et validé avant l'écriture du code. Ces algorithmes sont centralisés dans `docs/algorithms.md`.

---

## 4. Exigences de Qualité et de Maintenabilité (MAINT)

*   **MAINT-01 (Lisibilité du Code) :** Le code doit être propre et lisible. L'utilisation d'un linter (`flake8`, `black`) est encouragée.
*   **MAINT-02 (Documentation du Code) :** Les fonctions, classes et modules publics doivent être documentés via des docstrings (PEP 257).
*   **MAINT-03 (Non-Répétition - DRY) :** La duplication de code doit être évitée en factorisant la logique commune.

---

## 5. Exigences de Testabilité et de Validation (TEST)

*   **TEST-01 (Stratégie de Test) :** Le projet inclut une suite de tests automatisés basés sur la **Pyramide des Tests**, avec une base solide de **tests unitaires**.
*   **TEST-02 (Testabilité de la Logique) :** La logique métier (`logic.py`) est isolée de l'UI pour être testable unitairement.
*   **TEST-03 (Couverture des Cas) :** Les tests couvrent les cas **nominaux**, **limites** et d'**erreur**.
*   **TEST-04 (Framework de Test) :** Le framework `pytest` est utilisé.

---

## 6. Exigences de Robustesse et de Sécurité (ROB/SEC)

*   **ROB-01 (Gestion des Erreurs) :** Le système distingue les **erreurs attendues** (utilisateur) des **erreurs inattendues** (bugs), avec des messages adaptés.
*   **SEC-01 (Validation des Entrées) :** Toute donnée provenant de l'utilisateur est validée et nettoyée (`clean_entry`).
*   **SEC-02 (Gestion des Secrets) :** Aucun secret ne doit être écrit en dur dans le code (non applicable pour le MVP actuel, mais reste une règle).

---

## 7. Exigences de Reproductibilité et de Distribution (REPRO/DIST)

*   **REPRO-01 (Gestion des Dépendances) :** Les dépendances sont listées dans `requirements.txt`.
*   **REPRO-02 (Environnement Isolé) :** Le projet est développé dans un environnement virtuel Python (`.venv`).
*   **DIST-01 (Packaging) :** (Objectif futur) L'application devra pouvoir être empaquetée en un exécutable autonome (ex: `PyInstaller`).