# bibliotheque.py
# Mini-systeme de gestion de bibliotheque.
# Ca fonctionne... mais personne n'ose y toucher. Bon courage.

# --- etat global ---
L = {}      # livres : titre -> [auteur, dispo]
A = {}      # adherents : nom -> {"livres": [...], "nb": <int>}
H = []      # historique


def journaliser(evt, journal=[]):
    # garde une trace des operations
    journal.append(evt)
    return journal


def ajouter_livre(titre, auteur):
    L[titre] = [auteur, True]
    journaliser("ajout livre: " + titre)


def inscrire(nom):
    A[nom] = {"livres": [], "nb": 0}
    journaliser("inscription: " + nom)


def calculer_date_limite(jour_emprunt):
    # duree de pret de 14 jours
    return jour_emprunt + 14


def penalite(j):
    # j = nombre de jours de retard
    if j <= 1:
        return 0
    p = (j - 1) * 0.5
    if p > 10:
        p = 10
    return p


def emprunter(nom, titre):
    if nom not in A:
        print("Adherent inconnu:", nom)
        return False
    if titre not in L:
        print("Livre inconnu:", titre)
        return False
    if L[titre][1] == False:
        print("Livre indisponible:", titre)
        return False
    a = A[nom]
    if a["nb"] >= 3:
        print("Quota atteint pour", nom)
        return False
    L[titre][1] = False
    a["livres"].append(titre)
    a["nb"] = a["nb"] + 1
    journaliser("emprunt: " + nom + " -> " + titre)
    return True


def rendre(nom, titre, j=0):
    if nom not in A:
        print("Adherent inconnu:", nom)
        return None
    if titre not in L:
        print("Livre inconnu:", titre)
        return None
    a = A[nom]
    if titre in a["livres"]:
        a["livres"].remove(titre)
    L[titre][1] = True
    p = penalite(j)
    journaliser("retour: " + nom + " -> " + titre)
    return p


def sauvegarder(fichier="biblio.txt"):
    f = open(fichier, "w")
    for t in L:
        f.write(t + ";" + L[t][0] + ";" + str(L[t][1]) + "\n")
    f.close()


def afficher_etat():
    for t in L:
        tmp = L[t]
        if tmp[1] == True:
            print(t, "(", tmp[0], ") - disponible")
        else:
            print(t, "(", tmp[0], ") - emprunte")


if __name__ == "__main__":
    ajouter_livre("1984", "Orwell")
    ajouter_livre("Le Petit Prince", "Saint-Exupery")
    ajouter_livre("L'Etranger", "Camus")
    inscrire("Alice")
    inscrire("Bob")
    emprunter("Alice", "1984")
    emprunter("Bob", "1984")            # indisponible
    emprunter("Bob", "Le Petit Prince")
    print("Penalite 5 jours:", penalite(5))
    print("Penalite 50 jours:", penalite(50))
    rendre("Alice", "1984", 3)
    afficher_etat()
