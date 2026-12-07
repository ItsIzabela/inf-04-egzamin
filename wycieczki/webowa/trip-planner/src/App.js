import './App.css';
import 'bootstrap/dist/css/bootstrap.css';
import Places from './components/places';


function App() {
  return (
    <div className="App">
      <header className='p'>
        <a href=''>Wczasy</a>
        <a href=''>Wycieczki</a>
        <a href=''>All inclusive</a>
      </header>
      <div id="left">
      </div>
      <div id="right">
        <Places />
      </div>
    </div>
  );
}

export default App;
