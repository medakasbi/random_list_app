import pytest
from logic import shuffle_list
from logic import clean_entry


@pytest.mark.parametrize("input_str, expected_output", [
    # Cas nominal avec des espaces superflus
    (" 1,2, 3 , 4, 5 ", ["1", "2", "3", "4", "5"]),
    # Cas limite : chaîne vide
    ("", []),
    # Cas limite : que des virgules et des espaces
    (" , , , ", []),
    # Cas nominal simple
    ("apple, banana, cherry", ["apple", "banana", "cherry"]),
    # Cas nominal avec espaces autour des éléments
    ("  apple , banana ,  cherry  ", ["apple", "banana", "cherry"]),
])
def test_clean_entry(input_str, expected_output):
    """Teste la fonction clean_entry avec différents cas d'entrée."""
    assert clean_entry(input_str) == expected_output


def test_clean_entry_raises_value_error_for_integer():
    """Vérifie que clean_entry lève une ValueError pour une entrée non chaîne."""
    with pytest.raises(
        ValueError, match="L'entrée doit être une chaîne de caractères."
    ):
        clean_entry(123)


def test_shuffle_list_empty_raises_error():
    """Vérifie que shuffle_list lève une ValueError pour une liste vide."""
    with pytest.raises(
        ValueError, match="La liste à mélanger ne peut pas être vide."
    ):
        shuffle_list([])


def test_shuffle_list_non_list_raises_error():
    """Vérifie que shuffle_list lève une ValueError pour une entrée non liste."""
    with pytest.raises(ValueError, match="L'entrée doit être une liste."):
        shuffle_list("not a list")


def test_shuffle_list():
    """Tests pour la fonction shuffle_list"""
    original = ['a', 'b', 'c', 'd', 'e']
    shuffled = shuffle_list(original)

    # Vérifie que la liste mélangée contient les mêmes éléments
    assert sorted(original) == sorted(shuffled)

    # Vérifie que l'ordre a changé (il y a une très faible chance que
    # ce test échoue si le mélange retourne la même liste)
    assert original != shuffled
