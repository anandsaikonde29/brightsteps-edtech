// API service - uses demo mode when no backend (works on Amplify)

import axios from 'axios'
import { DEMO_USERS, DEMO_QUIZZES, DEMO_STUDENT_DASHBOARD, DEMO_TEACHER_DASHBOARD } from './mockData'

const DEMO_MODE = !import.meta.env.VITE_API_URL || import.meta.env.VITE_DEMO_MODE === 'true'

const axiosInstance = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '/api',
  headers: { 'Content-Type': 'application/json' },
  timeout: 8000
})

axiosInstance.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) config.headers.Authorization = `Bearer ${token}`
    return config
  },
  (error) => Promise.reject(error)
)

// Demo API responses
async function getDemoResponse(url) {
  await new Promise(r => setTimeout(r, 200))
  if (url === '/auth/me') {
    const username = localStorage.getItem('demo_user')
    if (username && DEMO_USERS[username]) {
      const { password, ...user } = DEMO_USERS[username]
      return { data: { user } }
    }
    throw { response: { status: 401 } }
  }
  if (url === '/dashboard/student') return { data: DEMO_STUDENT_DASHBOARD }
  if (url === '/dashboard/teacher') return { data: DEMO_TEACHER_DASHBOARD }
  if (url === '/quiz/list') return { data: { quizzes: DEMO_QUIZZES } }
  const quizMatch = url?.match(/^\/quiz\/(\d+)$/)
  if (quizMatch) {
    const quiz = DEMO_QUIZZES.find(q => q.id === parseInt(quizMatch[1]))
    if (quiz) return { data: { quiz: JSON.parse(JSON.stringify(quiz)) } }
  }
  throw new Error('Not found')
}

async function postDemoResponse(url, data) {
  await new Promise(r => setTimeout(r, 200))
  if (url === '/auth/login') {
    const u = Object.values(DEMO_USERS).find(x => x.username === data?.username && x.password === data?.password)
    if (u) {
      const { password, ...user } = u
      localStorage.setItem('demo_user', user.username)
      return { data: { access_token: 'demo-token', user } }
    }
    throw { response: { data: { error: 'Invalid credentials. Use: teacher1/student1/parent1 with password123' } } }
  }
  if (url?.match(/\/quiz\/\d+\/attempt$/)) {
    return { data: { attempt: { percentage: 85, score: 85, total_points: 100 } } }
  }
  if (url === '/ml/generate-learning-path') {
    return { data: { learning_path: DEMO_STUDENT_DASHBOARD.learning_paths[0] } }
  }
  if (url === '/openai/explain-question') {
    return { data: { explanation: 'This is the correct answer based on the concepts covered in the lesson. Review the material to understand why.' } }
  }
  throw new Error('Not found')
}

// API wrapper - tries real API, falls back to demo
const api = {
  async get(url) {
    if (DEMO_MODE) return getDemoResponse(url)
    try {
      return await axiosInstance.get(url)
    } catch (e) {
      if (!e.response) return getDemoResponse(url)
      throw e
    }
  },
  async post(url, data) {
    if (DEMO_MODE) return postDemoResponse(url, data)
    try {
      return await axiosInstance.post(url, data)
    } catch (e) {
      if (!e.response) return postDemoResponse(url, data)
      throw e
    }
  }
}

api.setAuthToken = (token) => {
  if (token) axiosInstance.defaults.headers.common['Authorization'] = `Bearer ${token}`
  else delete axiosInstance.defaults.headers.common['Authorization']
}

export default api
