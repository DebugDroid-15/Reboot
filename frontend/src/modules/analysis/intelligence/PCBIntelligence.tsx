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
                    {data.components.map((comp, idx) => (
                        <div key={idx} className="bg-black/50 border border-gray-800 p-3 rounded font-mono text-sm">
                            <div className="flex justify-between items-center mb-2 border-b border-gray-800 pb-1">
                                <span className="text-white font-bold">{comp.name}</span>
                                <span className="text-primary text-xs">Conf: {comp.confidence}%</span>
                            </div>
                            <div className="flex justify-between text-xs mb-1">
                                <span className="text-gray-500">Role:</span>
                                <span className="text-gray-300">{comp.role}</span>
                            </div>
                            <div className="flex justify-between text-xs mb-1">
                                <span className="text-gray-500">Subsystem:</span>
                                <span className="text-gray-300">{comp.subsystem || 'Unknown'}</span>
                            </div>
                            <div className="flex justify-between text-xs">
                                <span className="text-gray-500">Status:</span>
                                <span className={`${comp.status === 'Healthy' ? 'text-success' : comp.status === 'Warning' ? 'text-warning' : 'text-critical'}`}>
                                    {comp.status}
                                </span>
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </motion.div>
    );
}
