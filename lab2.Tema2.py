import csv
# I.Structura
# dictionarul principal
glosar = {}

# 1.Adaugare termen
def adauga_termen():
    termen = input("Introdu temenul: ")

    if termen in glosar:
        print("Termenul exista deja!")
        return
    definitie = input("Introdu definite: ")
    glosar[termen] = definitie
    categorie = input("Introdu categorie: ")
    glosar[categorie] = definitie
    exemplu = input("Introdu exemplu: ")
    glosar[exemplu] = definitie

    print("Termen adaugat!")

# 2.Cautare exacta
def cautare_exacta():
    termen = input("Introdu temenul: ")
    if termen in glosar:
        info = glosar[termen]
        print("Intodu definitie: ", info)
        print("Intodu categorie: ", info)
        print("Intodu exemplu: ", info)
    else:
        print("Termen nu exista!")
# 3.Cautare fragment
def cautare_fragment():
    fragment = input("Introdu fragmentul: ")

    gasit = False
    for termen in glosar:
        if fragment in termen:
            print(termen, "->", glosar[termen])
            gasit = True

    if not gasit:
        print("Nu s-a gasit nici un termen care contine acest fragment.")

# 4.Actualizare termen
def atualizare_termen():
    termen = input("Temenul de actualizat: ")
    if termen in glosar:
        print("Campuri: definitie | categorie | exemplu")
        camp = input("Ce camp doriti sa modificati? ")
        if camp in glosar[termen]:
            valoare_noua = input(f"Intoduceti noua valoare pentru '{camp}': ")
            glosar[termen][camp] = valoare_noua
            print("Informatia a fost actualizata!")
        else:
            print("Campul introdus nu este valid!")
    else:
        print("Termen nu exista!")

# 5.Stergere termen
def stergere_termen():
    termen = input("Introdu termenul de sters: ")

    if termen in glosar:
        del glosar[termen]
        print("Termen sters cu succes!")
    else:
        print("Termen nu exista!")

# 6.Afisare completa
def afisare_completa():
    if len(glosar) == 0:
        print("Glosarul este gol.")
        return
    for termen in glosar:
        print("Termen:", termen)
        print("Definite:", glosar[termen])
        print("Categorie:", glosar[termen])
        print("Exemplu:", glosar[termen])
        print("-------------------")

# 7.Statistici
# Calcul total si distributie pe categorii
def statitici():
    total = len(glosar)
    categorii = {}

    for termen in glosar:
        cat = glosar[termen]["categorie"]

        if cat not in categorii:
            categorii[cat] = 0
            categorii[cat] += 1
    print("Total termeni:", total)
    print("Termeni pe categorii:")
    for c in categorii:
        print(c, ":", categorii[c])


# 8.Salvare in csv
def salvare_csv():
    with open("glosar.csv", "w", newline="") as f:
        writer = csv.writer(f)
        for termen in glosar:
            writer.writerow([
                termen,
                glosar[termen]["definitie"],
                glosar[termen]["categorie"],
                glosar[termen]["exemplu"]
            ])

print("Salvat in glosar.csv")

# 9.Incarvare in csv
def incarcare_csv():
    try:
        with open("glosar.csv", "r") as f:
            reader = csv.reader(f)

            for row in reader:
                termen, definite, categorie, exemplu = row

                glosar[termen] = {
                    "definitie": definite,
                    "categorie": categorie,
                    "exemplu": exemplu
                }
        print("Glosar incarcat")
    except FileNotFoundError:
        print("Fisierul nu exista!")


def meniu():
    while True:
        print("\n---Meniu---")
        print("1. Adauga termen")
        print("2. Cautare exacta")
        print("3. Cautare fragment")
        print("4. Actualizare termen")
        print("5. Stergere termen")
        print("6. Afisare completa")
        print("7. Statitici")
        print("8. Salvare csv")
        print("9. Incarcare csv")
        print("0. Exit")

        opt = int(input("\nAlege optiunea: "))
        if opt == 1:
            adauga_termen()
        elif opt == 2:
            cautare_exacta()
        elif opt == 3:
            cautare_fragment()
        elif opt == 4:
            atualizare_termen()
        elif opt == 5:
            stergere_termen()
        elif opt == 6:
            afisare_completa()
        elif opt == 7:
            statitici()
        elif opt == 8:
            salvare_csv()
        elif opt == 9:
            incarcare_csv()
        elif opt == 0:
            break
        else:
            print("Optiune invalida!")


meniu()







