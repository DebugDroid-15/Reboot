import React, { useRef, useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Upload, Cpu, Zap, Radio, AlertOctagon, History, PlayCircle, Loader2, ScanLine } from 'lucide-react';
import { rebootAPI } from '../../../services/rebootAPI';

const CONDITIONS = [
    { value: 'healthy', label: 'Healthy Board', desc: 'Nominal baseline operation' },
    { value: 'power_failure', label: 'Power Rail Fault', desc: 'AMS1117 regulator / filter cap breakdown' },
    { value: 'comm_failure', label: 'Serial Bus Failure', desc: 'ATmega16U2 / CH340 UART bridge fault' },
    { value: 'degraded', label: 'Aging & Thermal Wear', desc: 'Subsystem impedance drift' },
];

const PRESETS = [
    { name: 'Arduino Uno (Healthy)', board: 'arduino_uno', condition: 'healthy', icon: Cpu },
    { name: 'Arduino Uno (Power Sag)', board: 'arduino_uno', condition: 'power_failure', icon: Zap },
    { name: 'Arduino Mega (Bus Fault)', board: 'arduino_mega', condition: 'comm_failure', icon: Radio },
    { name: 'ESP32 (Thermal Degradation)', board: 'esp32_devkit', condition: 'degraded', icon: AlertOctagon },
];

