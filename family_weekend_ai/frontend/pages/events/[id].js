import fs from 'fs'
import path from 'path'
import Link from 'next/link'

export default function EventDetail({ event }){
  if(!event) return (<div style={{padding:20}}>Event not found</div>)
  return (
    <main className="container main">
      <div className="header"><div className="brand"><div className="logo"></div><div className="name">Family Weekend</div></div></div>
      <div style={{paddingTop:12}}>
        <h1 className="h1">{event.title}</h1>
        <div className="meta">{event.date}</div>
        <div style={{height:12}}></div>
        <div style={{display:'flex',gap:12}}>
          <div style={{flex:'1 1 320px'}}>
            {event.link ? <img src={event.image||('/_event_placeholder.png')} alt={event.title} style={{width:'100%',height:200,objectFit:'cover',borderRadius:8}}/> : <div className="placeholder-img">No image</div>}
          </div>
          <div style={{flex:1}}>
            <div className="card" style={{padding:12}}>
              <div><strong>Date</strong><div className="meta">{event.date}</div></div>
              <div style={{marginTop:8}}><strong>Venue</strong><div className="meta">{event.venue||'—'}</div></div>
              <div style={{marginTop:8}}><strong>Price</strong><div className="meta">{event.free? 'Free':'Paid'}</div></div>
            </div>
            <div style={{marginTop:12}} className="card">
              <strong>About</strong>
              <p className="desc">{event.description||'No description available.'}</p>
            </div>
          </div>
        </div>
        <div style={{marginTop:12}} className="card">
          <strong>Map</strong>
          <div style={{height:200,marginTop:8,background:'#eef2f7',borderRadius:8,display:'flex',alignItems:'center',justifyContent:'center'}}>Map placeholder (Leaflet planned)</div>
        </div>
        <div style={{marginTop:12}}>
          <Link href="/"><a className="btn">Back to results</a></Link>
        </div>
      </div>
    </main>
  )
}

export async function getServerSideProps({ params }){
  const id = params.id
  const dataPath = path.join(process.cwd(), '..', '..', 'data', 'auckland_council_events.cleaned.json')
  let events = []
  try{
    const raw = fs.readFileSync(dataPath,'utf-8')
    events = JSON.parse(raw)
  }catch(e){events=[]}
  const idx = parseInt(id,10)
  const ev = (Number.isFinite(idx) && events[idx]) ? events[idx] : null
  return { props: { event: ev } }
}
