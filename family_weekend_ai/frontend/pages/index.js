import fs from 'fs'
import path from 'path'

export default function Home({ events }) {
  return (
    <main style={{ padding: 24, fontFamily: 'Arial, sans-serif' }}>
      <h1>Family Weekend AI — Sample Events</h1>
      <p>Data source: local JSON (auckland_council_events.cleaned.json)</p>
      <ul>
        {events.map((e, i) => (
          <li key={i} style={{ marginBottom: 12 }}>
            <a href={e.link} target="_blank" rel="noreferrer"><strong>{e.title}</strong></a>
            <div>{e.date}</div>
            <div style={{ color: '#555' }}>{e.description}</div>
          </li>
        ))}
      </ul>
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
