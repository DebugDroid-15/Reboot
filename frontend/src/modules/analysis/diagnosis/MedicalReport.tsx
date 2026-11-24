import { useState } from 'react';
import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { AlertTriangle, ShieldCheck, HelpCircle, FileText, CheckCircle2, Activity, Bot } from 'lucide-react';
import DiagnosticChat from '../../../components/DiagnosticChat';

export default function MedicalReport() {
    const { phase, data } = useDemo();
    const [showChat, setShowChat] = useState(false);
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

            {/* Phase 7: Cascading Failure Risk Analysis */}
            {data.cascadingRisks && data.cascadingRisks.length > 0 && (
                <div className="mt-6 bg-rose-950/20 p-4 border border-rose-500/30 rounded-lg">
                    <span className="block text-rose-400 font-mono text-xs uppercase tracking-wider mb-2 font-bold flex items-center gap-1.5">
                        <AlertTriangle className="w-3.5 h-3.5 text-rose-400" />
                        Cascading Failure Propagation Risk
                    </span>
                    <div className="space-y-3">
                        {data.cascadingRisks.map((risk, rIdx) => (
                            <div key={rIdx} className="bg-black/60 p-3 rounded border border-rose-500/20">
                                <div className="flex justify-between items-center mb-1.5">
                                    <span className="text-white font-mono text-xs font-semibold">{risk.failure_event}</span>
                                    <span className="text-[10px] font-mono font-bold text-rose-400 bg-rose-500/10 px-2 py-0.5 rounded border border-rose-500/30">
                                        {risk.risk_level}
                                    </span>
                                </div>
                                <div className="text-[11px] font-mono text-gray-300 mb-1.5 flex items-center gap-1 flex-wrap">
                                    <span className="text-gray-500">Path:</span>
                                    {risk.propagation_path.map((node, nIdx) => (
                                        <span key={nIdx} className="flex items-center gap-1">
                                            <span className="text-rose-300 bg-rose-950/40 px-1.5 py-0.5 rounded text-[10px]">{node}</span>
                                            {nIdx < risk.propagation_path.length - 1 && <span className="text-gray-600">→</span>}
                                        </span>
                                    ))}
                                </div>
                                <div className="text-[10px] font-mono text-amber-300/90 bg-amber-950/30 p-2 rounded border border-amber-500/20">
                                    <span className="font-bold">Isolation Safeguard: </span>
                                    {risk.prevention_isolation_rule}
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            )}

            {/* Phase 7: Next Most Informative Measurement (NMIM) */}
            {data.nextInformativeMeasurement && (
                <div className="mt-6 bg-cyan-950/20 p-4 border border-cyan-500/30 rounded-lg">
                    <div className="flex justify-between items-center mb-2">
                        <span className="text-cyan-400 font-mono text-xs uppercase tracking-wider font-bold flex items-center gap-1.5">
                            <Activity className="w-3.5 h-3.5 text-cyan-400" />
                            Next Most Informative Measurement (NMIM)
                        </span>
                        <span className="text-[10px] font-mono text-cyan-300 bg-cyan-500/10 px-2 py-0.5 rounded border border-cyan-500/30">
                            Priority: {data.nextInformativeMeasurement.priority}
                        </span>
                    </div>
                    <div className="bg-black/60 p-3 rounded border border-cyan-500/20 space-y-2">
                        <div className="flex justify-between items-center text-xs font-mono">
                            <span className="text-gray-400">Target Net:</span>
                            <span className="text-white font-semibold">{data.nextInformativeMeasurement.target_net}</span>
                        </div>
                        <div className="flex justify-between items-center text-xs font-mono">
                            <span className="text-gray-400">Instrument Mode:</span>
                            <span className="text-cyan-300">{data.nextInformativeMeasurement.instrument_mode}</span>
                        </div>
                        <div className="flex justify-between items-center text-xs font-mono">
                            <span className="text-gray-400">Expected Nominal:</span>
                            <span className="text-emerald-400">{data.nextInformativeMeasurement.expected_nominal}</span>
                        </div>
                        <div className="text-[11px] font-mono text-gray-400 border-t border-gray-800 pt-2">
                            <span className="text-gray-500 block mb-1">Probe Test Points:</span>
                            <div className="flex flex-wrap gap-1.5">
                                {data.nextInformativeMeasurement.probe_test_points.map((pt, pIdx) => (
                                    <span key={pIdx} className="bg-white/5 border border-white/10 px-2 py-0.5 rounded text-[10px] text-gray-200">
                                        {pt}
                                    </span>
                                ))}
                            </div>
                        </div>
                        <p className="text-[10px] font-mono text-gray-300 bg-cyan-950/30 p-2 rounded border border-cyan-500/20 leading-relaxed">
                            {data.nextInformativeMeasurement.rationale}
                        </p>
                    </div>
                </div>
            )}

            {/* Embedded Interactive AI Diagnostic Consultation */}
            <div className="mt-6 pt-4 border-t border-gray-800">
                <button
                    type="button"
                    onClick={() => setShowChat(!showChat)}
                    className="w-full py-2.5 px-4 bg-primary/10 border border-primary/30 rounded text-primary font-mono text-xs uppercase tracking-wider flex items-center justify-between hover:bg-primary/20 transition cursor-pointer"
                >
                    <span className="flex items-center gap-2">
                        <Bot className="w-4 h-4 text-primary" />
                        {showChat ? 'Close AI Diagnostic Assistant' : 'Launch Autonomous Diagnostic Consultation'}
                    </span>
                    <span className="text-[10px] text-gray-400 font-mono">
                        {showChat ? '▲ Collapse' : '▼ Expand'}
                    </span>
                </button>
                {showChat && (
                    <div className="mt-4">
                        <DiagnosticChat 
                            failureTitle={data.diagnosis.observation || "Circuit Failure"} 
                            boardName={data.boardName || "Circuit Board"} 
                        />
                    </div>
                )}
            </div>
        </motion.div>
    );
}
