import React, { useRef, useState } from 'react';
import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { Upload } from 'lucide-react';
import { rebootAPI } from '../../../services/rebootAPI';

const CONDITIONS = [
    { value: 'healthy', label: 'Healthy Board', desc: 'Nominal operation' },
    { value: 'power_failure', label: 'Power Failure', desc: 'Regulator / capacitor fault' },
    { value: 'comm_failure', label: 'Communication Failure', desc: 'USB/UART bridge fault' },
    { value: 'degraded', label: 'Component Degradation', desc: 'Aging across subsystems' },
    { value: 'unknown', label: 'Unknown Fault', desc: 'Multi-subsystem failure' },
];

export default function PatientAdmission() {
    const { phase, startDemo, setData } = useDemo();
    const fileInputRef = useRef<HTMLInputElement>(null);
    const [condition, setCondition] = useState('healthy');
    const isActive = phase === 'IDLE';

    const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
        const file = e.target.files?.[0];
        if (file) {
            try {
                const result = await rebootAPI.uploadPCBImage(file, condition);
                setData(result);
                const url = (result as any).processed_image_base64 || URL.createObjectURL(file);
                startDemo(url);
            } catch (error) {
                console.error("Failed to upload PCB:", error);
                startDemo(URL.createObjectURL(file));
            }
        }
    };

    if (!isActive) return null;

    return (
        <motion.div 
            initial={{ opacity: 0, scale: 0.95 }} animate={{ opacity: 1, scale: 1 }}
            className="glass-panel p-8 border border-primary shadow-[0_0_40px_rgba(0,229,255,0.2)] max-w-2xl mx-auto mt-20"
        >
            <div className="flex justify-between items-center mb-8 border-b border-white/10 pb-4">
                <h2 className="text-2xl font-black text-white tracking-widest uppercase">Electronic Patient Admission</h2>
                <span className="text-primary font-mono text-xs uppercase animate-pulse">System Ready</span>
            </div>

            <div className="mb-6">
                <h3 className="text-sm font-mono text-gray-400 mb-3 uppercase tracking-wide">Patient Condition Simulator</h3>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    {CONDITIONS.map(c => (
                        <label key={c.value} className={`flex items-center gap-3 p-3 rounded border transition-colors cursor-pointer ${condition === c.value ? 'border-primary bg-primary/10' : 'border-gray-700 hover:border-gray-500'}`}>
                            <input
                                type="radio"
                                name="condition"
                                value={c.value}
                                checked={condition === c.value}
                                onChange={() => setCondition(c.value)}
                                className="w-4 h-4 accent-primary"
                            />
                            <div>
                                <div className="text-white font-mono text-sm">{c.label}</div>
                                <div className="text-gray-500 font-mono text-xs">{c.desc}</div>
                            </div>
                        </label>
                    ))}
                </div>
            </div>

            <div className="flex flex-col items-center justify-center p-12 border-2 border-dashed border-gray-700 bg-black/40 rounded-xl cursor-pointer hover:border-primary transition-colors group" onClick={() => fileInputRef.current?.click()}>
                <Upload className="w-12 h-12 text-gray-500 mb-4 group-hover:text-primary transition-colors" />
                <span className="text-white font-mono text-sm uppercase text-center mb-2">Upload PCB Image to Begin Admission Protocol</span>
                <span className="text-gray-500 font-mono text-xs uppercase text-center">Supported: JPG, JPEG, PNG</span>
                
                <input 
                    type="file" 
                    ref={fileInputRef} 
                    onChange={handleFileChange} 
                    accept="image/jpeg, image/png, image/jpg" 
                    className="hidden" 
                />
            </div>
        </motion.div>
    );
}
