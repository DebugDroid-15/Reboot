import { Target } from 'lucide-react';
import { motion } from 'framer-motion';

export default function SDGImpact() {
  const sdgs = [
    { title: "SDG 12", name: "RESPONSIBLE_CONSUMPTION", value: "84%", color: "text-yellow-500", border: "border-yellow-500", bg: "bg-yellow-500", glow: "hover:shadow-[0_0_40px_rgba(234,179,8,0.15)] hover:border-yellow-500/50" },
    { title: "SDG 09", name: "INDUSTRY_INNOVATION", value: "92%", color: "text-orange-500", border: "border-orange-500", bg: "bg-orange-500", glow: "hover:shadow-[0_0_40px_rgba(249,115,22,0.15)] hover:border-orange-500/50" },
    { title: "SDG 13", name: "CLIMATE_ACTION", value: "76%", color: "text-green-500", border: "border-green-500", bg: "bg-green-500", glow: "hover:shadow-[0_0_40px_rgba(34,197,94,0.15)] hover:border-green-500/50" },
    { title: "SDG 04", name: "QUALITY_EDUCATION", value: "65%", color: "text-blue-500", border: "border-blue-500", bg: "bg-blue-500", glow: "hover:shadow-[0_0_40px_rgba(59,130,246,0.15)] hover:border-blue-500/50" },
  ];

  return (
    <section id="impact" className="py-24 bg-[#03060a] border-y border-gray-800 font-mono relative overflow-hidden">
      <div className="absolute top-0 right-0 w-64 h-64 bg-ai/5 blur-[100px] pointer-events-none"></div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="flex items-center gap-3 mb-12 border-b border-gray-800 pb-4"
        >
          <Target className="text-gray-500 w-6 h-6" />
          <h2 className="text-xl font-bold text-gray-300 uppercase tracking-widest">Global Telemetry Matrix</h2>
        </motion.div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {sdgs.map((sdg, index) => (
            <motion.div 
              initial={{ opacity: 0, scale: 0.95 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ duration: 0.4, delay: index * 0.1 }}
              key={index} 
              className={`bg-black border border-gray-800 rounded p-6 transition-all duration-500 relative group cursor-default ${sdg.glow}`}
            >
              <div className={`absolute top-0 left-0 w-2 h-2 border-t border-l border-gray-500 group-hover:${sdg.border} transition-colors`}></div>
              <div className={`absolute bottom-0 right-0 w-2 h-2 border-b border-r border-gray-500 group-hover:${sdg.border} transition-colors`}></div>

              <div className="flex justify-between items-end mb-6">
                <h3 className={`text-2xl font-bold ${sdg.color} tracking-tighter`}>{sdg.title}</h3>
                <span className="text-3xl font-light text-white drop-shadow-[0_0_10px_rgba(255,255,255,0.3)] group-hover:scale-110 transition-transform origin-right">{sdg.value}</span>
              </div>
              
              <p className="text-[10px] text-gray-500 mb-3 tracking-widest uppercase truncate group-hover:text-gray-300 transition-colors">{sdg.name}</p>
              
              <div className="w-full h-1 bg-gray-900 overflow-hidden relative">
                 <motion.div 
                   initial={{ width: "0%" }}
                   whileInView={{ width: sdg.value }}
                   viewport={{ once: true }}
                   transition={{ duration: 1, delay: 0.5 + (index * 0.1) }}
                   className={`absolute top-0 left-0 h-full ${sdg.bg} shadow-[0_0_10px_currentColor]`}
                 ></motion.div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
