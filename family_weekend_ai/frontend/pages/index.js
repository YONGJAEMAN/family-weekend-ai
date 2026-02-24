import fs from 'fs'
import path from 'path'

export default function Home({ events }) {
  return (
    <main className="container py-8">
      <h1 className="text-2xl font-bold mb-2">Family Weekend AI — Sample Events</h1>
      <p className="text-sm text-gray-600 mb-4">Data source: local JSON (auckland_council_events.cleaned.json)</p>

      <div className="mb-4">
        <input id="search" placeholder="Search title or description..." className="w-full p-2 border rounded" />
      </div>

      <div id="list">
        {events.map((e, i) => (
          <div key={i} className="card">
            <a href={e.link} target="_blank" rel="noreferrer" className="title">{e.title}</a>
            <div className="meta">{e.date}</div>
            <div className="mt-2 text-gray-700">{e.description}</div>
          </div>
        ))}
      </div>

      <script dangerouslySetInnerHTML={{ __html: `
        const input = document.getElementById('search');
        input.addEventListener('input', function(e){
          const q = this.value.toLowerCase();
          document.querySelectorAll('#list .card').forEach(card=>{
            const text = card.innerText.toLowerCase();
            card.style.display = text.includes(q) ? '' : 'none';
          })
        })
      `}} />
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
