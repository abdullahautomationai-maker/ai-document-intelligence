import { useState } from 'react';
import { uploadDocument } from '../api/documents';

export default function UploadForm({ onUpload }) {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [message, setMessage] = useState('');

  const handleUpload = async () => {
    if (!file) return;
    setUploading(true);
    setMessage('');
    try {
      const result = await uploadDocument(file);
      setMessage(`✅ Uploaded! Document ID: ${result.document_id} — Processing started...`);
      setFile(null);
      onUpload();
    } catch (err) {
      setMessage('❌ Upload failed. Only PDF files are allowed.');
    }
    setUploading(false);
  };

  return (
    <div style={{
      background: '#1e1e2e',
      border: '2px dashed #4a4a6a',
      borderRadius: '12px',
      padding: '30px',
      textAlign: 'center',
      marginBottom: '30px',
    }}>
      <h2 style={{ color: '#fff', marginBottom: '16px' }}>📤 Upload PDF Document</h2>
      <input
        type="file"
        accept=".pdf"
        onChange={e => setFile(e.target.files[0])}
        style={{ color: '#aaa', marginBottom: '16px', display: 'block', margin: '0 auto 16px' }}
      />
      <button onClick={handleUpload} disabled={!file || uploading} style={{
        background: uploading ? '#555' : '#6c63ff',
        color: 'white',
        border: 'none',
        borderRadius: '8px',
        padding: '12px 28px',
        fontSize: '15px',
        cursor: file && !uploading ? 'pointer' : 'not-allowed',
      }}>
        {uploading ? 'Uploading...' : 'Upload & Process'}
      </button>
      {message && <p style={{ color: '#2ecc71', marginTop: '12px' }}>{message}</p>}
    </div>
  );
}