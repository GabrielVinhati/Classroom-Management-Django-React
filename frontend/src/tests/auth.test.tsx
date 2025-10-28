import { describe, it, expect, beforeEach } from 'vitest'
import { isAuthenticated, login, logout } from '@/lib/auth'

describe('Auth', () => {
  beforeEach(() => {
    localStorage.clear()
  })

  it('should return false when not authenticated', () => {
    expect(isAuthenticated()).toBe(false)
  })

  it('should return true when authenticated', () => {
    localStorage.setItem('access', 'test-token')
    expect(isAuthenticated()).toBe(true)
  })

  it('should clear tokens on logout', () => {
    localStorage.setItem('access', 'test-token')
    localStorage.setItem('refresh', 'test-refresh')
    logout()
    expect(localStorage.getItem('access')).toBeNull()
    expect(localStorage.getItem('refresh')).toBeNull()
  })
})

