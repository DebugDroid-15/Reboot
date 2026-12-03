import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Activity, ShieldAlert, HeartPulse } from 'lucide-react';

export default function VitalsMonitor() {
    const { phase, data } = useDemo();
    const isVisible = ['VITALS', 'DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'VITALS';

    if (!isVisible) return null;

    const getLifeColor = (score: number) => {
        if (score >= 80) return 'text-emerald-400';
        if (score >= 55) return 'text-amber-400';
        return 'text-rose-500';
    };

    const getStatusText = (score: number) => {
        if (score >= 80) return 'DEPLOYMENT READY';
        if (score >= 55) return 'RECOVERABLE / REWORKABLE';
        return 'CRITICAL SILICON DEGRADATION';
    };

    return (
        <motion.div 
            initial={{ opacity: 0, scale: 0.98 }} animate={{ opacity: 1, scale: 1 }}
            className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_30px_rgba(0,229,255,0.4)]' : 'border-gray-800'} col-span-full`}
        >
            <div className="flex flex-wrap justify-between items-center gap-2 mb-6 border-b border-white/10 pb-4">
                <div className="flex items-center gap-3">
                    <Activity className="w-6 h-6 text-primary animate-pulse" />
                    <div>
                        <h2 className="text-xl font-mono text-white tracking-widest uppercase">Electronic Vitals & Life Index</h2>
                        <p className="text-xs font-mono text-gray-400">
                            Weighted Silicon Health Assessment & Subsystem Reliability Telemetry
                        </p>
                    </div>
                </div>
                <div className="flex items-center gap-2 font-mono text-xs text-gray-400 bg-white/5 px-3 py-1.5 rounded border border-white/10">
                    <HeartPulse className="w-4 h-4 text-primary" />
                    <span>Calculated from {data.totalComponents || data.components.length} Verified Components</span>
                </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-8 items-center">
                {/* Main Life Index Gauge */}
                <div className="flex flex-col items-center justify-center p-8 bg-black/60 border border-primary/20 rounded-2xl w-full max-w-[280px] h-[280px] mx-auto relative shadow-[inset_0_0_30px_rgba(0,229,255,0.15)]">
                    <svg viewBox="0 0 240 240" className="absolute inset-0 w-full h-full transform -rotate-90 p-4">
                        <circle cx="120" cy="120" r="95" stroke="rgba(255,255,255,0.06)" strokeWidth="10" fill="none" />
                        <circle 
                            cx="120" 
                            cy="120" 
                            r="95" 
                            stroke="currentColor" 
                            strokeWidth="10" 
                            fill="none" 
                            strokeDasharray="596.9" 
                            strokeDashoffset={596.9 - (596.9 * data.lifeIndex) / 100} 
                            className={`transition-all duration-1000 ${getLifeColor(data.lifeIndex)}`}
                            strokeLinecap="round"
                        />
                    </svg>
                    <span className="text-gray-400 font-mono text-xs uppercase mb-1">Electronic Life Index</span>
                    <span className={`text-6xl font-black ${getLifeColor(data.lifeIndex)} tracking-tighter`}>
                        {data.lifeIndex}<span className="text-2xl text-primary font-normal">%</span>
                    </span>
                    <span className="mt-3 text-[11px] font-mono uppercase tracking-wider text-gray-300 bg-white/10 px-3 py-1 rounded-full border border-white/10 text-center">
                        {getStatusText(data.lifeIndex)}
                    </span>
                </div>

                {/* Sub-parameters */}
                <div className="md:col-span-2 grid grid-cols-1 sm:grid-cols-2 gap-4">
                    {data.vitals.map((vital, idx) => (
                        <div key={idx} className="bg-black/70 border border-gray-800/80 p-4 rounded-lg flex flex-col gap-2 hover:border-gray-700 transition-colors">
                            <div className="flex justify-between items-center">
                                <span className="font-mono text-xs text-gray-300 uppercase tracking-wider">{vital.name}</span>
                                <span className={`font-mono text-sm font-bold ${vital.score >= 80 ? 'text-emerald-400' : vital.score >= 60 ? 'text-amber-400' : 'text-rose-500'}`}>
                                    {vital.score}%
                                </span>
                            </div>
                            {/* Linear Progress Bar */}
                            <div className="w-full h-1.5 bg-gray-900 rounded-full overflow-hidden">
                                <motion.div 
                                    initial={{ width: 0 }}
                                    animate={{ width: `${vital.score}%` }}
                                    transition={{ duration: 1.2, delay: 0.15 * idx }}
                                    className={`h-full rounded-full ${vital.score >= 80 ? 'bg-emerald-400' : vital.score >= 60 ? 'bg-amber-400' : 'bg-rose-500'}`}
                                />
                            </div>
                            <div className="flex justify-between items-center text-[10px] font-mono text-gray-500 mt-1">
                                <span>Status: {vital.score >= 80 ? 'Optimal' : vital.score >= 60 ? 'Degraded' : 'Fault State'}</span>
                                {vital.score < 60 && <ShieldAlert className="w-3 h-3 text-rose-500" />}
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </motion.div>
    );
}
