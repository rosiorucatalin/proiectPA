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
    f = open(nume_fisier, "w", encoding="utf-8")
    for id_flota in flota:
        e = flota[id_flota]
        f.write(str(id_flota) + ";" + e["marca"] + ";" + e["model"] + ";" + e["an_fabricatie"] + ";" + str(e["km"]) + ";" + str(e["pret_zi"]) + "\n")
    f.close()
    print("Datele au fost salvate in", nume_fisier)

# Afisare fisier

def afiseaza_fisier():
    print("-" * 80)
    print(f"{'ID':<4}{'Marca':<14}{'Model':<14}{'An fabricatie':<15}{'Km':<10}{'Pret zi':<10}{'Disponibila':<12}")
    print("-" * 80)
    
def afiseaza_flota(id_flota, e):
    disp = "Da" if e['disponibila'] else "Nu"
    print(f"{id_flota:<4}{e['marca']:<14}{e['model']:<14}{e['an_fabricatie']:<15}{e['km']:<10}{e['pret_zi']:<10}{disp:<12}")
        
def listeaza(flota, lista_id=None):
    if len(flota) == 0:
        print("Nu exista nici-o masina in baza de date")
        return
    if lista_id is None:
        lista_id = list(flota.keys())
    afiseaza_fisier()
    for id_flota in lista_id:
        afiseaza_flota(id_flota, flota[id_flota])
    print("-" * 72)
    print("Total flota:", len(lista_id))
    
# Sortare



# Meniu
def meniu():
    flota = citest_date(NUME_FISIER)
    print("S-au incarcat", len(flota), "masini din sifier!")
    while True:
        print("\n========== GESTIUNE FLOTA   ==========")
        print("1. Listare masini")
        print("2. Sortare masini")
        print("3. Adaugare masina")
        print("4. Stergere masina")
        print("5. Actualizare masina")
        print("6. Cautare masina")
        print("7. Statistici")
        print("8. Salvare in fisier")
        print("0. Iesire")
        optiune = input("Optiune dumneavoastra: ").strip()
        if optiune == "1":
            listeaza(flota)
        elif optiune == "0":
            r = input("Salvati modificarile inainte de iesire? (da/nu): ")
            if r.lower() == "da":
                salveaza_date(NUME_FISIER, flota)
            print("Operatiune terminata cu succes!")
            break
        else:
            print("Optiune invalida, incercati din nou!")
    
    listeaza(flota)
meniu()