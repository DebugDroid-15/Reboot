export default function RecoveryInventory() {
  return (
    <section className="font-mono">
      <h2 className="text-xl font-bold text-gray-500 uppercase tracking-widest mb-8 flex items-center gap-3">
        <span className="w-3 h-3 bg-gray-500 rounded-sm"></span>
        SURVIVING COMPONENTS
      </h2>
      
      <div className="space-y-4">
        
        <div className="border border-[#39FF88]/30 bg-[#39FF88]/5 rounded-xl p-6">
          <span className="text-[#39FF88] text-[10px] uppercase tracking-widest block mb-3 font-bold border-b border-[#39FF88]/20 pb-2">RETAIN</span>
          <div className="flex justify-between items-center">
            <span className="text-white font-bold tracking-wider">ATmega328P</span>
            <span className="text-[#39FF88] text-xs">Healthy</span>
          </div>
        </div>

        <div className="border border-[#00BFFF]/30 bg-[#00BFFF]/5 rounded-xl p-6">
          <span className="text-[#00BFFF] text-[10px] uppercase tracking-widest block mb-3 font-bold border-b border-[#00BFFF]/20 pb-2">REUSE</span>
          <div className="flex justify-between items-center">
            <span className="text-white font-bold tracking-wider">Headers</span>
            <span className="text-[#00BFFF] text-xs">Healthy</span>
          </div>
        </div>

        <div className="border border-[#FFC107]/30 bg-[#FFC107]/5 rounded-xl p-6">
          <span className="text-[#FFC107] text-[10px] uppercase tracking-widest block mb-3 font-bold border-b border-[#FFC107]/20 pb-2">HARVEST</span>
          <div className="flex justify-between items-center">
            <span className="text-white font-bold tracking-wider">Passive Components</span>
            <span className="text-[#FFC107] text-xs">Recoverable</span>
          </div>
        </div>

      </div>
    </section>
  );
}
