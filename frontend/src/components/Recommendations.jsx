import React, { useEffect, useState } from 'react';
import axios from 'axios';

const BACKEND = process.env.REACT_APP_BACKEND_URL || 'http://localhost:8000';

export default function Recommendations({ userId }) {
  const [recs, setRecs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function fetchRecs() {
      setLoading(true);
      setError(null);
      try {
        const res = await axios.get(`${BACKEND}/recommendations/${userId}`);
        setRecs(res.data);
      } catch (err) {
        setError(err.message || 'Failed to fetch');
      } finally {
        setLoading(false);
      }
    }
    if (userId) fetchRecs();
  }, [userId]);

  if (loading) return <div>Loading recommendations...</div>;
  if (error) return <div>Error: {error}</div>;
  if (!recs.length) return <div>No recommendations found.</div>;

  return (
    <div style={{display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: 12}}>
      {recs.map(book => (
        <div key={book.id} style={{padding: 12, border: '1px solid #eee', borderRadius: 8}}>
          <h3 style={{margin: '6px 0'}}>{book.title}</h3>
          <p style={{margin: '6px 0', color: '#555'}}>{book.author}</p>
          <p style={{margin: '6px 0'}}>Rating: {book.avg_rating ?? '—'}</p>
        </div>
      ))}
    </div>
  );
}
