import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import api from '@/lib/api'
import { logout } from '@/lib/auth'

interface Treinamento {
  id: number
  nome: string
  descricao: string
  turmas_count: number
}

export default function Treinamentos() {
  const navigate = useNavigate()
  const [treinamentos, setTreinamentos] = useState<Treinamento[]>([])
  const [loading, setLoading] = useState(true)
  const [showModal, setShowModal] = useState(false)
  const [editing, setEditing] = useState<Treinamento | null>(null)
  const [formData, setFormData] = useState({ nome: '', descricao: '' })

  useEffect(() => {
    loadTreinamentos()
  }, [])

  const loadTreinamentos = async () => {
    try {
      const response = await api.get('/treinamentos/')
      setTreinamentos(response.data.results || [])
    } catch (error) {
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    try {
      if (editing) {
        await api.put(`/treinamentos/${editing.id}/`, formData)
      } else {
        await api.post('/treinamentos/', formData)
      }
      setShowModal(false)
      setEditing(null)
      setFormData({ nome: '', descricao: '' })
      loadTreinamentos()
    } catch (error) {
      console.error(error)
      alert('Erro ao salvar treinamento')
    }
  }

  const handleEdit = (treinamento: Treinamento) => {
    setEditing(treinamento)
    setFormData({ nome: treinamento.nome, descricao: treinamento.descricao })
    setShowModal(true)
  }

  const handleDelete = async (id: number) => {
    if (!confirm('Deseja realmente excluir este treinamento?')) return
    try {
      await api.delete(`/treinamentos/${id}/`)
      loadTreinamentos()
    } catch (error) {
      console.error(error)
      alert('Erro ao excluir treinamento')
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
            <h1 className="text-3xl font-bold">Gerenciar Treinamentos</h1>
          </div>
          <Button variant="outline" onClick={handleLogout}>
            Sair
          </Button>
        </div>

        <div className="mb-4">
          <Button onClick={() => {
            setEditing(null)
            setFormData({ nome: '', descricao: '' })
            setShowModal(true)
          }}>
            Novo Treinamento
          </Button>
        </div>

        <Card>
          <CardHeader>
            <CardTitle>Treinamentos</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b">
                    <th className="text-left p-2">Nome</th>
                    <th className="text-left p-2">Descrição</th>
                    <th className="text-left p-2">Turmas</th>
                    <th className="text-right p-2">Ações</th>
                  </tr>
                </thead>
                <tbody>
                  {treinamentos.map((t) => (
                    <tr key={t.id} className="border-b">
                      <td className="p-2">{t.nome}</td>
                      <td className="p-2">{t.descricao}</td>
                      <td className="p-2">{t.turmas_count}</td>
                      <td className="p-2 text-right">
                        <Button size="sm" variant="outline" onClick={() => handleEdit(t)} className="mr-2">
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
            <Card className="w-full max-w-md">
              <CardHeader>
                <CardTitle>{editing ? 'Editar' : 'Novo'} Treinamento</CardTitle>
              </CardHeader>
              <CardContent>
                <form onSubmit={handleSubmit} className="space-y-4">
                  <div>
                    <Label htmlFor="nome">Nome</Label>
                    <Input
                      id="nome"
                      value={formData.nome}
                      onChange={(e) => setFormData({ ...formData, nome: e.target.value })}
                      required
                    />
                  </div>
                  <div>
                    <Label htmlFor="descricao">Descrição</Label>
                    <textarea
                      id="descricao"
                      className="w-full border rounded p-2"
                      value={formData.descricao}
                      onChange={(e) => setFormData({ ...formData, descricao: e.target.value })}
                      rows={4}
                    />
                  </div>
                  <div className="flex gap-2">
                    <Button type="submit" className="flex-1">Salvar</Button>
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

