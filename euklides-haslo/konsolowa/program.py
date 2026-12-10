class AlgorytmEuklidesa:
    def szukaj_nwd(self, a, b):
        while a!=b:
            if a > b:
                a = a - b
            else:
                b = b - a

        return a

if __name__ == "__main__":
    program = AlgorytmEuklidesa()
    while True:
        try:
            a = int(input("Podaj a: "))
            b = int(input("Podaj b:"))
            if a <= 0 and b <=0:
                print("liczby muszą byc dodatnie!")
                continue

            wynik = program.szukaj_nwd(a,b)
            print(f"NWD: {wynik}")
            break

        except ValueError:
            print("Podano zła wartość, spróbuj ponownie!")
        

    