import React, { useState } from 'react';
import ArenaMap from '../components/ArenaMap';
import VideoPlayer from '../components/VideoPlayer';

export default function Dashboard() {
  const [selectedRobotId, setSelectedRobotId] = useState<number | null>(null);

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif', background: '#0f172a', color: '#f8fafc', minHeight: '100vh' }}>
      <h1>Dual-Arm Swarm Robotics Observation Platform</h1>
      <p>Target Tracked: {selectedRobotId !== null ? `Robot #${selectedRobotId}` : 'None (Idle)'}</p>
      
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', marginTop: '20px' }}>
        <div style={{ background: '#1e293b', padding: '16px', borderRadius: '8px' }}>
          <h2>Live Arena Tracking</h2>
          <ArenaMap onSelectRobot={setSelectedRobotId} />
        </div>
        
        <div style={{ background: '#1e293b', padding: '16px', borderRadius: '8px' }}>
          <h2>End-Effector Inspection Feed</h2>
          <VideoPlayer />
        </div>
      </div>
    </div>
  );
}
