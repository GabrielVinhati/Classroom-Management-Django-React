import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import api from '@/lib/api'
import { logout } from '@/lib/auth'

export default function AdminDashboard() {
  const navigate = useNavigate()
  const [stats, setStats] = useState({ treinamentos: 0, turmas: 0, alunos: 0, recursos: 0 })

  useEffect(() => {
    loadStats()
  }, [])

  const loadStats = async () => {
    try {
      // Faz chamadas concorrentes para buscar as contagens de cada entidade
      const [treinamentos, turmas, alunos, recursos] = await Promise.all([
        api.get('/treinamentos/'),
        api.get('/turmas/'),
        api.get('/alunos/'),
        api.get('/recursos/')
      ])
      // Atualiza o estado com as contagens obtidas (usando 'count' da paginação DRF)
      setStats({
        treinamentos: treinamentos.data.count || 0,
        turmas: turmas.data.count || 0,
        alunos: alunos.data.count || 0,
        recursos: recursos.data.count || 0
      })
    } catch (error) {
      console.error("Erro ao carregar estatísticas:", error)
      // Poderia adicionar um estado de erro para exibir na UI
    }
  }

  // Função para deslogar o usuário e redirecionar para a página de login
  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-7xl mx-auto">
        {/* Cabeçalho com Título e Botão Sair */}
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold">Painel Administrativo</h1>
          <Button onClick={handleLogout} variant="outline">
            Sair
          </Button>
        </div>

        {/* Grid com Cards de Estatísticas */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <Card>
            <CardHeader>
              <CardTitle className="text-lg">Treinamentos</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-3xl font-bold">{stats.treinamentos}</p>
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <CardTitle className="text-lg">Turmas</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-3xl font-bold">{stats.turmas}</p>
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <CardTitle className="text-lg">Alunos</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-3xl font-bold">{stats.alunos}</p>
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <CardTitle className="text-lg">Recursos</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-3xl font-bold">{stats.recursos}</p>
            </CardContent>
          </Card>
        </div>

        {/* Grid com Botões de Gerenciamento - ATUALIZADO */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          <Button onClick={() => navigate('/admin/treinamentos')} className="h-24" variant="outline">
            Gerenciar Treinamentos
          </Button>
          <Button onClick={() => navigate('/admin/turmas')} className="h-24" variant="outline">
            Gerenciar Turmas
          </Button>
          <Button onClick={() => navigate('/admin/alunos')} className="h-24" variant="outline">
            Gerenciar Alunos
          </Button>
          {/* Botões de Recursos e Matrículas removidos */}
        </div>
      </div>
    </div>
  )
}
