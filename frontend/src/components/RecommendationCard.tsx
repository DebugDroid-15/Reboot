import { Wrench, Check, Settings2 } from 'lucide-react';

export default function RecommendationCard() {
  return (
    <div className="border border-gray-800 bg-black/60 rounded-xl p-4 font-mono relative flex flex-col h-full">
      <div className="absolute top-0 right-0 w-3 h-3 border-t border-r border-gray-600"></div>

      <h3 className="flex-none font-bold text-[10px] mb-3 text-gray-400 uppercase tracking-widest flex items-center gap-1.5">
        <Settings2 className="w-3 h-3" />
        Action Directives
      </h3>
      
      <div className="flex-1 min-h-0 overflow-hidden">
        <ul className="space-y-2 h-full overflow-y-auto custom-scrollbar pr-1">
          <li className="flex items-start gap-2 bg-gray-900 border border-gray-800 p-2 rounded">
            <Wrench className="w-3 h-3 text-medical mt-0.5 shrink-0" />
            <div>
              <p className="font-bold text-medical text-[10px] uppercase tracking-wider mb-0.5 leading-none">REPLACE_LDO</p>
              <p className="text-[9px] text-gray-500 leading-tight">LM7805 showing thermal damage</p>
            </div>
          </li>
          <li className="flex items-start gap-2 bg-gray-900 border border-gray-800 p-2 rounded">
            <Check className="w-3 h-3 text-primary mt-0.5 shrink-0" />
            <div>
              <p className="font-bold text-primary text-[10px] uppercase tracking-wider mb-0.5 leading-none">RETAIN_MCU</p>
              <p className="text-[9px] text-gray-500 leading-tight">ATmega328P passes memory test</p>
            </div>
          </li>
        </ul>
      </div>
    </div>
  );
}
