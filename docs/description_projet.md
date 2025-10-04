# Description du Projet : random_list_app

---

## 1. Vision du Projet

### Nom du Projet

`random_list_app`

### Pitch (en une phrase)

Une application de bureau simple pour mélanger une liste d'éléments fournis par l'utilisateur et sauvegarder le résultat.

### Problématique

Avoir besoin de mélanger rapidement une liste d'éléments (noms pour un tirage au sort, tâches à faire, etc.) sans utiliser un outil en ligne ou un script en ligne de commande.

### Solution Envisagée

Une application de bureau simple, autonome et robuste développée en Python avec Tkinter, en appliquant les standards de l'ingénierie logicielle (tests, documentation, qualité de code).

---

## 2. Périmètre et Fonctionnalités (Le "Quoi")

### Fonctionnalités Clés (MVP)

*   `[✅]` En tant qu'utilisateur, je peux saisir une liste d'éléments dans un champ de texte.
*   `[✅]` En tant qu'utilisateur, je peux cliquer sur un bouton pour déclencher le mélange de la liste.
*   `[✅]` En tant qu'utilisateur, je peux voir le résultat de la liste mélangée dans l'interface.
*   `[✅]` En tant qu'utilisateur, je peux cliquer sur un bouton pour sauvegarder la liste mélangée dans un fichier texte.

### Fonctionnalités Futures (Post-MVP)

*   `[⚪️]` Améliorer l'interface (thème, couleurs, polices).
*   `[⚪️]` Charger une liste depuis un fichier (texte, CSV, Excel).
*   `[⚪️]` Packager l'application en un exécutable autonome.

### Ce que le projet ne fera PAS

*   Le projet ne gérera pas plusieurs fenêtres ou des configurations complexes.
*   Il n'y aura pas de connexion à des services externes.

---

## 3. Architecture et Technologies (Le "Comment")

### Stack Technologique

*   **Langage :** Python 3
*   **Interface Graphique :** Tkinter (bibliothèque standard)
*   **Tests :** Pytest, pytest-cov
*   **Qualité de code :** flake8

### Diagramme d'Architecture Simplifié

```
+------------------------------------+
|         UI (main.py)               |
| Fenêtre, Boutons, Champs de Texte  |
|       (Vue & Contrôleur)           |
+------------------------------------+
                 |
                 | Appelle
                 v
+------------------------------------+
|      Logique (logic.py)            |
|          (Modèle)                  |
+------------------------------------+
```