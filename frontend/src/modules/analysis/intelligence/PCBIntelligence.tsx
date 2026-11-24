import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';

export default function PCBIntelligence() {
    const { phase, data, uploadedImage } = useDemo();
    const isVisible = ['INTELLIGENCE', 'DIGITAL_TWIN', 'VITALS', 'DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
    const isActive = phase === 'INTELLIGENCE';

    if (!isVisible) return null;

    // Prefer annotated image from backend
    const displayImage = (data as any).processed_image_base64 || uploadedImage;

    return (
        <motion.div 
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_20px_rgba(0,229,255,0.3)]' : 'border-gray-800'} col-span-full`}
        >
            <div className="flex justify-between items-center mb-6 border-b border-white/10 pb-4">
                <h2 className="text-xl font-mono text-white tracking-widest uppercase">PCB Intelligence View</h2>
                <span className="text-primary font-mono text-sm uppercase animate-pulse">Telemetry Active</span>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <div className="lg:col-span-2 relative bg-black border border-gray-800 rounded flex items-center justify-center min-h-[400px] overflow-hidden group">
                    <div className="absolute inset-0 bg-[linear-gradient(to_right,#00e5ff10_1px,transparent_1px),linear-gradient(to_bottom,#00e5ff10_1px,transparent_1px)] bg-[size:40px_40px]"></div>
                    {/* The actual uploaded PCB image with overlay */}
                    <div className="relative z-10 w-full h-full p-4 flex items-center justify-center">
                        <div className="w-full h-full max-w-2xl bg-gray-900 border border-gray-700 relative overflow-hidden flex items-center justify-center">
                            {displayImage ? (
                                <img src={displayImage} alt="PCB Analysis" className="max-w-full max-h-[500px] object-contain" />
                            ) : (
                                <span className="text-gray-500 font-mono">No Image Uploaded</span>
                            )}
                        </div>
                    </div>
                    {isActive && <div className="absolute left-0 w-full h-1 bg-primary/50 shadow-[0_0_15px_#00e5ff] animate-scan z-20"></div>}
                </div>

                <div className="flex flex-col gap-3 overflow-y-auto max-h-[400px] pr-2 custom-scrollbar">
                    {data.components.map((comp, idx) => {
                        const tier = comp.intelligence_tier || 'Identified';
                        const tierStyle = tier === 'Identified' 
                            ? 'bg-cyan-950/60 text-cyan-400 border-cyan-500/30' 
                            : tier === 'Classified' 
                            ? 'bg-amber-950/60 text-amber-400 border-amber-500/30' 
                            : 'bg-slate-800/80 text-slate-400 border-slate-700';

                        return (
                            <div key={idx} className="bg-black/50 border border-gray-800 p-3 rounded font-mono text-sm hover:border-gray-700 transition-colors">
                                <div className="flex justify-between items-center mb-1.5 border-b border-gray-800 pb-1.5">
                                    <div className="flex items-center gap-2">
                                        <span className="text-white font-bold">{comp.name}</span>
                                        {comp.reference_designator && (
                                            <span className="text-[10px] bg-gray-800 px-1 py-0.5 rounded text-gray-400">
                                                {comp.reference_designator}
                                            </span>
                                        )}
                                    </div>
                                    <span className="text-primary text-xs">Conf: {comp.confidence}%</span>
                                </div>
                                
                                <div className="flex items-center gap-1.5 mb-2">
                                    <span className={`text-[10px] px-1.5 py-0.5 rounded border uppercase tracking-wider font-semibold ${tierStyle}`}>
                                        {tier}
                                    </span>
                                    {comp.package_type && (
                                        <span className="text-[10px] text-gray-400 bg-gray-900 border border-gray-800 px-1.5 py-0.5 rounded">
                                            {comp.package_type}
                                        </span>
                                    )}
                                </div>

                                <div className="flex justify-between text-xs mb-1">
                                    <span className="text-gray-500">Role:</span>
                                    <span className="text-gray-300 truncate max-w-[200px]" title={comp.role}>{comp.role}</span>
                                </div>
                                <div className="flex justify-between text-xs mb-1">
                                    <span className="text-gray-500">Subsystem:</span>
                                    <span className="text-gray-300">{comp.subsystem || 'Unknown'}</span>
                                </div>
                                {comp.evidence_source && (
                                    <div className="flex justify-between text-[11px] mb-1">
                                        <span className="text-gray-500">Evidence:</span>
                                        <span className="text-gray-400 truncate max-w-[190px]" title={comp.evidence_source}>{comp.evidence_source}</span>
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
        </motion.div>
    );
}
