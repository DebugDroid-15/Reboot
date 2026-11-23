import { TriangleAlert, BrainCircuit, HeartPulse, Activity } from 'lucide-react';
import { motion } from 'framer-motion';

export default function CircuitPatient() {
  const cards = [
    {
      title: "MODULE 01: ADMISSION",
      status: "CRITICAL_STATE",
      icon: <TriangleAlert className="w-8 h-8 text-medical group-hover:scale-110 transition-transform duration-300" />,
      text: "A failed board enters critical condition. Telemetry indicates catastrophic voltage collapse.",
      color: "border-medical text-medical",
      bg: "bg-medical/5",
      glow: "group-hover:shadow-[0_0_30px_rgba(255,82,82,0.15)] group-hover:border-medical/50"
    },
    {
      title: "MODULE 02: DIAGNOSIS",
      status: "AI_PROCESSING",
      icon: <BrainCircuit className="w-8 h-8 text-ai group-hover:scale-110 transition-transform duration-300" />,
      text: "AI neural net isolates failure points. Functional sub-circuits identified and mapped.",
      color: "border-ai text-ai",
      bg: "bg-ai/5",
      glow: "group-hover:shadow-[0_0_30px_rgba(0,191,255,0.15)] group-hover:border-ai/50"
    },
    {
      title: "MODULE 03: RECOVERY",
      status: "SECOND_LIFE_INIT",
      icon: <HeartPulse className="w-8 h-8 text-primary group-hover:scale-110 transition-transform duration-300" />,
      text: "Repair prescriptions issued. Board prepared for repurposing into designated IoT application.",
      color: "border-primary text-primary",
      bg: "bg-primary/5",
      glow: "group-hover:shadow-[0_0_30px_rgba(57,255,136,0.15)] group-hover:border-primary/50"
    }
  ];

  return (
    <section id="technology" className="py-24 relative overflow-hidden bg-[#03060a]">
      {/* Background Grid */}
      <div className="absolute inset-0 bg-[linear-gradient(to_right,#ffffff03_1px,transparent_1px),linear-gradient(to_bottom,#ffffff03_1px,transparent_1px)] bg-[size:40px_40px] pointer-events-none"></div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <motion.div 
          initial={{ opacity: 0, x: -20 }}
          whileInView={{ opacity: 1, x: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
          className="mb-16 border-l-4 border-primary pl-6"
        >
          <h2 className="text-3xl font-bold mb-2 text-white tracking-widest uppercase font-mono">
            Treat Every Circuit Like A Patient
          </h2>
          <p className="text-gray-500 font-mono text-sm tracking-wider">
            TRIAGE PROTOCOL V1.4 ACTIVE
          </p>
        </motion.div>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {cards.map((card, index) => (
            <motion.div 
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: index * 0.2 }}
              key={index} 
              className={`border border-gray-800 ${card.bg} rounded font-mono p-6 relative group overflow-hidden transition-all duration-500 ${card.glow}`}
            >
              <div className={`absolute top-0 left-0 w-full h-1 ${card.bg.replace('bg-', 'bg-').split('/')[0]} opacity-50`}></div>
              
              <div className="flex justify-between items-start mb-6">
                <div className={`p-3 bg-black border border-gray-800 rounded group-hover:border-gray-600 transition-colors`}>
                  {card.icon}
                </div>
                <div className="flex flex-col items-end">
                  <span className={`text-[10px] tracking-widest uppercase px-2 py-1 rounded border bg-black/50 backdrop-blur ${card.color}`}>
                    {card.status}
                  </span>
                  <Activity className="w-4 h-4 text-gray-600 mt-2 animate-pulse" />
                </div>
              </div>
              
              <h3 className="text-sm font-bold mb-3 text-white tracking-widest group-hover:text-gray-200 transition-colors">{card.title}</h3>
              <p className="text-gray-500 text-xs leading-relaxed group-hover:text-gray-400 transition-colors">{card.text}</p>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
