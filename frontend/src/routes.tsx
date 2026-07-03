import { Route, Routes } from 'react-router-dom'
import AppShell from './layouts/app-shell'
import DashboardPage from './pages/dashboard'
import NotFoundPage from './pages/not-found'

export default function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<AppShell />}>
        <Route index element={<DashboardPage />} />
        <Route path="*" element={<NotFoundPage />} />
      </Route>
    </Routes>
  )
}
