import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { RefreshCw, Leaf, CheckCircle, Cpu, ShieldCheck } from 'lucide-react';

export default function FutureEngine() {
    const { phase, data } = useDemo();
    const isVisible = ['SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'SECOND_LIFE';

    if (!isVisible) return null;

    const { recommendation, compatibility, alternative, recoveredCapabilities, environmentalImpact } = data.secondLife || {};
    const carbonSaved = environmentalImpact?.embodiedCarbonSavedKg ?? 2.4;
    const landfillDiverted = environmentalImpact?.landfillDivertedPct ?? 95;
    const salvageVal = environmentalImpact?.salvageValueUSD ?? 18.50;
    const confLevel = environmentalImpact?.confidenceLevel ?? "Fraunhofer LCA Standard";

    return (
        <motion.div 
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_20px_rgba(0,229,255,0.3)]' : 'border-gray-800'} col-span-full`}
        >
            <div className="flex flex-wrap justify-between items-center mb-6 border-b border-white/10 pb-4 gap-2">
                <div className="flex items-center gap-3">
                    <RefreshCw className="w-6 h-6 text-emerald-400" />
                    <div>
                        <h2 className="text-xl font-mono text-white tracking-widest uppercase">Second-Life Circular Intelligence</h2>
                        <p className="text-xs font-mono text-gray-400">Algorithmic Hardware Repurposing & Audited E-Waste LCA Engine</p>
                    </div>
                </div>
                <div className="flex items-center gap-2 font-mono text-xs bg-emerald-500/10 text-emerald-400 border border-emerald-500/30 px-3 py-1 rounded">
                    <Leaf className="w-3.5 h-3.5" />
                    <span>LCA Audited: {confLevel}</span>
                </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                {/* Primary Recommendation */}
                <div className="bg-black/60 border border-emerald-500/30 p-6 rounded-lg relative overflow-hidden flex flex-col justify-between">
                    <div className="absolute top-0 right-0 w-32 h-32 bg-emerald-500/10 rounded-full blur-2xl pointer-events-none"></div>
                    <div>
                        <div className="flex justify-between items-start mb-4">
                            <div>
                                <span className="font-mono text-[11px] text-gray-400 uppercase tracking-widest block mb-1">
                                    Primary Second-Life Mission
                                </span>
                                <h3 className="font-mono text-xl font-bold text-white tracking-wide">
                                    {recommendation || "SMART AGRICULTURE NODE"}
                                </h3>
                            </div>
                            <span className="font-mono text-xl font-black text-emerald-400 bg-emerald-500/20 px-3 py-1 rounded border border-emerald-500/40">
                                {compatibility || 90}%
                            </span>
                        </div>

                        <p className="font-mono text-xs text-gray-300 leading-relaxed mb-6">
                            Residual processing & interface capabilities exceed the minimum threshold for standalone low-power telemetry and edge computing applications.
                        </p>

                        <div className="mb-4">
                            <span className="font-mono text-[11px] text-gray-400 uppercase tracking-wider block mb-2">
                                Recovered Hardware Capabilities:
                            </span>
                            <div className="flex flex-wrap gap-2">
                                {recoveredCapabilities?.map((cap, idx) => (
                                    <span key={idx} className="flex items-center gap-1.5 font-mono text-xs text-gray-200 bg-white/5 border border-white/10 px-2.5 py-1 rounded">
                                        <CheckCircle className="w-3 h-3 text-emerald-400" />
                                        {cap}
                                    </span>
                                ))}
                            </div>
                        </div>
                    </div>

                    <div className="pt-4 border-t border-gray-800/80 mt-4 flex items-center justify-between text-xs font-mono text-gray-400">
                        <span>Alternative Deployment:</span>
                        <span className="text-gray-200 font-semibold">{alternative || "Basic IoT Sensor Hub"}</span>
                    </div>
                </div>

                {/* ESG & Environmental Impact Metrics */}
                <div className="bg-black/50 border border-gray-800 p-6 rounded-lg flex flex-col justify-between">
                    <div>
                        <h3 className="font-mono text-sm text-white uppercase tracking-wider mb-4 flex items-center gap-2">
                            <Cpu className="w-4 h-4 text-primary" />
                            Audited Circular Economics & LCA Metrics
                        </h3>

                        <div className="grid grid-cols-2 gap-4 mb-6">
                            <div className="bg-white/5 border border-white/10 p-3.5 rounded-lg">
                                <span className="block text-[10px] font-mono text-gray-400 uppercase">Embodied Carbon Saved</span>
                                <span className="text-xl font-mono font-bold text-emerald-400">~{carbonSaved} kg CO₂e</span>
                                <span className="block text-[10px] font-mono text-gray-500 mt-1">Avoided fab emissions</span>
                            </div>
                            <div className="bg-white/5 border border-white/10 p-3.5 rounded-lg">
                                <span className="block text-[10px] font-mono text-gray-400 uppercase">PCB Landfill Diverted</span>
                                <span className="text-xl font-mono font-bold text-primary">{landfillDiverted}% of Mass</span>
                                <span className="block text-[10px] font-mono text-gray-500 mt-1">Zero toxic leaching</span>
                            </div>
                            <div className="bg-white/5 border border-white/10 p-3.5 rounded-lg">
                                <span className="block text-[10px] font-mono text-gray-400 uppercase">Critical Materials Retained</span>
                                <span className="text-xl font-mono font-bold text-amber-400">Cu, Sn, Au, Si</span>
                                <span className="block text-[10px] font-mono text-gray-500 mt-1">Raw metal preservation</span>
                            </div>
                            <div className="bg-white/5 border border-white/10 p-3.5 rounded-lg">
                                <span className="block text-[10px] font-mono text-gray-400 uppercase">Hardware Capital Salvage</span>
                                <span className="text-xl font-mono font-bold text-white">${salvageVal.toFixed(2)} USD</span>
                                <span className="block text-[10px] font-mono text-gray-500 mt-1">Retained functional value</span>
                            </div>
                        </div>
                    </div>

                    <div className="flex items-center justify-between text-xs font-mono text-primary pt-3 border-t border-gray-800/80">
                        <span className="flex items-center gap-1.5">
                            <ShieldCheck className="w-4 h-4 text-emerald-400" /> RE:BOOT Circular Passport Ready
                        </span>
                        <span className="text-gray-400">UN SDG 12: Sustainable Lifecycle</span>
                    </div>
                </div>
            </div>
        </motion.div>
    );
}
