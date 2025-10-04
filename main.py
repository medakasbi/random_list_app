import logging
import os
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog, messagebox
from tkinter import ttk


from logic import clean_entry, shuffle_list

# Configuration du logging pour le débogage

if not os.path.exists('logs'):
    os.makedirs('logs')
logging.basicConfig(
    filename='logs/app.log',
    filemode='w',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)



class ListPermutatorApp:
    """
    Application principale pour le permutateur de liste.
    Cette classe encapsule l'interface graphique et la logique métier.
    """

    STYLE_CONFIG = {
        "font": ("Verdana", 12),
        "bg_color": "#282a36",
        "fg_color": "#f8f8f2",
        "accent_color": "#ccff79",
        "secondary_color": "#6272a4",
        "disabled_color": "#44475a",
        "result_color": "#50fa7b",
        "error_color": "#ff5555"
    }


    def __init__(self, root):
        """
        Initialise l'application en tant qu'instance.
        - root: La fenêtre principale (tk.Tk) de l'application.
        """
        # Les attributs sont maintenant des attributs d'instance (préfixés par self)
        self.root = root
        self.root.title("Permutateur de Liste")
        self.root.geometry("600x400")
        self.root.configure(bg=self.STYLE_CONFIG["bg_color"])
        self.root.resizable(True, True)

        style = ttk.Style()
        style.theme_use("clam")
        style.map("TButton",
                  foreground=[('disabled', self.STYLE_CONFIG["disabled_color"])],
                  background=[('disabled', self.STYLE_CONFIG["disabled_color"])])
        style.configure("TButton",
                        font=self.STYLE_CONFIG["font"],
                        background=self.STYLE_CONFIG["accent_color"],
                        foreground=self.STYLE_CONFIG["fg_color"],
                        borderwidth=0,
                        focusthickness=3,
                        focuscolor='none')
        style.map("TButton",
                  background=[('active', self.STYLE_CONFIG["secondary_color"])])
        style.configure("TLabel",
                        background=self.STYLE_CONFIG["bg_color"],
                        foreground=self.STYLE_CONFIG["fg_color"],
                        font=self.STYLE_CONFIG["font"])
        style.configure("TEntry",
                        fieldbackground=self.STYLE_CONFIG["bg_color"],
                        foreground=self.STYLE_CONFIG["fg_color"],
                        font=self.STYLE_CONFIG["font"],
                        borderwidth=0)
        style.map("TEntry",
                  fieldbackground=[('disabled', self.STYLE_CONFIG["disabled_color"])],  
                  foreground=[('disabled', self.STYLE_CONFIG["disabled_color"])])   
        style.configure("Result.TLabel",
                        background=self.STYLE_CONFIG["bg_color"],
                        foreground=self.STYLE_CONFIG["result_color"],
                        font=self.STYLE_CONFIG["font"])
        
        # On déclare les attributs des widgets, mais on ne les crée pas encore.
        # Leur création sera la responsabilité de _create_widgets().
        self.entry_list = None
        self.label_result_value = None
        self.shuffled_list = []
        # Convention: snake_case pour les noms de variables
        self.button_permute = None
        self.label_instruction = None  # Renommé pour plus de clarté
        self.save_button = None
        self.quit_button = None

        # Lancement de la construction de l'UI
        # Convention: _ pour les méthodes "privées"
        self._create_widgets()
        self._layout_widgets()

    def run(self):
        """Lance la boucle principale de l'application."""
        self.root.mainloop()

    def _create_widgets(self):
        """Crée les instances de tous les widgets de l'application."""
        # --- Création des widgets ---
        # Le parent de chaque widget est self.root
        self.label_instruction = ttk.Label(
            self.root, text="Saisissez les éléments séparés par des virgules :",
            
        )
        self.entry_list = ttk.Entry(self.root, width=50,
                                   )
        self.button_permute = ttk.Button(
            self.root, text="Mélanger !", command=self._on_shuffle_click
        )
        self.label_result_value = ttk.Label(self.root, text="Résultat :"
                                            , wraplength=500, justify="center" , style="Result.TLabel"
                                            # Ajouté pour une meilleure lisibilité
                                           )
        self.save_button = ttk.Button(
            self.root, text="Sauvegarder",
            command=self._on_save_click, state='disabled'
        )
        self.quit_button = ttk.Button(
            self.root, text="Quitter", command=self.root.quit
        )

    def _layout_widgets(self):
        """Dispose les widgets dans la fenêtre principale."""
        # --- Placement des widgets ---
        self.label_instruction.pack(pady=10)
        self.entry_list.pack(pady=5)
        self.button_permute.pack(pady=10)
        self.label_result_value.pack(pady=10)
        self.save_button.pack(pady=5)
        self.quit_button.pack(pady=10)

    # Convention: _ pour les méthodes internes appelées par les commandes
    def _on_shuffle_click(self):
        """Gère l'événement du clic sur le bouton 'Mélanger'.

        Récupère l'entrée de l'utilisateur, la nettoie, la mélange et met à jour
        l'interface graphique avec le résultat. Le bouton 'Sauvegarder' est activé
        en cas de succès.

        En cas d'erreur de validation (ex: champ vide), un message d'erreur
        est affiché à l'utilisateur. Pour toute autre erreur inattendue, un
        message générique est affiché et l'erreur est loguée.
        """
        user_input = self.entry_list.get()
        try:
            cleaned_list = clean_entry(user_input)
            self.shuffled_list = shuffle_list(cleaned_list)
            result = ", ".join(self.shuffled_list)
            self.label_result_value.config(text=f"Résultat : {result}")
            self.save_button.config(state='normal')

        except ValueError as ve:
            # Erreur attendue (ex: champ vide),
            # message actionnable pour l'utilisateur.S
            self.label_result_value.config(text=f"Erreur : {ve}")
            logging.warning(f"Validation échouée : {ve}")
            self.save_button.config(state='disabled')
        except Exception:
            # Erreur inattendue (bug), message générique et log pour le dev.
            self.label_result_value.config(
                text="Une erreur inattendue est survenue."
            )
            logging.exception("Erreur inattendue lors du mélange.")
            self.save_button.config(state='disabled')

    def _on_save_click(self):
        """Gère le clic sur le bouton 'Sauvegarder'."""
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Fichiers Texte", "*.txt"),
                ("Tous les fichiers", "*.*")
            ]
        )

        if not file_path:
            return
        try:

            with open(file_path, mode='w', encoding='utf-8') as file:
                content_to_save = "\n".join(self.shuffled_list)
                file.write(content_to_save)
            messagebox.showinfo(
                title="Sauvegarde réussie",
                message=f"Résultat sauvegardé dans {file_path}"
            )
        except OSError as error:
            messagebox.showerror(
                message=f"Erreur de sauvegarde : {error}"
            )
            logging.error(f"Erreur d'écriture du fichier : {error}")
        except Exception:
            # Pour une erreur inattendue, on log la trace complète pour le dev
            logging.exception("Erreur inattendue lors de la sauvegarde.")
            # ...et on affiche un message simple à l'utilisateur.
            messagebox.showerror(
                message="Une erreur inattendue est survenue."
            )


# --- Point d'entrée de l'application ---
if __name__ == "__main__":
    # 1. On crée la fenêtre principale
    main_window = tk.Tk()
    # 2. On crée une instance de notre application
    app = ListPermutatorApp(main_window)
    # 3. On lance l'application
    app.run()
