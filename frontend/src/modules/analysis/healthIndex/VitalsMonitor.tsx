import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Activity } from 'lucide-react';

export default function VitalsMonitor() {
    const { phase, data } = useDemo();
    const isVisible = ['VITALS', 'DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'VITALS';

    if (!isVisible) return null;

    return (
        <motion.div 
            initial={{ opacity: 0, scale: 0.95 }} animate={{ opacity: 1, scale: 1 }}
            className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_30px_rgba(0,229,255,0.4)]' : 'border-gray-800'} col-span-full`}
        >
            <div className="flex items-center gap-3 mb-6 border-b border-white/10 pb-4">
                <Activity className="w-6 h-6 text-primary animate-pulse" />
                <h2 className="text-xl font-mono text-white tracking-widest uppercase">Electronic Vitals Monitor</h2>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-8 items-center">
                
                {/* Main Life Index */}
                <div className="flex flex-col items-center justify-center p-8 bg-black/50 border border-primary/20 rounded-full w-64 h-64 mx-auto relative shadow-[inset_0_0_20px_rgba(0,229,255,0.2)]">
                    <svg className="absolute inset-0 w-full h-full transform -rotate-90">
                        <circle cx="128" cy="128" r="120" stroke="rgba(255,255,255,0.05)" strokeWidth="4" fill="none" />
                        <circle cx="128" cy="128" r="120" stroke="#00e5ff" strokeWidth="8" fill="none" strokeDasharray="753.9" strokeDashoffset={753.9 - (753.9 * data.lifeIndex) / 100} className="transition-all duration-2000" />
                    </svg>
                    <span className="text-gray-500 font-mono text-xs uppercase mb-1">Life Index</span>
                    <span className="text-6xl font-black text-white">{data.lifeIndex}<span className="text-2xl text-primary">%</span></span>
                    <span className="mt-2 text-warning font-mono text-sm uppercase tracking-widest bg-warning/10 px-3 py-1 rounded">Recoverable</span>
                </div>

                {/* Sub-parameters */}
                <div className="md:col-span-2 grid grid-cols-1 sm:grid-cols-2 gap-4">
                    {data.vitals.map((vital, idx) => (
                        <div key={idx} className="bg-black/60 border border-gray-800 p-4 rounded flex flex-col gap-2">
                            <div className="flex justify-between items-center">
                                <span className="font-mono text-xs text-gray-400 uppercase">{vital.name}</span>
                                <span className={`font-mono font-bold ${vital.score > 80 ? 'text-success' : vital.score > 60 ? 'text-warning' : 'text-critical'}`}>{vital.score}%</span>
                            </div>
                            {/* Linear Bar */}
                            <div className="w-full h-1 bg-gray-900 rounded-full overflow-hidden">
                                <motion.div 
                                    initial={{ width: 0 }}
                                    animate={{ width: `${vital.score}%` }}
                                    transition={{ duration: 1.5, delay: 0.2 * idx }}
                                    className={`h-full ${vital.score > 80 ? 'bg-success' : vital.score > 60 ? 'bg-warning' : 'bg-critical'}`}
                                />
                            </div>
                            {/* Fake waveform line for aesthetic */}
                            <div className="h-6 w-full opacity-30 mt-1 bg-[url('data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxMDAiIGhlaWdodD0iMjAiPjxwYXRoIGQ9Ik0wLDEwIEwyMCwxMCBMMjUsMiBMMzUsMTggTDQwLDEwIEwxMDAsMTAiIHN0cm9rZT0iIzM5ZmYxNCIgZmlsbD0ibm9uZSIvPjwvc3ZnPg==')] bg-repeat-x animation-waveform"></div>
                        </div>
                    ))}
                </div>
            </div>
        </motion.div>
    );
}
