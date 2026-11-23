import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Cpu, Zap, Radio, LayoutGrid, CheckCircle2, AlertTriangle, XCircle, ShieldCheck } from 'lucide-react';

export default function SystemMap() {
    const { phase, data } = useDemo();
    const isVisible = ['DIGITAL_TWIN', 'VITALS', 'DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'DIGITAL_TWIN';

    if (!isVisible) return null;

    const getIcon = (name: string) => {
        if (name.includes('Processing')) return <Cpu className="w-5 h-5" />;
        if (name.includes('Power')) return <Zap className="w-5 h-5" />;
        if (name.includes('Communication')) return <Radio className="w-5 h-5" />;
        return <LayoutGrid className="w-5 h-5" />;
    };

    const getStatusBadge = (status: string) => {
        if (status === 'Healthy') {
            return (
                <span className="flex items-center gap-1 text-[10px] font-mono uppercase px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                    <CheckCircle2 className="w-3 h-3" /> Nominal
                </span>
            );
        }
        if (status === 'Warning') {
            return (
                <span className="flex items-center gap-1 text-[10px] font-mono uppercase px-2 py-0.5 rounded bg-amber-500/10 text-amber-400 border border-amber-500/30">
                    <AlertTriangle className="w-3 h-3" /> Degraded
                </span>
            );
        }
        return (
            <span className="flex items-center gap-1 text-[10px] font-mono uppercase px-2 py-0.5 rounded bg-rose-500/10 text-rose-400 border border-rose-500/30">
                <XCircle className="w-3 h-3" /> Fault
            </span>
        );
    };

    const getBorderColor = (status: string) => {
        if (status === 'Healthy') return 'border-emerald-500/40 hover:border-emerald-400';
        if (status === 'Warning') return 'border-amber-500/50 hover:border-amber-400';
        return 'border-rose-500/60 hover:border-rose-400';
    };

    return (
        <motion.div 
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_20px_rgba(0,229,255,0.3)]' : 'border-gray-800'} col-span-full`}
        >
            <div className="flex flex-wrap justify-between items-center mb-6 border-b border-white/10 pb-4 gap-2">
                <div>
                    <h2 className="text-xl font-mono text-white tracking-widest uppercase flex items-center gap-2">
                        <ShieldCheck className="w-5 h-5 text-primary" />
                        Component-Aware Digital Twin
                    </h2>
                    <p className="text-xs font-mono text-gray-400 mt-1">
                        Live Subsystem Telemetry Map & Component Connectivity Mesh
                    </p>
                </div>
                <div className="flex items-center gap-2">
                    <span className="inline-block w-2 h-2 rounded-full bg-primary animate-ping"></span>
                    <span className="text-xs font-mono text-primary uppercase">Hardware Sync: Active</span>
                </div>
            </div>

            <div className="relative py-4">
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 relative z-10">
                    {data.subsystems.map((sys, idx) => (
                        <div 
                            key={idx} 
                            className={`bg-black/80 border ${getBorderColor(sys.status)} p-5 rounded-lg backdrop-blur-md relative transition-all duration-300 shadow-lg`}
                        >
                            <div className="flex items-center justify-between gap-3 mb-4 border-b border-gray-800 pb-2">
                                <div className="flex items-center gap-2">
                                    <div className={`${sys.status === 'Healthy' ? 'text-emerald-400' : sys.status === 'Warning' ? 'text-amber-400' : 'text-rose-400'}`}>
                                        {getIcon(sys.name)}
                                    </div>
                                    <h3 className="font-mono text-xs font-bold text-white uppercase tracking-wider">{sys.name}</h3>
                                </div>
                                {getStatusBadge(sys.status)}
                            </div>

                            <div className="font-mono text-[11px] text-gray-400 mb-2 flex items-center justify-between">
                                <span>Verified Active Nodes:</span>
                                <span className="text-white font-bold">{sys.components.length}</span>
                            </div>

                            <div className="space-y-1.5 pl-2 border-l-2 border-gray-800">
                                {sys.components.map((c, i) => (
                                    <div key={i} className="flex items-center justify-between text-[11px] font-mono text-gray-300 bg-white/5 px-2 py-1 rounded">
                                        <span className="truncate pr-2">{c}</span>
                                        <span className="text-[10px] text-primary/80">OK</span>
                                    </div>
                                ))}
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </motion.div>
    );
}
