import axios from 'axios'

// The public static demo stores fictional surveys in this browser session.
// Local and server deployments continue to use the FastAPI endpoints.
const key = 'gmu-campus-survey-demo-v1'
function records() {
  return JSON.parse(sessionStorage.getItem(key) || '[]')
}

const demoClient = {
  async get() {
    return { data: records() }
  },
  async post(url, survey) {
    const data = records()
    const surveyId = Math.max(0, ...data.map(row => row.surveyId)) + 1
    data.push({ ...survey, surveyId })
    sessionStorage.setItem(key, JSON.stringify(data))
  },
  async put(url, survey) {
    const id = Number(url.split('/').pop())
    const data = records().map(row => row.surveyId === id ? { ...survey, surveyId: id } : row)
    sessionStorage.setItem(key, JSON.stringify(data))
  },
  async delete(url) {
    const id = Number(url.split('/').pop())
    sessionStorage.setItem(key, JSON.stringify(records().filter(row => row.surveyId !== id)))
  }
}

export default import.meta.env.MODE === 'portfolio' ? demoClient : axios
