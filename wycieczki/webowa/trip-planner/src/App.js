import './App.css';
import 'bootstrap/dist/css/bootstrap.css';
import Places from './components/places';
import { useState } from 'react';

const places = [
  {
    number: 1,
    name: 'Malbork',
    price: 2000,
    image: '/images/malbork.png',
  },
  {
    number: 2,
    name: 'Gdańsk',
    price: 2100,
    image: '/images/gdansk.png',
  },
  {
    number: 3,
    name: 'Gdynia',
    price: 3250,
    image: '/images/gdynia.png',
  },
  {
    number: 4,
    name: 'Rzym',
    price: 4500,
    image: '/images/rzym.png',
  },
];

function App() {
  const [place, setPlace] = useState('');
  const [adults, setAdults] = useState('');
  const [children, setChildren] = useState('');
  const [tripDate, setTripDate] = useState('');
  const [tripPrice, setTripPrice] = useState(null);

  function countTripPrice(event) {
    event.preventDefault();

    const selectedPlace = places.find(
      (item) => item.number === Number(place)
    );

    if (!selectedPlace) {
      setTripPrice(null);
      return;
    }

    const adultsAmount = Number(adults);
    const childrenAmount = Number(children);

    const sum =
      selectedPlace.price * adultsAmount +
      selectedPlace.price * childrenAmount;

    setTripPrice(sum);
  }

  return (
    <div className="container-fluid">
      <header className="row navbar navbar-expand-full navbar-light bg-info text-center p-2">
        <a
          className="col text-white link-underline link-underline-opacity-0"
          href=""
        >
          Wczasy
        </a>

        <a
          className="col text-white link-underline link-underline-opacity-0"
          href=""
        >
          Wycieczki
        </a>

        <a
          className="col text-white link-underline link-underline-opacity-0"
          href=""
        >
          All inclusive
        </a>
      </header>

      <div className="row">
        <div className="col text-center">
          <h3 className="text-dark font-weight-bold">
            Twój cel wyprawy
          </h3>

          <form
            className="d-flex flex-column align-items-center p-4 m-4"
            onSubmit={countTripPrice}
          >
            <label htmlFor="place">Miejsce wycieczki</label>

            <input
              id="place"
              type="number"
              min="1"
              max={places.length}
              value={place}
              onChange={(event) => setPlace(event.target.value)}
              placeholder="wpisz numer wycieczki"
            />

            <label htmlFor="adults">Ile dorosłych:</label>

            <input
              id="adults"
              type="number"
              min="0"
              value={adults}
              onChange={(event) => setAdults(event.target.value)}
              placeholder="l. osób dorosłych"
            />

            <label htmlFor="children">Ile dzieci:</label>

            <input
              id="children"
              type="number"
              min="0"
              value={children}
              onChange={(event) => setChildren(event.target.value)}
              placeholder="l. dzieci"
            />

            <label htmlFor="departure">Data wyjazdu:</label>

            <input
              id="departure"
              type="date"
              value={tripDate}
              onChange={(event) => setTripDate(event.target.value)}
            />

            <input type="submit" value="Symulacja ceny" />
          </form>

          <h4 className="text-dark font-weight-bold">
            Koszt wycieczki:{' '}
            {tripPrice !== null
              ? tripPrice.toLocaleString('pl-PL', {
                  style: 'currency',
                  currency: 'PLN',
                })
              : '—'}
          </h4>
        </div>

        <div className="col">
          <Places />
        </div>
      </div>
    </div>
  );
}

export default App;
