import pytest

from mediatheque.documents import Document, Livre, DVD
from mediatheque.adherent import Adherent


############## Tests Document / Livre / DVD ##############

def test_document_est_abstrait():
    with pytest.raises(TypeError):
        Document("Test", 2020, "C001")


def test_livre_duree_pret():
    livre = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    assert livre.duree_pret() == 21


def test_dvd_duree_pret():
    dvd = DVD(
        "Camp de Thiaroye",
        1988,
        "D001",
        realisateur="Sembene Ousmane",
        duree_min=147,
    )

    assert dvd.duree_pret() == 7


def test_documents_sont_disponibles_a_la_creation():
    livre = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    dvd = DVD(
        "Camp de Thiaroye",
        1988,
        "D001",
        realisateur="Sembene Ousmane",
        duree_min=147,
    )

    assert livre.disponible
    assert dvd.disponible


def test_documents_egaux_si_meme_code():
    livre1 = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    livre2 = Livre(
        "Autre titre",
        2020,
        "L001",
        auteur="Autre auteur",
        nb_pages=100,
    )

    assert livre1 == livre2


def test_titre_et_code_sont_accessibles():
    livre = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    assert livre.titre == "L'Aventure ambiguë"
    assert livre.code == "L001"

############## Tests Adherent ##############

def test_adherent_sans_emprunt():
    adherent = Adherent("Awa Diop", "A001")

    assert adherent.nom == "Awa Diop"
    assert adherent.numero == "A001"
    assert len(adherent) == 0


def test_len_adherent_compte_les_emprunts():
    adherent = Adherent("Awa Diop", "A001")

    adherent.emprunts.append("L001")
    adherent.emprunts.append("D001")

    assert len(adherent) == 2