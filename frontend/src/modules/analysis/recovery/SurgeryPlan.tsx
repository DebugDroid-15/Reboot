import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { 
    Wrench, ShieldCheck, AlertCircle, Thermometer, CheckSquare, 
    Layers, Sparkles, CheckCircle2, Award, Zap, Activity, X
} from 'lucide-react';

export default function SurgeryPlan() {
    const { phase, data, submitPostRepairVerification } = useDemo();
    const [isVerifying, setIsVerifying] = useState(false);
    const [submitting, setSubmitting] = useState(false);
    const [verificationSource, setVerificationSource] = useState<'manual_dmm' | 'physical_serial_bridge' | 'calibrated_simulator'>('manual_dmm');
    const [verificationSuccess, setVerificationSuccess] = useState<boolean | null>(null);

    // Default bench verification measurements
    const [rails, setRails] = useState([
        { net_name: "5V_MAIN", measured_value: 5.01, nominal_value: 5.0, tolerance_pct: 5.0, unit: "V", critical: true },
        { net_name: "3V3_AUX", measured_value: 3.32, nominal_value: 3.3, tolerance_pct: 5.0, unit: "V", critical: true },
        { net_name: "VIN_RAW", measured_value: 9.05, nominal_value: 9.0, tolerance_pct: 25.0, unit: "V", critical: false }
    ]);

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

    const handleRunVerification = async () => {
        setSubmitting(true);
        try {
            const formatted = rails.map(r => ({
                net_name: r.net_name,
                measured_value: Number(r.measured_value),
                unit: r.unit,
                source: verificationSource
            }));
            const res = await submitPostRepairVerification(formatted, verificationSource);
            if (res && res.is_certified) {
                setVerificationSuccess(true);
            } else {
                setVerificationSuccess(false);
            }
        } catch (e) {
            console.error("Verification error:", e);
            setVerificationSuccess(false);
        } finally {
            setSubmitting(false);
        }
    };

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
                    <button
                        onClick={() => setIsVerifying(true)}
                        className="flex items-center gap-1.5 text-xs font-mono text-black bg-primary px-3.5 py-1.5 rounded font-bold hover:bg-white transition-all shadow-[0_0_15px_rgba(0,229,255,0.4)] ml-2"
                    >
                        <Zap className="w-3.5 h-3.5" />
                        Verify Rework on Bench
                    </button>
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
                            <div className="mt-5 pt-4 border-t border-gray-800/80 bg-emerald-950/30 p-3.5 rounded border border-emerald-500/40">
                                <div className="flex justify-between items-center mb-1.5">
                                    <span className="text-xs font-mono font-bold text-emerald-400 flex items-center gap-1.5">
                                        <Award className="w-4 h-4 text-emerald-400" />
                                        {data.resurrectionCertificate.resurrection_status}
                                    </span>
                                    <span className="text-[9px] font-mono text-gray-400">
                                        {data.resurrectionCertificate.certificate_id}
                                    </span>
                                </div>
                                <div className="text-[11px] font-mono text-gray-300 space-y-1">
                                    <div>Recovery: <span className="text-emerald-300 font-bold">+{data.resurrectionCertificate.life_index_delta}% ELI</span></div>
                                    <div>Carbon Saved: <span className="text-emerald-300">{data.resurrectionCertificate.embodied_carbon_saved_kg} kg CO2e</span></div>
                                    <div>e-Waste Diverted: <span className="text-emerald-300">{data.resurrectionCertificate.diverted_e_waste_grams}g</span></div>
                                    <div>Second Life Role: <span className="text-cyan-300 font-semibold">{data.resurrectionCertificate.recommended_second_life_role}</span></div>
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

            {/* Post-Repair Bench Verification Modal */}
            <AnimatePresence>
                {isVerifying && (
                    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/80 backdrop-blur-sm p-4">
                        <motion.div 
                            initial={{ opacity: 0, scale: 0.95 }}
                            animate={{ opacity: 1, scale: 1 }}
                            exit={{ opacity: 0, scale: 0.95 }}
                            className="bg-[#0b0e14] border border-primary/50 max-w-xl w-full p-6 rounded-xl shadow-[0_0_50px_rgba(0,229,255,0.2)]"
                        >
                            <div className="flex justify-between items-center mb-4 border-b border-gray-800 pb-3">
                                <div className="flex items-center gap-2">
                                    <Activity className="w-5 h-5 text-primary" />
                                    <h3 className="font-mono text-base text-white font-bold uppercase tracking-wider">
                                        HIL Post-Repair Bench Certification
                                    </h3>
                                </div>
                                <button 
                                    onClick={() => { setIsVerifying(false); setVerificationSuccess(null); }}
                                    className="text-gray-400 hover:text-white"
                                >
                                    <X className="w-5 h-5" />
                                </button>
                            </div>

                            <p className="text-xs font-mono text-gray-400 mb-4">
                                Acquire or enter bench multimeter readings following rework of <strong className="text-white">{data.diagnosis?.affectedComponent || 'identified part'}</strong>.
                            </p>

                            <div className="mb-4">
                                <label className="block text-xs font-mono text-gray-400 mb-2 uppercase">Telemetry Acquisition Mode</label>
                                <div className="grid grid-cols-3 gap-2">
                                    {[
                                        { id: 'manual_dmm', label: 'Manual DMM' },
                                        { id: 'physical_serial_bridge', label: 'USB-Serial Probe' },
                                        { id: 'calibrated_simulator', label: 'Calibrated HIL' },
                                    ].map(src => (
                                        <button
                                            key={src.id}
                                            type="button"
                                            onClick={() => setVerificationSource(src.id as any)}
                                            className={`p-2 text-xs font-mono rounded border transition ${verificationSource === src.id ? 'border-primary bg-primary/20 text-white' : 'border-gray-800 bg-black/40 text-gray-400'}`}
                                        >
                                            {src.label}
                                        </button>
                                    ))}
                                </div>
                            </div>

                            <div className="space-y-3 mb-6">
                                <label className="block text-xs font-mono text-gray-400 uppercase">Measured Post-Rework Voltage Rails</label>
                                {rails.map((rail, idx) => (
                                    <div key={idx} className="flex items-center gap-3 bg-black/50 p-2.5 rounded border border-gray-800">
                                        <span className="font-mono text-xs text-white font-bold w-24">{rail.net_name}</span>
                                        <input
                                            type="number"
                                            step="0.01"
                                            value={rail.measured_value}
                                            onChange={e => {
                                                const val = parseFloat(e.target.value);
                                                setRails(prev => prev.map((r, i) => i === idx ? { ...r, measured_value: val } : r));
                                            }}
                                            className="bg-black border border-gray-700 px-3 py-1 text-sm font-mono text-primary rounded w-24 text-right"
                                        />
                                        <span className="font-mono text-xs text-gray-400">{rail.unit}</span>
                                        <span className="font-mono text-[10px] text-gray-500 ml-auto">
                                            Nominal: {rail.nominal_value}V (±{rail.tolerance_pct}%)
                                        </span>
                                    </div>
                                ))}
                            </div>

                            {verificationSuccess !== null && (
                                <div className={`mb-4 p-3 rounded font-mono text-xs flex items-center gap-2 border ${verificationSuccess ? 'bg-emerald-950/40 border-emerald-500/50 text-emerald-300' : 'bg-rose-950/40 border-rose-500/50 text-rose-300'}`}>
                                    {verificationSuccess ? <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" /> : <AlertCircle className="w-4 h-4 text-rose-400 shrink-0" />}
                                    <span>
                                        {verificationSuccess ? 'Recovery Verified! Electronic Life Index restored and official certificate issued.' : 'Verification failed: One or more rails exceeded strict tolerances.'}
                                    </span>
                                </div>
                            )}

                            <div className="flex justify-end gap-3 pt-3 border-t border-gray-800">
                                <button
                                    onClick={() => { setIsVerifying(false); setVerificationSuccess(null); }}
                                    className="px-4 py-2 font-mono text-xs text-gray-400 hover:text-white"
                                >
                                    Close
                                </button>
                                <button
                                    disabled={submitting}
                                    onClick={handleRunVerification}
                                    className="px-5 py-2 font-mono text-xs font-bold text-black bg-primary rounded hover:bg-white transition flex items-center gap-2"
                                >
                                    {submitting ? 'Certifying...' : 'Certify Post-Repair Telemetry'}
                                </button>
                            </div>
                        </motion.div>
                    </div>
                )}
            </AnimatePresence>
        </motion.div>
    );
}
