import { StrictMode, useRef, useState } from 'react'
import type { FormEvent } from 'react'
import { createRoot } from 'react-dom/client'
import { Bar, BarChart, ResponsiveContainer, XAxis, YAxis } from 'recharts'
import { encodeValue, example, formatMoney } from './finance'
import type { Comparison, Field, Form, Projection } from './finance'
import './styles.css'

const fields: { id: Field; label: string; hint?: string }[] = [
  { id: 'current_age_years', label: 'Current age (years)' },
  { id: 'retirement_age_years', label: 'Retirement age (years)' },
  { id: 'existing_savings_inr', label: 'Current eligible savings (₹)', hint: 'Count each eligible balance once.' },
  { id: 'monthly_contribution_inr', label: 'New monthly contribution (₹)', hint: 'Include only future new contributions.' },
  { id: 'monthly_expenses_today_inr', label: 'Monthly retirement spending in today’s rupees (₹)' },
  { id: 'annual_return', label: 'Assumed annual return (%)' },
  { id: 'annual_inflation', label: 'Assumed annual inflation (%)' },
]
type Change = 'monthly_contribution_inr' | 'annual_inflation' | 'retirement_age_years'
const changes: { id: Change; label: string }[] = [
  { id: 'monthly_contribution_inr', label: 'Monthly contribution (₹)' },
  { id: 'retirement_age_years', label: 'Retirement age (years)' },
  { id: 'annual_inflation', label: 'Annual inflation (%)' },
]
const apiOrigin = (import.meta.env.VITE_API_BASE_URL || '').replace(/\/$/, '')

async function request<T>(path: string, body: object): Promise<T> {
  const response = await fetch(apiOrigin + '/api/v1/' + path, {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
    cache: 'no-store', signal: AbortSignal.timeout(75000),
  })
  if (!response.ok) {
    if (response.status === 422) throw new Error('Check the submitted values, including the retirement age and scenario change.')
    throw new Error('The calculator could not respond. It may be waking up. Your inputs are still here. Try again.')
  }
  if (!response.headers.get("content-type")?.includes("application/json")) {
    throw new Error("The calculator may be waking up. Your inputs are still here. Try again.")
  }
  return response.json() as Promise<T>
}

function padMoney(value: string) {
  const [whole, fraction = ''] = value.split('.')
  return whole + '.' + fraction.padEnd(2, '0')
}

function Metrics({ result }: { result: Projection }) {
  const target = result.required_corpus_inr === '0.00' && result.funding_ratio_percent !== null
    ? 'Less than ₹0.01' : formatMoney(result.required_corpus_inr)
  const position = result.funding_status === 'zero_target' ? 'No expense target'
    : result.funding_status === 'balanced_to_paise' ? 'Balanced to the nearest paise'
    : formatMoney(result.net_funding_position_inr.replace(/^-/, ''))
  const positionLabel = result.funding_status === 'shortfall' ? 'Estimated shortfall'
    : result.funding_status === 'surplus' ? 'Modeled surplus' : 'Funding position'
  return <>
    <p className="basis">Future rupees at age {result.retirement_age_years} · In {result.years_to_retirement} years</p>
    <dl className="metrics">
      <div><dt>Projected savings</dt><dd>{formatMoney(result.projected_corpus_inr)}</dd></div>
      <div><dt>Estimated target</dt><dd>{target}</dd></div>
      <div><dt>{positionLabel}</dt><dd>{position}</dd></div>
      <div><dt>Estimated monthly spending at retirement</dt><dd>{formatMoney(result.monthly_expenses_at_retirement_inr)}</dd></div>
      <div><dt>Funding ratio</dt><dd>{result.funding_ratio_percent === null ? 'Not applicable' : result.funding_ratio_percent + '%'}</dd></div>
    </dl>
  </>
}

