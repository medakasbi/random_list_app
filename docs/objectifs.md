re# Objectifs d'Apprentissage : Projet Permutateur de Liste

Ce document liste les compétences et connaissances spécifiques que ce projet vise à développer. Il sert de checklist pour valider l'acquisition des concepts clés.

---

## 1. Objectifs Fondamentaux (Tkinter & IHM)

Ces objectifs couvrent les bases de la création d'une interface graphique avec la bibliothèque standard de Python. - `[x]` **Maîtrise des Widgets :** Savoir créer et configurer les widgets de base : `tk.Tk` (fenêtre), `tk.Label`, `tk.Entry`, `tk.Button`.
-   `[x]` **Gestion de la Géométrie :** Comprendre et utiliser un gestionnaire de géométrie comme `.pack()` pour disposer les widgets dans la fenêtre.
-   `[x]` **Programmation Événementielle :** Connecter une action utilisateur (clic sur un bouton) à une fonction Python en utilisant l'option `command`.
-   `[x]` **Interaction avec les Widgets :** Savoir récupérer le contenu d'un champ de saisie (`.get()`) et mettre à jour le texte d'un label (`.config(text=...)`).

---

## 2. Objectifs Avancés (Logique & Interaction Système)

Ces objectifs vont au-delà de la simple interface et touchent à la logique métier et aux interactions avec l'environnement de l'utilisateur.

-   `[x]` **Utilisation de Modules Standards :** Intégrer et utiliser des fonctionnalités de la bibliothèque standard Python, spécifiquement le module `random` pour la permutation (`random.shuffle`).
-   `[x]` **Interaction avec le Système de Fichiers :** Utiliser le module `tkinter.filedialog` pour ouvrir une boîte de dialogue native et permettre à l'utilisateur de choisir un emplacement de sauvegarde de manière sécurisée.
-   `[x]` **Manipulation de Données :** Gérer la conversion de types de données entre ce que l'utilisateur fournit (chaîne de caractères) et ce dont la logique a besoin (liste Python).

---

## 3. Objectifs Transversaux (Génie Logiciel)

-   `[x]` **Conception Orientée Objet :** Structurer l'application au sein d'une classe pour encapsuler l'état et le comportement de l'interface.
-   `[x]` **Séparation des Préoccupations :** Distinguer clairement les méthodes responsables de la création de l'interface (`_create_widgets`), de sa disposition (`_layout_widgets`) et de la logique métier (`_on_shuffle_click`).
-   `[x]` **Suivi de Projet Agile :** Appliquer une méthodologie simple (Scrum) avec un backlog (`roadmap.md`) pour suivre l'avancement de manière structurée.
-   `[x]` **Gestion des Erreurs :** Gérer les erreurs de manière différenciée (erreurs utilisateur vs. erreurs programme) et fournir un feedback clair.