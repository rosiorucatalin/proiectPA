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
            "an_fabricatie": int(campuri[3]),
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
        print("Nu exista nicio masina in baza de date")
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
    print(tabulate(randuri, headers=antet, tablefmt="github"))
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
            if camp == "marca":
                a = a.lower()
                b = b.lower()
            if (not descrescator and a > b) or (descrescator and a < b):
                id_flota[j], id_flota[j + 1] = id_flota[j + 1], id_flota[j]
    listeaza(flota, id_flota)
    
def citeste_int(mesaj):
    while True:
        try:
            return int(input(mesaj))
        except ValueError:
            print("Introduceti un numar intreg!")
            
def citeste_pret(mesaj):
    while True:
        try:
            pret = float(input(mesaj))
            if pret > 0:
                return pret
            print("Pretul trebuie sa fie mai mare decat 0!")
        except ValueError:
            print("Introduceti un numar valid (ex: 150.50)!")

# Adaugare

def adauga(flota):
    if len(flota) == 0:
        id_nou = 1
    else:
        id_nou = max(flota.keys()) + 1
    
    print("\Adaugare masina nou (ID automat:", id_nou, ")")
    marca = input("Marca: ").strip()
    model = input("Model: ").strip()
    an_fabricatie = citeste_int("An Fabricatie: ")
    km = citeste_int("Km: ")
    pret_zi = citeste_pret("Pret pe zi: ")
    disponibila = input("Disponibila (da/nu): ").strip().lower() == "da"
    
    flota[id_nou] = {
     "marca" : marca,
     "model" : model,
     "an_fabricatie" : an_fabricatie,
     "km" : km,
     "pret_zi" : pret_zi,
     "disponibila": disponibila
    }
    print("Masina a fost adaugata!")

# Sterge

def sterge(flota):
    listeaza(flota)
    if len(flota) == 0:
        print("Nu exista masini de sters.")
        return
    id_flota = citeste_int("ID-ul masinii pe care doriti sa o stergeti: ")
    if id_flota not in flota:
        print("Nu exista masina cu ID-ul respectiv!")
        return
    e = flota[id_flota]
    confirm = input(f"Sigur doriti sa stergeti masina {e['marca']} {e['model']}? (da/nu): ")
    if confirm.lower().strip() == "da":
        del flota[id_flota]
        print("Masina a fost stearsa!")
    else:
        print("Stergere anulata!")

# Actualizare flota

def actualizare(flota):
    listeaza(flota)
    id_flota = citeste_int("ID-ul masinii de modificat: ")
    if id_flota not in flota:
        print("Nu exista masina cu acest ID!")
        return
    e = flota[id_flota]
    listeaza(flota, [id_flota])
    print("Lasati campul gol (Enter) daca nu vreti sa-l modificati!")
    marca = input(f"Marca [{e['marca']}]: ").strip()
    if marca != "":
        e["marca"] = marca
    model = input(f"Model [{e['model']}]: ").strip()
    if model != "":
        e["model"] = model
    an_fabricatie = input(f"An fabricatie [{e['an_fabricatie']}]: ").strip()
    if an_fabricatie != "":
        e["an_fabricatie"] = an_fabricatie
    km = input(f"Km [{e['km']}]: ").strip()
    if km != "":
        e["km"] = km
    pret_zi = input(f"Pret pe zi [{e['pret_zi']}]: ").strip()
    if pret_zi != "":
        try:
            pret_nou = float(pret_zi)
            if pret_nou > 0:
                e["pret_zi"] = pret_nou
            else:
                print("Pretul trebuie sa fie > 0. Se pastreaza valoarea veche")
        except ValueError:
            print("Numar invalid. Se pastreaza valoarea veche.")
    disp_curent = "da" if e["disponibila"] else "nu"
    disponibila = input(f"Disponibila (da/nu) [{disp_curent}]: ").strip().lower()
    if disponibila != "":
        e["disponibila"] = (disponibila == "da")
    print("Datele au fost modificate cu succes!")
    


            # "marca": campuri[1],
            # "model": campuri[2],
            # "an_fabricatie": int(campuri[3]),
            # "km": int(campuri[4]),
            # "pret_zi": float(campuri[5]),
            # "disponibila": campuri[6].strip().lower() == "da"

# Cautare

def cautare(flota):
    text = input("Introduceti marca sau model cautate: ").strip().lower()
    gasita = []
    for id_flota in flota:
        e = flota[id_flota]
        if text in e["marca"].lower() or text in e["model"].lower():
            gasita.append(id_flota)
    if len(gasita) == 0:
        print("Niciun rezultat.")
    else:
        listeaza(flota, gasita)

# Meniu
def meniu():
    flota = citest_date(NUME_FISIER)
    print("S-au incarcat", len(flota), "masini din fisier!")
    while True:
        print("\n========== GESTIUNE FLOTA ==========")
        print("1. Listare masini")
        print("2. Sortare masini")
        print("3. Adaugare masina")
        print("4. Stergere masina")
        print("5. Actualizare masina")
        print("6. Cautare masina")
        # print("7. Statistici")
        # print("8. Salvare in fisier")
        print("0. Iesire")
        optiune = input("Optiunea dumneavoastra: ").strip()
        if optiune == "1":
            listeaza(flota)
        elif optiune == "2":
            sorteza(flota) 
        elif optiune == "3":
            adauga(flota)
        elif optiune == "4":
            sterge(flota)
        elif optiune == "5":
            actualizare(flota)
        elif optiune == "6":
            cautare(flota)
        elif optiune == "0":
            r = input("Salvati modificarile inainte de iesire? (da/nu): ")
            if r.lower().strip() == "da":
                salveaza_date(NUME_FISIER, flota)
            print("Operatiune terminata cu succes!")
            break
        else:
            print("Optiune invalida, incercati din nou!")
    
    # listeaza(flota)
meniu()