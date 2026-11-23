export default function LifeScoreCard({ viability, status }: { viability?: number, status?: string }) {
  const isHealthy = viability !== undefined && viability > 70;
  const isWarning = viability !== undefined && viability <= 70 && viability > 40;
  
  const displayViability = viability !== undefined ? `${viability}%` : '--%';
  const displayStatus = status || 'AWAITING SCAN';

  return (
    <div className="flex flex-col h-full">
      <h2 className="text-xs font-bold text-gray-500 uppercase tracking-widest mb-4">Board Viability Index</h2>
      
      <div className="flex-1 flex flex-col justify-center">
        <div className="flex justify-between items-end mb-2">
          <span className="text-4xl font-bold text-gray-200">{displayViability}</span>
          <span className={`text-[10px] font-bold px-2 py-1 rounded border uppercase tracking-wider ${
            viability === undefined ? 'bg-gray-800/50 border-gray-700 text-gray-500' :
            isHealthy ? 'bg-emerald-500/10 border-emerald-500/20 text-emerald-400' : 
            isWarning ? 'bg-amber-500/10 border-amber-500/20 text-amber-400' : 
            'bg-red-500/10 border-red-500/20 text-red-400'
          }`}>
            {displayStatus}
          </span>
        </div>
        
        <div className="w-full h-2 bg-gray-800 rounded-full overflow-hidden mb-4">
          <div 
            className={`h-full transition-all duration-1000 ${viability === undefined ? 'bg-transparent' : isHealthy ? 'bg-emerald-500/80' : isWarning ? 'bg-amber-500/80' : 'bg-red-500/80'}`}
            style={{ width: viability !== undefined ? `${viability}%` : '0%' }}
          ></div>
        </div>
        
        <p className="text-[11px] text-gray-500 leading-relaxed">
          Based on aggregate YOLO component detection confidences and logical path analysis. 
          Values above 70% represent economically viable repurposing targets.
        </p>
      </div>
    </div>
  );
}
