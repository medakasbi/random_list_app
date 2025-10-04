# Random List App

**Une application de bureau simple pour mélanger une liste d'éléments et sauvegarder le résultat.**

Ce projet est avant tout un cas d'étude pour l'application des principes d'ingénierie logicielle (tests, architecture, documentation, etc.) sur une application Python simple, dans le cadre d'un parcours de mentorat.

![Aperçu de l'application](docs/assets/screenshot.png)

## Fonctionnalités

*   Saisie d'une liste d'éléments séparés par des virgules.
*   Mélange de la liste en un seul clic.
*   Affichage du résultat directement dans l'interface.
*   Sauvegarde de la liste mélangée dans un fichier texte.
*   Gestion des erreurs (ex: champ de saisie vide).
*   L'interface guide l'utilisateur en désactivant les actions non disponibles (ex: le bouton "Sauvegarder" est désactivé si aucun résultat n'est généré).

## Stack Technique

*   **Langage :** Python 3
*   **Interface Graphique :** Tkinter (bibliothèque standard)
*   **Tests :** Pytest avec `pytest-cov` pour la couverture de code.
*   **Qualité du code :** Flake8 pour le linting.

## Installation

Ce projet utilise Python 3. Il est **fortement recommandé** de l'exécuter dans un environnement virtuel.

1.  **Clonez le dépôt** (si applicable) et naviguez dans le répertoire du projet.

2.  **Créez et activez un environnement virtuel :**
    ```bash
    # Créez l'environnement
    python -m venv .venv
 
    # Activez-le (Windows)
    .venv\Scripts\activate
 
    # Activez-le (macOS/Linux)
    source .venv/bin/activate
    ```

3.  **Installez les dépendances :**
    ```bash
    pip install -r requirements.txt
    ```
## Utilisation

1.  Assurez-vous d'être à la racine du projet et que votre environnement virtuel est activé.
2.  Lancez l'application avec la commande suivante :

```bash
python main.py
```

## Tests

Pour lancer la suite de tests, utilisez `pytest` :

```bash
pytest
```