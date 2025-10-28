import { Navigate } from 'react-router-dom'
import { isAuthenticated, getMe } from './auth'
import { useEffect, useState } from 'react'

export const ProtectedRoute = ({ children }: { children: JSX.Element }) => {
  if (!isAuthenticated()) {
    return <Navigate to="/login" replace />
  }
  return children
}

export const AdminRoute = ({ children }: { children: JSX.Element }) => {
  const [isAdmin, setIsAdmin] = useState<boolean | null>(null)

  useEffect(() => {
    const checkAdmin = async () => {
      if (!isAuthenticated()) {
        setIsAdmin(false)
        return
      }
      const user = await getMe()
      setIsAdmin(user?.is_staff || false)
    }
    checkAdmin()
  }, [])

  if (isAdmin === null) {
    return <div className="min-h-screen flex items-center justify-center">Carregando...</div>
  }

  if (!isAdmin) {
    return <Navigate to="/aluno/painel" replace />
  }

  return children
}

