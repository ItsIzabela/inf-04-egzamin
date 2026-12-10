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

        haslo_frame = tk.Frame(main_frame, borderwidth=1)
        haslo_frame.grid(row=0, column=1)

        tk.Label(haslo_frame, text="Ile znaków?").grid()
        self.znaki_entry = tk.Entry(haslo_frame)
        self.znaki_entry.grid()

        self.litery_checkbox = tk.Checkbutton(haslo_frame)
        self.litery_checkbox.grid()
        tk.Label(haslo_frame, text="Małe i wielkie litery").grid()

        self.cyfry_checkbox = tk.Checkbutton(haslo_frame)
        self.cyfry_checkbox.grid()
        tk.Label(haslo_frame, text="Cyfry").grid()

        self.znaki_specjalne_checkbox = tk.Checkbutton(haslo_frame)
        self.znaki_specjalne_checkbox.grid()
        tk.Label(haslo_frame, text="Znaki specjalne").grid()

        generuj_haslo_btn = tk.Button(haslo_frame, text="Generuj hasło", command=self.generuj_haslo)
        generuj_haslo_btn.grid()

        zatwierdz_btn = tk.Button(root, text="Zatwierdz", command=self.zatwierdz)
        zatwierdz_btn.grid()

    def generuj_haslo(self):
        znaki_val = int(self.znaki_entry.get())
        litery_val = self.litery_checkbox.get()
        cyfry_val = self.cyfry_checkbox.get()
        znaki_specjalne_val = self.znaki_specjalne_checkbox.get()
        
        self.haslo = ""
        self.zbior = ""

        litery = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOQPRSTUVWXYZ"
        cyfry = "0123456789"
        znaki_specjalne = "!@#$%^&*()_+"

        if litery_val == True:
            self.zbior += litery

        if cyfry_val == True:
            self.zbior += cyfry

        if znaki_specjalne_val == True:
            self.zbior += znaki_specjalne

        self.zbior_tablica = self.zbior.split()

        for n in range(znaki_val):
            self.haslo += self.zbior_tablica[random.randint(0, len(self.zbior_tablica))]

        print(self.haslo)


    def zatwierdz(self):
        imie_val = self.imie_entry.get()



if __name__ == "__main__":
    root = tk.Tk()
    root.title("Dodaj pracownika XYZ")
    root.geometry("500x500")
    program = DanePracownika(root)

    root.mainloop()
