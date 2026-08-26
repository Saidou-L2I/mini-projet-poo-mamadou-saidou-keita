from abc import ABC, abstractmethod


class Document(ABC):
    def __init__(self, titre, annee, code):
        self._titre = titre
        self._annee = annee
        self._code = code
        self._disponible = True

    @property
    def titre(self):
        return self._titre

    @property
    def code(self):
        return self._code

    @property
    def disponible(self):
        return self._disponible

    @abstractmethod
    def duree_pret(self):
        pass

    def __str__(self):
        return f'{self._titre} ({self._annee})'

    def __eq__(self, other):
        if not isinstance(other, Document):
            return NotImplemented
        return self._code == other._code


class Livre(Document):
    def __init__(self, titre, annee, code, auteur, nb_pages):
        super().__init__(titre, annee, code)
        self.auteur = auteur
        self.nb_pages = nb_pages

    def duree_pret(self):
        return 21

    def __str__(self):
        return f'Livre {super().__str__()} - {self.auteur}'


class DVD(Document):
    def __init__(self, titre, annee, code, realisateur, duree_min):
        super().__init__(titre, annee, code)
        self.realisateur = realisateur
        self.duree_min = duree_min

    def duree_pret(self):
        return 7

    def __str__(self):
        return f'DVD {super().__str__()} - {self.realisateur}'