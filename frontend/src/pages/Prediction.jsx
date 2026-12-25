import { useState } from 'react'
import { motion as Motion } from 'framer-motion'
import { RotateCcw } from 'lucide-react'
import model from '../../../backend/model.json'
import metrics from '../../../backend/metrics.json'
import { predict, sensitivities } from '../inference'

const steps = [0.1, 0.005, 0.01, 0.1, 0.001, 0.5, 0.5, 0.00001, 0.01, 0.01, 0.1]
const units = ['g/L','g/L','g/L','g/L','g/L','mg/L','mg/L','g/mL','','g/L','%']
const label = key => key.replaceAll('_', ' ')
const presets = ['Red 01', 'White 01', 'Red 02', 'White 02']

export default function Prediction() {
  const [rows, setRows] = useState(model.samples.slice(0, 2))
  const [active, setActive] = useState(0)
  const row = rows[active]
  const replace = values => setRows(rows.map((r, i) => i === active ? values : r))
  const impacts = sensitivities(model, row).slice(0, 3)
  function update(i, value) {
    const next = [...row]
    next[i] = Number(value)
    if (next[5] > next[6]) next[i === 5 ? 6 : 5] = next[i]
    replace(next)
  }
  return <div>
    <p className="eyebrow">Interactive lab · Vinho Verde</p>
    <h1 className="text-4xl my-3">Compare two wines</h1>
    <p className="text-stone-300 mb-6">Select A or B, then adjust its measurements. Scores update as you move.</p>
    <div className="grid lg:grid-cols-[1fr_1.5fr] gap-6 items-start">
      <section className="lg:sticky lg:top-24">
        <div className="grid grid-cols-2 gap-3">
          {rows.map((r,i) => <button key={i} aria-pressed={active===i} onClick={() => setActive(i)}
            className="sample">
            Sample {i ? 'B' : 'A'}
            <Motion.strong key={predict(model,r).toFixed(1)} initial={{opacity:0.6,y:3}} animate={{opacity:1,y:0}}>
              {predict(model,r).toFixed(1)}<small> / 10</small>
            </Motion.strong>
          </button>)}
        </div>
        <div className="panel mt-4">
          <h2 className="text-xl mb-3">What moves the score?</h2>
          {impacts.map(({name,delta}) => <div className="flex justify-between my-2 capitalize" key={name}>
            {label(name)} <b className={delta >= 0 ? 'text-teal-300' : 'text-rose-300'}>{delta>0?'+':''}{delta.toFixed(2)}</b>
          </div>)}
          <p className="hint">Sample {active?'B':'A'} compared with replacing one measurement at a time by its training median. Effects can overlap and do not imply causation.</p>
        </div>
        <p className="hint px-1 mt-3">Mean absolute test error · {metrics.mae.toFixed(2)} points</p>
      </section>
      <section className="panel">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-2xl">Sample {active?'B':'A'}</h2>
          <button className="flex gap-2 items-center text-sm" onClick={() => replace(model.samples[active])}><RotateCcw size={14}/> Reset</button>
        </div>
        <div className="flex flex-wrap gap-2 mb-5">
          {presets.map((name,i) => <button className="preset" key={name} onClick={() => replace(model.samples[i])}>{name}</button>)}
        </div>
        {[10,1,3,7,8,0,2,4,5,6,9].map(i => <label key={i} className="block py-2">
          <span className="flex justify-between capitalize text-sm">{label(model.features[i])}
            <output className="text-gold tabular-nums normal-case">{row[i]} {units[i]}</output>
          </span>
          <input aria-label={label(model.features[i])} type="range" className="w-full h-7 accent-[#edbc75]"
            value={row[i]} min={model.minimum[i]} max={model.maximum[i]} step={steps[i]}
            onChange={e => update(i, e.target.value)} />
        </label>)}
        <p className="hint">Ranges follow the dataset. Sulfur values adjust together to keep free sulfur dioxide at or below the total.</p>
      </section>
    </div>
  </div>
}
