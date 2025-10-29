import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import api from '@/lib/api'
import { logout } from '@/lib/auth'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'

interface Turma {
  id: number
  treinamento: number
  treinamento_nome: string
  nome: string
  data_inicio: string
  data_conclusao: string
  link_acesso: string
}

interface Treinamento {
  id: number
  nome: string
}

export default function Turmas() {
  const navigate = useNavigate()
  const [turmas, setTurmas] = useState<Turma[]>([])
  const [treinamentos, setTreinamentos] = useState<Treinamento[]>([])
  const [loading, setLoading] = useState(true)
  const [showModal, setShowModal] = useState(false)
  const [editing, setEditing] = useState<Turma | null>(null)
  const [formData, setFormData] = useState({
    treinamento: '',
    nome: '',
    data_inicio: '',
    data_conclusao: '',
    link_acesso: '',
  })

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const [turmasResponse, treinamentosResponse] = await Promise.all([
        api.get('/turmas/'),
        api.get('/treinamentos/'),
      ])
      setTurmas(turmasResponse.data.results || [])
      setTreinamentos(treinamentosResponse.data.results || [])
    } catch (error) {
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    try {
      const payload = {
        ...formData,
        treinamento: parseInt(formData.treinamento),
      }
      if (editing) {
        await api.put(`/turmas/${editing.id}/`, payload)
      } else {
        await api.post('/turmas/', payload)
      }
      setShowModal(false)
      setEditing(null)
      setFormData({ treinamento: '', nome: '', data_inicio: '', data_conclusao: '', link_acesso: '' })
      loadData()
    } catch (error) {
      console.error(error)
      alert('Erro ao salvar turma')
    }
  }

  const handleEdit = (turma: Turma) => {
    setEditing(turma)
    setFormData({
      treinamento: String(turma.treinamento),
      nome: turma.nome,
      data_inicio: turma.data_inicio,
      data_conclusao: turma.data_conclusao,
      link_acesso: turma.link_acesso || '',
    })
    setShowModal(true)
  }

  const handleDelete = async (id: number) => {
    if (!confirm('Deseja realmente excluir esta turma?')) return
    try {
      await api.delete(`/turmas/${id}/`)
      loadData()
    } catch (error) {
      console.error(error)
      alert('Erro ao excluir turma')
    }
  }

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  if (loading) {
    return <div className="min-h-screen flex items-center justify-center">Carregando...</div>
  }

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-7xl mx-auto">
        <div className="flex justify-between items-center mb-8">
          <div className="flex gap-4 items-center">
            <Button variant="outline" onClick={() => navigate('/admin/dashboard')}>
              Voltar
            </Button>
            <h1 className="text-3xl font-bold">Gerenciar Turmas</h1>
          </div>
          <Button variant="outline" onClick={handleLogout}>
            Sair
          </Button>
        </div>

        <div className="mb-4">
          <Button
            onClick={() => {
              setEditing(null)
              setFormData({ treinamento: '', nome: '', data_inicio: '', data_conclusao: '', link_acesso: '' })
              setShowModal(true)
            }}
          >
            Nova Turma
          </Button>
        </div>

        <Card>
          <CardHeader>
            <CardTitle>Turmas</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b">
                    <th className="text-left p-2">Nome</th>
                    <th className="text-left p-2">Treinamento</th>
                    <th className="text-left p-2">Início</th>
                    <th className="text-left p-2">Conclusão</th>
                    <th className="text-right p-2">Ações</th>
                  </tr>
                </thead>
                <tbody>
                  {turmas.map((t) => (
                    <tr key={t.id} className="border-b">
                      <td className="p-2">{t.nome}</td>
                      <td className="p-2">{t.treinamento_nome}</td>
                      <td className="p-2">{new Date(t.data_inicio).toLocaleDateString('pt-BR')}</td>
                      <td className="p-2">{new Date(t.data_conclusao).toLocaleDateString('pt-BR')}</td>
                      <td className="p-2 text-right">
                        <Button
                          size="sm"
                          variant="outline"
                          onClick={() => handleEdit(t)}
                          className="mr-2"
                        >
                          Editar
                        </Button>
                        <Button size="sm" variant="destructive" onClick={() => handleDelete(t.id)}>
                          Excluir
                        </Button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </CardContent>
        </Card>

        {showModal && (
          <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <Card className="w-full max-w-lg">
              <CardHeader>
                <CardTitle>{editing ? 'Editar' : 'Nova'} Turma</CardTitle>
              </CardHeader>
              <CardContent>
                <form onSubmit={handleSubmit} className="space-y-4">
                  <div>
                    <Label htmlFor="treinamento">Treinamento</Label>
                    <Select
                      value={formData.treinamento}
                      onValueChange={(value) => setFormData({ ...formData, treinamento: value })}
                      required
                    >
                      <SelectTrigger className="w-full">
                        <SelectValue placeholder="Selecione um Treinamento" />
                      </SelectTrigger>
                      <SelectContent>
                        {treinamentos.map((t) => (
                          <SelectItem key={t.id} value={String(t.id)}>
                            {t.nome}
                          </SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                  </div>
                  <div>
                    <Label htmlFor="nome">Nome</Label>
                    <Input
                      id="nome"
                      value={formData.nome}
                      onChange={(e) => setFormData({ ...formData, nome: e.target.value })}
                      required
                    />
                  </div>
                  <div className="flex gap-4">
                    <div className="flex-1">
                      <Label htmlFor="data_inicio">Data Início</Label>
                      <Input
                        id="data_inicio"
                        type="date"
                        value={formData.data_inicio}
                        onChange={(e) => setFormData({ ...formData, data_inicio: e.target.value })}
                        required
                      />
                    </div>
                    <div className="flex-1">
                      <Label htmlFor="data_conclusao">Data Conclusão</Label>
                      <Input
                        id="data_conclusao"
                        type="date"
                        value={formData.data_conclusao}
                        onChange={(e) => setFormData({ ...formData, data_conclusao: e.target.value })}
                        required
                      />
                    </div>
                  </div>
                  <div>
                    <Label htmlFor="link_acesso">Link de Acesso (Opcional)</Label>
                    <Input
                      id="link_acesso"
                      value={formData.link_acesso}
                      onChange={(e) => setFormData({ ...formData, link_acesso: e.target.value })}
                    />
                  </div>
                  <div className="flex gap-2">
                    <Button type="submit" className="flex-1">
                      Salvar
                    </Button>
                    <Button type="button" variant="outline" onClick={() => setShowModal(false)}>
                      Cancelar
                    </Button>
                  </div>
                </form>
              </CardContent>
            </Card>
          </div>
        )}
      </div>
    </div>
  )
}