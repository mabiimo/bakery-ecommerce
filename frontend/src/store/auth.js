import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/api'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(JSON.parse(localStorage.getItem('user') || 'null'))
  const token = ref(localStorage.getItem('token') || null)

  const isLoggedIn = computed(() => !!token.value)
  const isAdmin = computed(() => user.value?.is_admin === true)

  async function login(email, password) {
    const res = await api.post('/auth/login', { email, password })
    setAuth(res.data)
    return res.data
  }

  async function register(email, full_name, password) {
    const res = await api.post('/auth/register', { email, full_name, password })
    setAuth(res.data)
    return res.data
  }

  async function fetchMe() {
    try {
      const res = await api.get('/auth/me')
      user.value = res.data
      localStorage.setItem('user', JSON.stringify(res.data))
    } catch {
      logout()
    }
  }

  function setAuth(data) {
    token.value = data.access_token
    user.value = data.user
    localStorage.setItem('token', data.access_token)
    localStorage.setItem('user', JSON.stringify(data.user))
  }

  function setToken(t) {
    token.value = t
    localStorage.setItem('token', t)
  }

  function logout() {
    token.value = null
    user.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('user')
  }

  async function getGoogleLoginUrl() {
    const res = await api.get('/auth/google')
    return res.data.url
  }

  return { user, token, isLoggedIn, isAdmin, login, register, fetchMe, setAuth, setToken, logout, getGoogleLoginUrl }
})
