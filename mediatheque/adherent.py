class Adherent:
    def __init__(self, nom, numero):
        self.nom = nom
        self.numero = numero
        self.emprunts = []

    def __len__(self):
        return len(self.emprunts)