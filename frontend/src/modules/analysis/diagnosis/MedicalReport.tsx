import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { AlertTriangle, ShieldCheck, HelpCircle, FileText, CheckCircle2, Activity } from 'lucide-react';

export default function MedicalReport() {
    const { phase, data } = useDemo();
    const isVisible = ['DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'DIAGNOSIS';

    if (!isVisible) return null;

    const isFault = data.diagnosis.affectedComponent !== 'None';
    const faultStatus = data.diagnosis.faultStatus || (isFault ? 'Suspected (Requires Bench Test)' : 'Verified Nominal');

    return (
        <motion.div 
            initial={{ opacity: 0, x: -20 }} animate={{ opacity: 1, x: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-amber-400/80 shadow-[0_0_20px_rgba(255,170,0,0.25)]' : 'border-gray-800'}`}
        >
            <div className="flex justify-between items-center mb-6 border-b border-white/10 pb-4">
                <div className="flex items-center gap-2">
                    <FileText className="w-5 h-5 text-amber-400" />
                    <h2 className="text-xl font-mono text-white tracking-widest uppercase">Clinical Observation & Triage</h2>
                </div>
                <div className="flex items-center gap-3">
                    <span className="text-gray-400 font-mono text-xs uppercase bg-white/5 px-2.5 py-1 rounded border border-white/10">
                        Case ID: {data.patientId}
                    </span>
                    <span className="text-primary font-mono text-xs uppercase bg-primary/10 px-2.5 py-1 rounded border border-primary/30">
                        {data.boardName}
                    </span>
                </div>
            </div>

            <div className="flex items-start gap-4 mb-6 bg-black/40 p-4 border border-gray-800 rounded-lg">
                <div className={`p-3 rounded border ${isFault ? 'bg-amber-500/10 border-amber-500/40 text-amber-400' : 'bg-emerald-500/10 border-emerald-500/40 text-emerald-400'}`}>
                    {isFault ? <AlertTriangle className="w-6 h-6" /> : <ShieldCheck className="w-6 h-6" />}
                </div>
                <div className="flex-1">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                        <h3 className="font-mono text-white text-base font-bold">{data.diagnosis.observation}</h3>
                        <span className={`text-[11px] font-mono px-2 py-0.5 rounded border ${isFault ? 'bg-amber-500/20 text-amber-300 border-amber-500/40' : 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40'}`}>
                            {faultStatus}
                        </span>
                    </div>
                    <p className="text-gray-400 font-mono text-xs mt-1">
                        Isolated Component Net: <span className="text-gray-200 font-semibold">{data.diagnosis.affectedComponent}</span>
                    </p>
                </div>
            </div>

            <div className="grid grid-cols-2 gap-4 mb-6">
                <div className="bg-black/60 p-4 border border-gray-800 rounded-lg">
                    <span className="block text-gray-500 font-mono text-xs uppercase mb-1">Architectural Severity</span>
                    <span className={`font-bold font-mono text-lg uppercase ${data.diagnosis.severity === 'Critical' ? 'text-rose-500' : data.diagnosis.severity === 'High' ? 'text-amber-400' : 'text-emerald-400'}`}>
                        {data.diagnosis.severity}
                    </span>
                </div>
                <div className="bg-black/60 p-4 border border-gray-800 rounded-lg">
                    <span className="block text-gray-500 font-mono text-xs uppercase mb-1">Diagnostic Confidence</span>
                    <span className="text-white font-bold font-mono text-lg">{data.diagnosis.probability}%</span>
                </div>
            </div>

            <div className="bg-black/60 p-4 border border-gray-800 rounded-lg">
                <span className="block text-gray-400 font-mono text-xs uppercase tracking-wider mb-3 flex items-center gap-1.5">
                    <HelpCircle className="w-3.5 h-3.5 text-primary" />
                    Explainable Diagnostic Evidence Trace
                </span>
                <ul className="space-y-2.5">
                    {data.diagnosis.reasoning.map((r, i) => (
                        <li key={i} className="flex gap-2.5 text-xs font-mono text-gray-300 leading-relaxed">
                            <span className="text-amber-400 font-bold select-none">{">"}</span>
                            <span>{r}</span>
                        </li>
                    ))}
                </ul>
                {data.diagnosis.evidenceTrace && (
                    <div className="mt-4 pt-3 border-t border-gray-800 text-[11px] font-mono text-primary/90 flex items-center gap-1.5">
                        <CheckCircle2 className="w-3.5 h-3.5" />
                        <span>{data.diagnosis.evidenceTrace}</span>
                    </div>
                )}
            </div>

            {data.rootCauseAnalysis && (
                <div className="mt-6 bg-black/70 p-4 border border-primary/20 rounded-lg">
                    <span className="block text-primary font-mono text-xs uppercase tracking-wider mb-2 font-bold flex items-center gap-1.5">
                        <Activity className="w-3.5 h-3.5 text-primary" />
                        Root Cause Hypothesis & Differential Alternatives
                    </span>
                    <div className="mb-3 flex items-center justify-between flex-wrap gap-2">
                        <span className="text-white font-mono text-sm font-semibold">{data.rootCauseAnalysis.primary_hypothesis}</span>
                        <span className="text-xs font-mono text-cyan-400 bg-cyan-950/60 px-2 py-0.5 rounded border border-cyan-500/30">
                            Confidence: {Math.round(data.rootCauseAnalysis.confidence_score * 100)}%
                        </span>
                    </div>

                    {data.rootCauseAnalysis.alternative_explanations && data.rootCauseAnalysis.alternative_explanations.length > 0 && (
                        <div className="mt-3 pt-3 border-t border-gray-800">
                            <span className="text-gray-400 font-mono text-xs uppercase block mb-1.5">Alternative Differential Explanations:</span>
                            <ul className="space-y-1">
                                {data.rootCauseAnalysis.alternative_explanations.map((alt, idx) => (
                                    <li key={idx} className="text-gray-400 font-mono text-xs flex items-start gap-1.5">
                                        <span className="text-gray-600 select-none">•</span>
                                        <span>{alt}</span>
                                    </li>
                                ))}
                            </ul>
                        </div>
                    )}
                </div>
            )}
        </motion.div>
    );
}
