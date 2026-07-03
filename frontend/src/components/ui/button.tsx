import { type ButtonHTMLAttributes, type PropsWithChildren } from 'react'
import { twMerge } from 'tailwind-merge'

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary'
}

export function Button({ className, variant = 'primary', ...props }: PropsWithChildren<ButtonProps>) {
  const baseStyles =
    'inline-flex items-center justify-center rounded-full px-4 py-2 text-sm font-semibold transition focus:outline-none focus:ring-2 focus:ring-slate-500'
  const variantStyles =
    variant === 'secondary'
      ? 'bg-slate-100 text-slate-900 hover:bg-slate-200'
      : 'bg-slate-900 text-white hover:bg-slate-800'

  return <button className={twMerge(baseStyles, variantStyles, className)} {...props} />
}
