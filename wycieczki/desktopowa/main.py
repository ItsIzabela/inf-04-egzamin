import tkinter as tk
from datetime import datetime, date
from PIL import Image, ImageTk
import os

imagesPath = os.path.join(os.path.dirname(__file__), "images")
print(os.listdir(imagesPath))


class Trip:
    def __init__(self):
        imagesPath = os.path.join(os.path.dirname(__file__), "images")

        self.tripList = [
            {
                "name": "Malbork",
                "price": 2000,
                "image": os.path.join(imagesPath, "malbork.png")
            },
            {
                "name": "Gdańsk",
                "price": 2100,
                "image": os.path.join(imagesPath, "gdanks.png")
            },
            {
                "name": "Gdynia",
                "price": 3250,
                "image": os.path.join(imagesPath, "gdynia.png")
            },
            {
                "name": "Rzym",
                "price": 4500,
                "image": os.path.join(imagesPath, "rzym.png")
            }
        ]

        self.plannedTrips = []

        tk.Label(root, text=" --- Zaplanuj swoją wycieczkę! --- \n 1.Zaplanuj swoją wycieczkę \n2. Sprawdź zaplanowane wycieczki \n3. Wyjscie").pack()

        self.choice = tk.Entry(root)
        self.choice.pack()

        self.submit = tk.Button(root, text="zatwierdz", command=self.changeViews)
        self.submit.pack()

        self.planTripFrame = tk.Frame(root)
        self.seeYourTripsFrame = tk.Frame(root)

        self.infoLabel = tk.Label(root, text="")
        self.infoLabel.pack(side="bottom")

        self.errorLabel = tk.Label(root, text="", fg="red")
        self.errorLabel.pack(side="bottom")

        self.trip = "Lista wycieczek: \n"

        self.images = []

        tk.Label(root, text="Lista wycieczek:").pack()

        self.tripsFrame = tk.Frame(root)
        self.tripsFrame.pack()

        for number, items in enumerate(self.tripList, start=1):
            tripFrame = tk.Frame(self.tripsFrame)
            tripFrame.grid(row=0, column=number - 1, padx=10, pady=10)

            text = f"{number}. {items['name']}\nCena: {items['price']} PLN"

            tripLabel = tk.Label(tripFrame, text=text)
            tripLabel.pack()

            image = Image.open(items["image"])
            image = image.resize((150, 100))

            photo = ImageTk.PhotoImage(image)
            self.images.append(photo)

            imageLabel = tk.Label(tripFrame, image=photo)
            imageLabel.pack()




    def planTripView(self):
        self.seeYourTripsFrame.forget()

        for item in self.planTripFrame.winfo_children():
            item.destroy()

        self.planTripFrame.pack()

        tk.Label(self.planTripFrame, text="--- Zaplanuj swoja wycieczke ---").pack()

        tk.Label(self.planTripFrame, text="Wpisz numer wycieczki (1-4): ").pack()
        self.whereTo = tk.Entry(self.planTripFrame)
        self.whereTo.pack()

        tk.Label(self.planTripFrame, text="Ilość dorosłych: ").pack()
        self.adults = tk.Entry(self.planTripFrame)
        self.adults.pack()

        tk.Label(self.planTripFrame, text="Ilość dzieci: ").pack()
        self.children = tk.Entry(self.planTripFrame)
        self.children.pack()

        self.planTrip = tk.Button(
            self.planTripFrame,
            text="Zaplanuj",
            command=self.getData
        )
        self.planTrip.pack()


    def getData(self):
        try:
            self.whereToValue = int(self.whereTo.get())
            self.adultsValue = int(self.adults.get())
            self.childrenValue = int(self.children.get())

            if self.whereToValue < 1 or self.whereToValue > len(self.tripList):
                self.errorLabel.config(text="Wybierz wycieczkę od 1 do 4!")
                return

            if self.adultsValue < 0 or self.childrenValue < 0:
                self.errorLabel.config(text="Liczba osób nie może być ujemna!")
                return

            selectedTrip = self.tripList[self.whereToValue - 1]

            plannedTrip = {
                "name": selectedTrip["name"],
                "price": selectedTrip["price"],
                "adults": self.adultsValue,
                "children": self.childrenValue
            }

            self.plannedTrips.append(plannedTrip)

            self.infoLabel.config(text="Zaplanowano wycieczkę")
            self.errorLabel.config(text="")

        except ValueError:
            self.errorLabel.config(text="Wpisz poprawne liczby!")

    def seeYourTripsView(self):
        self.planTripFrame.forget()
        self.seeYourTripsFrame.pack()

        for item in self.seeYourTripsFrame.winfo_children():
            item.destroy()

        tk.Label(self.seeYourTripsFrame, text="--- Twoje wycieczki ---").pack()

        if len(self.plannedTrips) == 0:
            tk.Label(self.seeYourTripsFrame, text="Nie masz jeszcze zaplanowanych wycieczek.").pack()
        else:
            for number, trip in enumerate(self.plannedTrips, start=1):
                self.tripPrice = trip['adults'] * trip['price'] + trip['children'] * trip['price']
                text = f"{number}. {trip['name']} - l.doroslych: {trip['adults']}, l.dzieci: {trip['children']}, cena: {self.tripPrice} pln"
                tk.Label(self.seeYourTripsFrame, text=text).pack()

    def changeViews(self):
        self.planTripFrame.forget()
        self.seeYourTripsFrame.forget()

        try:
            self.choiceValue = int(self.choice.get())

            if self.choiceValue == 1:
                self.planTripView()
            elif self.choiceValue == 2:
                self.seeYourTripsView()
            elif self.choiceValue == 3:
                root.quit()
            else:
                self.errorLabel.configure(text="Poza skalą! Sprobuj ponownie! (1-3)")

        except ValueError:
            self.errorLabel.configure(text="Sprobuj ponownie!")

    def run(self):
        root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("800x600")
    root.title("Zaplanuj swoją wycieczkę")
    program = Trip()
    program.run()
