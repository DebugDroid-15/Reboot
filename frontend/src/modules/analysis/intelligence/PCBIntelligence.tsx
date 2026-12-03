import { useState } from 'react';
import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Cpu, Zap, Info, X, ShieldAlert, CheckCircle, Network } from 'lucide-react';
import type { DatasheetInfo } from '../../../services/types';

export default function PCBIntelligence() {
    const { phase, data, uploadedImage } = useDemo();
    const [selectedMpn, setSelectedMpn] = useState<string | null>(null);

    const isVisible = ['INTELLIGENCE', 'DIGITAL_TWIN', 'VITALS', 'DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'INTELLIGENCE';

    if (!isVisible) return null;

    // Prefer annotated image from backend
    const displayImage = (data as any).processed_image_base64 || uploadedImage;
    const datasheets = (data as any).datasheets || {};
    const circuitUnder = data.circuitUnderstanding;
    const activeDatasheet: DatasheetInfo | undefined = selectedMpn ? datasheets[selectedMpn] : undefined;

    return (
        <motion.div 
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_20px_rgba(0,229,255,0.3)]' : 'border-gray-800'} col-span-full`}
        >
            <div className="flex justify-between items-center mb-6 border-b border-white/10 pb-4">
                <div className="flex items-center gap-2">
                    <Cpu className="w-5 h-5 text-primary" />
                    <h2 className="text-xl font-mono text-white tracking-widest uppercase">Deep PCB Intelligence & Circuit Understanding</h2>
                </div>
                <div className="flex items-center gap-3">
                    <span className="text-gray-400 font-mono text-xs uppercase bg-white/5 px-2.5 py-1 rounded border border-white/10">
                        {data.components.length} Components Isolated
                    </span>
                    <span className="text-primary font-mono text-xs uppercase animate-pulse">Telemetry Active</span>
                </div>
            </div>

            {/* Split View: Optical Image and Component List */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">
                <div className="lg:col-span-2 relative bg-black border border-gray-800 rounded flex items-center justify-center min-h-[400px] overflow-hidden group">
                    <div className="absolute inset-0 bg-[linear-gradient(to_right,#00e5ff10_1px,transparent_1px),linear-gradient(to_bottom,#00e5ff10_1px,transparent_1px)] bg-[size:40px_40px]"></div>
                    <div className="relative z-10 w-full h-full p-4 flex items-center justify-center">
                        <div className="w-full h-full max-w-2xl bg-gray-950/90 border border-gray-700/80 relative overflow-hidden flex items-center justify-center rounded-lg">
                            {displayImage ? (
                                <img src={displayImage} alt="PCB Analysis" className="max-w-full max-h-[500px] object-contain" />
                            ) : (
                                <div className="w-full h-full p-6 flex flex-col justify-between bg-[radial-gradient(circle_at_center,rgba(0,229,255,0.08),transparent_70%)]">
                                    <div className="flex justify-between items-center border-b border-primary/20 pb-2">
                                        <span className="text-[11px] font-mono text-primary uppercase tracking-widest">
                                            Interactive PCB Schematic Blueprint • {data.boardName}
                                        </span>
                                        <span className="text-[10px] font-mono text-emerald-400 bg-emerald-500/10 border border-emerald-500/30 px-2 py-0.5 rounded">
                                            PROFILE MAPPED
                                        </span>
                                    </div>
                                    <div className="grid grid-cols-2 sm:grid-cols-3 gap-3 my-4">
                                        {data.components.slice(0, 6).map((c, cIdx) => {
                                            const isCrit = c.status === 'Critical';
                                            const isWarn = c.status === 'Warning';
                                            return (
                                                <div
                                                    key={cIdx}
                                                    onClick={() => datasheets[c.name] && setSelectedMpn(c.name)}
                                                    className={`p-3 rounded border font-mono text-xs transition-all cursor-pointer ${
                                                        isCrit
                                                            ? 'bg-rose-950/30 border-rose-500/50 text-rose-200 shadow-[0_0_15px_rgba(244,63,94,0.2)]'
                                                            : isWarn
                                                            ? 'bg-amber-950/30 border-amber-500/50 text-amber-200'
                                                            : 'bg-black/70 border-primary/30 text-gray-200 hover:border-primary'
                                                    }`}
                                                >
                                                    <div className="flex items-center justify-between mb-1">
                                                        <span className="text-[10px] text-primary font-bold">{c.reference_designator || `U${cIdx + 1}`}</span>
                                                        <span className={`w-2 h-2 rounded-full ${isCrit ? 'bg-rose-500 animate-ping' : isWarn ? 'bg-amber-400' : 'bg-emerald-400'}`} />
                                                    </div>
                                                    <div className="font-bold text-white truncate">{c.name}</div>
                                                    <div className="text-[10px] text-gray-400 truncate">{c.package_type || c.type}</div>
                                                </div>
                                            );
                                        })}
                                    </div>
                                    <div className="text-[10px] font-mono text-gray-400 flex justify-between items-center border-t border-gray-800 pt-2">
                                        <span>Bench Preset Mode (Upload or run Live Sample Scan for pixel HUD)</span>
                                        <span className="text-primary">{data.components.length} Nodes Mapped</span>
                                    </div>
                                </div>
                            )}
                        </div>
                    </div>
                    {isActive && <div className="absolute left-0 w-full h-1 bg-primary/50 shadow-[0_0_15px_#00e5ff] animate-scan z-20"></div>}
                </div>

                <div className="flex flex-col gap-3 overflow-y-auto max-h-[440px] pr-2 custom-scrollbar">
                    {data.components.map((comp, idx) => {
                        const tier = comp.intelligence_tier || 'Identified';
                        const tierStyle = tier === 'Identified' 
                            ? 'bg-cyan-950/60 text-cyan-400 border-cyan-500/30' 
                            : tier === 'Classified' 
                            ? 'bg-amber-950/60 text-amber-400 border-amber-500/30' 
                            : 'bg-slate-800/80 text-slate-400 border-slate-700';

                        const hasDs = Boolean(datasheets[comp.name]);

                        return (
                            <div 
                                key={idx} 
                                onClick={() => hasDs && setSelectedMpn(comp.name)}
                                className={`bg-black/50 border p-3 rounded font-mono text-sm transition-all cursor-pointer ${
                                    selectedMpn === comp.name ? 'border-primary shadow-[0_0_10px_rgba(0,229,255,0.2)]' : 'border-gray-800 hover:border-gray-700'
                                }`}
                            >
                                <div className="flex justify-between items-center mb-1.5 border-b border-gray-800 pb-1.5">
                                    <div className="flex items-center gap-2">
                                        <span className="text-white font-bold">{comp.name}</span>
                                        {comp.reference_designator && (
                                            <span className="text-[10px] bg-primary/20 text-primary border border-primary/30 px-1 py-0.5 rounded font-bold">
                                                {comp.reference_designator}
                                            </span>
                                        )}
                                    </div>
                                    <span className="text-primary text-xs">Conf: {comp.confidence}%</span>
                                </div>
                                
                                <div className="flex items-center gap-1.5 mb-2 flex-wrap">
                                    <span className={`text-[10px] px-1.5 py-0.5 rounded border uppercase tracking-wider font-semibold ${tierStyle}`}>
                                        {tier}
                                    </span>
                                    {comp.package_type && (
                                        <span className="text-[10px] text-gray-400 bg-gray-900 border border-gray-800 px-1.5 py-0.5 rounded">
                                            {comp.package_type}
                                        </span>
                                    )}
                                    {hasDs && (
                                        <span className="text-[10px] text-primary/80 bg-primary/10 border border-primary/20 px-1.5 py-0.5 rounded ml-auto flex items-center gap-1">
                                            <Info className="w-2.5 h-2.5" /> Datasheet
                                        </span>
                                    )}
                                </div>

                                <div className="flex justify-between text-xs mb-1">
                                    <span className="text-gray-500">Role:</span>
                                    <span className="text-gray-300 truncate max-w-[190px]" title={comp.role}>{comp.role}</span>
                                </div>
                                <div className="flex justify-between text-xs mb-1">
                                    <span className="text-gray-500">Subsystem:</span>
                                    <span className="text-gray-300">
                                        {comp.subsystem || (
                                            comp.type === 'LDO' || comp.type === 'Passive' ? 'Power' :
                                            comp.type === 'MCU' || comp.type === 'Oscillator' ? 'Processing' :
                                            comp.type === 'Interface' || comp.type === 'USB-UART' ? 'Communication' : 'I/O'
                                        )}
                                    </span>
                                </div>
                                {comp.evidence_source && (
                                    <div className="flex justify-between text-[11px] mb-1">
                                        <span className="text-gray-500">Evidence:</span>
                                        <span className="text-gray-400 truncate max-w-[180px]" title={comp.evidence_source}>{comp.evidence_source}</span>
                                    </div>
                                )}
                                <div className="flex justify-between text-xs">
                                    <span className="text-gray-500">Status:</span>
                                    <span className={`${comp.status === 'Healthy' ? 'text-success' : comp.status === 'Warning' ? 'text-warning' : 'text-critical'}`}>
                                        {comp.status}
                                    </span>
                                </div>
                            </div>
                        );
                    })}
                </div>
            </div>

            {/* Interactive Datasheet Viewer Modal / Drawer */}
            {activeDatasheet && (
                <div className="mb-6 bg-gray-950/90 border border-cyan-500/40 rounded-lg p-5 font-mono relative shadow-2xl">
                    <button 
                        onClick={() => setSelectedMpn(null)}
                        className="absolute top-4 right-4 text-gray-400 hover:text-white p-1 rounded bg-white/5"
                    >
                        <X className="w-4 h-4" />
                    </button>
                    
                    <div className="flex items-center gap-2 mb-3">
                        <Zap className="w-4 h-4 text-primary" />
                        <h3 className="text-base text-white font-bold tracking-wide">
                            Technical Semiconductor Datasheet: {activeDatasheet.part_number}
                        </h3>
                        <span className="text-xs bg-cyan-950 text-cyan-400 border border-cyan-500/30 px-2 py-0.5 rounded">
                            {activeDatasheet.manufacturer}
                        </span>
                        {activeDatasheet.is_verified_datasheet && (
                            <span className="text-xs bg-emerald-950/60 text-emerald-400 border border-emerald-500/30 px-2 py-0.5 rounded flex items-center gap-1">
                                <CheckCircle className="w-3 h-3" /> JEDEC Audited
                            </span>
                        )}
                    </div>

                    <p className="text-xs text-gray-300 mb-4">{activeDatasheet.functional_description}</p>

                    <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-xs mb-4">
                        <div className="bg-black/60 p-2.5 rounded border border-gray-800">
                            <span className="text-gray-500 block mb-1">Standard Package</span>
                            <span className="text-gray-200 font-semibold">{activeDatasheet.package.standard_name} ({activeDatasheet.package.pin_count ? `${activeDatasheet.package.pin_count}-Lead` : 'SMD'})</span>
                        </div>
                        <div className="bg-black/60 p-2.5 rounded border border-gray-800">
                            <span className="text-gray-500 block mb-1">Operating Voltage</span>
                            <span className="text-emerald-400 font-semibold">{activeDatasheet.electrical_characteristics.voltage_nominal} ({activeDatasheet.electrical_characteristics.voltage_range})</span>
                        </div>
                        <div className="bg-black/60 p-2.5 rounded border border-gray-800">
                            <span className="text-gray-500 block mb-1">Max Operating Current</span>
                            <span className="text-amber-400 font-semibold">{activeDatasheet.electrical_characteristics.operating_current_max_ma ? `${activeDatasheet.electrical_characteristics.operating_current_max_ma} mA` : 'N/A'}</span>
                        </div>
                        <div className="bg-black/60 p-2.5 rounded border border-gray-800">
                            <span className="text-gray-500 block mb-1">Safe Rework Thermals</span>
                            <span className="text-primary font-semibold">
                                {activeDatasheet.rework_parameters.safe_temperature_range_c ? `${activeDatasheet.rework_parameters.safe_temperature_range_c[0]}°C - ${activeDatasheet.rework_parameters.safe_temperature_range_c[1]}°C` : '320°C - 340°C'}
                            </span>
                        </div>
                    </div>

                    {activeDatasheet.pin_configuration && activeDatasheet.pin_configuration.length > 0 && (
                        <div className="mb-3">
                            <span className="text-xs text-gray-400 uppercase tracking-wider block mb-1.5">Pin Configuration & Signal Netout:</span>
                            <div className="flex flex-wrap gap-1.5">
                                {activeDatasheet.pin_configuration.map((pin, i) => (
                                    <span key={i} className="text-[11px] bg-gray-900 border border-gray-800 px-2 py-0.5 rounded text-gray-300">
                                        {pin}
                                    </span>
                                ))}
                            </div>
                        </div>
                    )}

                    <div className="text-[11px] text-gray-500 border-t border-gray-800 pt-2 flex justify-between items-center flex-wrap gap-2">
                        <span>Source: {activeDatasheet.provenance.source}</span>
                        <span>Salvage Valuation: ${activeDatasheet.salvage_value_usd?.toFixed(2) || '0.50'} USD</span>
                    </div>
                </div>
            )}

            {/* Circuit Understanding & Functional Circuits Section */}
            {circuitUnder && (
                <div className="mt-2 bg-black/60 p-5 rounded-lg border border-gray-800 font-mono">
                    <div className="flex items-center justify-between mb-4 flex-wrap gap-2">
                        <div className="flex items-center gap-2">
                            <Network className="w-5 h-5 text-primary" />
                            <h3 className="text-sm font-bold text-white uppercase tracking-wider">Functional Circuit Understanding & Topology Hypotheses</h3>
                        </div>
                        <span className="text-xs text-gray-400 bg-gray-900 px-2.5 py-1 rounded border border-gray-800">
                            {circuitUnder.functional_circuits.length} Circuits Inferred | {circuitUnder.ref_des_match_count} Silk Labels Matched
                        </span>
                    </div>

                    {/* Functional Circuit Cards */}
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-4">
                        {circuitUnder.functional_circuits.map((circ, idx) => (
                            <div key={idx} className="bg-black/40 border border-gray-800 p-3 rounded text-xs">
                                <div className="flex justify-between items-start mb-2">
                                    <span className="text-white font-bold">{circ.circuit_name}</span>
                                    <span className={`text-[10px] px-1.5 py-0.5 rounded ${circ.status === 'Nominal' ? 'bg-emerald-950 text-emerald-400 border border-emerald-500/30' : 'bg-rose-950 text-rose-400 border border-rose-500/30'}`}>
                                        {circ.status}
                                    </span>
                                </div>
                                <p className="text-gray-400 text-[11px] mb-2">{circ.circuit_role}</p>
                                <div className="text-[11px] text-gray-500 mb-1">
                                    Rails: <span className="text-gray-300">{circ.primary_voltage_rails.join(', ')}</span>
                                </div>
                                <div className="text-[11px] text-gray-500">
                                    Nodes: <span className="text-primary">{circ.key_components.slice(0, 3).join(', ')}</span>
                                </div>
                            </div>
                        ))}
                    </div>

                    {/* Topology Hypotheses */}
                    {circuitUnder.topology_hypotheses.length > 0 && (
                        <div className="mb-4">
                            <span className="text-xs text-gray-400 uppercase tracking-wider block mb-2 font-semibold">
                                Testable Topology Hypotheses:
                            </span>
                            <div className="space-y-2">
                                {circuitUnder.topology_hypotheses.map((hyp, i) => (
                                    <div key={i} className="bg-gray-900/60 border border-gray-800 p-3 rounded text-xs flex flex-col md:flex-row md:items-center justify-between gap-2">
                                        <div>
                                            <div className="flex items-center gap-2 mb-1">
                                                <span className="text-primary font-bold">{hyp.hypothesis_id}: {hyp.description}</span>
                                                <span className="text-[10px] bg-cyan-950/80 text-cyan-300 border border-cyan-500/30 px-1.5 py-0.2 rounded">
                                                    Confidence: {Math.round(hyp.confidence_score * 100)}%
                                                </span>
                                            </div>
                                            <p className="text-gray-400 text-[11px] mb-1">
                                                Verification: <span className="text-gray-300">{hyp.verification_procedure}</span>
                                            </p>
                                        </div>
                                        <span className={`text-[10px] px-2 py-0.5 rounded border self-start md:self-center uppercase ${hyp.electrical_status === 'Electrically Corroborated' ? 'bg-emerald-950 text-emerald-400 border-emerald-500/30' : 'bg-gray-800 text-gray-400 border-gray-700'}`}>
                                            {hyp.electrical_status}
                                        </span>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}

                    {/* Mandatory Engineering Disclaimer */}
                    <div className="flex items-start gap-2 bg-rose-950/20 border border-rose-500/30 p-2.5 rounded text-[11px] text-rose-300/90">
                        <ShieldAlert className="w-4 h-4 text-rose-400 flex-shrink-0 mt-0.5" />
                        <span>{circuitUnder.engineering_disclaimer}</span>
                    </div>
                </div>
            )}
        </motion.div>
    );
}
