export default function EventCard({e, idx}){
  const placeholder = '/_event_placeholder.png'
  const imgSrc = e.image || `https://source.unsplash.com/640x480/?${encodeURIComponent(e.title||'family')}`
  return (
    <article className="card flex flex-col md:flex-row">
      <div className="md:w-40 w-full h-36 md:h-28 overflow-hidden rounded-md mr-0 md:mr-4">
        <img src={imgSrc} alt={e.title||'event'} className="w-full h-full object-cover" onError={(ev)=>{ev.currentTarget.onerror=null; ev.currentTarget.src=placeholder}} loading="lazy"/>
      </div>
      <div className="mt-3 md:mt-0 md:flex-1">
        <a href={e.link} target="_blank" rel="noreferrer" className="title">{e.title}</a>
        <div style={{marginTop:6}}>
          <a href={"/events/"+propsIndex(e)} className="btn" style={{textDecoration:'none',marginRight:8}}>View details</a>
        </div>
        <div className="meta">{e.date}</div>
        <p className="mt-2 text-gray-700 text-sm">{e.description}</p>
        <div className="mt-3 flex items-center justify-between">
          <div className="text-sm text-gray-600">{e.venue||''}</div>
          <div className="text-sm font-medium text-sky-600">{e.free? 'Free':'Paid'}</div>
        </div>
      </div>
    </article>
  )
}
