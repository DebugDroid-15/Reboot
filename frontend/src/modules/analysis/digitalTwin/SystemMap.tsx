import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Cpu, Zap, Radio, LayoutGrid, CheckCircle2, AlertTriangle, XCircle, ShieldCheck, Gauge, Terminal, GitCommit } from 'lucide-react';

export default function SystemMap() {
    const { phase, data } = useDemo();
    const isVisible = ['DIGITAL_TWIN', 'VITALS', 'DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'DIGITAL_TWIN';

    if (!isVisible) return null;

    const hilData = data.hilTelemetry;
    const structData = data.structuralIntelligence;

    const getIcon = (name: string) => {
        if (name.includes('Processing')) return <Cpu className="w-5 h-5" />;
        if (name.includes('Power')) return <Zap className="w-5 h-5" />;
        if (name.includes('Communication')) return <Radio className="w-5 h-5" />;
        return <LayoutGrid className="w-5 h-5" />;
    };

    const getStatusBadge = (status: string) => {
        if (status === 'Healthy' || status === 'Nominal' || status === 'Pass') {
            return (
                <span className="flex items-center gap-1 text-[10px] font-mono uppercase px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                    <CheckCircle2 className="w-3 h-3" /> Nominal
                </span>
            );
        }
        if (status === 'Warning' || status === 'Low' || status === 'High') {
            return (
                <span className="flex items-center gap-1 text-[10px] font-mono uppercase px-2 py-0.5 rounded bg-amber-500/10 text-amber-400 border border-amber-500/30">
                    <AlertTriangle className="w-3 h-3" /> Alert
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
        if (status === 'Healthy' || status === 'Nominal') return 'border-emerald-500/40 hover:border-emerald-400';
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
                        Circuit-Aware Digital Twin & Structural Intelligence
                    </h2>
                    <p className="text-xs font-mono text-gray-400 mt-1">
                        Functional PCB Sections, Component Relationship Mesh & Live Hardware Probing
                    </p>
                </div>
                <div className="flex items-center gap-3">
                    {structData && (
                        <span className="flex items-center gap-1.5 text-xs font-mono text-gray-300 bg-white/5 px-2.5 py-1 rounded border border-white/10">
                            <GitCommit className="w-3.5 h-3.5 text-primary" /> Mesh Density: {structData.graph_density}
                        </span>
                    )}
                    <span className="flex items-center gap-1.5 text-xs font-mono text-primary bg-primary/10 px-2.5 py-1 rounded border border-primary/30">
                        <Gauge className="w-3.5 h-3.5" /> Source: {hilData?.instrumentation_source || 'Hardware Probe'}
                    </span>
                </div>
            </div>

            {/* Functional PCB Sections Strip */}
            {structData && structData.functional_sections && (
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-6">
                    {structData.functional_sections.map((sec, sIdx) => (
                        <div key={sIdx} className="bg-black/60 border border-gray-800 p-3 rounded-lg flex flex-col justify-between">
                            <div className="flex justify-between items-center mb-1">
                                <span className="text-xs font-mono text-white font-bold">{sec.name}</span>
                                {getStatusBadge(sec.status)}
                            </div>
                            <div className="text-[11px] font-mono text-gray-400">
                                Rail: <span className="text-primary">{sec.voltage_rail}</span>
                            </div>
                            <div className="text-[10px] font-mono text-gray-500 mt-1">
                                Active Nodes: {sec.active_node_count}
                            </div>
                        </div>
                    ))}
                </div>
            )}

            {/* Subsystems Map */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-6">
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

            {/* Hardware-in-the-Loop (HIL) Probed Rails Strip */}
            {hilData && hilData.rails && hilData.rails.length > 0 && (
                <div className="bg-black/70 border border-primary/20 p-5 rounded-lg">
                    <div className="flex justify-between items-center mb-3">
                        <span className="text-xs font-mono text-primary uppercase tracking-widest flex items-center gap-2">
                            <Terminal className="w-4 h-4" />
                            Hardware In-The-Loop (HIL) Multimeter Rail Telemetry
                        </span>
                        <span className="text-[11px] font-mono text-gray-400">
                            Electrical Health: <strong className={hilData.overall_electrical_health === 'Nominal' ? 'text-emerald-400' : 'text-rose-400'}>{hilData.overall_electrical_health}</strong>
                        </span>
                    </div>

                    <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
                        {hilData.rails.map((rail, rIdx) => (
                            <div key={rIdx} className="bg-white/5 border border-white/10 p-3 rounded flex flex-col justify-between">
                                <div className="flex justify-between items-start mb-1">
                                    <span className="font-mono text-[11px] text-gray-300 font-bold">{rail.net_name}</span>
                                    {getStatusBadge(rail.status)}
                                </div>
                                <div className="text-xl font-mono font-black text-white my-1">
                                    {rail.measured_value.toFixed(2)} <span className="text-xs font-normal text-gray-400">{rail.unit}</span>
                                </div>
                                <div className="text-[10px] font-mono text-gray-500">
                                    Target: {rail.nominal_value.toFixed(2)}{rail.unit} (±{rail.tolerance_pct}%)
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            )}
        </motion.div>
    );
}
