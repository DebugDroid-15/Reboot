import { AlertTriangle, ZapOff, CheckCircle2 } from 'lucide-react';

export default function DiagnosisPanel() {
  return (
    <section className="font-mono h-full flex flex-col">
      <h2 className="text-xl font-bold text-gray-500 uppercase tracking-widest mb-8 flex items-center gap-3">
        <span className="w-3 h-3 bg-[#FF5252] rounded-sm"></span>
        ELECTRONIC MEDICAL REPORT
      </h2>

      <div className="border border-gray-800 bg-[#050814]/80 rounded-xl p-8 relative flex-1">
        <div className="absolute top-0 right-0 w-8 h-8 border-t-2 border-r-2 border-gray-600 opacity-50"></div>

        <div className="mb-8">
          <span className="text-gray-500 text-xs uppercase tracking-widest block mb-2">PRIMARY CONDITION:</span>
          <div className="text-[#FF5252] font-bold text-xl uppercase tracking-wider">
            Power Regulation Failure
          </div>
        </div>

        <div className="mb-8">
          <span className="text-gray-500 text-xs uppercase tracking-widest block mb-3">ANOMALIES:</span>
          <ul className="space-y-3">
            <li className="flex items-center gap-3 bg-[#FF5252]/10 border border-[#FF5252]/20 p-3 rounded text-sm text-[#FF5252]">
              <ZapOff className="w-4 h-4" />
              <span className="font-bold tracking-widest">ERR_VREG_THERMAL</span>
            </li>
            <li className="flex items-center gap-3 bg-[#FFC107]/10 border border-[#FFC107]/20 p-3 rounded text-sm text-[#FFC107]">
              <AlertTriangle className="w-4 h-4" />
              <span className="font-bold tracking-widest">WARN_I2C_TIMEOUT</span>
            </li>
          </ul>
        </div>

        <div>
          <span className="text-gray-500 text-xs uppercase tracking-widest block mb-3 border-b border-gray-800 pb-2">AI EXPLANATION:</span>
          <p className="text-gray-300 text-sm leading-relaxed mb-6 italic">
            "Voltage regulator shows abnormal thermal behaviour and unstable output voltage. MCU and communication subsystem remain functional."
          </p>

          <span className="text-[#00BFFF] text-[10px] uppercase tracking-widest block mb-3 font-bold">WHY AI THINKS THIS:</span>
          <ul className="space-y-2 text-xs text-gray-400">
            <li className="flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-[#39FF88]" />
              Thermal hotspot detected
            </li>
            <li className="flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-[#39FF88]" />
              Voltage deviation detected
            </li>
            <li className="flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-[#39FF88]" />
              Component damage visible
            </li>
          </ul>
        </div>

      </div>
    </section>
  );
}
