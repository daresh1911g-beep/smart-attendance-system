import { type InputHTMLAttributes, type PropsWithChildren } from 'react'
import { twMerge } from 'tailwind-merge'

interface InputProps extends InputHTMLAttributes<HTMLInputElement> {
  label?: string
}

export function Input({ className, label, ...props }: PropsWithChildren<InputProps>) {
  return (
    <label className="flex w-full flex-col gap-2 text-sm text-slate-700">
      {label}
      <input className={twMerge('rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 focus:border-slate-400 focus:outline-none focus:ring-2 focus:ring-slate-200', className)} {...props} />
    </label>
  )
}