export default function PatientAdmission() {
    const { phase, startDemo, setData, jumpToPhase } = useDemo();
    const fileInputRef = useRef<HTMLInputElement>(null);
    const [condition, setCondition] = useState('healthy');
    const [loading, setLoading] = useState(false);
    const [sessions, setSessions] = useState<any[]>([]);
    const isActive = phase === 'IDLE';

    useEffect(() => {
        if (isActive) {
            rebootAPI.listSessions()
                .then(res => setSessions(res.sessions || []))
                .catch(() => setSessions([]));
        }
    }, [isActive]);

    const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
        const file = e.target.files?.[0];
        if (file) {
            setLoading(true);
            try {
                const result = await rebootAPI.uploadPCBImage(file, condition);
                setData(result);
                const url = (result as any).processed_image_base64 || URL.createObjectURL(file);
                startDemo(url);
            } catch (error) {
                console.error("Failed to upload PCB:", error);
                startDemo(URL.createObjectURL(file));
            } finally {
                setLoading(false);
            }
        }
    };

    const handlePresetLoad = async (boardType: string, cond: string) => {
        setLoading(true);
        try {
            const result = await rebootAPI.scanPresetBoard(cond, boardType);
            setData(result);
            startDemo();
            jumpToPhase('INTELLIGENCE');
        } catch (error) {
            console.error("Failed to load preset board:", error);
            startDemo();
        } finally {
            setLoading(false);
        }
    };

    const handleSampleLiveScan = async () => {
        setLoading(true);
        try {
            const result = await rebootAPI.scanSamplePCB(condition, 'arduino_uno');
            setData(result);
            startDemo((result as any).processed_image_base64);
            jumpToPhase('INTELLIGENCE');
        } catch (error) {
            console.error("Failed to run live sample scan:", error);
        } finally {
            setLoading(false);
        }
    };

    const handleResumeSession = async (patientId: string) => {
        setLoading(true);
        try {
            const result = await rebootAPI.getAnalysisResult(patientId);
            setData(result);
            startDemo((result as any).processed_image_base64);
            jumpToPhase('DIGITAL_TWIN');
        } catch (error) {
            console.error("Failed to resume session:", error);
        } finally {
            setLoading(false);
        }
    };

    if (!isActive) return null;

    return (
        <motion.div 
            initial={{ opacity: 0, scale: 0.95 }} animate={{ opacity: 1, scale: 1 }}
            className="glass-panel p-8 border border-primary/50 shadow-[0_0_40px_rgba(0,229,255,0.15)] max-w-4xl mx-auto my-8 w-full"
        >
            <div className="flex justify-between items-center mb-8 border-b border-white/10 pb-4">
                <div>
                    <h2 className="text-2xl font-black text-white tracking-widest uppercase">Electronic Patient Admission</h2>
                    <p className="text-xs font-mono text-gray-400 mt-1">Acquire optical PCB imagery or inject hardware profile telemetry</p>
                </div>
                <span className="text-primary font-mono text-xs uppercase px-3 py-1 bg-primary/10 border border-primary/30 rounded-full animate-pulse">
                    System Ready
                </span>
            </div>

            {/* Quick Load Presets */}
            <div className="mb-8">
                <div className="flex flex-wrap items-center justify-between gap-2 mb-3">
                    <div className="flex items-center gap-2">
                        <PlayCircle className="w-4 h-4 text-primary" />
                        <h3 className="text-xs font-mono text-gray-300 uppercase tracking-wider">Quick Bench Triage Presets</h3>
                    </div>
                    <button
                        type="button"
                        disabled={loading}
                        onClick={handleSampleLiveScan}
                        className="flex items-center gap-1.5 px-3 py-1.5 rounded bg-primary/15 border border-primary/50 text-primary hover:bg-primary hover:text-black font-mono text-xs font-bold transition-all shadow-[0_0_15px_rgba(0,229,255,0.2)] cursor-pointer"
                    >
                        <ScanLine className="w-3.5 h-3.5" />
                        Run Live YOLOv8 Sample Scan
                    </button>
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                    {PRESETS.map((p, pIdx) => {
                        const Icon = p.icon;
                        return (
                            <button
                                key={pIdx}
                                disabled={loading}
                                onClick={() => handlePresetLoad(p.board, p.condition)}
                                className="bg-black/60 border border-gray-800 hover:border-primary/60 p-3 rounded-lg text-left transition-all hover:bg-primary/5 group"
                            >
                                <div className="flex items-center justify-between mb-2">
                                    <Icon className="w-4 h-4 text-primary group-hover:scale-110 transition-transform" />
                                    <span className="text-[10px] font-mono text-gray-500 uppercase">{p.condition}</span>
                                </div>
                                <div className="text-xs font-mono font-bold text-white group-hover:text-primary transition-colors">
                                    {p.name}
                                </div>
                            </button>
                        );
                    })}
                </div>
            </div>

            {/* Condition Mode Selector */}
            <div className="mb-8">
                <h3 className="text-xs font-mono text-gray-400 mb-3 uppercase tracking-wider">Condition Mode Simulation (For Optical Ingestion)</h3>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    {CONDITIONS.map(c => (
                        <label key={c.value} className={`flex items-center gap-3 p-3 rounded border transition-colors cursor-pointer ${condition === c.value ? 'border-primary bg-primary/10' : 'border-gray-800 hover:border-gray-700 bg-black/40'}`}>
                            <input
                                type="radio"
                                name="condition"
                                value={c.value}
                                checked={condition === c.value}
                                onChange={() => setCondition(c.value)}
                                className="w-4 h-4 accent-primary"
                            />
                            <div>
                                <div className="text-white font-mono text-xs font-bold">{c.label}</div>
                                <div className="text-gray-400 font-mono text-[11px]">{c.desc}</div>
                            </div>
                        </label>
                    ))}
                </div>
            </div>

            {/* Optical Upload Zone */}
            <div 
                className="flex flex-col items-center justify-center p-10 border-2 border-dashed border-gray-700 bg-black/50 rounded-xl cursor-pointer hover:border-primary transition-all group relative overflow-hidden" 
                onClick={() => !loading && fileInputRef.current?.click()}
            >
                {loading ? (
                    <div className="flex flex-col items-center gap-3 py-4">
                        <Loader2 className="w-10 h-10 text-primary animate-spin" />
                        <span className="font-mono text-sm text-primary uppercase tracking-widest">Processing PCB Ingestion...</span>
                    </div>
                ) : (
                    <>
                        <Upload className="w-10 h-10 text-gray-500 mb-3 group-hover:text-primary group-hover:scale-110 transition-all" />
                        <span className="text-white font-mono text-sm uppercase text-center mb-1 font-bold">
                            Upload PCB Image to Begin Admission Protocol
                        </span>
                        <span className="text-gray-500 font-mono text-xs uppercase text-center">
                            Supports high-res JPG, PNG, WEBP (YOLOv8 + RapidOCR Silkscreen Pipeline)
                        </span>
                    </>
                )}
                
                <input 
                    type="file" 
                    ref={fileInputRef} 
                    onChange={handleFileChange} 
                    accept="image/jpeg, image/png, image/jpg, image/webp" 
                    className="hidden" 
                />
            </div>

            {/* Recent Sessions */}
            {sessions.length > 0 && (
                <div className="mt-8 pt-6 border-t border-gray-800">
                    <div className="flex items-center gap-2 mb-3">
                        <History className="w-4 h-4 text-gray-400" />
                        <h3 className="text-xs font-mono text-gray-400 uppercase tracking-wider">Recent Diagnostic Sessions</h3>
                    </div>
                    <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
                        {sessions.slice(0, 6).map((s, idx) => (
                            <button
                                key={idx}
                                onClick={() => handleResumeSession(s.patientId)}
                                className="bg-black/40 border border-gray-800 hover:border-gray-600 p-2.5 rounded text-left flex justify-between items-center transition"
                            >
                                <div>
                                    <div className="text-xs font-mono text-white font-bold">{s.patientId}</div>
                                    <div className="text-[10px] font-mono text-gray-400">{s.boardName}</div>
                                </div>
                                <div className="text-right">
                                    <div className="text-xs font-mono text-primary font-bold">{s.lifeIndex}% ELI</div>
                                    <div className="text-[9px] font-mono text-gray-500 uppercase">{s.status}</div>
                                </div>
                            </button>
                        ))}
                    </div>
                </div>
            )}
        </motion.div>
    );
}
