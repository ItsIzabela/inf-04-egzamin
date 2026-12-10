import { useState } from 'react'
import 'bootstrap/dist/css/bootstrap.css';
import './App.css'

function App() {
  const [count, setCount] = useState(0)

  return (
    <div className='d-flex flex-column'>
      <div id="side">

      </div>
      <div id="main">
        <div id="header"></div>
        <div id="nav">
          <input type="button" value="kolor" id="color"/>
          <input type="button" value="kształt" id="pattern"/>
          <input type="button" value="wzór" id="style"/>
        </div>
        <div id="one"></div>
        <div id="two"></div>
        <div id="three"></div>
      </div>
      <div id="footer"></div>
    </div>
  )
}

export default App
