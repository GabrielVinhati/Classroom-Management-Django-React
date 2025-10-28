import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import api from '@/lib/api'
import { logout } from '@/lib/auth'

export default function RecursoArquivo() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [recurso, setRecurso] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadRecurso()
  }, [id])

  const loadRecurso = async () => {
    try {
      const response = await api.get(`/recursos/${id}/`)
      setRecurso(response.data)
    } catch (error) {
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const handleDownload = async () => {
    try {
      const response = await api.get(`/downloads/recurso/${id}/`)
      window.open(response.request.responseURL, '_blank')
    } catch (error) {
      console.error(error)
    }
  }

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  if (loading) return <p>Carregando...</p>

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-4xl mx-auto">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold">Recurso</h1>
          <div className="flex gap-2">
            <Button onClick={() => navigate('/aluno/painel')} variant="outline">
              Voltar
            </Button>
            <Button onClick={handleLogout} variant="outline">
              Sair
            </Button>
          </div>
        </div>

        <Card>
          <CardHeader>
            <CardTitle>{recurso?.nome}</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <p className="text-gray-600">{recurso?.descricao}</p>
            <Button onClick={handleDownload}>Baixar</Button>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}

