import csv
import pandas as pd
from tabulate import tabulate

# Tworzenie csv
fields = ['ID', 'Nazwa', 'Status']
rows = []
filename = "db.csv"

# Wyświetlanie menu
prompt = (
    "\nWitaj w programie TODO List do tworzenia listy zadań!\n"
    "Co chcesz zrobić?\n"
    "1) Utwórz bazę danych (jezeli nie istnieje).\n"
    "2) Dodaj nowe zadanie.\n"
    "3) Pokaz listę zadań.\n"
    "4) Usuń zadanie.\n"
    "5) Edytuj zadanie.\n"
    "6) Wyjdź z programu\n"
)

# Funkcja 
def askForInput():
    while True:
        try:
            return int(input("Wybierz opcję: "))
        except ValueError:
            print("Wprowadź poprawną liczbę.")


# Sprawdź, czy plik istnieje. Jezeli nie - stwórz go.
def check_db():
    print("Sprawdzam, czy baza danych istnieje...")
    try:
        with open(filename, 'x') as csvfile:
            csvwriter = csv.writer(csvfile)
            csvwriter.writerow(fields)
        print("Plik bazy danych został utworzony.")
    except FileExistsError:
        print("Baza danych istnieje.")

# Sprawdź, czy plik ma tylko header. Jezeli tak, przypisz zmiennej ID wartość 1.
def if_header():
    try:
        df = pd.read_csv(filename)
        if df.empty:
            print("Plik CSV ma tylko nagłówek lub jest pusty.")
            return 1
        else:
            last_id = df['ID'].iloc[-1]
            return last_id + 1
    except FileNotFoundError:
        print("Plik nie istnieje. Tworzę nowy plik.")
        with open(filename, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(fields)
        return 1


# Dodaj nowe zadanie
def new_task():
    id_number = if_header()
    title = input("Podaj tytuł zadania: ")
    status = input("Podaj status zadania (Niewykonane, Rozpoczęte, W trakcie, Zakończone): ")
    rows = [id_number, title, status]
    
    print(rows)

    with open(filename, 'a') as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(rows)

# Usuń konkretne zadanie. Pokaz wszystkie zadania, a potem zapytaj, które ID ma usunąć
def delete_task():
    # Pokazuje tabelę
    table = pd.read_csv(filename)
    pd.options.display.max_columns = len(table.columns)
    print(tabulate(table, headers="keys", tablefmt="grid", showindex=False))

    toDelete = int(input("Jakie zadanie mam usunąć (podaj ID zadania)? "))
    if toDelete not in table['ID'].values:
        print("Nie znaleziono zadania o podanym ID.")
        return

    table = table.drop(table[table.ID == toDelete].index)
    table.to_csv(filename, index=False)
    print(tabulate(table, headers="keys", tablefmt="grid", showindex=False))

def show_table():
    table = pd.read_csv(filename)
    pd.options.display.max_columns = len(table.columns)
    print(tabulate(table, headers="keys", tablefmt="grid", showindex=False))

# Edycja tasku
def edit_task():
    try:
        table = pd.read_csv(filename)
        pd.options.display.max_columns = len(table.columns)

        if table.empty:
            print("Brak zadań do edycji.")
            return

        print(tabulate(table, headers="keys", tablefmt="grid", showindex=False))

        try:
            toEdit = int(input("Które zadanie chcesz edytować (podaj ID)? "))
        except ValueError:
            print("Niepoprawne ID. Wprowadź liczbę całkowitą.")
            return

        if toEdit not in table['ID'].values:
            print("Nie znaleziono zadania o podanym ID.")
            return

        new_title = input("Podaj nową nazwę zadania (pozostaw puste, aby nie zmieniać): ")
        new_status = input("Podaj nowy status zadania (pozostaw puste, aby nie zmieniać): ")

        if new_title:
            table.loc[table['ID'] == toEdit, 'Nazwa'] = new_title
        if new_status:
            table.loc[table['ID'] == toEdit, 'Status'] = new_status

        table.to_csv(filename, index=False)
        print("Zadanie zostało zaktualizowane.")
        print(tabulate(table, headers="keys", tablefmt="grid", showindex=False))

    except FileNotFoundError:
        print("Plik bazy danych nie istnieje. Najpierw utwórz bazę danych.")


# Funkcja menu
def switch(choice):
    if choice == 1:
        check_db()
    elif choice == 2:
        new_task()
    elif choice == 3:
        show_table()
    elif choice == 4:
        delete_task()
    elif choice == 5:
        edit_task()
    

while True:
    print(prompt)
    choice = int(askForInput())
    if choice == 6:
        exit()
    switch(choice)