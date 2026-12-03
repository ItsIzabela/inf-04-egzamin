import tkinter as tk
from datetime import datetime, date
from PIL import Image

class Trip:
    def __init__(self):
        self.tripList = [{"name": "Malbork", "price":2000, "image":"malbork.png"},
                         {"name": "Gdańsk", "price":2100, "image":"gdansk.png"},
                         {"name": "Gdynia", "price":3250, "image":"gdynia.png"},
                         {"name": "Rzym", "price":4500, "image":"rzym.png"}]
        self.plannedTrips = []
        
        tk.Label(root, text=" --- Zaplanuj swoją wycieczkę! --- \n 1. Wyświetl dostepne wycieczki \n 2. Zaplanuj swoją wycieczkę \n3. Sprawdź zaplanowane wycieczki \n4. Wyjscie").pack()

        self.choice = tk.Entry(root)
        self.choice.pack()

        self.submit = tk.Button(root, text="zatwierdz", command=self.changeViews)
        self.submit.pack()

        self.showTripFrame = tk.Frame(root)
        self.planTripFrame = tk.Frame(root)
        self.seeYourTripsFrame = tk.Frame(root)

        self.errorLabel = tk.Label(root, text="", fg="red")
        self.errorLabel.pack(side="bottom")

    def showTripView(self):
        self.planTripFrame.pack_forget()
        self.seeYourTripsFrame.pack_forget()

        self.showTripFrame.pack()

        self.trip = "Lista wycieczek: \n"

        for number, (items) in enumerate(self.tripList, start=1):
                    self.trip += f"{number}. {items['name']} - {items['price']} \n"

        tk.Label(self.showTripFrame, text=self.trip).pack()  
        

    def planTripView(self):
        self.showTripFrame.forget()
        self.seeYourTripsFrame.forget()

        self.planTripFrame.pack()

        tk.Label(self.planTripFrame, text=self.trip).pack()  

    def seeYourTripsView(self):
        self.seeYourTripsFrame.forget()
        self.planTripFrame.forget()

        self.seeYourTripsFrame.pack()

    def changeViews(self):
        self.choiceValue = int(self.choice.get())
        try:
            if self.choiceValue == 1:
                self.showTripView()
            elif self.choiceValue == 2:
                self.planTripView()
            elif self.choiceValue == 3:
                self.seeYourTripsView()
            elif self.choiceValue == 4:
                self.root.quit()
            else:
                self.errorLabel.configure(text="Poza skalą! Sprobuj ponownie! (1-4)")

        except ValueError:
            self.errorLabel.configure(text="Sprobuj ponownie!")
            

    def run(self):
        root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("600x600")
    root.title("Zaplanuj swoją wycieczkę")
    program = Trip()
    program.run()