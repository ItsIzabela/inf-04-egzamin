class myTasks:
    def __init__(self, taskName=""):
        self.taskName = taskName
        self.taskList = []
        self.doneList = []

    def addNewTask(self):
        print("--- Dodawanie nowego zadania ---")
        self.taskName = input("Dodaj zadanie: ")
        self.taskList.append(self.taskName)
        print(f"Dodano nowe zadanie: {self.taskName}")

    def addDoneTask(self):
        print("--- Dodawanie zadania do wykonanych zadań ---")
        if not self.taskList:
            print("Lista jest pusta, nie mozna przeniesc zadania do wykonanych!")
        else:
            n = len(self.taskList)
            for i in range(n):                
                print(f"{i+1}.{self.taskList[i]}")

            self.doneChoice = int(input("Które zadanie chcesz odznaczyc jako wykonane? (Podaj numer z listy):"))
            self.doneList.append(self.taskList[self.doneChoice-1])
            self.taskList.pop(self.doneChoice-1)
            m = len(self.doneList)
            for j in range(m):
                print(f"{i+j}.{self.doneList[j]}")

    def seeAllTasks(self):
        print("--- Twoje zadania ---")
        if not self.taskList:
            print("Lista jest pusta")
        else:
            n = len(self.taskList)
            for i in range(n):
                print(f"{i+1}.{self.taskList[i]}")

    def seeDoneTasks(self):
        print("--- Twoje wykonane zadania ---")
        if not self.doneList:
            print("Lista jest pusta")
        else:
            n = len(self.doneList)
            for i in range(n):
                print(f"\033[9m{i+1}.{self.doneList[i]}\033[0m")

    def view(self):
        while True:
            print("--- Moje zadania ---")
            print("1. Dodaj nowe zadanie \n2. Przenies zadanie do wykonanych \n3. Lista zadań \n4. Lista wykonanych zadan \n5. Wyjscie")
            self.choice = int(input("Wybierz opcje (1-5):"))

            try:    
                if self.choice == 1:
                    self.addNewTask()
                elif self.choice == 2:
                    self.addDoneTask()
                elif self.choice == 3:
                    self.seeAllTasks()
                elif self.choice == 4:
                    self.seeDoneTasks()
                elif self.choice == 5:
                    break
            except ValueError: 
                print("Podano zły wybór!")

if __name__ =="__main__":
    program = myTasks()
    program.view()