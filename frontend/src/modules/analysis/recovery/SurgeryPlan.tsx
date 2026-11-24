import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Wrench, ShieldCheck, AlertCircle, Thermometer, CheckSquare, Layers, Sparkles } from 'lucide-react';

export default function SurgeryPlan() {
    const { phase, data } = useDemo();
    const isVisible = ['SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'SURGERY';

    if (!isVisible) return null;

    const hasSteps = data.repairPlan && data.repairPlan.steps && data.repairPlan.steps.length > 0;
    const tempRange = data.repairPlan?.safeTemperatureRange || '340°C - 360°C';
    const alternatives = data.repairPlan?.compatibleAlternatives || [];
    const projectedLife = data.repairPlan?.projectedLifeIndexPostRepair || Math.min(96, data.lifeIndex + 35);
    const checklist = data.repairPlan?.verificationChecklist || [];

    return (
        <motion.div 
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_20px_rgba(0,229,255,0.3)]' : 'border-gray-800'} col-span-full`}
        >
            <div className="flex flex-wrap justify-between items-center mb-6 border-b border-white/10 pb-4 gap-2">
                <div className="flex items-center gap-3">
                    <Wrench className="w-6 h-6 text-primary" />
                    <div>
                        <h2 className="text-xl font-mono text-white tracking-widest uppercase">Intelligent Repair & Hardware Surgery</h2>
                        <p className="text-xs font-mono text-gray-400">Component Compatibility Matrix, JEDEC Solder Profiles & Post-Repair Reassessment</p>
                    </div>
                </div>
                <div className="flex items-center gap-3">
                    <div className="flex items-center gap-1.5 text-xs font-mono text-amber-300 bg-amber-500/10 px-3 py-1 rounded border border-amber-500/30">
                        <Thermometer className="w-4 h-4 text-amber-400" />
                        <span>Thermal Profile: {tempRange}</span>
                    </div>
                    <div className="flex items-center gap-1.5 text-xs font-mono text-emerald-400 bg-emerald-500/10 px-3 py-1 rounded border border-emerald-500/30">
                        <Sparkles className="w-4 h-4 text-emerald-400" />
                        <span>Projected Health: {projectedLife}% ELI</span>
                    </div>
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                {/* Repair Sequence */}
                <div className="lg:col-span-2 space-y-4">
                    <div>
                        <h3 className="font-mono text-xs text-gray-300 uppercase tracking-wider mb-2 flex items-center gap-2">
                            <AlertCircle className="w-4 h-4 text-primary" />
                            Targeted Surgical Repair Protocol
                        </h3>
                        {hasSteps ? (
                            <div className="space-y-2.5">
                                {data.repairPlan.steps.map((step, idx) => (
                                    <div key={idx} className="bg-black/60 border border-gray-800 p-3.5 rounded-lg flex items-start gap-3.5 hover:border-gray-700 transition-colors">
                                        <span className="font-mono text-xs font-bold bg-primary/20 text-primary border border-primary/40 px-2 py-0.5 rounded mt-0.5">
                                            0{idx + 1}
                                        </span>
                                        <div className="text-xs font-mono text-gray-200 leading-relaxed">
                                            {step}
                                        </div>
                                    </div>
                                ))}
                            </div>
                        ) : (
                            <div className="p-4 bg-black/40 border border-gray-800 rounded font-mono text-sm text-gray-400">
                                No component-level surgery required. Board is within nominal operational boundaries.
                            </div>
                        )}
                    </div>

                    {/* Pinout-Compatible Drop-In Alternatives */}
                    {alternatives.length > 0 && (
                        <div className="mt-4 bg-black/50 border border-primary/20 p-4 rounded-lg">
                            <div className="flex items-center gap-2 mb-3">
                                <Layers className="w-4 h-4 text-primary" />
                                <span className="font-mono text-xs text-white uppercase tracking-wider">
                                    Certified Drop-In Replacement Alternatives (RE-ECD Matched)
                                </span>
                            </div>
                            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                                {alternatives.map((alt, aIdx) => (
                                    <div key={aIdx} className="bg-white/5 border border-white/10 p-3 rounded">
                                        <div className="flex justify-between items-center mb-1">
                                            <span className="font-mono text-xs font-bold text-white">{alt.part_number}</span>
                                            <span className="text-[10px] font-mono text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded border border-emerald-500/30">
                                                {alt.compatibility_pct}% Pin Compatible
                                            </span>
                                        </div>
                                        <div className="text-[11px] font-mono text-gray-400 mb-1">
                                            Vendor: {alt.manufacturer} | Pkg: {alt.package}
                                        </div>
                                        <p className="text-[10px] font-mono text-gray-400 leading-tight">
                                            {alt.notes}
                                        </p>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}
                </div>

                {/* Sidebar: Preservation & Post-Repair Reassessment */}
                <div className="bg-black/50 border border-gray-800 p-5 rounded-lg flex flex-col justify-between">
                    <div>
                        <h3 className="font-mono text-xs text-gray-400 uppercase tracking-wider mb-3 flex items-center gap-2">
                            <ShieldCheck className="w-4 h-4 text-emerald-400" />
                            Preserved Healthy Silicon
                        </h3>
                        <p className="text-xs text-gray-400 mb-4 font-mono leading-relaxed">
                            Verified nominal components. Protect these active packages from excessive thermal bleed during rework:
                        </p>
                        <div className="flex flex-wrap gap-2">
                            {data.repairPlan?.preserve?.map((comp, idx) => (
                                <span key={idx} className="text-xs font-mono px-2.5 py-1 bg-white/5 border border-emerald-500/30 text-emerald-300 rounded">
                                    {comp}
                                </span>
                            ))}
                        </div>

                        {/* Post-Repair Validation Checklist */}
                        <div className="mt-6 pt-4 border-t border-gray-800/80">
                            <span className="text-[11px] font-mono text-gray-400 uppercase tracking-wider block mb-2 flex items-center gap-1.5">
                                <CheckSquare className="w-3.5 h-3.5 text-primary" />
                                Post-Repair Reassessment Gate
                            </span>
                            <div className="space-y-1.5">
                                {(checklist.length > 0 ? checklist : [
                                    "1. Visual: Solder fillet concavity verified.",
                                    "2. Cold Impedance: VCC to GND > 1.0k Ohm.",
                                    "3. Power: Rail voltage within ±2.5% tolerance."
                                ]).map((item, cIdx) => (
                                    <div key={cIdx} className="text-[11px] font-mono text-gray-300 bg-black/60 p-2 rounded border border-gray-800/80">
                                        {item}
                                    </div>
                                ))}
                            </div>
                        </div>
                    </div>

                    <div className="mt-6 pt-4 border-t border-gray-800/80">
                        <div className="text-[11px] font-mono text-emerald-400 flex items-center justify-between">
                            <span>Post-Repair Health Gain:</span>
                            <span className="font-bold">+{projectedLife - data.lifeIndex}% ELI</span>
                        </div>
                    </div>
                </div>
            </div>
        </motion.div>
    );
}
