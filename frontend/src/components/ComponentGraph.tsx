import { ArrowDown } from 'lucide-react';

export default function ComponentGraph() {
  return (
    <section className="font-mono">
      <h2 className="text-xl font-bold text-gray-500 uppercase tracking-widest mb-8 flex items-center gap-3">
        <span className="w-3 h-3 bg-[#00BFFF] rounded-sm"></span>
        CIRCUIT FUNCTIONAL MAP
      </h2>
      
      <div className="border border-gray-800 bg-[#050814]/80 rounded-xl p-8 md:p-12 relative overflow-hidden">
        <div className="absolute top-0 right-0 w-32 h-32 bg-[#FFC107]/5 blur-[80px]"></div>
        
        <div className="max-w-2xl mx-auto flex flex-col items-center">
          
          <div className="border border-[#39FF88]/30 bg-[#39FF88]/10 text-[#39FF88] px-8 py-3 rounded-lg font-bold tracking-widest uppercase w-full md:w-1/2 text-center">
            Power Input
          </div>
          <ArrowDown className="w-6 h-6 text-gray-600 my-4" />
          
          <div className="border border-[#FFC107]/50 bg-[#FFC107]/10 text-[#FFC107] px-8 py-3 rounded-lg font-bold tracking-widest uppercase w-full md:w-1/2 text-center shadow-[0_0_20px_rgba(255,193,7,0.2)] animate-pulse">
            Voltage Regulator
          </div>
          <ArrowDown className="w-6 h-6 text-[#FFC107] my-4" />
          
          <div className="border border-[#FFC107]/30 bg-[#FFC107]/5 text-[#FFC107] px-8 py-3 rounded-lg font-bold tracking-widest uppercase w-full md:w-1/2 text-center">
            Power Rail
          </div>
          
          <div className="flex gap-4 my-4 w-full justify-center">
            <ArrowDown className="w-6 h-6 text-[#FFC107] rotate-[30deg]" />
            <ArrowDown className="w-6 h-6 text-[#FFC107] -rotate-[30deg]" />
          </div>

          <div className="flex flex-col md:flex-row gap-6 w-full max-w-xl justify-center">
            <div className="border border-gray-700 bg-gray-900 text-gray-400 px-8 py-3 rounded-lg font-bold tracking-widest uppercase flex-1 text-center opacity-70 relative overflow-hidden">
              <div className="absolute inset-0 bg-[#FFC107]/5"></div>
              <span className="relative z-10">MCU</span>
              <p className="text-[9px] mt-2 text-[#FFC107] font-normal normal-case relative z-10">Affected by Power Rail</p>
            </div>
            <div className="border border-gray-700 bg-gray-900 text-gray-400 px-8 py-3 rounded-lg font-bold tracking-widest uppercase flex-1 text-center opacity-70 relative overflow-hidden">
              <div className="absolute inset-0 bg-[#FFC107]/5"></div>
              <span className="relative z-10">Sensors</span>
              <p className="text-[9px] mt-2 text-[#FFC107] font-normal normal-case relative z-10">Affected by Power Rail</p>
            </div>
          </div>

        </div>

        <div className="mt-12 bg-[#FFC107]/10 border border-[#FFC107]/20 p-6 rounded-lg text-sm max-w-2xl mx-auto">
          <p className="text-[#FFC107] font-bold mb-2 uppercase tracking-widest">Cascade Failure Analysis:</p>
          <ul className="list-disc list-inside space-y-2 text-gray-300">
            <li>Voltage regulator failure affects: <span className="text-[#FFC107]">Sensor stability</span></li>
            <li>Voltage regulator failure affects: <span className="text-[#FFC107]">MCU reliability</span></li>
          </ul>
        </div>
      </div>
    </section>
  );
}
