import { useEffect, useState } from 'react';
import { getSecondLife } from '../services/api';
import type { SecondLifeRecommendation } from '../services/types';
import { ArrowRight } from 'lucide-react';

export default function SecondLifeCard({ boardId }: { boardId?: string }) {
  const [recommendation, setRecommendation] = useState<SecondLifeRecommendation | null>(null);

  useEffect(() => {
    if (boardId) {
      getSecondLife(boardId).then(setRecommendation).catch(console.error);
    } else {
      setRecommendation(null);
    }
  }, [boardId]);

  return (
    <div className="flex flex-col h-full">
      <h2 className="text-xs font-bold text-gray-500 uppercase tracking-widest mb-4">Routing Directive</h2>
      
      <div className="flex-1 flex flex-col justify-center">
        <div className="flex items-center gap-4 mb-4 bg-[#161a22] p-4 rounded border border-gray-800/50">
          <div className="flex-1 text-center">
            <div className="text-[10px] text-gray-500 uppercase tracking-widest mb-1.5">Detected Profile</div>
            <div className="font-medium text-gray-300 text-sm truncate" title={recommendation?.recommendation}>{recommendation?.recommendation || '---'}</div>
          </div>
          <ArrowRight className="w-4 h-4 text-gray-600 shrink-0" />
          <div className="flex-1 text-center">
            <div className="text-[10px] text-blue-400 font-bold uppercase tracking-widest mb-1.5">Target App</div>
            <div className="font-medium text-gray-100 text-sm truncate" title={recommendation?.alternative}>{recommendation?.alternative || '---'}</div>
          </div>
        </div>

        <div className="flex justify-between items-center text-sm mb-3">
          <span className="text-gray-500 text-xs">Match Confidence:</span>
          <span className="font-mono text-emerald-400 text-xs">{recommendation ? `${recommendation.compatibility}%` : '--%'}</span>
        </div>
        
        <div className="mt-2 pt-3 border-t border-gray-800/50">
          <span className="text-[10px] text-gray-600 uppercase tracking-widest mb-2 block">Secondary Options:</span>
          <div className="flex flex-wrap gap-2">
            {recommendation ? recommendation.recoveredCapabilities.map((alt, i) => (
              <span key={i} className="bg-gray-800 text-gray-400 px-2 py-1 rounded text-[10px]">{alt}</span>
            )) : (
              <span className="text-gray-600 text-xs italic">Awaiting scan...</span>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
