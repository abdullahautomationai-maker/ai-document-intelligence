const statusColors = {
  queued: '#f39c12',
  extracting_text: '#3498db',
  generating_summary: '#9b59b6',
  generating_keypoints: '#1abc9c',
  completed: '#2ecc71',
  failed: '#e74c3c',
};

const statusLabels = {
  queued: '⏳ Queued',
  extracting_text: '📄 Extracting Text',
  generating_summary: '🤖 Generating Summary',
  generating_keypoints: '🔍 Generating Key Points',
  completed: '✅ Completed',
  failed: '❌ Failed',
};

export default function StatusBadge({ status }) {
  return (
    <span style={{
      backgroundColor: statusColors[status] || '#95a5a6',
      color: 'white',
      padding: '4px 12px',
      borderRadius: '20px',
      fontSize: '13px',
      fontWeight: 'bold',
    }}>
      {statusLabels[status] || status}
    </span>
  );
}