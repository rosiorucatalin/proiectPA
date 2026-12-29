# Gestionare flota auto

Aplicatie in Python pentru gestionarea unei flote auto. Datele masinilor sunt incarcate din si salvate in fisierul `flota_auto.txt`.

## Cerinte

- Python 3
- Pachetul `tabulate`

Instaleaza dependinta cu:

```powershell
py -m pip install tabulate
```

## Rulare

Din folderul proiectului, ruleaza:

```powershell
py main.py
```

## Functionalitati

Din meniul principal poti:

1. Lista masinile intr-un tabel, impreuna cu ID-ul, marca, modelul, anul fabricatiei, kilometrajul, pretul pe zi si disponibilitatea.
2. Sorta masinile crescator sau descrescator dupa marca, pretul pe zi, kilometraj sau disponibilitate.
3. Adauga masini cu ID generat automat.
4. Sterge o masina dupa ID, cu confirmarea stergerii.
5. Actualiza datele unei masini. Campurile lasate goale raman neschimbate; valorile numerice si disponibilitatea sunt validate.
6. Cauta masini dupa marca sau model.
7. Filtra masinile disponibile care se incadreaza intr-un buget zilnic maxim.
8. Salva modificarile in `flota_auto.txt`.
9. Afisa statistici despre flota: numarul de masini disponibile si indisponibile, pretul mediu pe zi, kilometrajul mediu, precum si masinile cu cele mai mici si mai mari tarife.
10. Vizualiza istoricul actiunilor salvate in `log.txt` direct din consola.
11. Exporta un raport tabelar cu masinile disponibile in fisierul `raport_disponibile.txt` (cu data generarii si totalul acestora).

La iesire, aplicatia intreaba daca vrei sa salvezi modificarile. Operatiile de adaugare, actualizare, stergere, salvare si export raport sunt inregistrate cu data si ora in `log.txt`.

## Fisierele aplicatiei

- `flota_auto.txt` – baza de date a masinilor
- `log.txt` – istoricul actiunilor efectuate
- `raport_disponibile.txt` – raportul exportat cu masinile disponibile

## Formatul fisierului de date

Fisierul `flota_auto.txt` contine cate o masina pe linie, cu campurile separate prin punct si virgula:

```text
ID;marca;model;an_fabricatie;km;pret_zi;disponibila
```

Pentru disponibilitate se folosesc valorile `da` si `nu`. La salvare, pretul pe zi este scris cu doua zecimale.