function Chart({ result }: { result: Projection }) {
  const savings = BigInt(result.projected_corpus_inr.replace('.', ''))
  const target = BigInt(result.required_corpus_inr.replace('.', ''))
  const maximum = savings > target ? savings : target
  if (!maximum) return null
  const chart = [
    { label: 'Savings', relative: Number(savings * 10000n / maximum) / 100 },
    { label: 'Target', relative: Number(target * 10000n / maximum) / 100 },
  ]
  return <div aria-hidden="true" className="chart"><ResponsiveContainer width="100%" height={128}>
    <BarChart layout="vertical" data={chart} accessibilityLayer={false}>
      <XAxis type="number" hide domain={[0, 100]} />
      <YAxis dataKey="label" type="category" width={68} tick={{fill:'#42566c'}} />
      <Bar dataKey="relative" fill="#075b55" radius={[0, 6, 6, 0]} isAnimationActive={false} />
    </BarChart>
  </ResponsiveContainer></div>
}

function App() {
  const [form, setForm] = useState<Form>({ ...example })
  const [baseline, setBaseline] = useState<{ inputs: object; form: Form; result: Projection } | null>(null)
  const [variant, setVariant] = useState<Comparison | null>(null)
  const [change, setChange] = useState<Change>('monthly_contribution_inr')
  const [changeValue, setChangeValue] = useState('18000')
  const [errors, setErrors] = useState<Partial<Record<Field, string>>>({})
  const [networkError, setNetworkError] = useState('')
  const [busy, setBusy] = useState<'projection' | 'comparison' | null>(null)
  const errorRef = useRef<HTMLDivElement>(null)
  const dirty = baseline !== null && fields.some(({ id }) => baseline.form[id] !== form[id])

  async function run(event: FormEvent, mode: 'projection' | 'comparison') {
    event.preventDefault()
    if (busy) return
    setNetworkError('')
    if (mode === 'projection') {
      const inputs: Record<string, number | string> = {}
      const invalid: Partial<Record<Field, string>> = {}
      for (const { id } of fields) {
        try { inputs[id] = encodeValue(id, form[id]) } catch (error) { invalid[id] = (error as Error).message }
      }
      if (Number(inputs.retirement_age_years) < Number(inputs.current_age_years)) invalid.retirement_age_years = 'Must be at least your current age.'
      setErrors(invalid)
      if (Object.keys(invalid).length) {
        requestAnimationFrame(() => errorRef.current?.focus())
        return
      }
      setBusy(mode)
      try {
        const result = await request<Projection>('projections', inputs)
        setBaseline({ inputs, form: { ...form }, result })
        setVariant(null)
      } catch (error) {
        setNetworkError(error instanceof TypeError || (error instanceof DOMException && error.name === 'TimeoutError')
          ? 'The service is unavailable or waking up. Your inputs are still here. Try again.'
          : (error as Error).message)
      } finally { setBusy(null) }
      return
    }
    if (!baseline) return
    setBusy(mode)
    try {
      const value = encodeValue(change, changeValue)
      const result = await request<Comparison>('scenario-comparisons', { baseline: baseline.inputs, change: { field: change, value } })
      setVariant(result)
    } catch (error) {
      setNetworkError(error instanceof TypeError || error instanceof DOMException
        ? 'Comparison is unavailable. The baseline is still here. Try again.'
        : (error as Error).message)
    } finally { setBusy(null) }
  }

  return <>
    <a className="skip" href="#calculator">Skip to calculator</a>
    <header><div className="wrap flex items-center justify-between gap-4 py-4"><strong>RetirementIQ</strong><a href="#assumptions">Method and limits</a></div></header>
    <main className="wrap py-8 md:py-12">
      <h1>Explore your retirement plan</h1>
      <p className="intro">Estimate how your savings may grow and compare how one change affects the result. Start with the fictional values below or enter your own. Inputs are sent to the calculator on submit and are not saved.</p>
      <div ref={errorRef} tabIndex={-1}>
        {Object.keys(errors).length > 0 && <div className="notice" role="alert"><strong>Check the highlighted fields.</strong><ul>
          {fields.filter(({ id }) => errors[id]).map(({ id, label }) => <li key={id}><a href={'#' + id}>{label}: {errors[id]}</a></li>)}
        </ul></div>}
      </div>
      {networkError && <p className="notice" role="alert">{networkError}</p>}
      <p><strong>Educational preview.</strong> Explore illustrative scenarios. RetirementIQ does not provide personalized financial or investment advice.</p>
      <p role="status" className="status">{busy ? (busy === 'projection' ? 'Calculating your projection…' : 'Comparing scenarios…') : variant ? 'Comparison ready.' : baseline ? 'Projection ready.' : ''}</p>
      <div className="grid items-start gap-6 md:grid-cols-2">
        <form id="calculator" className="panel" onSubmit={event => void run(event, 'projection')} noValidate>
          <div className="panel-title"><h2>Projection inputs</h2><button className="secondary" type="button" onClick={() => { setForm({ ...example }); setErrors({}) }}>Load fictional example</button></div>
          <div className="grid gap-4 sm:grid-cols-2">{fields.map(({ id, label, hint }) => <div className="field" key={id}>
            <label htmlFor={id}>{label}</label>
            <input id={id} required inputMode={id.endsWith('_age_years') ? 'numeric' : 'decimal'} value={form[id]} aria-invalid={Boolean(errors[id])}
              aria-describedby={[hint ? id + '-hint' : '', errors[id] ? id + '-error' : ''].filter(Boolean).join(' ') || undefined}
              onChange={event => setForm({ ...form, [id]: event.target.value })} />
            {hint && <small id={id + '-hint'}>{hint}</small>}
            {errors[id] && <small className="validation" id={id + '-error'}>{errors[id]}</small>}
          </div>)}</div>
          <button className="primary" disabled={busy !== null}>Run projection</button>
        </form>
        <section aria-busy={busy === 'projection'} className="panel" aria-labelledby="result-title">
          <h2 id="result-title">Projection result</h2>
          {baseline ? <>{dirty && <p className="notice">Inputs changed. This result still uses the last submitted assumptions.</p>}
            <Metrics result={baseline.result} /><Chart result={baseline.result} />
            <p className="basis">Assumptions: {baseline.form.annual_return}% annual return · {baseline.form.annual_inflation}% annual inflation · {formatMoney(padMoney(String(encodeValue('monthly_expenses_today_inr', baseline.form.monthly_expenses_today_inr))))} monthly spending in today’s rupees.</p>
          </> : <p className="basis">Run the projection to see estimated savings, spending, and your funding position.</p>}
        </section>
      </div>
      {baseline && <section className="panel mt-6" aria-labelledby="comparison-title" aria-busy={busy === 'comparison'}>
        <h2 id="comparison-title">Compare a change</h2>
        <p>Change one assumption while keeping the other submitted values fixed.</p>
        <form className="compare-form" onSubmit={event => void run(event, 'comparison')}>
          <div className="field"><label htmlFor="change">Input to change</label><select id="change" disabled={busy !== null} value={change} onChange={event => {
            const field = event.target.value as Change
            setChange(field); setChangeValue(baseline.form[field]); setVariant(null)
          }}>{changes.map(item => <option key={item.id} value={item.id}>{item.label}</option>)}</select></div>
          <div className="field"><label htmlFor="change-value">New {changes.find(item => item.id === change)?.label.toLowerCase()}</label><input id="change-value" disabled={busy !== null} inputMode="decimal" required value={changeValue} onChange={event => { setChangeValue(event.target.value); setVariant(null) }} /></div>
          <button className="primary" disabled={busy !== null}>Run comparison</button>
        </form>
        {variant && <><p className="basis">{changes.find(item => item.id === change)?.label}: {baseline.form[change]} → {changeValue}. {!variant.same_retirement_horizon && 'Different retirement ages. Each result uses future rupees at its own horizon.'}</p>
          <div className="grid gap-6 sm:grid-cols-2"><div><h3>Baseline</h3><Metrics result={variant.baseline} /></div><div><h3>Variant</h3><Metrics result={variant.variant} /></div></div>
        </>}
      </section>}
      <section id="assumptions" className="panel mt-6"><h2>Method and limits</h2>
        <p>The estimated target is 25 times estimated annual spending at retirement. Monthly contributions enter at month-end. The calculator uses the annual return and inflation you enter, with no separate model for taxes, fees, pensions, or market volatility.</p>
        <p>The calculator holds annual return and inflation constant. The 25-times-expenses target is a simplified benchmark. Returns and retirement outcomes are never guaranteed. Independently verify assumptions and results before making financial decisions.</p>
        {baseline && <p className="basis">Calculation version: {baseline.result.calculation_version}</p>}
      </section>
    </main>
  </>
}

createRoot(document.getElementById('root')!).render(<StrictMode><App /></StrictMode>)
