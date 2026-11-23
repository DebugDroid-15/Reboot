import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { AlertTriangle } from 'lucide-react';

export default function MedicalReport() {
    const { phase, data } = useDemo();
    const isVisible = ['DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'DIAGNOSIS';

    if (!isVisible) return null;

    return (
        <motion.div 
            initial={{ opacity: 0, x: -20 }} animate={{ opacity: 1, x: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-warning shadow-[0_0_20px_rgba(255,170,0,0.2)]' : 'border-gray-800'}`}
        >
            <div className="flex justify-between items-center mb-6 border-b border-white/10 pb-4">
                <h2 className="text-xl font-mono text-white tracking-widest uppercase">Clinical Observation</h2>
                <span className="text-gray-500 font-mono text-xs uppercase">Case: {data.patientId}</span>
            </div>

            <div className="flex items-start gap-4 mb-6">
                <div className="p-3 bg-warning/10 border border-warning rounded">
                    <AlertTriangle className="w-6 h-6 text-warning" />
                </div>
                <div>
                    <h3 className="font-mono text-white text-lg">{data.diagnosis.observation}</h3>
                    <p className="text-gray-400 font-mono text-sm mt-1">Focus Area: {data.diagnosis.affectedComponent}</p>
                </div>
            </div>

            <div className="grid grid-cols-2 gap-4 mb-6">
                <div className="bg-black/40 p-4 border border-gray-800 rounded">
                    <span className="block text-gray-500 font-mono text-xs uppercase mb-1">Severity Assessment</span>
                    <span className="text-warning font-bold font-mono text-lg uppercase">{data.diagnosis.severity}</span>
                </div>
                <div className="bg-black/40 p-4 border border-gray-800 rounded">
                    <span className="block text-gray-500 font-mono text-xs uppercase mb-1">AI Probability Vector</span>
                    <span className="text-white font-bold font-mono text-lg">{data.diagnosis.probability}%</span>
                </div>
            </div>

            <div className="bg-black/40 p-4 border border-gray-800 rounded">
                <span className="block text-gray-500 font-mono text-xs uppercase mb-3">Diagnostic Reasoning Vectors</span>
                <ul className="space-y-2">
                    {data.diagnosis.reasoning.map((r, i) => (
                        <li key={i} className="flex gap-3 text-sm font-mono text-gray-300">
                            <span className="text-warning">{">"}</span> {r}
                        </li>
                    ))}
                </ul>
            </div>
        </motion.div>
    );
}
