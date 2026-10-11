import { useEffect, useState } from 'react';

export function useTelemetryWebSocket(wsUrl: string) {
  const [telemetry, setTelemetry] = useState<any>(null);

  useEffect(() => {
    const ws = new WebSocket(wsUrl);
    ws.onmessage = (event) => {
      setTelemetry(JSON.parse(event.data));
    };
    return () => ws.close();
  }, [wsUrl]);

  return telemetry;
}
