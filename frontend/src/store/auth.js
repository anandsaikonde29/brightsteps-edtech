import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../services/api'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const token = ref(localStorage.getItem('token') || null)

  const isAuthenticated = computed(() => !!token.value)

  async function login(username, password) {
    try {
      const response = await api.post('/auth/login', { username, password })
      token.value = response.data.access_token
      user.value = response.data.user
      localStorage.setItem('token', token.value)
      localStorage.setItem('user', JSON.stringify(response.data.user))
      api.setAuthToken(token.value)
      return { success: true }
    } catch (error) {
      return { 
        success: false, 
        error: error?.response?.data?.error || error?.message || 'Login failed. Try: teacher1/student1 + password123' 
      }
    }
  }

  async function register(userData) {
    try {
      const response = await api.post('/auth/register', userData)
      token.value = response.data.access_token
      user.value = response.data.user
      localStorage.setItem('token', token.value)
      api.setAuthToken(token.value)
      return { success: true }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.error || 'Registration failed' 
      }
    }
  }

  async function fetchCurrentUser() {
    try {
      const response = await api.get('/auth/me')
      user.value = response.data.user
      return { success: true }
    } catch (error) {
      if (token.value) user.value = JSON.parse(localStorage.getItem('user') || 'null')
      return { success: !!user.value }
    }
  }

  function logout() {
    token.value = null
    user.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    localStorage.removeItem('demo_user')
    api.setAuthToken(null)
  }

  // Initialize token if exists
  if (token.value) {
    api.setAuthToken(token.value)
  }

  return {
    user,
    token,
    isAuthenticated,
    login,
    register,
    fetchCurrentUser,
    logout
  }
})


