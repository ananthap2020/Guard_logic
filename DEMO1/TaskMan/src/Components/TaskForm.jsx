import { useState } from 'react'

export default function TaskForm({ addTask }) {
  const [task, setTask] = useState('')
  const [priority, setPriority] = useState('Medium')
  const [category, setCategory] = useState('General')

  const handleSubmit = (e) => {
    e.preventDefault()
    if (!task.trim()) return

    addTask({ text: task.trim(), priority, category, completed: false })
    // Reset State:
    setTask('')
    setPriority('Medium')
    setCategory('General')
  }

  return (
    <form onSubmit={handleSubmit} className="task-form-card">
      <div className="task-input-wrapper">
        <span className="input-icon">
          <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 4v16m8-8H4" />
          </svg>
        </span>
        <input
          type="text"
          className="task-input"
          placeholder="What needs to be done?"
          value={task}
          onChange={(e) => setTask(e.target.value)}
          autoFocus
        />
      </div>

      <div className="form-controls">
        <div className="select-group">
          <div className="custom-select-wrapper">
            <select
              className="custom-select"
              value={priority}
              onChange={(e) => setPriority(e.target.value)}
            >
              <option value="High">🔴 High Priority</option>
              <option value="Medium">🟡 Medium Priority</option>
              <option value="Low">🟢 Low Priority</option>
            </select>
            <span className="select-chevron">
              <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 9l-7 7-7-7" />
              </svg>
            </span>
          </div>

          <div className="custom-select-wrapper">
            <select
              className="custom-select"
              value={category}
              onChange={(e) => setCategory(e.target.value)}
            >
              <option value="General">📁 General</option>
              <option value="Work">💼 Work</option>
              <option value="Personal">👤 Personal</option>
            </select>
            <span className="select-chevron">
              <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 9l-7 7-7-7" />
              </svg>
            </span>
          </div>
        </div>

        <button type="submit" className="btn-add-task">
          <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2.5" d="M12 4v16m8-8H4" />
          </svg>
          Add Task
        </button>
      </div>
    </form>
  )
}

