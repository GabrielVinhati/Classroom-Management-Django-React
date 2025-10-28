import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import api from '@/lib/api'
import { logout } from '@/lib/auth'

interface Recurso {
  id: number
  tipo: string
  nome: string
  descricao: string
  video_url?: string
  acesso_previo: boolean
  draft: boolean
}

interface Turma {
  id: number
  treinamento_nome: string
  nome: string
  data_inicio: string
  data_conclusao: string
  link_acesso: string
  recursos: Recurso[]
}

export default function PainelAluno() {
  const navigate = useNavigate()
  const [turmas, setTurmas] = useState<Turma[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadPainel()
  }, [])

  const loadPainel = async () => {
    try {
      const response = await api.get('/painel/')
      setTurmas(response.data.turmas)
    } catch (error) {
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-7xl mx-auto">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold">Painel do Aluno</h1>
          <Button onClick={handleLogout} variant="outline">
            Sair
          </Button>
        </div>

        {loading ? (
          <p>Carregando...</p>
        ) : (
          <div className="space-y-6">
            {turmas.map((turma) => (
              <Card key={turma.id}>
                <CardHeader>
                  <CardTitle>
                    {turma.treinamento_nome} - {turma.nome}
                  </CardTitle>
                  <p className="text-sm text-gray-500">
                    {new Date(turma.data_inicio).toLocaleDateString('pt-BR')} até{' '}
                    {new Date(turma.data_conclusao).toLocaleDateString('pt-BR')}
                  </p>
                </CardHeader>
                <CardContent>
                  {turma.recursos.length === 0 ? (
                    <p className="text-gray-500">Nenhum recurso disponível</p>
                  ) : (
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                      {turma.recursos.map((recurso) => (
                        <Card key={recurso.id} className="bg-white">
                          <CardHeader>
                            <CardTitle className="text-lg">{recurso.nome}</CardTitle>
                          </CardHeader>
                          <CardContent>
                            <p className="text-sm text-gray-600 mb-3">{recurso.descricao}</p>
                            <div className="flex gap-2">
                              <Button
                                size="sm"
                                onClick={() => navigate(`/aluno/recurso/${recurso.id}`)}
                              >
                                Visualizar
                              </Button>
                            </div>
                          </CardContent>
                        </Card>
                      ))}
                    </div>
                  )}
                </CardContent>
              </Card>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

