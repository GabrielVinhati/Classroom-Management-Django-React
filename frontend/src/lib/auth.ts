import api from './api'

export interface LoginCredentials {
  username: string
  password: string
}

export interface AuthResponse {
  access: string
  refresh: string
}

export interface User {
  id: number
  email: string
  is_staff: boolean
  nome: string
}

export const login = async (credentials: LoginCredentials): Promise<AuthResponse> => {
  const response = await api.post('/auth/login/', credentials)
  const { access, refresh } = response.data
  localStorage.setItem('access', access)
  localStorage.setItem('refresh', refresh)
  return response.data
}

export const getMe = async (): Promise<User | null> => {
  try {
    const response = await api.get('/auth/me/')
    return response.data
  } catch {
    return null
  }
}

export const logout = () => {
  localStorage.removeItem('access')
  localStorage.removeItem('refresh')
}

export const isAuthenticated = (): boolean => {
  return !!localStorage.getItem('access')
}

export const getAccessToken = (): string | null => {
  return localStorage.getItem('access')
}

