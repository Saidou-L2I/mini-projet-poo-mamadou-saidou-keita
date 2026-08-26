import pytest

from mediatheque.documents import Document, Livre, DVD
from mediatheque.adherent import Adherent
from mediatheque.mediatheque import Mediatheque
from mediatheque.erreurs import (
    MediathequeError,
    DocumentIndisponible,
    TropDEmprunts,
    DocumentInconnu,
)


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


############## Tests Mediatheque ##############


def test_ajouter_document():
    media = Mediatheque("Médiathèque de Dakar")

    livre = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    media.ajouter_document(livre)

    assert livre in media.documents


def test_inscrire_adherent():
    media = Mediatheque("Médiathèque de Dakar")

    adherent = media.inscrire("Awa Diop")

    assert adherent.nom == "Awa Diop"
    assert adherent.numero == 1
    assert adherent in media.adherents


def test_emprunt_rend_le_document_indisponible():
    media = Mediatheque("Test")

    livre = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    media.ajouter_document(livre)
    adherent = media.inscrire("Awa Diop")

    media.emprunter(adherent.numero, "L001")

    assert not livre.disponible
    assert len(adherent) == 1


def test_emprunter_document_deja_prete():
    media = Mediatheque("Test")

    livre = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    media.ajouter_document(livre)
    adherent = media.inscrire("Awa Diop")

    media.emprunter(adherent.numero, "L001")

    with pytest.raises(DocumentIndisponible):
        media.emprunter(adherent.numero, "L001")


def test_quatrieme_emprunt_leve_trop_emprunts():
    media = Mediatheque("Test")
    adherent = media.inscrire("Awa Diop")

    for numero in range(1, 4):
        livre = Livre(
            f"Livre {numero}",
            2020,
            f"L00{numero}",
            auteur="Auteur",
            nb_pages=100,
        )
        media.ajouter_document(livre)
        media.emprunter(adherent.numero, f"L00{numero}")

    livre4 = Livre(
        "Livre 4",
        2020,
        "L004",
        auteur="Auteur",
        nb_pages=100,
    )
    media.ajouter_document(livre4)

    with pytest.raises(TropDEmprunts):
        media.emprunter(adherent.numero, "L004")


def test_rendre_document_le_remet_en_circulation():
    media = Mediatheque("Test")

    livre = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    media.ajouter_document(livre)
    adherent = media.inscrire("Awa Diop")

    media.emprunter(adherent.numero, "L001")

    assert not livre.disponible

    media.rendre(adherent.numero, "L001")

    assert livre.disponible
    assert len(adherent) == 0


def test_rechercher_est_insensible_a_la_casse():
    media = Mediatheque("Test")

    livre = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    media.ajouter_document(livre)

    resultat = media.rechercher("aventure")

    assert livre in resultat


def test_documents_disponibles():
    media = Mediatheque("Test")

    livre1 = Livre(
        "Livre disponible",
        2020,
        "L001",
        auteur="Auteur",
        nb_pages=100,
    )

    livre2 = Livre(
        "Livre emprunte",
        2020,
        "L002",
        auteur="Auteur",
        nb_pages=100,
    )

    media.ajouter_document(livre1)
    media.ajouter_document(livre2)

    adherent = media.inscrire("Awa Diop")
    media.emprunter(adherent.numero, "L002")

    disponibles = media.documents_disponibles()

    assert livre1 in disponibles
    assert livre2 not in disponibles


def test_emprunts_de():
    media = Mediatheque("Test")

    livre = Livre(
        "L'Aventure ambiguë",
        1961,
        "L001",
        auteur="Cheikh Hamidou Kane",
        nb_pages=191,
    )

    media.ajouter_document(livre)

    adherent = media.inscrire("Awa Diop")
    media.emprunter(adherent.numero, "L001")

    emprunts = media.emprunts_de(adherent.numero)

    assert emprunts == [livre]


############## Tests Exceptions ##############


def test_exceptions_heritent_de_mediatheque_error():
    assert issubclass(DocumentIndisponible, MediathequeError)
    assert issubclass(TropDEmprunts, MediathequeError)
    assert issubclass(DocumentInconnu, MediathequeError)


def test_document_inconnu_leve_exception():
    media = Mediatheque("Test")
    adherent = media.inscrire("Awa Diop")

    with pytest.raises(DocumentInconnu):
        media.emprunter(adherent.numero, "INCONNU")