import random


def clean_entry(entry: str) -> list:

    """Nettoie et divise une chaîne de caractères en une liste.

    Supprime les espaces superflus au début et à la fin de la chaîne,
    la divise par les virgules, et retourne une liste d'éléments non vides.

    Args:
        entry (str): La chaîne de caractères à nettoyer.

    Returns:
        list: Une liste de chaînes de caractères nettoyées.

    Raises:
        ValueError: Si l'entrée n'est pas une chaîne de caractères.
    """
    if not isinstance(entry, str):
        raise ValueError("L'entrée doit être une chaîne de caractères.")
    entry = entry.strip()
    lst = entry.split(",")
    lst = [item.strip() for item in lst if item.strip()]
    return lst


def shuffle_list(input_list: list) -> list:
    """Mélange les éléments d'une liste et retourne une nouvelle liste.

    Args:
        input_list (list): La liste à mélanger.

    Returns:
        list: Une nouvelle liste contenant les mêmes éléments dans un ordre aléatoire.

    Raises:
        ValueError: Si l'entrée n'est pas une liste ou si elle est vide.
    """
    if not isinstance(input_list, list):
        raise ValueError("L'entrée doit être une liste.")
    if not input_list:
        raise ValueError("La liste à mélanger ne peut pas être vide.")
    shuffled = input_list[:]
    random.shuffle(shuffled)
    return shuffled
