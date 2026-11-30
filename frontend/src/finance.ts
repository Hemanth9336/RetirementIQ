export const example = {
  current_age_years: '26', retirement_age_years: '60',
  existing_savings_inr: '500000.00', monthly_contribution_inr: '15000.00',
  monthly_expenses_today_inr: '35000.00', annual_return: '10', annual_inflation: '6',
}

export type Form = typeof example
export type Field = keyof Form
export type Projection = {
  calculation_version: string
  retirement_age_years: number
  years_to_retirement: number
  projected_corpus_inr: string
  monthly_expenses_at_retirement_inr: string
  required_corpus_inr: string
  funding_ratio_percent: string | null
  shortfall_inr: string
  net_funding_position_inr: string
  funding_status: 'zero_target' | 'shortfall' | 'surplus' | 'balanced_to_paise'
}
export type Comparison = { baseline: Projection; variant: Projection; same_retirement_horizon: boolean }

export function decimalRate(value: string) {
  if (!/^-?\d+(\.\d{1,4})?$/.test(value)) throw new Error('Enter a percentage with up to four decimal places.')
  const negative = value.startsWith('-')
  const [whole, fraction = ''] = value.replace(/^-/, '').split('.')
  const digits = (whole + fraction).padStart(fraction.length + 3, '0')
  const point = digits.length - fraction.length - 2
  return (negative ? '-' : '') + digits.slice(0, point).replace(/^0+(?=\d)/, '') + '.' + digits.slice(point)
}

export function formatMoney(value: string): string {
  const [whole, fraction] = value.replace(/^-/, '').split('.')
  const end = whole.slice(-3)
  const leading = whole.slice(0, -3).replace(/\B(?=(\d{2})+(?!\d))/g, ',')
  return (value.startsWith('-') ? '−' : '') + '₹' + (leading ? leading + ',' : '') + end + '.' + fraction
}

export function encodeValue(field: Field, raw: string): string | number {
  const value = raw.trim()
  if (field.endsWith('_age_years')) {
    if (!/^\d{2,3}$/.test(value) || Number(value) < 18 || Number(value) > 100) throw new Error('Enter a whole age from 18 to 100.')
    return Number(value)
  }
  if (field === 'annual_return' || field === 'annual_inflation') {
    const rate = decimalRate(value)
    const maximum = field === 'annual_return' ? 30 : 25
    const minimum = field === 'annual_return' ? -90 : -10
    if (Number(value) < minimum || Number(value) > maximum) throw new Error('Enter ' + minimum + '% to ' + maximum + '%.')
    return rate
  }
  if (!/^(?:\d+|\d{1,2}(?:,\d{2})*,\d{3})(?:\.\d{1,2})?$/.test(value)) {
    throw new Error('Enter a nonnegative INR amount with up to two decimal places.')
  }
  const decimal = value.replaceAll(',', '').replace(/^0+(?=\d)/, '')
  const [whole, fraction = ''] = decimal.split('.')
  const paise = BigInt(whole + fraction.padEnd(2, '0'))
  const max = field === 'existing_savings_inr' ? 100000000000n : 10000000000n
  if (paise > max) throw new Error('Enter an amount within the supported range.')
  return decimal
}
