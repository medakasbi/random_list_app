# Architecture en Couches du Projet

Ce document décrit l'architecture logique du projet "Permutateur de Liste" en utilisant le modèle d'architecture en couches. L'objectif est d'appliquer le principe de **Séparation des Préoccupations** pour rendre l'application plus maintenable, testable et évolutive.

Même pour un projet simple, penser en termes de couches permet d'acquérir des réflexes de conception logicielle robustes.

## Le Modèle à 3 Couches

Nous pouvons décomposer notre application en trois couches logiques distinctes :

1.  **Couche de Présentation (UI)** : Ce que l'utilisateur voit et avec quoi il interagit.
2.  **Couche Logique (Métier)** : Le cœur fonctionnel de l'application.
3.  **Couche d'Accès aux Données** : La gestion de la persistance des données (sauvegarde/lecture).

```mermaid
graph TD
    subgraph "Application"
        A[Couche de Présentation UI] --> B[Couche Logique Métier];
        B --> C[Couche d'Accès aux Données];
    end

    style A fill:#cde4ff
    style B fill:#b4d4ff
    style C fill:#a1c4ff
```

---

### 1. Couche de Présentation (UI)

*   **Rôle :** Gérer toute l'interaction avec l'utilisateur. Elle est responsable de l'affichage des informations et de la capture des actions de l'utilisateur (saisie de texte, clics de bouton). Elle ne contient aucune logique métier.
*   **Responsabilités :**
    *   Créer et configurer la fenêtre principale (`tk.Tk`).
    *   Instancier les widgets (`tk.Label`, `tk.Entry`, `tk.Button`).
    *   Disposer les widgets à l'écran (`_layout_widgets`).
    *   Capturer les événements (ex: un clic sur le bouton "Mélanger !") et les déléguer à la couche logique.
    *   Afficher les résultats ou les messages d'erreur fournis par la couche logique.
*   **Composants dans notre projet :** Les méthodes `__init__`, `_create_widgets`, `_layout_widgets`, et `run` de la classe `ListPermutatorApp`.

### 2. Couche Logique (Métier)

*   **Rôle :** Contenir les règles et les processus qui définissent ce que l'application fait. Cette couche est le "cerveau" de l'application. Idéalement, elle ne sait pas comment les données sont affichées (UI) ni comment elles sont stockées (Données).
*   **Responsabilités :**
    *   Prendre une chaîne de caractères en entrée et la transformer en une liste d'éléments.
    *   Utiliser le module `random` pour mélanger la liste.
    *   Gérer les cas d'erreur (ex: la liste d'entrée est vide).
*   **Composants dans notre projet :** Le module `logic.py`.
*   **Note d'ingénierie :** La logique métier a été délibérément extraite dans son propre module (`logic.py`) pour la découpler de l'interface graphique, ce qui la rend indépendamment testable et réutilisable. C'est une application directe du Principe de Responsabilité Unique.

### 3. Couche d'Accès aux Données

*   **Rôle :** Gérer toutes les interactions avec les sources de données externes. Dans notre cas, il s'agit du système de fichiers de l'utilisateur.
*   **Responsabilités :**
    *   Demander à l'utilisateur où il souhaite sauvegarder le fichier (`tkinter.filedialog.asksaveasfilename`).
    *   Ouvrir, écrire les données dans le fichier, et le fermer correctement.
*   **Composants dans notre projet :** La logique contenue dans la méthode `_on_save_click()`.
*   **Note d'ingénierie :** De même que pour la couche logique, dans une application plus complexe, on créerait un module dédié (ex: `data_access.py`) pour gérer toutes les opérations de fichiers.