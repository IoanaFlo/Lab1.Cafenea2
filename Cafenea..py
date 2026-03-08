# Date initiale
produse = ["espresso", "latte", "cappuccino", "ceai", "ciocolata calda", "croissant"]
preturi = [8.0, 12.0, 11.0, 7.0, 10.0, 9.0]
stoc = [20, 15, 18, 30, 12, 10]
cant_comanda = [0, 0, 0, 0, 0, 0]
reducere_curenta = 0.0
tip_reducere_activa = "fara reducere"


# --- FUNCTII OBLIGATORII ---

def afisare_meniu(produse, preturi, stoc):
    print("\n--- MENIU PRODUSE ---")
    for i in range(len(produse)):
        print(f"{i}. {produse[i]:<15} | Pret: {preturi[i]:>5.2f} lei | Stoc: {stoc[i]}")


def adaugare_produs(cant_comanda, stoc, index, cantitate):
    if 0 <= index < len(cant_comanda):
        if cantitate > 0:
            if cant_comanda[index] + cantitate <= stoc[index]:
                cant_comanda[index] += cantitate
                print(f"Adaugat: {cantitate} x {produse[index]}")
                return True
            else:
                print("Eroare: Stoc insuficient!")
        else:
            print("Eroare: Cantitatea trebuie sa fie pozitiva!")
    else:
        print("Eroare: Index invalid!")
    return False
def scadere_produs(cant_comanda, index, cantitate):
    if 0 <= index < len(cant_comanda):
        if cantitate > 0:
            if cant_comanda[index] >= cantitate:
                cant_comanda[index] -= cantitate
                print(f"Scurs: {cantitate} x {produse[index]}")
                return True
            else:
                print("Eroare: Nu poti scadea mai mult decat ai in comanda!")
        else:
            print("Eroare: Cantitatea trebuie sa fie pozitiva!")
    else:
        print("Eroare: Index invalid!")
    return False

def calcul_total(cant_comanda, preturi):
    total = 0.0
    for i in range(len(cant_comanda)):
        total += cant_comanda[i] * preturi[i]
    return total

def stabilire_reducere(total, tip):
    if tip == "student":
        if total >= 30.0:
            return total * 0.10
        print("Total insuficient pentru student (minim 30.00 lei).")
    elif tip == "happy":
        if total >= 50.0:
            return total * 0.15
        print("Total insuficient pentru happy (minim 50.00 lei).")
    elif tip == "cupon":
        if total >= 25.0:
            return min(7.0, total)
        print("Total insuficient pentru cupon (minim 25.00 lei).")
    return 0.0

def afisare_bon(cant_comanda, produse, preturi, reducere):
    total_fara = calcul_total(cant_comanda, preturi)
    print("\n--- BON FISCAL ---")
    for i in range(len(produse)):
        if cant_comanda[i] > 0:
            subtotal = cant_comanda[i] * preturi[i]
            print(f"{produse[i]:<15} x {cant_comanda[i]:>2} = {subtotal:>6.2f} lei")
    print("-" * 30)
    print(f"Subtotal:       {total_fara:>6.2f} lei")
    print(f"Reducere:      -{reducere:>6.2f} lei")
    print(f"TOTAL FINAL:    {max(0, total_fara - reducere):>6.2f} lei")

def finalizare_comanda(stoc, cant_comanda):
    for i in range(len(stoc)):
        stoc[i] -= cant_comanda[i]
        cant_comanda[i] = 0

def anulare_comanda(cant_comanda):
    for i in range(len(cant_comanda)):
        cant_comanda[i] = 0


while True:
    print("\n=== CAFENEA - MENIU PRINCIPAL ===")
    print("1. Afisare meniu produse")
    print("2. Adaugare produs in comanda")
    print("3. Scadere produs din comanda")
    print("4. Aplicare reducere")
    print("5. Finalizare comanda")
    print("6. Anulare comanda")
    print("0. Iesire")

    optiune = input("Alege optiunea: ")

    if optiune == "1":
        afisare_meniu(produse, preturi, stoc)

    elif optiune == "2":
        try:
            idx = int(input("Index produs: "))
            cant = int(input("Cantitate: "))
            adaugare_produs(cant_comanda, stoc, idx, cant)
        except ValueError:
            print("Introdu numere valide!")

    elif optiune == "3":
        try:
            idx = int(input("Index produs: "))
            cant = int(input("Cantitate de scazut: "))
            scadere_produs(cant_comanda, idx, cant)
        except ValueError:
            print("Introdu numere valide!")

    elif optiune == "4":
        total_acum = calcul_total(cant_comanda, preturi)
        if total_acum == 0:
            print("Comanda este goala!")
            reducere_curenta = 0
        else:
            print(f"\nSub-meniu Reduceri (Total actual: {total_acum:.2f} lei)")
            print("a. student (10% la >= 30 lei)")
            print("b. happy (15% la >= 50 lei)")
            print("c. cupon (-7 lei la >= 25 lei)")
            print("d. fara reducere")
            print("e. inapoi")
            sub_opt = input("Alege: ").lower()

            if sub_opt == 'a':
                tip_reducere_activa = "student"
                reducere_curenta = stabilire_reducere(total_acum, "student")
            elif sub_opt == 'b':
                tip_reducere_activa = "happy"
                reducere_curenta = stabilire_reducere(total_acum, "happy")
            elif sub_opt == 'c':
                tip_reducere_activa = "cupon"
                reducere_curenta = stabilire_reducere(total_acum, "cupon")
            elif sub_opt == 'd':
                tip_reducere_activa = "fara reducere"
                reducere_curenta = 0
            elif sub_opt == 'e':
                pass

    elif optiune == "5":
        total_final = calcul_total(cant_comanda, preturi)
        if total_final == 0:
            print("Nu exista produse in comanda!")
        else:
            # Recalculam reducerea in caz ca s-au scos produse intre timp
            reducere_efectiva = stabilire_reducere(total_final,
                                                   tip_reducere_activa) if tip_reducere_activa != "fara reducere" else 0
            afisare_bon(cant_comanda, produse, preturi, reducere_efectiva)
            finalizare_comanda(stoc, cant_comanda)
            reducere_curenta = 0
            tip_reducere_activa = "fara reducere"
            print("Comanda finalizata cu succes!")

    elif optiune == "6":
        anulare_comanda(cant_comanda)
        reducere_curenta = 0
        tip_reducere_activa = "fara reducere"
        print("Comanda a fost anulata.")

    elif optiune == "0":
        print("La revedere!")
        break
    else:
        print("Optiune invalida!")