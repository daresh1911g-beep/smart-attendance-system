import { Outlet } from 'react-router-dom'
import { Sidebar } from './components/ui/sidebar'
import { Navbar } from './components/ui/navbar'

export default function AppShell() {
  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <Navbar />
      <div className="flex">
        <Sidebar />
        <main className="flex-1 p-6">
          <Outlet />
        </main>
      </div>
    </div>
  )
}
