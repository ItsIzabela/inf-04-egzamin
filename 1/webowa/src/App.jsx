import './App.css';
import { useState } from 'react';

export default function MyTasks() {
  const [task, setTask] = useState('');
  const [tasks, setTasks] = useState([]);

  function addTask(event) {
    event.preventDefault();

    if (task.trim() === '') {
      return;
    }

    const newTask = {
      id: Date.now(),
      text: task,
      completed: false,
    };

    setTasks((previousTasks) => [...previousTasks, newTask]);
    setTask('');
  }

  function checkAsDone(id) {
    setTasks((previousTasks) =>
      previousTasks.map((task) =>
        task.id === id
          ? { ...task, completed: !task.completed }
          : task
      )
    );
  }

  return (
    <>
      <section id="header">
        <h1>Moje Zadania</h1>

        <form onSubmit={addTask}>
          <input
            type="text"
            id="task"
            placeholder="Dodaj zadanie..."
            value={task}
            onChange={(event) => setTask(event.target.value)}
          />

          <button type="submit">Dodaj</button>
        </form>
      </section>

      <section id="main">
        <ul>
          {tasks.map((task) => (
            <li
              key={task.id}
              className={task.completed ? 'completed' : ''}
            >
              <span>{task.text}</span>

              <button
                type="button"
                onClick={() => checkAsDone(task.id)}
              >
                {task.completed ? 'Cofnij' : 'Wykonane'}
              </button>
            </li>
          ))}
        </ul>
      </section>

      <section id="footer">
        <p>Notatki: XYZ</p>
      </section>
    </>
  );
}
