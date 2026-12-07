import { memo } from 'react';

const places = [
  { number: 1, name: 'Malbork', price: 2000, image: '/images/malbork.png' },
  { number: 2, name: 'Gdańsk', price: 2100, image: '/images/gdansk.png' },
  { number: 3, name: 'Gdynia', price: 3250, image: '/images/gdynia.png' },
  { number: 4, name: 'Rzym', price: 4500, image: '/images/rzym.png' },
];

const Places = () => (
  <div>
    <h2>Places</h2>

    {places.map((place) => (
      <div key={place.number}>
        <h3>{place.name}</h3>
        <p>Cena: {place.price}</p>
        <img src={place.image} alt={place.name} width={170} height={100} />
      </div>
    ))}
  </div>
);

export default memo(Places);
