import tkinter as tk


class myTasks:
    def __init__(self):
        tk.Label(root, text="Moje Zadania").pack()

        self.task = tk.Entry(root)
        self.task.pack()

        self.addButton = tk.Button(root,text="Dodaj",command=self.addNewTask)
        self.addButton.pack()

        self.taskList = []
        self.taskDoneList = []

        self.taskListView = tk.Label(root, text="Twoje zadania: \n")
        self.taskListView.pack()

        tk.Label(root, text="Twoje wykonane zadania:").pack()

        self.taskDoneView = tk.Label(root, text="")
        self.taskDoneView.pack()

        tk.Label(root,text="Które zadanie chcesz oznaczyc jako wykonane? (wpisz numer elementu z listy)").pack()

        self.delete = tk.Entry(root)
        self.delete.pack()

        self.deleteTaskButton = tk.Button(root,text="Usuń",command=self.deleteTask)
        self.deleteTaskButton.pack()

    def addNewTask(self):
        self.taskValue = self.task.get()

        if self.taskValue == "":
            return

        self.taskList.append(self.taskValue)

        n = len(self.taskList)
        self.allTasks = "Twoje zadania: \n"

        for i in range(n):
            self.allTasks += f"{i + 1}. {self.taskList[i]}\n"

        self.taskListView.configure(text=self.allTasks)
        self.task.delete(0, "end")

    def deleteTask(self):
        try:
            self.deleteValue = int(self.delete.get())
        except ValueError:
            self.delete.delete(0, "end")
            return

        self.done = self.deleteValue - 1

        if self.done < 0 or self.done >= len(self.taskList):
            self.delete.delete(0, "end")
            return

        self.taskDoneList.append(self.taskList[self.done])
        self.taskList.pop(self.done)

        n = len(self.taskList)
        self.allTasks = "Twoje zadania: \n"

        for i in range(n):
            self.allTasks += f"{i + 1}. {self.taskList[i]}\n"

        self.taskListView.configure(text=self.allTasks)

        m = len(self.taskDoneList)
        self.doneTasks = ""

        for j in range(m):
            self.doneTasks += f"{self.taskDoneList[j]}\n"

        self.taskDoneView.configure(text=self.doneTasks,font=("Arial", 8, "overstrike"))

        self.delete.delete(0, "end")

    def run(self):
        root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("500x500")
    root.title("Moje Zadania")

    program = myTasks()
    program.run()
