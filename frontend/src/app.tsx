import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { ProtectedRoute, AdminRoute } from '@/lib/guards'
import Login from '@/routes/login'
import Index from '@/routes/index'
import PainelAluno from '@/routes/aluno/painel'
import RecursoVideo from '@/routes/aluno/recurso_video'
import RecursoArquivo from '@/routes/aluno/recurso_arquivo'
import AdminDashboard from '@/routes/admin/dashboard'
import AdminTreinamentos from '@/routes/admin/treinamentos'
import AdminTurmas from '@/routes/admin/turmas' // NOVO IMPORT
import AdminAlunos from '@/routes/admin/alunos' // NOVO IMPORT

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route
          path="/aluno/painel"
          element={
            <ProtectedRoute>
              <PainelAluno />
            </ProtectedRoute>
          }
        />
        <Route
          path="/aluno/recurso/:id"
          element={
            <ProtectedRoute>
              <RecursoVideo />
            </ProtectedRoute>
          }
        />
        <Route
          path="/aluno/arquivo/:id"
          element={
            <ProtectedRoute>
              <RecursoArquivo />
            </ProtectedRoute>
          }
        />
        <Route
          path="/admin/dashboard"
          element={
            <AdminRoute>
              <AdminDashboard />
            </AdminRoute>
          }
        />
        <Route
          path="/admin/treinamentos"
          element={
            <AdminRoute>
              <AdminTreinamentos />
            </AdminRoute>
          }
        />
        {/* NOVA ROTA */}
        <Route
          path="/admin/turmas"
          element={
            <AdminRoute>
              <AdminTurmas />
            </AdminRoute>
          }
        />
        {/* NOVA ROTA */}
         <Route
          path="/admin/alunos"
          element={
            <AdminRoute>
              <AdminAlunos />
            </AdminRoute>
          }
        />
        <Route path="/" element={<Index />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App