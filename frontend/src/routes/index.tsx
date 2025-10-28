import { useEffect } from 'react'
import { Navigate } from 'react-router-dom'
import { isAuthenticated } from '@/lib/auth'

export default function Index() {
  useEffect(() => {
    if (!isAuthenticated()) {
      window.location.href = '/login'
    } else {
      window.location.href = '/aluno/painel'
    }
  }, [])

  return null
}

