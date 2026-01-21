import { useEffect, useState } from 'react'
import axios from 'axios'

function App() {

  const [category, setCategory] = useState('ham')
  const [checked, setChecked] = useState(false);
  const [val, setVal] = useState("")


  useEffect(()=>{
    if(val.length==0)setChecked(false)
  },[val])

  function checkMail(e){
    e.preventDefault();
    setChecked(false)
    axios.post('http://localhost:3000/check', {mail:e.target[0].value})
    .then((res)=>{
      setChecked(true)
      console.log(typeof(res.data))
      setCategory(res.data.trim())
    })
    .catch((err)=>{
      console.error(err.message)
    })
    

  }
  function toggle_theme(){
    document.documentElement.classList.toggle('dark');
  }
  return (
      <div className='w-full h-screen flex flex-col items-center justify-center gap-10 dark:bg-slate-800'>
        <div onClick={toggle_theme} className=' dark:text-white cursor-pointer absolute top-0 right-0 text-black '>toggle</div>
        <h1 className='text-5xl font-bold text-gray-600'> Mail Spam Detection System</h1>
        <form onSubmit={checkMail} className='inputs flex p-5 gap-5 border-2 border-gray-600 rounded-2xl'>
          <input name="mail" value={val} className=' w-96 focus:outline-0 p-2 rounded-2xl border border-gray-600 ' type='text' onChange={(e)=>setVal(e.target.value)} required placeholder='mail body'/>
          <button className='rounded-2xl bg-cyan-500 text-white px-4 cursor-pointer active:scale-95' type='submit'>Check</button>
        </form>
        {checked&&<div className='category'>
          <h1 className={`text-3xl ${category==='ham'?'text-cyan-600':'text-rose-600'} font-bold`}>{category}</h1>
        </div>}
      </div>
  )
}

export default App
