import { useNavigate } from 'react-router-dom';
import StatusBadge from './StatusBadge';
import { deleteDocument } from '../api/documents';

export default function DocumentCard({ doc, onDelete }) {
  const navigate = useNavigate();

  const handleDelete = async (e) => {
    e.stopPropagation();
    if (window.confirm(`Delete "${doc.filename}"?`)) {
      await deleteDocument(doc.id);
      onDelete();
    }
  };

  return (
    <div onClick={() => navigate(`/documents/${doc.id}`)} style={{
      background: '#1e1e2e',
      border: '1px solid #2d2d44',
      borderRadius: '12px',
      padding: '20px',
      cursor: 'pointer',
      transition: 'transform 0.2s, box-shadow 0.2s',
      marginBottom: '16px',
    }}
      onMouseEnter={e => e.currentTarget.style.transform = 'translateY(-2px)'}
      onMouseLeave={e => e.currentTarget.style.transform = 'translateY(0)'}
    >
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h3 style={{ color: '#fff', margin: '0 0 8px 0', fontSize: '16px' }}>📄 {doc.filename}</h3>
          <StatusBadge status={doc.status} />
          <p style={{ color: '#888', fontSize: '12px', margin: '8px 0 0 0' }}>
            {new Date(doc.created_at).toLocaleString()}
          </p>
        </div>
        <button onClick={handleDelete} style={{
          background: '#e74c3c',
          color: 'white',
          border: 'none',
          borderRadius: '8px',
          padding: '8px 14px',
          cursor: 'pointer',
          fontSize: '13px',
        }}>🗑️ Delete</button>
      </div>
      {doc.summary && (
        <p style={{ color: '#aaa', fontSize: '13px', marginTop: '12px', lineHeight: '1.5' }}>
          {doc.summary.substring(0, 150)}...
        </p>
      )}
    </div>
  );
}