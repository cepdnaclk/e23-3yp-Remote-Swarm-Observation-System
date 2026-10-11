import { useEffect, useRef } from 'react';

export function useWebRTC(signalingUrl: string) {
  const peerConnection = useRef<RTCPeerConnection | null>(null);

  useEffect(() => {
    // WebRTC connection logic
    return () => {
      peerConnection.current?.close();
    };
  }, [signalingUrl]);

  return { peerConnection };
}
