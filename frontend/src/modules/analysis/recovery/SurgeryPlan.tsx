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
    const difficulty = data.repairPlan?.difficultyRating || 'Intermediate (Standard Hot-Air SMD Rework)';
    const estTime = data.repairPlan?.estimatedReworkTimeMinutes || 15;
    const isolationRule = data.repairPlan?.isolationRule;
    const equipment = data.repairPlan?.equipmentRequired || [
        "Temperature-calibrated hot air rework station",
        "Fine curved anti-static ESD tweezers",
        "RMA No-Clean gel flux (NC-559)",
        "Desoldering copper braid (2.0mm)",
        "Digital Multimeter with needle probes"
    ];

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
                <div className="flex items-center gap-2 flex-wrap">
                    <span className="text-xs font-mono text-cyan-300 bg-cyan-950/60 px-3 py-1 rounded border border-cyan-500/30">
                        Difficulty: {difficulty.split(' ')[0]} ({estTime}m)
                    </span>
                    <div className="flex items-center gap-1.5 text-xs font-mono text-amber-300 bg-amber-500/10 px-3 py-1 rounded border border-amber-500/30">
                        <Thermometer className="w-4 h-4 text-amber-400" />
                        <span>Profile: {tempRange}</span>
                    </div>
                    <div className="flex items-center gap-1.5 text-xs font-mono text-emerald-400 bg-emerald-500/10 px-3 py-1 rounded border border-emerald-500/30">
                        <Sparkles className="w-4 h-4 text-emerald-400" />
                        <span>Projected: {projectedLife}% ELI</span>
                    </div>
                </div>
            </div>

            {/* Isolation Warning Rule */}
            {isolationRule && (
                <div className="mb-6 bg-amber-950/30 border border-amber-500/40 p-3.5 rounded-lg flex items-start gap-3">
                    <AlertCircle className="w-5 h-5 text-amber-400 shrink-0 mt-0.5" />
                    <div className="text-xs font-mono text-amber-200 leading-relaxed">
                        <span className="font-bold uppercase tracking-wider text-amber-300 block mb-1">Pre-Surgery Isolation Protocol:</span>
                        {isolationRule}
                    </div>
                </div>
            )}

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                {/* Repair Sequence */}
                <div className="lg:col-span-2 space-y-4">
                    <div>
                        <h3 className="font-mono text-xs text-gray-300 uppercase tracking-wider mb-2 flex items-center gap-2">
                            <AlertCircle className="w-4 h-4 text-primary" />
                            Targeted Surgical Repair Protocol ({difficulty})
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

                        {/* Equipment Required */}
                        <div className="mt-5 pt-4 border-t border-gray-800/80">
                            <span className="text-[11px] font-mono text-gray-400 uppercase tracking-wider block mb-2 flex items-center gap-1.5">
                                <Wrench className="w-3.5 h-3.5 text-primary" />
                                Prescribed Rework Equipment
                            </span>
                            <ul className="space-y-1">
                                {equipment.map((eq, eIdx) => (
                                    <li key={eIdx} className="text-[10px] font-mono text-gray-300 flex items-start gap-1.5">
                                        <span className="text-primary select-none">•</span>
                                        <span>{eq}</span>
                                    </li>
                                ))}
                            </ul>
                        </div>

                        {/* Post-Repair Validation Checklist */}
                        <div className="mt-5 pt-4 border-t border-gray-800/80">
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

                        {/* Official Resurrection Certificate if available */}
                        {data.resurrectionCertificate && (
                            <div className="mt-5 pt-4 border-t border-gray-800/80 bg-emerald-950/20 p-3 rounded border border-emerald-500/30">
                                <div className="flex justify-between items-center mb-1.5">
                                    <span className="text-[11px] font-mono font-bold text-emerald-400">
                                        {data.resurrectionCertificate.resurrection_status}
                                    </span>
                                    <span className="text-[9px] font-mono text-gray-400">
                                        {data.resurrectionCertificate.certificate_id}
                                    </span>
                                </div>
                                <div className="text-[10px] font-mono text-gray-300 space-y-1">
                                    <div>Recovery: <span className="text-emerald-300 font-bold">+{data.resurrectionCertificate.life_index_delta}% ELI</span></div>
                                    <div>Carbon Saved: <span className="text-emerald-300">{data.resurrectionCertificate.embodied_carbon_saved_kg} kg CO2e</span></div>
                                    <div>e-Waste Diverted: <span className="text-emerald-300">{data.resurrectionCertificate.diverted_e_waste_grams}g</span></div>
                                </div>
                            </div>
                        )}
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
