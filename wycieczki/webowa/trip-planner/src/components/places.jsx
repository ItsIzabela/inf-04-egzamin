import { memo } from 'react';

const places = [
  { number: 1, name: 'Malbork', price: 2000, image: '/images/malbork.png' },
  { number: 2, name: 'Gdańsk', price: 2100, image: '/images/gdansk.png' },
  { number: 3, name: 'Gdynia', price: 3250, image: '/images/gdynia.png' },
  { number: 4, name: 'Rzym', price: 4500, image: '/images/rzym.png' },
];

const Places = () => (
  <div className='container'>
    <h2 className='text-center'>Places</h2>
    <div className="d-flex flex-column align-items-center">
    {places.map((place) => (
      <div key={place.number} className='col bg-info p-4 m-4 w-75 text-left rounded-pill'>
        <h3>{place.name}</h3>
        <p>Cena: {place.price}</p>
        <img src={place.image} alt={place.name} width={170} height={100} />
      </div>
    ))}
    </div>
  </div>
);

export default memo(Places);
