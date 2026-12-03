from datetime import datetime, date

class Trip:
    def __init__(self):
        self.tripList = {
                    "Malbork":2000,
                    "Gdańsk":2100,
                    "Gdynia":3250,
                    "Rzym":4500
                }
        self.plannedTrips = []
    def seeAvaibleTrips(self):
        print("--- Dostępne wycieczki ---")
        for number, (name, price) in enumerate(self.tripList.items(), start=1):
            print(f"{number}. {name}, {price} pln/os")

    def planYourTrip(self):
        print("--- Planowanie wycieczki ---")
        while True:
            try:
                self.seeAvaibleTrips()
                self.tripInfo = ""

                whereTrip = int(input("Podaj numer wycieczki, na którą chcesz pojechać (1-4): "))

                if whereTrip < 1 or whereTrip > len(self.tripList):
                    print("Nieprawidłowy numer wycieczki!")
                    continue

                adultAmount = int(input("Podaj liczbę dorosłych: "))
                kidAmount = int(input("Podaj liczbę dzieci: "))

                dateText = input("Podaj datę wyjazdu (YYYY-MM-DD): ")
                try:
                    tripDate = datetime.strptime(dateText, "%Y-%m-%d").date()
                except ValueError:
                    print("Podano nieprawidłową datę!")
                    continue

                if tripDate < date.today():
                    print("Data wyjazdu nie może być datą z przeszłości!")
                    continue

                if adultAmount < 0 or kidAmount < 0:
                    print("Liczba osób nie może być ujemna!")
                    continue

                trips = list(self.tripList.items())

                name, price = trips[whereTrip - 1]

                tripPrice = (adultAmount + kidAmount) * price

                self.tripInfo = (
                    f"---\n"
                    f"Wycieczka: {name}\n"
                    f"data: {tripDate}\n"
                    f"l. dorosłych: {adultAmount}\n"
                    f"l. dzieci: {kidAmount}\n"
                    f"przewidywana cena: {tripPrice} PLN\n"
                    f"---\n"
                )

                self.plannedTrips.append(self.tripInfo)

                print(f"{self.tripInfo}Wycieczka została zaplanowana.")
                break


            except ValueError:
                print("Podano nieprawidłową wartość!")

    def seePlannedTrips(self):
        if not self.plannedTrips:
            print("Lista jest pusta!")
        else:
            print("--- Zaplanowane wycieczki ---")
            for number, trip in enumerate(self.plannedTrips, start=1):
                print(f"{number}:\n{trip}")

    def view(self):
        while True:
            print("--- Zaplanuj swoją wycieczke! ---")
            print("1. Wyświetl dostepne wycieczki \n2. Zaplanuj swoją wycieczkę \n3. Sprawdź zaplanowane wycieczki \n4. Wyjscie")
            self.viewChoice = int(input("Co chcesz zrobić? (1-4): "))
            
            try:
                if self.viewChoice == 1:
                    self.seeAvaibleTrips()
                elif self.viewChoice == 2:
                    self.planYourTrip()
                elif self.viewChoice ==3:
                    self.seePlannedTrips()
                elif self.viewChoice == 4:
                    break
            except ValueError:
                print("Podano zły wybór!")

if __name__ == "__main__":
    program = Trip()
    program.view()