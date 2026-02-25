import Header from '../components/Header'
export default function Layout({children}){
  return (
    <div>
      <Header />
      <div className="pt-16">{children}</div>
    </div>
  )
}
