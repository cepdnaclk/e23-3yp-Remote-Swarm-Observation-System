import React from 'react';

interface ArenaMapProps {
  onSelectRobot: (id: number) => void;
}

export default function ArenaMap({ onSelectRobot }: ArenaMapProps) {
  return (
    <div style={{ border: '2px solid #334155', height: '300px', position: 'relative', borderRadius: '4px', background: '#020617' }}>
      <div style={{ position: 'absolute', top: 10, left: 10, color: '#94a3b8' }}>
        Zone A (Arm 1) | Overlap Zone | Zone B (Arm 2)
      </div>
      <button 
        style={{ position: 'absolute', top: '50%', left: '30%', padding: '8px 16px', background: '#3b82f6', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }}
        onClick={() => onSelectRobot(5)}
      >
        Track Robot #5
      </button>
    </div>
  );
}
