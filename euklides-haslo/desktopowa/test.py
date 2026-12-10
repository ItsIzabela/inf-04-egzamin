import tkinter as tk
import random


class DanePracownika:
    def __init__(self, root):
        self.root = root
        self.utworz_interfejs()

    def utworz_interfejs(self):
        main_frame = tk.Frame(self.root)
        main_frame.grid()

        pracownik_frame = tk.Frame(main_frame, borderwidth=1)
        pracownik_frame.grid(row=0, column=0)

        tk.Label(pracownik_frame, text="Imię:").grid()
        self.imie_entry = tk.Entry(pracownik_frame)
        self.imie_entry.grid()

        tk.Label(pracownik_frame, text="Nazwisko:").grid()
        self.nazwisko_entry = tk.Entry(pracownik_frame)
        self.nazwisko_entry.grid()

        tk.Label(pracownik_frame, text="Stanowisko").grid()
        self.stanowisko_entry = tk.Entry(pracownik_frame)
        self.stanowisko_entry.grid()

        haslo_frame = tk.Frame(main_frame, borderwidth=1)
        haslo_frame.grid(row=0, column=1)

        tk.Label(haslo_frame, text="Ile znaków?").grid()
        self.znaki_entry = tk.Entry(haslo_frame)
        self.znaki_entry.grid()

        self.litery_checkbox = tk.IntVar()
        tk.Checkbutton(
            haslo_frame,
            variable=self.litery_checkbox
        ).grid(row=1, column=0)

        tk.Label(
            haslo_frame,
            text="Małe i wielkie litery"
        ).grid(row=1, column=1)

        self.cyfry_checkbox = tk.IntVar()
        tk.Checkbutton(
            haslo_frame,
            variable=self.cyfry_checkbox
        ).grid(row=2, column=0)

        tk.Label(
            haslo_frame,
            text="Cyfry"
        ).grid(row=2, column=1)

        self.znaki_specjalne_checkbox = tk.IntVar()
        tk.Checkbutton(
            haslo_frame,
            variable=self.znaki_specjalne_checkbox
        ).grid(row=3, column=0)

        tk.Label(
            haslo_frame,
            text="Znaki specjalne"
        ).grid(row=3, column=1)

        generuj_haslo_btn = tk.Button(
            haslo_frame,
            text="Generuj hasło",
            command=self.generuj_haslo
        )
        generuj_haslo_btn.grid(row=4, column=0, columnspan=2)

        self.haslo_label = tk.Label(haslo_frame, text="")
        self.haslo_label.grid(row=5, column=0, columnspan=2)

        zatwierdz_btn = tk.Button(
            self.root,
            text="Zatwierdź",
            command=self.zatwierdz
        )
        zatwierdz_btn.grid()

    def generuj_haslo(self):
        try:
            znaki_val = int(self.znaki_entry.get())
        except ValueError:
            self.haslo_label.config(text="Podaj poprawną liczbę znaków")
            return

        litery_val = self.litery_checkbox.get()
        cyfry_val = self.cyfry_checkbox.get()
        znaki_specjalne_val = self.znaki_specjalne_checkbox.get()

        self.haslo = ""
        self.zbior = ""

        litery = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        cyfry = "0123456789"
        znaki_specjalne = "!@#$%^&*()_+"

        if litery_val == 1:
            self.zbior += litery

        if cyfry_val == 1:
            self.zbior += cyfry

        if znaki_specjalne_val == 1:
            self.zbior += znaki_specjalne

        if not self.zbior:
            self.haslo_label.config(text="Wybierz co najmniej jeden rodzaj znaków")
            return

        for n in range(znaki_val):
            self.haslo += random.choice(self.zbior)

        self.haslo_label.config(text=self.haslo)

    def zatwierdz(self):
        imie_val = self.imie_entry.get()
        nazwisko_val = self.nazwisko_entry.get()
        stanowisko_val = self.stanowisko_entry.get()

        print(imie_val)
        print(nazwisko_val)
        print(stanowisko_val)
        print(self.haslo)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Dodaj pracownika XYZ")
    root.geometry("500x500")
    program = DanePracownika(root)

    root.mainloop()
