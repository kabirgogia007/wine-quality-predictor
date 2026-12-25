import { Link } from 'react-router-dom'
import { ArrowRight, ChartNoAxesCombined } from 'lucide-react'
import { motion as Motion } from 'framer-motion'
import metrics from '../../../backend/metrics.json'

export default function LandingPage() {
  return <Motion.section initial={{opacity:0,y:16}} animate={{opacity:1,y:0}} transition={{duration:0.5}} className="hero">
    <div>
      <p className="eyebrow">01 / Vinho Verde · Portugal</p>
      <h1>Wine, by the <em>numbers.</em></h1>
      <p className="max-w-lg text-stone-300 leading-relaxed">Explore how eleven chemical measurements shape a model’s estimate of a wine’s sensory rating. Compare real samples or build your own.</p>
      <div className="flex gap-4 items-center mt-7 flex-wrap">
        <Link to="/predict" className="btn-primary flex items-center gap-3">Compare wines <ArrowRight size={18}/></Link>
        <Link to="/dashboard" className="text-gold flex gap-2 items-center"><ChartNoAxesCombined size={17}/>See the data</Link>
      </div>
    </div>
    <svg viewBox="0 0 340 400" aria-hidden="true">
      <defs>
        <linearGradient id="ruby" x2="0.25" y2="1"><stop stopColor="#ec6b80"/><stop offset=".5" stopColor="#8c1639"/><stop offset="1" stopColor="#400b20"/></linearGradient>
        <clipPath id="glass"><path d="M96 69 C66 174 65 230 170 253 C275 230 274 174 244 69Z"/></clipPath>
      </defs>
      {[0,1,2,3,4,5,6].map(i=><ellipse key={i} cx="170" cy="185" rx={150-i*9} ry={150-i*9} fill="none" stroke="#ffce8c" opacity=".13"/>)}
      <g clipPath="url(#glass)"><path d="M55 155 Q109 115 168 154 T281 146 V265 H50Z" fill="url(#ruby)"/>
        <path d="M49 166 Q130 194 204 148 T280 155 V265 H50Z" fill="url(#ruby)" opacity=".75"/></g>
      <g fill="none" stroke="#ffdda5" strokeWidth="2"><path d="M96 69 C66 174 65 230 170 253 C275 230 274 174 244 69Z M170 253V340 M170 323Q170 344 115 350H225Q170 344 170 323"/>
      <path d="M108 89 Q94 142 96 164" strokeLinecap="round" strokeWidth="5" opacity=".65"/></g>
    </svg>
    <div className="stats">{[[metrics.train+metrics.test,'Samples'],[metrics.test,'Test cases'],[metrics.mae.toFixed(3),'Mean error · MAE']].map(([value,label])=><div key={label}><strong>{value}</strong>{label}</div>)}</div>
  </Motion.section>
}
