import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import api from '@/lib/api'
import { logout } from '@/lib/auth'

interface Aluno {
  id: number
  nome: string
  email: string
  telefone: string
}

export default function Alunos() {
  const navigate = useNavigate()
  const [alunos, setAlunos] = useState<Aluno[]>([])
  const [loading, setLoading] = useState(true)
  const [showModal, setShowModal] = useState(false)
  const [editing, setEditing] = useState<Aluno | null>(null)
  const [formData, setFormData] = useState({ nome: '', email: '', telefone: '', password: '' })
  const [error, setError] = useState('')

  useEffect(() => {
    loadAlunos()
  }, [])

  const loadAlunos = async () => {
    setLoading(true)
    setError('')
    try {
      const response = await api.get('/alunos/')
      setAlunos(response.data.results || [])
    } catch (err) {
      console.error(err)
      setError('Falha ao carregar alunos.')
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError('')
    try {
      const payload: any = {
        nome: formData.nome,
        email: formData.email,
        telefone: formData.telefone || '',
      }
      if (editing) {
        // Para edição, não enviamos a senha e usamos PUT no ID específico
        await api.put(`/alunos/${editing.id}/`, payload)
      } else {
        // Para criação, incluímos a senha (se fornecida) e usamos POST
        if (formData.password) {
          payload.password = formData.password // O backend espera a senha no corpo da requisição POST
        }
        await api.post('/alunos/', payload)
      }
      setShowModal(false)
      setEditing(null)
      setFormData({ nome: '', email: '', telefone: '', password: '' })
      loadAlunos() // Recarrega a lista
    } catch (err: any) {
      console.error(err)
      if (err.response && err.response.data) {
         // Tenta pegar erro específico do backend (ex: email duplicado)
         const backendError = err.response.data.error || err.response.data.email?.[0] || 'Erro desconhecido.';
         setError(`Erro ao salvar aluno: ${backendError}`)
      } else {
        setError('Erro ao salvar aluno.')
      }
    }
  }

  const handleEdit = (aluno: Aluno) => {
    setEditing(aluno)
    // Preenche o form, mas limpa a senha (não editamos senha aqui)
    setFormData({ nome: aluno.nome, email: aluno.email, telefone: aluno.telefone || '', password: '' })
    setError('')
    setShowModal(true)
  }

  const handleDelete = async (id: number) => {
    if (!confirm('Deseja realmente excluir este aluno? Isso também removerá o usuário associado.')) return
    setError('')
    try {
      await api.delete(`/alunos/${id}/`)
      loadAlunos() // Recarrega a lista
    } catch (error) {
      console.error(error)
      setError('Erro ao excluir aluno.')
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
          <div className="flex gap-4 items-center">
            <Button variant="outline" onClick={() => navigate('/admin/dashboard')}>
              Voltar
            </Button>
            <h1 className="text-3xl font-bold">Gerenciar Alunos</h1>
          </div>
          <Button variant="outline" onClick={handleLogout}>
            Sair
          </Button>
        </div>

        <div className="mb-4">
          <Button
            onClick={() => {
              setEditing(null)
              setFormData({ nome: '', email: '', telefone: '', password: '' })
              setError('')
              setShowModal(true)
            }}
          >
            Novo Aluno
          </Button>
        </div>

        {error && <p className="mb-4 text-sm text-red-600 bg-red-100 p-2 rounded">{error}</p>}

        <Card>
          <CardHeader>
            <CardTitle>Alunos Cadastrados</CardTitle>
          </CardHeader>
          <CardContent>
            {loading ? (
              <p>Carregando...</p>
            ) : (
              <div className="overflow-x-auto">
                <table className="w-full">
                  <thead>
                    <tr className="border-b">
                      <th className="text-left p-2">Nome</th>
                      <th className="text-left p-2">Email</th>
                      <th className="text-left p-2">Telefone</th>
                      <th className="text-right p-2">Ações</th>
                    </tr>
                  </thead>
                  <tbody>
                    {alunos.map((a) => (
                      <tr key={a.id} className="border-b">
                        <td className="p-2">{a.nome}</td>
                        <td className="p-2">{a.email}</td>
                        <td className="p-2">{a.telefone || '-'}</td>
                        <td className="p-2 text-right">
                          <Button
                            size="sm"
                            variant="outline"
                            onClick={() => handleEdit(a)}
                            className="mr-2"
                          >
                            Editar
                          </Button>
                          <Button size="sm" variant="destructive" onClick={() => handleDelete(a.id)}>
                            Excluir
                          </Button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
                 {alunos.length === 0 && !loading && <p className="text-center text-gray-500 py-4">Nenhum aluno encontrado.</p>}
              </div>
            )}
          </CardContent>
        </Card>

        {/* Modal de Criação/Edição */}
        {showModal && (
          <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <Card className="w-full max-w-lg">
              <CardHeader>
                <CardTitle>{editing ? 'Editar' : 'Novo'} Aluno</CardTitle>
              </CardHeader>
              <CardContent>
                <form onSubmit={handleSubmit} className="space-y-4">
                  {error && <p className="text-sm text-red-500">{error}</p>}
                  <div>
                    <Label htmlFor="nome">Nome Completo</Label>
                    <Input
                      id="nome"
                      value={formData.nome}
                      onChange={(e) => setFormData({ ...formData, nome: e.target.value })}
                      required
                    />
                  </div>
                  <div>
                    <Label htmlFor="email">Email</Label>
                    <Input
                      id="email"
                      type="email"
                      value={formData.email}
                      onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                      required
                      disabled={!!editing} // Não permite editar email
                    />
                     {editing && <p className="text-xs text-gray-500 mt-1">O email não pode ser alterado após a criação.</p>}
                  </div>
                  {!editing && ( // Campo de senha apenas na criação
                    <div>
                      <Label htmlFor="password">Senha (Padrão: Aluno123!)</Label>
                      <Input
                        id="password"
                        type="password"
                        placeholder="Deixe em branco para usar a senha padrão"
                        value={formData.password}
                        onChange={(e) => setFormData({ ...formData, password: e.target.value })}
                      />
                    </div>
                  )}
                  <div>
                    <Label htmlFor="telefone">Telefone (Opcional)</Label>
                    <Input
                      id="telefone"
                      value={formData.telefone}
                      onChange={(e) => setFormData({ ...formData, telefone: e.target.value })}
                    />
                  </div>
                  <div className="flex gap-2">
                    <Button type="submit" className="flex-1">
                      Salvar Aluno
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