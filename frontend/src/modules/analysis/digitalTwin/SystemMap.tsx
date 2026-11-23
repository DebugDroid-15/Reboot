import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Cpu, Zap, Radio, LayoutGrid } from 'lucide-react';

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

    const getBorderColor = (status: string) => {
        if (status === 'Healthy') return 'border-success';
        if (status === 'Warning') return 'border-warning';
        return 'border-critical';
    };

    return (
        <motion.div 
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_20px_rgba(0,229,255,0.3)]' : 'border-gray-800'} col-span-full`}
        >
            <div className="flex justify-between items-center mb-8 border-b border-white/10 pb-4">
                <h2 className="text-xl font-mono text-white tracking-widest uppercase">Digital Twin Network</h2>
            </div>

            <div className="relative flex flex-col md:flex-row items-center justify-center gap-12 py-10 min-h-[300px]">
                
                {/* SVG Traces Background */}
                <div className="absolute inset-0 pointer-events-none hidden md:block">
                    <svg className="w-full h-full" style={{ opacity: 0.2 }}>
                        <path d="M 50% 50% L 20% 50%" stroke="#00e5ff" strokeWidth="2" fill="none" />
                        <path d="M 50% 50% L 80% 50%" stroke="#00e5ff" strokeWidth="2" fill="none" />
                        <path d="M 50% 50% L 50% 20%" stroke="#00e5ff" strokeWidth="2" fill="none" />
                        <path d="M 50% 50% L 50% 80%" stroke="#00e5ff" strokeWidth="2" fill="none" />
                    </svg>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-16 w-full max-w-4xl relative z-10">
                    {data.subsystems.map((sys, idx) => (
                        <div key={idx} className={`bg-black/80 border ${getBorderColor(sys.status)} p-4 rounded backdrop-blur-sm relative group hover:scale-105 transition-transform`}>
                            <div className="flex items-center gap-3 mb-3 border-b border-gray-800 pb-2">
                                <div className={`${sys.status === 'Healthy' ? 'text-success' : sys.status === 'Warning' ? 'text-warning' : 'text-critical'}`}>
                                    {getIcon(sys.name)}
                                </div>
                                <h3 className="font-mono text-sm text-white uppercase">{sys.name}</h3>
                            </div>
                            <div className="font-mono text-xs text-gray-400 mb-2">Components:</div>
                            <ul className="font-mono text-xs text-gray-500 space-y-1 pl-2 border-l border-gray-800">
                                {sys.components.map((c, i) => <li key={i}>{c}</li>)}
                            </ul>
                            <div className="absolute top-2 right-2 flex items-center gap-1">
                                <span className={`w-2 h-2 rounded-full ${sys.status === 'Healthy' ? 'bg-success' : sys.status === 'Warning' ? 'bg-warning animate-pulse' : 'bg-critical animate-ping'}`}></span>
                            </div>
                        </div>
                    ))}
                </div>

            </div>
        </motion.div>
    );
}
