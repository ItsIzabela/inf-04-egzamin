class Manicure:
    def __init__(self):
        self.manicure = []
    def chooseColor(self):
        print("--- Wybierz kolor ---")
        self.colorList = ['czarny', 'czerwony', 'nude', 'różowy', 'niebieski']
        for i in range(len(self.colorList)):
            print(f"{i+1}. {self.colorList[i]}")

        self.color_choice = int(input("Podaj numer koloru (1-4):"))

        if 1 <= self.color_choice <= len(self.colorList):
            self.selected_color = self.colorList[self.color_choice - 1]
            print(f"Wybrano kolor: {self.selected_color}")
        else:
            print("Nieprawidłowy numer koloru")
            
    def choosePattern(self):
        print("--- Wybierz kształt ---")
        self.patternList = ['kwadratowe', 'migdałki', 'owalne', 'balerina']
        for i in range(len(self.patternList)):
            print(f"{i+1}. {self.patternList[i]}")

        self.pattern_choice = int(input("Podaj numer kształtu (1-4):"))

        if 1 <= self.pattern_choice <= len(self.patternList):
            self.selected_pattern = self.patternList[self.pattern_choice - 1]
            print(f"Wybrano kształt: {self.selected_pattern}")
        else:
            print("Nieprawidłowy numer kształtu")

    def chooseStyle(self):
        print("--- Wybierz wzór ---")
        self.styleList = ['french', 'ombre', 'kwiatki', 'gwiazdki', 'serduszka', 'paski', 'marmur', 'bez wzoru']
        for i in range(len(self.styleList)):
            print(f"{i+1}. {self.styleList[i]}")

        self.style_choice = int(input("Podaj numer wzoru (1-8):"))

        if 1 <= self.style_choice <= len(self.styleList):
            self.selected_style = self.styleList[self.style_choice - 1]
            print(f"Wybrano wzór: {self.selected_style}")
        else:
            print("Nieprawidłowy numer koloru")

    def planManicure(self):
        self.chooseColor()
        self.choosePattern()
        self.chooseStyle()

        new_manicure = {
            "color": self.selected_color,
            "pattern": self.selected_pattern,
            "style": self.selected_style
        }

        self.manicure.append(new_manicure)

        print("Manicure został zapisany")

    def showPlannedManicures(self):
        if not self.manicure:
            print("Nie masz jeszcze zaplanowanych manicure.")
            return

        print("--- Twoje zaplanowane manicure ---")

        for i, manicure in enumerate(self.manicure, start=1):
            print(
                f"{i}. Kolor: {manicure['color']}, "
                f"kształt: {manicure['pattern']}, "
                f"wzór: {manicure['style']}"
            )
            print("--- ---")

    def run(self):
        print("--- Twoje wymarzone paznokcie ---")
        while True:
            print("1. Zaprojektuj paznokcie \n2. Twoje zaplanowane paznokcie \n3. wyjście")
            self.choice = int(input("Podaj numer co chcesz zrobić (1-3): "))

            try:
                if self.choice == 1:
                    self.planManicure()
                elif self.choice == 2:
                    self.showPlannedManicures()
                elif self.choice == 3:
                    break
            except ValueError:
                print("Wpisano zła wartość, spróbuj ponownie!")
            

if __name__ == "__main__":
    program = Manicure()
    program.run()