import React from 'react';
import Recommendations from './components/Recommendations';

function App(){
  const userId = 1;
  return (
    <div style={{padding: 20, fontFamily: 'Arial, sans-serif'}}>
      <h1>Personalized Book Recommendations</h1>
      <p>Demo user id: <strong>{userId}</strong></p>
      <Recommendations userId={userId} />
    </div>
  );
}

export default App;
