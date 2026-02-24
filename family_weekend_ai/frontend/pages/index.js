import fs from 'fs'
import path from 'path'
import { useState, useMemo } from 'react'

function formatDateLabel(d){
  if(!d) return ''
  return d
}

export default function Home({ events }) {
  const [view, setView] = useState('list') // 'list' or 'calendar'
  const [region, setRegion] = useState('All Auckland')
  const [dateFilter, setDateFilter] = useState('any') // any, today, this_week, this_weekend
  const [query, setQuery] = useState('')

  const regions = ['All Auckland','Central','North','South','West','East','Flat Bush','North Shore']

  const filtered = useMemo(()=>{
    const q = query.trim().toLowerCase()
    const now = new Date()
    const startOfWeek = new Date(now);
    startOfWeek.setDate(now.getDate() - now.getDay() + 1)
    return events.filter(e=>{
      if(region !== 'All Auckland'){
        // naive region match against title/description/link
        const locMatch = ((e.title||'') + ' ' + (e.description||'')).toLowerCase().includes(region.toLowerCase())
        if(!locMatch) return false
      }
      if(q){
        const hay = ((e.title||'') + ' ' + (e.description||'')).toLowerCase()
        if(!hay.includes(q)) return false
      }
      if(dateFilter === 'today'){
        // crude match: check if date string contains today's day or month
        const today = now.getDate()
        if(!(e.date && e.date.includes(String(today)))) return false
      }
      if(dateFilter === 'this_weekend'){
        // check for 'SAT'/'SUN' or 'Weekend' keywords in date field
        if(!(e.date && /SAT|SUN|WEEKEND|Weekend|weekend/i.test(e.date))) return false
      }
      return true
    })
  },[events, region, query, dateFilter])

  // build calendar groups by date (simple string grouping)
  const calendarGroups = useMemo(()=>{
    const groups = {}
    for(const e of filtered){
      const k = e.date || 'No date'
      if(!groups[k]) groups[k]=[]
      groups[k].push(e)
    }
    return groups
  },[filtered])

  return (
    <main className="container py-8">
      <h1 className="text-2xl font-bold mb-2">Family Weekend AI — Events (Eventfinda-style)</h1>
      <p className="text-sm text-gray-600 mb-4">Try region filter, date filters, and toggle calendar view.</p>

      <div className="flex gap-4 mb-4 items-center">
        <input value={query} onChange={(e)=>setQuery(e.target.value)} placeholder="Search title or description..." className="flex-1 p-2 border rounded" />
        <select value={region} onChange={(e)=>setRegion(e.target.value)} className="p-2 border rounded">
          {regions.map(r=> <option key={r} value={r}>{r}</option>)}
        </select>
        <select value={dateFilter} onChange={(e)=>setDateFilter(e.target.value)} className="p-2 border rounded">
          <option value="any">Any date</option>
          <option value="today">Today</option>
          <option value="this_week">This week</option>
          <option value="this_weekend">This weekend</option>
        </select>
        <div className="ml-auto">
          <button onClick={()=>setView('list')} className={`px-3 py-1 rounded ${view==='list'?'bg-blue-600 text-white':'bg-white border'}`}>List</button>
          <button onClick={()=>setView('calendar')} className={`ml-2 px-3 py-1 rounded ${view==='calendar'?'bg-blue-600 text-white':'bg-white border'}`}>Calendar</button>
        </div>
      </div>

      {view === 'list' && (
        <div>
          {filtered.map((e,i)=> (
            <div key={i} className="card flex items-start">
              <div className="flex-1">
                <a href={e.link} target="_blank" rel="noreferrer" className="title">{e.title}</a>
                <div className="meta">{formatDateLabel(e.date)}</div>
                <div className="mt-2 text-gray-700">{e.description}</div>
              </div>
            </div>
          ))}
          {filtered.length===0 && <div className="text-gray-600">No events match your filters.</div>}
        </div>
      )}

      {view === 'calendar' && (
        <div>
          {Object.keys(calendarGroups).length===0 && <div className="text-gray-600">No events.</div>}
          {Object.entries(calendarGroups).map(([date, items])=> (
            <div key={date} className="mb-6">
              <h3 className="font-semibold mb-2">{date} ({items.length})</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {items.map((e,idx)=> (
                  <div key={idx} className="card">
                    <a href={e.link} target="_blank" rel="noreferrer" className="title">{e.title}</a>
                    <div className="meta">{e.date}</div>
                    <div className="mt-2 text-gray-700">{e.description}</div>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      )}

    </main>
  )
}

export async function getServerSideProps() {
  const dataPath = path.join(process.cwd(), '..', '..', 'data', 'auckland_council_events.cleaned.json')
  let events = []
  try {
    const raw = fs.readFileSync(dataPath, 'utf-8')
    events = JSON.parse(raw)
  } catch (e) {
    events = []
  }
  return { props: { events } }
}
