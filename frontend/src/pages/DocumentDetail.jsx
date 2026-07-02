import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getDocument, askQuestion } from '../api/documents';
import StatusBadge from '../components/StatusBadge';

export default function DocumentDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [doc, setDoc] = useState(null);
  const [question, setQuestion] = useState('');
  const [answer, setAnswer] = useState('');
  const [asking, setAsking] = useState(false);

  const fetchDoc = async () => {
    const data = await getDocument(id);
    setDoc(data);
  };

  useEffect(() => {
    fetchDoc();
    const interval = setInterval(fetchDoc, 5000);
    return () => clearInterval(interval);
  }, [id]);

  const handleAsk = async () => {
    if (!question.trim()) return;
    setAsking(true);
    setAnswer('');
    try {
      const result = await askQuestion(id, question);
      setAnswer(result.answer);
    } catch (err) {
      setAnswer('❌ Could not get answer. Make sure document is completed.');
    }
    setAsking(false);
  };

  if (!doc) return <p style={{ color: '#fff', textAlign: 'center', marginTop: '40px' }}>Loading...</p>;

  return (
    <div style={{ minHeight: '100vh', background: '#13131f', padding: '40px 20px' }}>
      <div style={{ maxWidth: '900px', margin: '0 auto' }}>

        <button onClick={() => navigate('/')} style={{
          background: '#2d2d44', color: '#fff', border: 'none',
          borderRadius: '8px', padding: '10px 20px', cursor: 'pointer', marginBottom: '24px'
        }}>← Back</button>

        <div style={{ background: '#1e1e2e', borderRadius: '12px', padding: '30px', marginBottom: '24px' }}>
          <h2 style={{ color: '#fff', margin: '0 0 12px 0' }}>📄 {doc.filename}</h2>
          <StatusBadge status={doc.status} />
          <p style={{ color: '#888', fontSize: '13px', marginTop: '8px' }}>
            Uploaded: {new Date(doc.created_at).toLocaleString()}
          </p>
        </div>

        {doc.summary && (
          <div style={{ background: '#1e1e2e', borderRadius: '12px', padding: '24px', marginBottom: '20px' }}>
            <h3 style={{ color: '#6c63ff', margin: '0 0 12px 0' }}>📝 Summary</h3>
            <p style={{ color: '#ccc', lineHeight: '1.7' }}>{doc.summary}</p>
          </div>
        )}

        {doc.key_points?.length > 0 && (
          <div style={{ background: '#1e1e2e', borderRadius: '12px', padding: '24px', marginBottom: '20px' }}>
            <h3 style={{ color: '#6c63ff', margin: '0 0 12px 0' }}>🔑 Key Points</h3>
            <ul style={{ color: '#ccc', lineHeight: '2', paddingLeft: '20px' }}>
              {doc.key_points.map((point, i) => <li key={i}>{point}</li>)}
            </ul>
          </div>
        )}

        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', marginBottom: '20px' }}>
          {doc.keywords?.length > 0 && (
            <div style={{ background: '#1e1e2e', borderRadius: '12px', padding: '24px' }}>
              <h3 style={{ color: '#6c63ff', margin: '0 0 12px 0' }}>🏷️ Keywords</h3>
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
                {doc.keywords.map((kw, i) => (
                  <span key={i} style={{
                    background: '#2d2d44', color: '#aaa',
                    padding: '4px 10px', borderRadius: '20px', fontSize: '13px'
                  }}>{kw}</span>
                ))}
              </div>
            </div>
          )}

          {doc.people_mentioned?.length > 0 && (
            <div style={{ background: '#1e1e2e', borderRadius: '12px', padding: '24px' }}>
              <h3 style={{ color: '#6c63ff', margin: '0 0 12px 0' }}>👥 People Mentioned</h3>
              <ul style={{ color: '#ccc', lineHeight: '2', paddingLeft: '20px' }}>
                {doc.people_mentioned.map((p, i) => <li key={i}>{p}</li>)}
              </ul>
            </div>
          )}
        </div>

        {doc.important_dates?.length > 0 && (
          <div style={{ background: '#1e1e2e', borderRadius: '12px', padding: '24px', marginBottom: '20px' }}>
            <h3 style={{ color: '#6c63ff', margin: '0 0 12px 0' }}>📅 Important Dates</h3>
            <ul style={{ color: '#ccc', lineHeight: '2', paddingLeft: '20px' }}>
              {doc.important_dates.map((d, i) => <li key={i}>{d}</li>)}
            </ul>
          </div>
        )}

        {doc.status === 'completed' && (
          <div style={{ background: '#1e1e2e', borderRadius: '12px', padding: '24px' }}>
            <h3 style={{ color: '#6c63ff', margin: '0 0 16px 0' }}>💬 Ask a Question</h3>
            <div style={{ display: 'flex', gap: '12px', marginBottom: '16px' }}>
              <input
                type="text"
                placeholder="Ask anything about this document..."
                value={question}
                onChange={e => setQuestion(e.target.value)}
                onKeyDown={e => e.key === 'Enter' && handleAsk()}
                style={{
                  flex: 1, padding: '12px 16px', borderRadius: '8px',
                  border: '1px solid #2d2d44', background: '#13131f',
                  color: '#fff', fontSize: '14px',
                }}
              />
              <button onClick={handleAsk} disabled={asking} style={{
                background: asking ? '#555' : '#6c63ff',
                color: 'white', border: 'none', borderRadius: '8px',
                padding: '12px 20px', cursor: asking ? 'not-allowed' : 'pointer',
              }}>
                {asking ? 'Thinking...' : 'Ask'}
              </button>
            </div>
            {answer && (
              <div style={{ background: '#13131f', borderRadius: '8px', padding: '16px' }}>
                <p style={{ color: '#2ecc71', margin: '0 0 8px 0', fontWeight: 'bold' }}>Answer:</p>
                <p style={{ color: '#ccc', lineHeight: '1.7', margin: 0 }}>{answer}</p>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}