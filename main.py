from tabulate import tabulate
from datetime import datetime

NUME_FISIER = "flota_auto.txt"
NUME_LOG = "log.txt"
NUME_RAPORT = "raport_disponibile.txt"

# Log

def scrie_log(mesaj):
    acum = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(NUME_LOG, "a", encoding="utf-8") as f:
        f.write(f"[{acum}] {mesaj}\n")
        
def vezi_log():
    try:
        with open(NUME_LOG, "r", encoding="utf-8") as f:
            file_content = f.read()
            if file_content.strip() == "":
                print("Nu exista inca date de afisat in log.txt")
            else:
                print("\n--- ISTORIC ACTIUNI ---")
                print(file_content)
    except FileNotFoundError:
        print("Fisierul log.txt nu exista")
        

    
        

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
    scrie_log(f"Salvare date in {nume_fisier}")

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
    
    print("Adaugare masina nou (ID automat:", id_nou, ")")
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
    scrie_log(f"Adaugat ID {id_nou}: {marca} {model}")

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
        scrie_log(f"Sters ID {id_flota}: {e['marca']} {e['model']}")
        print("Masina a fost stearsa!")
    else:
        print("Stergere anulata!")
    
        
# Filtrare buget
def filtrare_buget(flota):
    if len(flota) == 0:
        print("Nu exista masini in baza de date.")
        return
    buget = citeste_pret("Introduceti bugetul maxim pe zi: ")
    gasite = []
    for id_flota in flota:
        e = flota[id_flota]
        if e["disponibila"] and e["pret_zi"] <= buget:
            gasite.append(id_flota)
    if len(gasite) == 0:
        print("Nu avem nici o masina in bugetul dumneavoastra!")
    else:
        listeaza(flota, gasite)
        
# Export raport
def export_raport(flota):
    if len(flota) == 0:
        print("Nu exista masini in baza de date.")
        return
    disponibila = []
    for id_flota in flota:
       if flota[id_flota]["disponibila"]:
           disponibila.append(id_flota)
    if len(disponibila) == 0:
        print("Nu exista masini disponibile pentru raport")
        return
    randuri = []
    for id_flota in disponibila:
        e = flota[id_flota]
        randuri.append([id_flota, e["marca"], e["model"], e["an_fabricatie"], e["km"], f"{e['pret_zi']:.2f}"])
    antet = ["ID", "MARCA", "MODEL", "An fabricatie", "Km", "Pret zi"]
    data_curenta = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(NUME_RAPORT, "w", encoding="utf-8") as f:
        f.write(f"RAPORT MASINI DISPONIBILE ({data_curenta})\n\n")
        f.write(tabulate(randuri, headers=antet, tablefmt="github"))
        f.write(f"\n\nTotal masioni disponibile: {len(disponibila)}\n")
    print(f"Raportul a fost salvat in {NUME_RAPORT}")
    scrie_log(f"Export raport in {NUME_RAPORT} ({len(disponibila)} masini)")
    
# Statistica Flota

def statistica(flota):
    if len(flota) == 0:
        print("Nu exista masini in baza de date.")
        return
    total = len(flota)
    disponibile = 0
    suma_pret = 0
    suma_km = 0
    primul_id = list(flota.keys())[0]
    id_ieftin = primul_id
    id_scump =  primul_id
    for id_flota in flota:
        e = flota[id_flota]
        disponibile += e["disponibila"]
        suma_pret += e["pret_zi"]
        suma_km += e["km"]
        if e["pret_zi"] < flota[id_ieftin]["pret_zi"]:
            id_ieftin = id_flota
        elif e["pret_zi"] > flota[id_scump]["pret_zi"]:
            id_scump = id_flota
    indisponibile = total - disponibile
    pret_mediu = suma_pret / total
    km_mediu = suma_km / total
    ieftina = flota[id_ieftin]
    scumpa = flota[id_scump]
    print(f"Total masini: {total} (disponibile: {disponibile}, indisponibile: {indisponibile})")
    print(f"Pretul mediu: {pret_mediu:.2f} lei/zi")
    print(f"Numarul mediu de km: {km_mediu:.1f}")
    print(f"Cea mai ieftina: {ieftina['marca']} {ieftina['model']} ({ieftina['pret_zi']:.2f} lei/zi)")
    print(f"Cea mai scumpa: {scumpa['marca']} {scumpa['model']} ({scumpa['pret_zi']:.2f} lei/zi)")


# Actualizare flota
def actualizare(flota):
    if len(flota) == 0:
        print("Nu exista masini in baza de date.")
        return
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
        try:
            an_fabricatie_nou = int(an_fabricatie)
            if an_fabricatie_nou > 0:
                e["an_fabricatie"] = an_fabricatie_nou
            else:
                print("Anul trebuie sa fie > 0. Se pastreaza valoarea veche")
        except ValueError:
            print("An invalid. Se pastreaza valoarea veche")
    km = input(f"Km [{e['km']}]: ").strip()
    if km != "":
        try:
            km_nou = int(km)
            if km_nou >= 0:
                e["km"] = km_nou
            else:
                print("Km introdusi trebuie sa fie >= 0. Se pastreaza km vechi")
        except ValueError:
            print("Km invalid. Se pastreaza valoarea veche")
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
        if disponibila in ("da", "nu"):
            e["disponibila"] = (disponibila == "da")
        else:
            print("Valoare invalida, se pastreaza statusul vechi!")
    print("Datele au fost modificate cu succes!")
    scrie_log(f"Actualizat ID {id_flota}: {e['marca']} {e['model']}")
        
# Cautare

def cautare(flota):
    text = input("Introduceti marca sau modelul cautat: ").strip().lower()
    if text == "":
        return
    gasite = []
    for id_flota in flota:
        e = flota[id_flota]
        if text in e["marca"].lower() or text in e["model"].lower():
            gasite.append(id_flota)
    if len(gasite) == 0:
        print("Niciun rezultat gasit!")
    else:
        listeaza(flota, gasite)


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
        print("7. Filtrare dupa buget")
        print("8. Salvare in fisier")
        print("9. Statistica")
        print("10. Vezi Log")
        print("11. Raport masini")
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
        elif optiune == "7":
            filtrare_buget(flota)
        elif optiune == "8":
            salveaza_date(NUME_FISIER, flota)
        elif optiune == "9":
            statistica(flota)
        elif optiune == "10":
            vezi_log()
        elif optiune == "11":
            export_raport(flota)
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