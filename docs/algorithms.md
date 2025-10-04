# Journal des Algorithmes

Ce document centralise tous les algorithmes conçus avant l'implémentation, conformément à l'exigence `SDLC-04` de notre cahier des charges.

---

## Algorithme 1 : Intégration du Système de Journalisation (Logging)

*   **Date :** 21/05/2024
*   **Tâche Associée :** Amélioration de la gestion des erreurs.

### Partie 1 : Configuration (à exécuter une seule fois au démarrage de `main.py`)

1.  **Importer** les modules `logging` et `os`.
2.  **Définir l'emplacement :**
    *   Créer une variable pour le nom du répertoire de logs (ex: `LOG_DIR = 'logs'`).
    *   Vérifier si ce répertoire existe avec `os.path.exists()`.
    *   S'il n'existe pas, le créer avec `os.makedirs()`.
3.  **Configurer le logger :** Appeler la fonction `logging.basicConfig()` avec les paramètres suivants :
    *   `level=logging.INFO` : Pour enregistrer tous les messages de niveau INFO et supérieurs.
    *   `filename='logs/app.log'` : Pour spécifier le fichier de destination.
    *   `filemode='w'` : Pour que le fichier de log soit réécrit à chaque lancement de l'application (mode développement).
    *   `format='%(asctime)s - %(levelname)s - %(message)s'` : Pour structurer chaque ligne de log.

### Partie 2 : Utilisation (dans les méthodes de la classe `ListPermutatorApp`)

1.  **Dans la méthode `_on_shuffle_click` :**
    *   Dans le bloc `except ValueError as ve:` :
        *   Ajouter un appel à `logging.warning(f"Validation échouée : {ve}")` pour enregistrer l'erreur de validation.
    *   Dans le bloc `except Exception as e:` :
        *   Remplacer `print(...)` par `logging.exception("Erreur inattendue lors du mélange.")`.

2.  **Dans la méthode `_on_save_click` :**
    *   Dans le bloc `except OSError as error:` :
        *   Ajouter un appel à `logging.error(f"Erreur d'écriture du fichier : {error}")`.
    *   Dans le bloc `except Exception as e:` :
        *   Ajouter un appel à `logging.exception("Erreur inattendue lors de la sauvegarde.")`.