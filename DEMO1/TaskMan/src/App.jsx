import { useState, useEffect } from 'react'
import Taskform from './Components/TaskForm'
import Tasklist from './Components/TaskList'
import Progresstracker from './Components/Progresstracker'
import './Style.css'

export default function App() {
  const [tasks, setTasks] = useState(() => {
    try {
      const saved = localStorage.getItem('tasks')
      return saved ? JSON.parse(saved) : []
    } catch {
      return []
    }
  })

  useEffect(() => {
    try {
      localStorage.setItem('tasks', JSON.stringify(tasks))
    } catch {
      // ignore storage errors
    }
  }, [tasks])

  const addTask = (task) => {
    setTasks([...tasks, task])
  }

  const updateTask = (updatedTask, index) => {
    const newtasks = [...tasks]
    newtasks[index] = updatedTask
    setTasks(newtasks)
  }

  const deleteTask = (index) => {
    setTasks(tasks.filter((_, i) => i !== index))
  }

  const clearTasks = () => {
    if (tasks.length === 0) return
    setTasks([])
  }

  const completedCount = tasks.filter((t) => t.completed).length
  const pendingCount = tasks.length - completedCount

  return (
    <div className="app-container">
      <header className="app-header">
        <div className="brand-badge">
          <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2.5" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" />
          </svg>
        </div>
        <h1 className="app-title">TaskMan</h1>
        <p className="app-subtitle">Your friendly modern task manager</p>

        {tasks.length > 0 && (
          <div className="stats-summary">
            <span className="stats-chip">
              <span className="stats-dot total"></span>
              Total: <strong>{tasks.length}</strong>
            </span>
            <span className="stats-divider">•</span>
            <span className="stats-chip">
              <span className="stats-dot pending"></span>
              Pending: <strong>{pendingCount}</strong>
            </span>
            <span className="stats-divider">•</span>
            <span className="stats-chip">
              <span className="stats-dot completed"></span>
              Done: <strong>{completedCount}</strong>
            </span>
          </div>
        )}
      </header>

      <Taskform addTask={addTask} />

      <Progresstracker tasks={tasks} />

      <Tasklist
        tasks={tasks}
        updateTask={updateTask}
        deleteTask={deleteTask}
      />

      {tasks.length > 0 && (
        <div className="clear-tasks-container">
          <button className="clear-btn" onClick={clearTasks}>
            <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth="2"
                d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
              />
            </svg>
            Clear All Tasks
          </button>
        </div>
      )}
    </div>
  )
}

