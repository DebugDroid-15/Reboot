import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Wrench, ShieldCheck, AlertCircle, ArrowRight, Thermometer, CheckSquare } from 'lucide-react';

export default function SurgeryPlan() {
    const { phase, data } = useDemo();
    const isVisible = ['SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'SURGERY';

    if (!isVisible) return null;

    const hasSteps = data.repairPlan && data.repairPlan.steps && data.repairPlan.steps.length > 0;
    const tempRange = data.repairPlan?.safeTemperatureRange || '340°C - 360°C';
    const verifProc = data.repairPlan?.verificationProcedure || 'DMM voltage rail test';

    return (
        <motion.div 
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_20px_rgba(0,229,255,0.3)]' : 'border-gray-800'} col-span-full`}
        >
            <div className="flex flex-wrap justify-between items-center mb-6 border-b border-white/10 pb-4 gap-2">
                <div className="flex items-center gap-3">
                    <Wrench className="w-6 h-6 text-primary" />
                    <div>
                        <h2 className="text-xl font-mono text-white tracking-widest uppercase">Targeted Hardware Surgery Plan</h2>
                        <p className="text-xs font-mono text-gray-400">JEDEC-Audited Hot-Air Rework & Controlled Reflow Procedures</p>
                    </div>
                </div>
                <div className="flex items-center gap-3">
                    <div className="flex items-center gap-1.5 text-xs font-mono text-amber-300 bg-amber-500/10 px-3 py-1 rounded border border-amber-500/30">
                        <Thermometer className="w-4 h-4 text-amber-400" />
                        <span>Safe Profile: {tempRange}</span>
                    </div>
                    <div className="flex items-center gap-1.5 text-xs font-mono text-emerald-400 bg-emerald-500/10 px-3 py-1 rounded border border-emerald-500/30">
                        <ShieldCheck className="w-4 h-4" />
                        <span>Non-Destructive Rework</span>
                    </div>
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <div className="lg:col-span-2 space-y-3">
                    <h3 className="font-mono text-xs text-gray-300 uppercase tracking-wider mb-2 flex items-center gap-2">
                        <AlertCircle className="w-4 h-4 text-primary" />
                        Prescribed Repair Sequence
                    </h3>
                    {hasSteps ? (
                        data.repairPlan.steps.map((step, idx) => (
                            <div key={idx} className="bg-black/60 border border-gray-800 p-4 rounded-lg flex items-start gap-4 hover:border-gray-700 transition-colors">
                                <span className="font-mono text-xs font-bold bg-primary/20 text-primary border border-primary/40 px-2 py-1 rounded mt-0.5">
                                    0{idx + 1}
                                </span>
                                <div className="text-xs font-mono text-gray-200 leading-relaxed">
                                    {step}
                                </div>
                            </div>
                        ))
                    ) : (
                        <div className="p-4 bg-black/40 border border-gray-800 rounded font-mono text-sm text-gray-400">
                            No component-level surgery required. Board is within nominal operational boundaries.
                        </div>
                    )}
                </div>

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

                        <div className="mt-6 pt-4 border-t border-gray-800/80">
                            <span className="text-[11px] font-mono text-gray-400 uppercase tracking-wider block mb-2 flex items-center gap-1.5">
                                <CheckSquare className="w-3.5 h-3.5 text-primary" />
                                Mandatory Verification Gate
                            </span>
                            <div className="text-xs font-mono text-gray-300 bg-black/60 p-2.5 rounded border border-gray-800 leading-relaxed">
                                {verifProc}
                            </div>
                        </div>
                    </div>

                    <div className="mt-6 pt-4 border-t border-gray-800/80">
                        <div className="text-[11px] font-mono text-gray-500 flex items-center gap-1.5">
                            <ArrowRight className="w-3.5 h-3.5 text-primary" />
                            <span>Estimated salvage value retention: 85% - 94%</span>
                        </div>
                    </div>
                </div>
            </div>
        </motion.div>
    );
}
