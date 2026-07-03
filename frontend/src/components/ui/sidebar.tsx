import { Link } from 'react-router-dom'
import { Home } from 'lucide-react'

const navigation = [
  { label: 'Dashboard', path: '/', icon: Home },
]

export function Sidebar() {
  return (
    <aside className="hidden w-72 flex-col gap-4 border-r border-slate-200 bg-slate-950 px-4 py-6 text-slate-100 md:flex">
      <div className="mb-6 text-sm uppercase tracking-[0.2em] text-slate-400">Workspace</div>
      <div className="space-y-2">
        {navigation.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className="flex items-center gap-3 rounded-2xl px-4 py-3 text-sm text-slate-200 transition hover:bg-slate-800"
          >
            <item.icon size={18} />
            {item.label}
          </Link>
        ))}
      </div>
    </aside>
  )
}
