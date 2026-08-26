from mediatheque.documents import Livre, DVD
from mediatheque.mediatheque import Mediatheque
from mediatheque.erreurs import DocumentIndisponible


mediatheque = Mediatheque("Médiathèque de Dakar")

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

mediatheque.ajouter_document(livre)
mediatheque.ajouter_document(dvd)

awa = mediatheque.inscrire("Awa Diop")

pret = mediatheque.emprunter(awa.numero, "L001")

print(pret)
print(len(awa))

try:
    mediatheque.emprunter(awa.numero, "L001")
except DocumentIndisponible as err:
    print("Impossible :", err)

for doc in mediatheque.documents_disponibles():
    print(doc)