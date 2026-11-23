import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Activity, Cpu, CircuitBoard } from 'lucide-react';

export default function HeroSection() {
  return (
    <section className="relative pt-32 pb-20 overflow-hidden">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div className="text-center max-w-4xl mx-auto">
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="inline-block bg-primary/10 border border-primary/30 text-primary px-4 py-1.5 rounded-full text-sm font-mono tracking-widest mb-6"
          >
            ELECTRONIC RESURRECTION INITIATIVE
          </motion.div>
          
          <motion.h1 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.1 }}
            className="text-5xl md:text-7xl font-bold tracking-tight mb-8 leading-tight font-sans text-white drop-shadow-lg"
          >
            Don't declare electronics dead.<br/>
            <span className="text-primary bg-clip-text text-transparent bg-gradient-to-r from-primary via-white to-ai drop-shadow-none">Give them a second opinion.</span>
          </motion.h1>
          <motion.p 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.2 }}
            className="text-xl text-gray-400 mb-12 max-w-2xl mx-auto leading-relaxed"
          >
            RE:BOOT is the intelligence layer bridging electronic failure and second-life recovery. Treat every circuit like a patient waiting for diagnosis.
          </motion.p>
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.4 }}
            className="flex flex-col sm:flex-row justify-center gap-6"
          >
            <Link 
              to="/analysis" 
              className="bg-primary text-black font-mono tracking-widest font-bold px-8 py-4 rounded hover:bg-white hover:text-black transition-all hover:scale-105 active:scale-95 shadow-[0_0_20px_rgba(57,255,136,0.4)] hover:shadow-[0_0_40px_rgba(57,255,136,0.6)] flex items-center justify-center gap-2"
            >
              <Activity className="w-5 h-5" />
              ENTER DIAGNOSTIC CENTER
            </Link>
          </motion.div>
        </div>

        {/* High-Tech Triage Sequence Placeholder */}
        <motion.div 
          initial={{ opacity: 0, scale: 0.95, y: 40 }}
          animate={{ opacity: 1, scale: 1, y: 0 }}
          transition={{ duration: 1, delay: 0.6 }}
          className="mt-24 relative h-[300px] md:h-[400px] w-full max-w-6xl mx-auto border border-gray-800 bg-black/50 overflow-hidden flex items-center justify-between px-4 md:px-12 font-mono group"
        >
          {/* Grid background */}
          <div className="absolute inset-0 bg-[linear-gradient(to_right,#ffffff05_1px,transparent_1px),linear-gradient(to_bottom,#ffffff05_1px,transparent_1px)] bg-[size:20px_20px] pointer-events-none"></div>

          {/* Scanning laser effect overlay */}
          <div className="absolute top-0 left-0 w-full h-0.5 bg-primary/30 shadow-[0_0_10px_#39FF88] animate-[scan-line_4s_linear_infinite] z-0 pointer-events-none opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>

          {/* Damaged PCB side */}
          <div className="flex flex-col items-center opacity-70 z-10 w-1/3 group-hover:opacity-100 transition-opacity duration-500">
            <CircuitBoard className="w-16 h-16 md:w-20 md:h-20 text-gray-600 mb-6 group-hover:text-medical transition-colors duration-500" />
            <div className="space-y-2 text-center w-full max-w-[200px] hidden sm:block">
              <div className="text-medical text-[10px] md:text-xs flex justify-between px-2 md:px-4 border-b border-gray-800 pb-1"><span>LDO:</span> <span className="animate-pulse">DEAD</span></div>
              <div className="text-gray-500 text-[10px] md:text-xs flex justify-between px-2 md:px-4 border-b border-gray-800 pb-1"><span>MCU:</span> <span>UNK</span></div>
              <div className="text-gray-500 text-[10px] md:text-xs flex justify-between px-2 md:px-4 border-b border-gray-800 pb-1"><span>HDR:</span> <span>UNK</span></div>
            </div>
            <span className="text-gray-500 text-[9px] md:text-[10px] tracking-widest mt-4 bg-gray-900 px-2 py-1 rounded border border-gray-800 text-center">STAGE 1: ADMISSION</span>
          </div>
          
          {/* AI Processing Line */}
          <div className="flex-1 flex justify-center items-center relative h-full">
            <div className="absolute inset-0 flex items-center justify-center w-full">
              <div className="w-full h-px bg-gray-800 relative overflow-hidden">
                <div className="absolute top-0 left-0 h-full w-1/2 bg-gradient-to-r from-transparent via-ai to-transparent animate-[scan-line_1.5s_linear_infinite] group-hover:via-white transition-colors duration-300" style={{ transform: 'rotate(90deg)' }}></div>
              </div>
            </div>
            <div className="bg-black border border-ai/50 p-4 rounded-full z-10 shadow-[0_0_30px_rgba(63,169,245,0.2)] group-hover:shadow-[0_0_50px_rgba(63,169,245,0.6)] group-hover:scale-110 transition-all duration-500">
               <Activity className="w-8 h-8 md:w-10 md:h-10 text-ai animate-pulse group-hover:text-white transition-colors" />
            </div>
          </div>

          {/* Revived PCB side */}
          <div className="flex flex-col items-center z-10 w-1/3">
            <Cpu className="w-16 h-16 md:w-20 md:h-20 text-primary mb-6 drop-shadow-[0_0_10px_rgba(57,255,136,0.3)] group-hover:drop-shadow-[0_0_30px_rgba(57,255,136,0.8)] transition-all duration-500" />
            <div className="space-y-2 text-center w-full max-w-[200px] hidden sm:block">
              <div className="text-medical text-[10px] md:text-xs flex justify-between px-2 md:px-4 border-b border-gray-800 pb-1"><span>LDO:</span> <span>ISOLATED</span></div>
              <div className="text-primary text-[10px] md:text-xs flex justify-between px-2 md:px-4 border-b border-gray-800 pb-1"><span>MCU:</span> <span>HEALTHY</span></div>
              <div className="text-primary text-[10px] md:text-xs flex justify-between px-2 md:px-4 border-b border-gray-800 pb-1"><span>HDR:</span> <span>RECOVERED</span></div>
            </div>
            <span className="text-primary text-[9px] md:text-[10px] tracking-widest mt-4 bg-primary/10 px-2 py-1 rounded border border-primary/30 text-center">STAGE 3: REPURPOSE</span>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
