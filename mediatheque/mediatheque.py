from mediatheque.adherent import Adherent
from mediatheque.erreurs import (
    DocumentIndisponible,
    DocumentInconnu,
    TropDEmprunts,
)


class Mediatheque:
    def __init__(self, nom):
        self.nom = nom
        self.documents = []
        self.adherents = []

    def ajouter_document(self, document):
        self.documents.append(document)

    def inscrire(self, nom):
        numero = len(self.adherents) + 1
        adherent = Adherent(nom, numero)
        self.adherents.append(adherent)
        return adherent

    def emprunter(self, numero, code):
        adherent = self._trouver_adherent(numero)
        document = self._trouver_document(code)

        if len(adherent) >= 3:
            raise TropDEmprunts(
                f"L'adhérent {adherent.nom} a déjà 3 emprunts."
            )

        if not document.disponible:
            raise DocumentIndisponible(
                f"Le document {document.code} est déjà emprunté."
            )

        document._disponible = False
        adherent.emprunts.append(document)

        return document

    def rendre(self, numero, code):
        adherent = self._trouver_adherent(numero)
        document = self._trouver_document(code)

        if document not in adherent.emprunts:
            raise DocumentInconnu(
                f"Le document {document.code} n'est pas emprunté "
                f"par cet adhérent."
            )

        adherent.emprunts.remove(document)
        document._disponible = True

    def rechercher(self, mot):
        mot = mot.casefold()

        return [
            document
            for document in self.documents
            if mot in document.titre.casefold()
        ]

    def documents_disponibles(self):
        return [
            document
            for document in self.documents
            if document.disponible
        ]

    def emprunts_de(self, numero):
        adherent = self._trouver_adherent(numero)
        return list(adherent.emprunts)

    def _trouver_adherent(self, numero):
        for adherent in self.adherents:
            if adherent.numero == numero:
                return adherent

        raise DocumentInconnu(
            f"L'adhérent {numero} est inconnu."
        )

    def _trouver_document(self, code):
        for document in self.documents:
            if document.code == code:
                return document

        raise DocumentInconnu(
            f"Le document {code} est inconnu."
        )