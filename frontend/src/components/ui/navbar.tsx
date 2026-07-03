import { Link } from 'react-router-dom'

export function Navbar() {
  return (
    <header className="border-b border-slate-200 bg-white px-6 py-4 shadow-sm">
      <div className="flex items-center justify-between gap-4 text-slate-900">
        <Link to="/" className="text-lg font-semibold">
          Smart Attendance
        </Link>
        <nav className="hidden gap-4 md:flex">
          <Link to="/" className="text-sm text-slate-600 hover:text-slate-900">
            Dashboard
          </Link>
        </nav>
      </div>
    </header>
  )
}
