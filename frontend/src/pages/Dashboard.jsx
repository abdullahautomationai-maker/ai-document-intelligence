import { useState, useEffect } from 'react';
import { listDocuments } from '../api/documents';
import DocumentCard from '../components/DocumentCard';
import UploadForm from '../components/UploadForm';

export default function Dashboard() {
  const [documents, setDocuments] = useState([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);

  const fetchDocuments = async () => {
    setLoading(true);
    const docs = await listDocuments(search);
    setDocuments(docs);
    setLoading(false);
  };

  useEffect(() => {
    fetchDocuments();
    const interval = setInterval(fetchDocuments, 5000);
    return () => clearInterval(interval);
  }, [search]);

  return (
    <div style={{ minHeight: '100vh', background: '#13131f', padding: '40px 20px' }}>
      <div style={{ maxWidth: '900px', margin: '0 auto' }}>

        <div style={{ textAlign: 'center', marginBottom: '40px' }}>
          <h1 style={{ color: '#fff', fontSize: '32px', margin: '0 0 8px 0' }}>
            🧠 AI Document Intelligence
          </h1>
          <p style={{ color: '#888' }}>Upload PDFs and get AI-powered summaries, insights, and Q&A</p>
        </div>

        <UploadForm onUpload={fetchDocuments} />

        <div style={{ display: 'flex', gap: '12px', marginBottom: '24px' }}>
          <input
            type="text"
            placeholder="🔍 Search documents..."
            value={search}
            onChange={e => setSearch(e.target.value)}
            style={{
              flex: 1,
              padding: '12px 16px',
              borderRadius: '8px',
              border: '1px solid #2d2d44',
              background: '#1e1e2e',
              color: '#fff',
              fontSize: '14px',
            }}
          />
          <button onClick={fetchDocuments} style={{
            background: '#6c63ff',
            color: 'white',
            border: 'none',
            borderRadius: '8px',
            padding: '12px 20px',
            cursor: 'pointer',
          }}>Refresh</button>
        </div>

        {loading ? (
          <p style={{ color: '#888', textAlign: 'center' }}>Loading...</p>
        ) : documents.length === 0 ? (
          <p style={{ color: '#888', textAlign: 'center' }}>No documents found. Upload a PDF to get started!</p>
        ) : (
          documents.map(doc => (
            <DocumentCard key={doc.id} doc={doc} onDelete={fetchDocuments} />
          ))
        )}
      </div>
    </div>
  );
}