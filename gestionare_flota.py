NUME_FISIER = "flota_auto.txt"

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
        flota = {
            "marca": campuri[1],
            "mode": campuri[2],
            "an_fabricatie": campuri[3],
            "km": campuri[4],
            "pret_zi": campuri[5],
            "disponibila": bool(campuri[6])
        }

def meniu():
    flota = citest_date(NUME_FISIER)
    print