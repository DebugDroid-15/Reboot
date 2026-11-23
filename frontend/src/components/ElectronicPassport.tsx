import { Cpu, Activity } from 'lucide-react';

export default function ElectronicPassport() {
  return (
    <section className="border border-gray-800 bg-[#050814]/80 p-6 md:p-8 rounded-xl font-mono relative overflow-hidden">
      <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-[#050814] via-[#00BFFF]/50 to-[#050814]"></div>
      
      <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-6">
        
        <div className="flex items-center gap-6">
          <div className="w-16 h-16 rounded-lg bg-black border border-gray-700 flex items-center justify-center shadow-[0_0_20px_rgba(0,191,255,0.15)]">
            <Cpu className="w-8 h-8 text-[#00BFFF]" />
          </div>
          <div>
            <h2 className="text-sm font-bold text-gray-500 uppercase tracking-widest mb-1">ELECTRONIC PATIENT PROFILE</h2>
            <div className="text-xl md:text-2xl font-bold text-white uppercase tracking-wider">Arduino Nano Expansion</div>
          </div>
        </div>

        <div className="flex-1 w-full md:w-auto overflow-hidden px-4 hidden lg:block">
           <div className="w-full h-[60px] relative flex items-center">
             <div className="absolute inset-0 bg-[linear-gradient(to_right,#ffffff05_1px,transparent_1px),linear-gradient(to_bottom,#ffffff05_1px,transparent_1px)] bg-[size:10px_10px]"></div>
             {/* Fake heartbeat SVG */}
             <svg className="w-full h-12 text-[#39FF88] opacity-70 drop-shadow-[0_0_5px_#39FF88]" viewBox="0 0 500 50" preserveAspectRatio="none">
               <polyline 
                 points="0,25 50,25 60,10 70,40 80,25 150,25 160,5 170,45 180,25 250,25 260,15 270,35 280,25 350,25 360,5 370,45 380,25 450,25 460,10 470,40 480,25 500,25" 
                 fill="none" 
                 stroke="currentColor" 
                 strokeWidth="1.5" 
                 strokeLinejoin="round"
                 strokeLinecap="round"
                 className="animate-[dash_3s_linear_infinite]"
                 style={{ strokeDasharray: 500, strokeDashoffset: 500 }}
               />
               <style>
                 {`@keyframes dash { to { stroke-dashoffset: 0; } }`}
               </style>
             </svg>
           </div>
        </div>

        <div className="grid grid-cols-2 md:grid-cols-1 gap-4 md:gap-2 text-[10px] uppercase tracking-widest whitespace-nowrap">
          <div className="flex justify-between gap-4">
            <span className="text-gray-500">DEVICE ID:</span>
            <span className="text-white">RB-0x9A4F2</span>
          </div>
          <div className="flex justify-between gap-4">
            <span className="text-gray-500">ARCHITECTURE:</span>
            <span className="text-white">8-bit AVR ATmega328P</span>
          </div>
          <div className="flex justify-between gap-4">
            <span className="text-gray-500">ADMISSION:</span>
            <span className="text-white">{new Date().toISOString().substring(11, 19)} UTC</span>
          </div>
          <div className="flex justify-between gap-4 border-t border-gray-800 pt-2 mt-1">
            <span className="text-gray-500">STATUS:</span>
            <span className="text-[#FFC107] font-bold flex items-center gap-1.5">
              <Activity className="w-3 h-3" />
              CRITICAL RECOVERABLE
            </span>
          </div>
        </div>
      </div>
    </section>
  );
}
