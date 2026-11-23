import { Terminal } from 'lucide-react';
import { motion } from 'framer-motion';

export default function ProcessTimeline() {
  const steps = [
    { num: "01", title: "OPTICAL_SCAN", desc: "Acquire high-res PCB imagery & thermal data", status: "DONE" },
    { num: "02", title: "DIGITAL_TWIN", desc: "Construct virtual circuit replica via AI", status: "DONE" },
    { num: "03", title: "LIFE_SCORE", desc: "Compute overall survivability metric", status: "ACTIVE" },
    { num: "04", title: "ACTION_PLAN", desc: "Generate component-level repair directives", status: "PENDING" },
    { num: "05", title: "REPURPOSE", desc: "Assign optimal second-life IoT profile", status: "PENDING" },
  ];

  return (
    <section id="how-it-works" className="py-24 relative bg-black font-mono">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="flex items-center gap-3 mb-16 border-b border-gray-800 pb-4"
        >
          <Terminal className="text-primary w-6 h-6" />
          <h2 className="text-xl font-bold text-white tracking-widest uppercase">Intelligence Pipeline</h2>
          <span className="ml-auto text-xs text-ai border border-ai/30 bg-ai/10 px-2 py-1 rounded hidden sm:inline-block">EXECUTION_FLOW</span>
        </motion.div>
        
        <div className="flex flex-col lg:flex-row justify-between relative gap-8 lg:gap-0">
          {/* Connecting Line (Desktop) */}
          <div className="hidden lg:block absolute top-[40px] left-0 w-full h-px bg-gray-800 -translate-y-1/2 z-0">
            <motion.div 
              initial={{ width: "0%" }}
              whileInView={{ width: "50%" }}
              viewport={{ once: true }}
              transition={{ duration: 1.5, ease: "easeInOut", delay: 0.2 }}
              className="h-full bg-primary shadow-[0_0_15px_#39FF88] relative"
            >
              <div className="absolute right-0 top-1/2 -translate-y-1/2 w-2 h-2 bg-white rounded-full shadow-[0_0_10px_white]"></div>
            </motion.div>
          </div>
          
          {steps.map((step, index) => (
            <motion.div 
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: index * 0.15 }}
              key={index} 
              className="relative z-10 flex flex-col items-start lg:items-center bg-black lg:bg-transparent pr-4 lg:pr-0 lg:w-1/5 group cursor-default"
            >
              <div className={`w-20 h-20 rounded border-2 flex flex-col items-center justify-center mb-6 bg-black transition-all duration-300
                ${step.status === 'DONE' ? 'border-gray-600 text-gray-500 group-hover:border-gray-400 group-hover:text-gray-300' : 
                  step.status === 'ACTIVE' ? 'border-primary text-primary shadow-[0_0_15px_rgba(57,255,136,0.2)] scale-110' : 
                  'border-gray-800 text-gray-700 group-hover:border-gray-600'}`}
              >
                <span className="text-2xl font-bold">{step.num}</span>
                <span className="text-[9px] mt-1 tracking-widest">{step.status}</span>
              </div>
              <div className="lg:text-center w-full">
                <h4 className={`text-xs font-bold tracking-widest mb-2 transition-colors duration-300 ${step.status === 'ACTIVE' ? 'text-primary' : 'text-gray-400 group-hover:text-gray-200'}`}>{step.title}</h4>
                <p className="text-[10px] text-gray-500 max-w-[150px] lg:mx-auto leading-relaxed group-hover:text-gray-400 transition-colors">{step.desc}</p>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
