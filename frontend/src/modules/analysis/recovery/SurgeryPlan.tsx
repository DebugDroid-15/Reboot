import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Wrench } from 'lucide-react';

export default function SurgeryPlan() {
    const { phase, data } = useDemo();
    const isVisible = ['SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'SURGERY';

    if (!isVisible) return null;

    return (
        <motion.div 
            initial={{ opacity: 0, x: 20 }} animate={{ opacity: 1, x: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-success shadow-[0_0_20px_rgba(57,255,136,0.2)]' : 'border-gray-800'}`}
        >
            <div className="flex justify-between items-center mb-6 border-b border-white/10 pb-4">
                <h2 className="text-xl font-mono text-white tracking-widest uppercase flex items-center gap-2">
                    <Wrench className="w-5 h-5 text-success" />
                    Recovery Procedure
                </h2>
            </div>

            <div className="mb-6">
                <span className="block text-gray-500 font-mono text-xs uppercase mb-3">Surgical Steps</span>
                <div className="space-y-3">
                    {data.repairPlan.steps.map((step, idx) => (
                        <div key={idx} className="flex gap-4 p-3 bg-black/40 border border-gray-800 rounded items-center">
                            <span className="flex-shrink-0 w-8 h-8 rounded-full bg-gray-900 border border-gray-700 text-gray-400 font-mono flex items-center justify-center text-xs">
                                S{idx + 1}
                            </span>
                            <span className="font-mono text-sm text-gray-200">{step}</span>
                        </div>
                    ))}
                </div>
            </div>

            <div className="bg-success/5 border border-success/30 p-4 rounded">
                <span className="block text-success font-mono text-xs uppercase mb-2">Biological Preservation</span>
                <p className="text-xs text-gray-400 font-mono mb-2">The following organs are healthy and must be preserved during operation:</p>
                <div className="flex flex-wrap gap-2">
                    {data.repairPlan.preserve.map((item, idx) => (
                        <span key={idx} className="px-2 py-1 bg-success/20 text-success text-[10px] font-mono uppercase rounded border border-success/50">
                            {item}
                        </span>
                    ))}
                </div>
            </div>
        </motion.div>
    );
}
