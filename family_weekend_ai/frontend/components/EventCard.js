export default function EventCard({e}){
  const img = e.image || `https://source.unsplash.com/480x320/?${encodeURIComponent(e.title||'family')}`
  return (
    <article className="card flex flex-col md:flex-row">
      <img src={img} alt="event" className="w-full md:w-40 h-32 object-cover rounded-md mr-4"/>
      <div className="mt-2 md:mt-0 md:flex-1">
        <a href={e.link} target="_blank" rel="noreferrer" className="title">{e.title}</a>
        <div className="meta">{e.date}</div>
        <p className="mt-2 text-gray-700 text-sm">{e.description}</p>
        <div className="mt-3 flex items-center justify-between">
          <div className="text-sm text-gray-600">{e.venue||''}</div>
          <div className="text-sm font-medium text-blue-600">{e.free? 'Free':'Paid'}</div>
        </div>
      </div>
    </article>
  )
}
