import { useEffect, useState, useRef } from 'react';
import { WS_BASE_URL } from '../services/api';

interface DiagnosisLog {
  timestamp: string;
  level: 'info' | 'success' | 'warn' | 'error';
  message: string;
}

export default function TelemetryLog({ isScanning, scanComplete }: { isScanning: boolean, scanComplete: boolean }) {
  const [logs, setLogs] = useState<DiagnosisLog[]>([]);
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (isScanning) {
      setLogs([{ timestamp: new Date().toISOString().substring(11, 23), level: 'info', message: 'System connected. Probing...' }]);
      
      const ws = new WebSocket(`${WS_BASE_URL}/api/telemetry/stream`);
      
      ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        setLogs(prev => [...prev, { ...data, timestamp: new Date().toISOString().substring(11, 23) }]);
      };
      
      ws.onerror = (err) => console.error("WebSocket error:", err);

      return () => ws.close();
    } else if (!scanComplete) {
      setLogs([]);
    }
  }, [isScanning, scanComplete]);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [logs]);

  return (
    <div className="h-full w-full bg-[#0a0c10] rounded border border-gray-800 p-4 font-mono text-[11px] flex flex-col overflow-hidden text-gray-400">
      <div className="flex-1 overflow-y-auto space-y-1.5 custom-scrollbar" ref={scrollRef}>
        {logs.length === 0 && <div className="text-gray-700 italic">Awaiting telemetry stream...</div>}
        {logs.map((log, i) => (
          <div key={i} className="flex gap-4 leading-tight">
            <span className="text-gray-600 shrink-0">{log.timestamp}</span>
            <span className={`w-12 shrink-0 uppercase tracking-wider
              ${log.level === 'info' ? 'text-blue-400/80' : ''}
              ${log.level === 'warn' ? 'text-amber-400/80' : ''}
              ${log.level === 'error' ? 'text-red-400/80' : ''}
              ${log.level === 'success' ? 'text-emerald-400/80' : ''}
            `}>
              [{log.level}]
            </span>
            <span className="break-all text-gray-300">{log.message}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
