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

# Afisare fisier

def afiseaza_fisier():
    print("-" * 62)
    print(f"{'ID':<4}{'Marca':<14}{'Model':<12}{'An fabricatie':<15}{'Km':<8}{'Pret zi':<7}")
    print("-" * 62)
    
def afiseaza_flota(id_flota, e):
    print(f"{id_flota:<4}{e['marca']:<14}{e['model']:<12}{e['an_fabricatie']:<15}{e['km']:<8}{e['pret_zi']:<7}")
        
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

def meniu():
    flota = citest_date(NUME_FISIER)
    listeaza(flota)
meniu()