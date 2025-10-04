# Feuille de Route Unifiée - `random_list_app`

Ce document est notre unique source de vérité pour la planification. Il fusionne la vision produit (User Stories) avec la vision technique (tâches d'ingénierie).

---

## Règle Fondamentale de Développement

**Conception d'abord :** Pour chaque User Story ou tâche technique, avant de commencer le code, une étape de conception algorithmique est obligatoire. L'apprenant doit proposer un algorithme en langage naturel (stocké dans `docs/algorithms.md`) qui sera revu et validé par le Mentor IA. Cette règle applique l'exigence `SDLC-04` de notre cahier des charges.

---

## Backlog Actif par Étapes

### Étape 1 : Finalisation du MVP (Priorité Haute)
*   **Objectif :** Rendre l'application pleinement fonctionnelle.
*   **User Stories Concernées :** `US-4.1`, `US-4.2`

### Étape 2 : Robustesse et Qualité (Priorité Haute)
*   **Objectif :** Atteindre un haut niveau de confiance dans notre code et automatiser les vérifications de qualité.
*   **Tâches & User Stories :**
    *   ✅ `(Audit TEST-03)` Compléter les tests unitaires pour les cas limites.
    *   ✅ `(Audit Bonus)` Mesurer la couverture de test avec `pytest-cov`.
    *   ✅ `(Audit MAINT-01)` Mettre en place un Linter (`flake8` ou `black`).

### Étape 3 : Amélioration UI/UX (Priorité Moyenne)
*   **Objectif :** Améliorer l'expérience utilisateur et l'esthétique de l'application.
*   **User Stories Concernées :** `US-8.1`

### Étape 4 : Industrialisation (DevOps) (Priorité Moyenne)
*   **Objectif :** Automatiser la validation et la préparation à la distribution du projet.
*   **User Stories Concernées :** `US-5.1`, `US-5.2`

### Étape 5 : Distribution (Priorité Basse)
*   **Objectif :** Rendre l'application facilement distribuable.
*   **User Stories Concernées :** `US-6.1`

### Étape 6 : Chargement depuis Excel (Post-MVP)
*   **Objectif :** Permettre à l'utilisateur de charger des listes depuis un fichier Excel.
*   **User Stories Concernées :** `US-7.1`, `US-7.2`, `US-7.3`, `US-7.4`, `US-7.5`

---

## Backlog Détaillé (User Stories)

| Statut | Epic (Thématique)          | User Story (Récit Utilisateur)                                                                                                                              | Priorité |
| :----: | -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | :------: |
|   ✅    | **0. Environnement**       | **US-0.1 :** En tant que développeur, je veux configurer un environnement virtuel (`.venv`) et un `.gitignore` pour garantir un projet propre et reproductible. | **Haute**  |
|   ✅    | **1. UI - Squelette**      | **US-1.1 :** En tant que développeur, je veux implémenter la classe `ListPermutatorApp` et la fenêtre principale pour avoir une base de code exécutable.        |  **Haute**   |
|   ✅    |                            | **US-1.2 :** En tant qu'utilisateur, je veux voir tous les widgets (champ de saisie, labels, boutons) pour comprendre l'interface.                           |  **Haute**   |
|   ✅    |                            | **US-1.3 :** En tant qu'utilisateur, je veux que les widgets soient disposés de manière logique et aérée pour une utilisation intuitive.                      |  **Haute**   |
|   ✅    | **2. Environnement de Test** | **US-2.1 :** En tant que développeur, je veux configurer l'environnement de test avec `pytest` pour pouvoir écrire et lancer des tests unitaires.             | **Haute**  |
|   ✅    | **3. Logique & Tests (TDD)** | **US-3.1 :** En tant que développeur, je veux écrire un **test unitaire qui échoue** pour la logique de permutation afin de garantir sa testabilité dès le départ. | **Haute**  |
|   ✅    |                            | **US-3.2 :** En tant que développeur, je veux implémenter la logique de permutation pour que le test unitaire passe au vert.                                    | **Haute**  |
|   ✅    |                            | **US-3.3 :** En tant qu'utilisateur, je veux que la logique de permutation soit connectée à l'interface pour que le résultat s'affiche au clic sur "Mélanger !". | **Haute**  |
|   ✅    |                            | **US-3.4 :** En tant que développeur, je veux ajouter des tests pour les cas d'erreur (ex: champ vide) et implémenter la gestion de ces erreurs.              | Moyenne  |
|   ✅    | **4. Interaction Fichier**   | **US-4.1 :** En tant qu'utilisateur, après un mélange, je veux pouvoir cliquer sur "Sauvegarder" pour enregistrer le résultat dans un fichier texte.         | Moyenne  |
|   ✅    |                            | **US-4.2 :** En tant que développeur, je veux que le bouton "Sauvegarder" soit inactif s'il n'y a aucun résultat à sauvegarder, pour guider l'utilisateur.    |  Basse   |
|   ✅    | **5. Qualité & Doc**       | **US-5.1 :** En tant que développeur, je veux documenter mon code avec des docstrings claires pour en faciliter la maintenance future.                      |  Basse   |
|   ✅    |                            | **US-5.2 :** En tant que développeur, je veux créer un fichier `README.md` expliquant le but du projet et comment l'exécuter.                               |  Basse   |
|   ✅    | **6. Distribution**        | **US-6.1 :** En tant que développeur, je veux packager l'application en un exécutable autonome pour une distribution facile.                               |  Basse   |
|   ⚪️    | **7. Interaction Fichier Avancée** | **US-7.1 :** En tant qu'utilisateur, je veux un bouton "Charger Excel" pour pouvoir sélectionner un fichier sur mon ordinateur. |  Basse   |
|   ⚪️    |                            | **US-7.2 :** En tant qu'utilisateur, une fois le fichier chargé, je veux pouvoir choisir une feuille de calcul via un menu déroulant. |  Basse   |
|   ⚪️    |                            | **US-7.3 :** En tant qu'utilisateur, après avoir choisi une feuille, je veux pouvoir choisir une colonne de données via un second menu déroulant. |  Basse   |
|   ⚪️    |                            | **US-7.4 :** En tant qu'utilisateur, une fois la colonne choisie, je veux que ses données soient chargées dans le champ de saisie principal. |  Basse   |
|   ⚪️    |                            | **US-7.5 (Tech):** En tant que développeur, je veux intégrer `pandas` et `openpyxl` au projet pour lire les fichiers `.xlsx`. |  Basse   |
|   ✅    | **8. Amélioration UI/UX**  | **US-8.1 :** En tant qu'utilisateur, je veux une interface plus agréable visuellement, avec un schéma de couleurs et une police cohérents. | Moyenne  |