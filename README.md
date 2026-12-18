# File Automation

Script Python pentru Windows care:

- sorteaza fisierele din Documents in subfoldere, dupa extensie('Documents/CV.pdf' -> 'Documents/PDF/CV.pdf')
- trimite in Recycle Bin fisierele din Downloads mai vechi de 20 de zile
- noteaza fiecare actiune in `automatizare.log`
  
**ATENTIE**

`main.py` muta si sterge fisiere reale. Pentru o simulare se va scoate
          `dry_run = False` din apelurile de la finalul fisierului

## Instalare

Necesita Python 3.12+

...
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
...
