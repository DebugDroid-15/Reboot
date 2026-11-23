import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Sparkles } from 'lucide-react';

export default function FutureEngine() {
    const { phase, data } = useDemo();
    const isVisible = ['SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'SECOND_LIFE';

    if (!isVisible) return null;

    return (
        <motion.div 
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            className={`glass-panel border-primary/50 bg-primary/5 p-8 text-center col-span-full ${isActive ? 'shadow-[0_0_40px_rgba(0,229,255,0.3)]' : ''}`}
        >
            <div className="inline-flex items-center justify-center p-3 rounded-full bg-primary/20 mb-4">
                <Sparkles className="w-8 h-8 text-primary animate-pulse" />
            </div>
            
            <h2 className="text-3xl font-black text-white uppercase tracking-widest mb-2 font-sans">
                Your Electronic Patient Has a Future
            </h2>
            <p className="text-gray-400 font-mono text-sm uppercase tracking-widest mb-10">
                AI Match: {data.boardName} &rarr; Repurposed Implementation
            </p>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-8 text-left max-w-5xl mx-auto">
                <div className="bg-black/60 border border-gray-800 p-6 rounded-xl">
                    <span className="block text-gray-500 font-mono text-xs uppercase mb-3">Recovered Capabilities</span>
                    <ul className="space-y-2">
                        {data.secondLife.recoveredCapabilities.map((cap, i) => (
                            <li key={i} className="flex gap-2 text-success font-mono text-sm items-center">
                                <div className="w-1.5 h-1.5 bg-success rounded-full"></div>
                                {cap}
                            </li>
                        ))}
                    </ul>
                </div>

                <div className="md:col-span-2 bg-primary/10 border border-primary/50 p-6 rounded-xl flex flex-col justify-center items-center text-center relative overflow-hidden">
                    <div className="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')] opacity-20"></div>
                    <span className="relative z-10 block text-primary font-mono text-xs uppercase mb-2">Optimal Secondary Application</span>
                    <h3 className="relative z-10 text-3xl font-bold text-white uppercase tracking-wider mb-2 drop-shadow-md">
                        {data.secondLife.recommendation}
                    </h3>
                    <div className="relative z-10 inline-block px-4 py-1 bg-black/50 border border-primary text-primary font-mono text-sm rounded-full">
                        Compatibility: {data.secondLife.compatibility}%
                    </div>
                </div>
            </div>

            <p className="text-gray-500 font-mono text-xs mt-8">Alternative Route: {data.secondLife.alternative}</p>
        </motion.div>
    );
}
