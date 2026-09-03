export default function TaskList({ tasks, updateTask, deleteTask }) {
  const toggleComplete = (index) => {
    const updatedTask = { ...tasks[index], completed: !tasks[index].completed }
    updateTask(updatedTask, index)
  }

  if (tasks.length === 0) {
    return (
      <div className="empty-state">
        <div className="empty-icon-wrapper">
          <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.8" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
        </div>
        <h3 className="empty-title">All caught up!</h3>
        <p className="empty-desc">
          No tasks on your radar right now. Add a task above to stay organized and boost your productivity.
        </p>
      </div>
    )
  }

  return (
    <div className="task-list-section">
      <ul className="task-list">
        {tasks.map((task, index) => {
          const priorityLower = (task.priority || 'medium').toLowerCase()
          const categoryLower = (task.category || 'general').toLowerCase()

          return (
            <li
              key={index}
              className={`task-item ${task.completed ? 'completed' : ''}`}
            >
              <div className="task-main">
                <button
                  type="button"
                  className={`custom-checkbox ${task.completed ? 'checked' : ''}`}
                  onClick={() => toggleComplete(index)}
                  aria-label={task.completed ? 'Mark task incomplete' : 'Mark task complete'}
                >
                  {task.completed && (
                    <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" d="M5 13l4 4L19 7" />
                    </svg>
                  )}
                </button>

                <div className="task-content">
                  <span className="task-text">{task.text}</span>
                  <div className="task-badges">
                    <span className={`badge badge-priority-${priorityLower}`}>
                      ● {task.priority || 'Medium'}
                    </span>
                    <span className={`badge badge-category-${categoryLower}`}>
                      {task.category || 'General'}
                    </span>
                  </div>
                </div>
              </div>

              <div className="task-actions">
                <button
                  type="button"
                  className={`btn-action toggle ${task.completed ? 'undo' : ''}`}
                  onClick={() => toggleComplete(index)}
                >
                  {task.completed ? (
                    <>
                      <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M3 10h10a8 8 0 018 8v2M3 10l6 6m-6-6l6-6" />
                      </svg>
                      Undo
                    </>
                  ) : (
                    <>
                      <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 13l4 4L19 7" />
                      </svg>
                      Complete
                    </>
                  )}
                </button>

                <button
                  type="button"
                  className="btn-action delete"
                  onClick={() => deleteTask(index)}
                  aria-label="Delete task"
                >
                  <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                  </svg>
                  Delete
                </button>
              </div>
            </li>
          )
        })}
      </ul>
    </div>
  )
}