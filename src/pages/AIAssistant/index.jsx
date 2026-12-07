import {useState} from 'react'
import {Link} from 'react-router-dom'
import api from '../../services/api'
import './index.css'

const AIAssistant = () => {
  const [task, setTask] = useState('')
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [priorityResult, setPriorityResult] = useState(null)
  const [priorityLoading, setPriorityLoading] = useState(false)
  const [priorityError, setPriorityError] = useState('')

  const analyzeTask = async event => {
    event.preventDefault()
    if (!task.trim()) {
      setError('Please describe your task first.')
      return
    }

    setLoading(true)
    setError('')
    setAnalysis(null)

    try {
      const response = await api.post('/ai/analyze', {task: task.trim()})
      setAnalysis(response.data)
    } catch (requestError) {
      console.error('AI Analysis Error:', requestError)
      setError('Unable to analyze the task. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const prioritizePendingTasks = async () => {
    setPriorityLoading(true)
    setPriorityError('')
    setPriorityResult(null)

    try {
      const taskResponse = await api.get('/tasks/')
      const pendingTasks = taskResponse.data.filter(
        item => !['completed', 'done'].includes((item.status || '').toLowerCase()),
      )

      if (!pendingTasks.length) {
        setPriorityError('You have no pending tasks to prioritize. Add tasks first.')
        return
      }

      const response = await api.post('/ai/prioritize', {tasks: pendingTasks})
      setPriorityResult(response.data)
    } catch (requestError) {
      console.error('AI Prioritization Error:', requestError)
      setPriorityError(
        requestError.response?.data?.detail ||
        'Unable to prioritize your tasks. Check the API connection and try again.',
      )
    } finally {
      setPriorityLoading(false)
    }
  }

  return (
    <div className="ai-page">
      <aside className="ai-sidebar">
        <div className="ai-logo">IntelliDesk <span>AI</span></div>
        <nav>
          <Link to="/dashboard">▦ Dashboard</Link>
          <Link to="/tasks">✓ My Tasks</Link>
          <Link to="/ai-assistant" className="active">✦ AI Assistant</Link>
          <Link to="/analytics">↗ Analytics</Link>
          <Link to="/notifications">● Notifications</Link>
          <Link to="/settings">⚙ Settings</Link>
        </nav>
        <div className="ai-user">
          <div className="ai-avatar">R</div>
          <div><strong>Ramesh</strong><p>Employee</p></div>
        </div>
      </aside>

      <main className="ai-main">
        <header className="ai-header">
          <p className="page-label">INTELLIGENT WORKSPACE</p>
          <h1>AI Assistant</h1>
          <p>Understand individual tasks and decide what deserves your attention first.</p>
        </header>

        <section className="ai-input-card">
          <div className="ai-card-title">
            <div className="ai-icon">✦</div>
            <div>
              <h2>Smart Task Prioritization</h2>
              <p>AI reviews your saved pending tasks, compares deadlines and impact, and explains its recommendations.</p>
            </div>
          </div>
          <button
            type="button"
            onClick={prioritizePendingTasks}
            disabled={priorityLoading}
          >
            {priorityLoading ? '✦ Reviewing your tasks...' : '✦ Prioritize My Pending Tasks'}
          </button>
          <p className="ai-helper-text">Completed tasks are excluded. Recommendations do not change your saved task priorities or statuses.</p>
          {priorityError && <p className="ai-error" role="alert">{priorityError}</p>}
        </section>

        {priorityResult && (
          <section className="analysis-section">
            <div className="analysis-header">
              <p className="page-label">YOUR WORK PLAN</p>
              <h2>Recommended task order</h2>
              <p className="ai-result-summary">{priorityResult.summary}</p>
            </div>
            <div className="priority-list">
              {priorityResult.ranked_tasks?.map(item => (
                <article className="priority-task-card" key={item.task_id}>
                  <div className="priority-task-heading">
                    <span className="priority-rank">#{item.rank}</span>
                    <div>
                      <h3>{item.title || `Task #${item.task_id}`}</h3>
                      <span className={`priority-pill ${(item.priority || 'medium').toLowerCase()}`}>{item.priority}</span>
                    </div>
                  </div>
                  <p><strong>Why this order:</strong> {item.reason}</p>
                  <p><strong>Next action:</strong> {item.recommended_action}</p>
                  <div className="priority-task-meta">
                    <span>Estimated: {item.estimated_time}</span>
                    <span>{item.schedule_note}</span>
                  </div>
                </article>
              ))}
            </div>
            <div className="analysis-details">
              <div className="steps-card">
                <h3>Deadline conflicts</h3>
                {priorityResult.deadline_conflicts?.length
                  ? <ul>{priorityResult.deadline_conflicts.map((conflict, index) => <li key={index}>{conflict}</li>)}</ul>
                  : <p>No deadline conflicts were identified from the supplied task details.</p>}
              </div>
              <div className="advice-card">
                <h3>Assumptions and missing details</h3>
                {priorityResult.assumptions?.length
                  ? <ul>{priorityResult.assumptions.map((item, index) => <li key={index}>{item}</li>)}</ul>
                  : <p>No additional assumptions reported.</p>}
              </div>
            </div>
          </section>
        )}

        <section className="ai-input-card ai-single-task-card">
          <div className="ai-card-title">
            <div className="ai-icon">✧</div>
            <div>
              <h2>Analyze a Single Task</h2>
              <p>Get a priority suggestion, estimated time, complexity and practical steps.</p>
            </div>
          </div>
          <form onSubmit={analyzeTask}>
            <textarea
              value={task}
              onChange={event => setTask(event.target.value)}
              placeholder="Example: Fix the production login issue before tomorrow's client demo."
            />
            {error && <p className="ai-error" role="alert">{error}</p>}
            <button type="submit" disabled={loading}>
              {loading ? '✦ Analyzing...' : '✦ Analyze Task'}
            </button>
          </form>
        </section>

        {analysis && (
          <section className="analysis-section">
            <div className="analysis-header">
              <p className="page-label">AI RESULT</p>
              <h2>Task Analysis</h2>
            </div>
            <div className="analysis-stats">
              <div className="analysis-card"><span>Priority</span><strong>{analysis.priority}</strong></div>
              <div className="analysis-card"><span>Estimated Time</span><strong>{analysis.estimatedTime}</strong></div>
              <div className="analysis-card"><span>Complexity</span><strong>{analysis.complexity}</strong></div>
            </div>
            <div className="analysis-details">
              <div className="steps-card">
                <h3>Recommended Steps</h3>
                <ol>{analysis.steps?.map((step, index) => <li key={index}>{step}</li>)}</ol>
              </div>
              <div className="advice-card"><h3>AI Advice</h3><p>{analysis.advice}</p></div>
            </div>
          </section>
        )}
      </main>
    </div>
  )
}

export default AIAssistant