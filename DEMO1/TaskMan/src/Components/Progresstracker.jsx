export default function Progresstracker({ tasks }) {
  const completedTasks = tasks.filter((task) => task.completed).length
  const totalTasks = tasks.length
  const progress = totalTasks === 0 ? 0 : (completedTasks / totalTasks) * 100
  const isAllCompleted = totalTasks > 0 && completedTasks === totalTasks

  return (
    <div className="progress-card">
      <div className="progress-header">
        <span className="progress-label">
          <svg fill="none" viewBox="0 0 24 24" stroke="currentColor" width="16" height="16">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
          </svg>
          Task Progress
        </span>
        <span className={`progress-percentage-pill ${isAllCompleted ? 'completed' : ''}`}>
          {Math.round(progress)}%
        </span>
      </div>

      <div className="progress-bar">
        <div
          className={`progress-fill ${isAllCompleted ? 'completed' : ''}`}
          style={{ width: `${progress}%` }}
        ></div>
      </div>

      <div className="progress-footer">
        <span>
          {totalTasks === 0
            ? 'No tasks created yet'
            : isAllCompleted
            ? '🎉 Outstanding! All tasks completed!'
            : `${completedTasks} of ${totalTasks} tasks completed`}
        </span>
        {totalTasks > 0 && (
          <span className="progress-counter">
            <strong>{totalTasks - completedTasks}</strong> remaining
          </span>
        )}
      </div>
    </div>
  )
}