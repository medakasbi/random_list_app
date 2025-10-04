## Conception Orientée Objet - Permutateur de Liste

Ce document décrit l'architecture logicielle de l'application "Permutateur de Liste" en utilisant une approche orientée objet.

### 1. Diagramme de Cas d'Utilisation (Use Case)

Ce diagramme montre les interactions possibles entre l'acteur (`Utilisateur`) et le système.

```mermaid
usecase
    actor Utilisateur
    rectangle "Système Permutateur" {
        Utilisateur -- (Saisir une liste d'éléments)
        Utilisateur -- (Générer une permutation)
        Utilisateur -- (Sauvegarder le résultat)
    }
```

### 2. Diagramme de Classes

Pour ce projet, une seule classe principale, `ListPermutatorApp`, encapsulera toute la logique et les composants de l'interface. Cette approche maintient la simplicité tout en étant bien structurée.

*   **`ListPermutatorApp`** : La classe principale de l'application. Elle est responsable de la création de la fenêtre, de l'initialisation des widgets, de la gestion des événements (clics) et de la mise à jour de l'interface.

```mermaid
classDiagram
    class ListPermutatorApp {
        -root : tk.Tk
        -entry_list : tk.Entry
        -label_result_value : tk.Label
        -shuffled_list : list
        +__init__(root: tk.Tk)
        -_create_widgets() void
        -_layout_widgets() void
        -_on_shuffle_click() void
        -_on_save_click() void
        +run() void
    }
```

### 3. Diagrammes de Séquence

Ces diagrammes détaillent le déroulement des deux interactions principales.

#### a) Séquence de Permutation

Cette séquence décrit ce qui se passe lorsque l'utilisateur clique sur "Mélanger !".

```mermaid
sequenceDiagram
    participant Utilisateur
    participant App as ListPermutatorApp
    participant random as module random

    Utilisateur->>App: Saisit du texte (ex: "a, b, c")
    Utilisateur->>App: Clique sur le bouton "Mélanger !"
    
    App->>App: Appelle _on_shuffle_click()
    Note right of App: 1. Récupère le texte de l'Entry
    Note right of App: 2. Convertit le texte en liste Python
    
    App->>random: Appelle shuffle(ma_liste)
    random-->>App: Retour (liste mélangée en place)
    
    Note right of App: 3. Reconvertit la liste en chaîne de caractères
    Note right of App: 4. Met à jour le Label de résultat
    
    App-->>Utilisateur: Affiche la nouvelle liste permutée
```

#### b) Séquence de Sauvegarde

Cette séquence décrit le processus de sauvegarde du résultat dans un fichier.

```mermaid
sequenceDiagram
    participant Utilisateur
    participant App as ListPermutatorApp
    participant filedialog as tkinter.filedialog

    Utilisateur->>App: Clique sur le bouton "Sauvegarder"
    App->>App: Appelle _on_save_click()
    
    alt Si une liste a déjà été permutée
        App->>filedialog: Appelle asksaveasfilename()
        filedialog-->>Utilisateur: Ouvre la boîte de dialogue système
        Utilisateur-->>filedialog: Choisit un nom/emplacement et valide
        filedialog-->>App: Retourne le chemin du fichier choisi
        
        opt Si un chemin valide est retourné
            App->>App: Ouvre, écrit et ferme le fichier
            Note right of App: Le résultat est sauvegardé sur le disque
        end
    else Aucune liste à sauvegarder
        App-->>Utilisateur: Affiche un message d'erreur (optionnel)
    end
```