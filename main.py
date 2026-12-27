from tabulate import tabulate

NUME_FISIER = "flota_auto.txt"

# Citire fisier
def citest_date(nume_fisier):
    flota ={}
    try:
        f = open(nume_fisier, "r", encoding="utf-8")
    except FileNotFoundError:
        print("Fisierul nu exista. Se porneste fara baza de date.")
        return flota
    for linie in f:
        linie = linie.strip()
        if linie == "":
            continue
        campuri = linie.split(";")
        id_flota = int(campuri[0])
        masina = {
            "marca": campuri[1],
            "model": campuri[2],
            "an_fabricatie": str(campuri[3]),
            "km": int(campuri[4]),
            "pret_zi": float(campuri[5]),
            "disponibila": campuri[6].strip().lower() == "da"
        }
        flota[id_flota] = masina
    f.close()
    return flota

# Salvare date
def salveaza_date(nume_fisier, flota):
    with open(nume_fisier, "w", encoding="utf-8") as f:
        for id_flota in flota:
            e = flota[id_flota]
            disp = "da" if e["disponibila"] else "nu"
            f.write(
                f"{id_flota};{e['marca']};{e['model']};{e['an_fabricatie']};{e['km']};{e['pret_zi']:.2f};{disp}\n"
            )
    print("Datele au fost salvate in", nume_fisier)

# Afisare fisier
def listeaza(flota, lista_id=None):
    if len(flota) == 0:
        print("Nu exista nici-o masina in baza de date")
        return
    if lista_id is None:
        lista_id = list(flota.keys())

    randuri = []
    for id_flota in lista_id:
        e = flota[id_flota]
        disp = "Da" if e["disponibila"] else "Nu"
        randuri.append([
            id_flota,
            e["marca"],
            e["model"],
            e["an_fabricatie"],
            e["km"],
            f"{e['pret_zi']:.2f}",
            disp
        ])

    antet = ["ID", "Marca", "Model", "An fabricatie", "Km", "Pret zi", "Disponibila"]
    print(tabulate(randuri, headers=antet, tablefmt="fancy_grid"))
    print("Total flota:", len(lista_id))

    
# Sortare
def sorteza(flota):
    print("\nSortare dupa:")
    print("1. Marca")
    print("2. Pret")
    print("3. Km")
    print("4. Disponibilitate")
    optiune = input("Alegeti criteriul: ")
    
    criterii = {"1": "marca", "2": "pret_zi", "3": "km", "4": "disponibila"}

    if optiune not in criterii:
        print("Optiune invalida.")
        return
    camp = criterii[optiune]
    
    ordine = input("Crescator (c) sau descrescator (d)? ").lower()
    descrescator = (ordine == "d")
    
    id_flota = list(flota.keys())
    n = len(id_flota)
    for i in range (n - 1):
        for j in range (n - 1 - i):
            a = flota[id_flota[j]][camp]
            b = flota[id_flota[j + 1]][camp]
            if (not descrescator and a > b) or (descrescator and a < b):
                id_flota[j], id_flota[j + 1] = id_flota[j + 1], id_flota[j]
    listeaza(flota, id_flota)

# Meniu
def meniu():
    flota = citest_date(NUME_FISIER)
    print("S-au incarcat", len(flota), "masini din sifier!")
    while True:
        print("\n========== GESTIUNE FLOTA ==========")
        print("1. Listare masini")
        print("2. Sortare masini")
        # print("3. Adaugare masina")
        # print("4. Stergere masina")
        # print("5. Actualizare masina")
        # print("6. Cautare masina")
        # print("7. Statistici")
        # print("8. Salvare in fisier")
        print("0. Iesire")
        optiune = input("Optiune dumneavoastra: ").strip()
        if optiune == "1":
            listeaza(flota)
        elif optiune == "2":
            sorteza(flota) 
        elif optiune == "0":
            r = input("Salvati modificarile inainte de iesire? (da/nu): ")
            if r.lower() == "da":
                salveaza_date(NUME_FISIER, flota)
            print("Operatiune terminata cu succes!")
            break
        else:
            print("Optiune invalida, incercati din nou!")
    
    # listeaza(flota)
meniu()