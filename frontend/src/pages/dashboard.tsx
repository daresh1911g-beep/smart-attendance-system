import { Activity, CheckCircle2, LayoutDashboard } from 'lucide-react'

export default function DashboardPage() {
  return (
    <div className="space-y-8">
      <header className="flex items-center justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-[0.2em] text-slate-500">Dashboard</p>
          <h1 className="text-3xl font-semibold text-slate-900">Smart Attendance</h1>
        </div>
      </header>

      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
        <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
          <div className="flex items-center gap-3 text-slate-700">
            <LayoutDashboard size={20} />
            <p className="text-sm font-semibold">System Overview</p>
          </div>
          <div className="mt-4 space-y-2">
            <p className="text-2xl font-bold">Live</p>
            <p className="text-sm text-slate-500">Backend and frontend are configured and ready for Module 2.</p>
          </div>
        </div>
        <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
          <div className="flex items-center gap-3 text-slate-700">
            <Activity size={20} />
            <p className="text-sm font-semibold">API Health</p>
          </div>
          <div className="mt-4 space-y-2">
            <p className="text-2xl font-bold">Ready</p>
            <p className="text-sm text-slate-500">Health checks and documentation endpoints are available.</p>
          </div>
        </div>
        <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
          <div className="flex items-center gap-3 text-slate-700">
            <CheckCircle2 size={20} />
            <p className="text-sm font-semibold">Frontend</p>
          </div>
          <div className="mt-4 space-y-2">
            <p className="text-2xl font-bold">Interactive</p>
            <p className="text-sm text-slate-500">Vite, TypeScript, and Tailwind are configured for component-driven UI.</p>
          </div>
        </div>
      </div>
    </div>
  )
}
