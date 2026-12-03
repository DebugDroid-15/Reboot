import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import { ScanLine, CheckCircle2 } from 'lucide-react';

const STEPS = [
    "Image normalization",
    "PCB boundary extraction",
    "Component segmentation",
    "Object detection",
    "Component classification",
    "Damage assessment",
    "Digital twin creation"
];

export default function VisionScanner() {
    const { phase } = useDemo();
    const isActive = phase === 'SCANNING';
    const [currentStep, setCurrentStep] = useState(0);

    useEffect(() => {
        if (isActive) {
            const interval = setInterval(() => {
                setCurrentStep(prev => (prev < STEPS.length ? prev + 1 : prev));
            }, 2000);
            return () => clearInterval(interval);
        } else if (phase === 'IDLE') {
            setCurrentStep(0);
        } else {
            setCurrentStep(STEPS.length);
        }
    }, [isActive, phase]);

    if (!isActive && phase === 'IDLE') return null;

    return (
        <motion.div 
            initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }}
            className={`glass-panel p-8 border ${isActive ? 'border-primary shadow-[0_0_20px_rgba(0,229,255,0.3)]' : 'border-success/50 bg-success/5'} col-span-full`}
        >
            <div className="flex items-center gap-4 mb-6 border-b border-white/10 pb-4">
                <ScanLine className={`w-6 h-6 ${isActive ? 'text-primary animate-pulse' : 'text-success'}`} />
                <h2 className={`text-xl font-mono tracking-widest uppercase ${isActive ? 'text-white' : 'text-success'}`}>
                    {isActive ? 'Vision Engine Online' : 'Vision Engine Complete'}
                </h2>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {STEPS.map((step, idx) => {
                    const isDone = idx < currentStep;
                    const isCurrent = idx === currentStep && isActive;
                    
                    return (
                        <div key={idx} className="flex items-center gap-3 font-mono text-sm">
                            {isDone ? (
                                <CheckCircle2 className="w-4 h-4 text-success" />
                            ) : (
                                <div className={`w-4 h-4 border ${isCurrent ? 'border-primary border-t-transparent animate-spin rounded-full' : 'border-gray-700 rounded-sm'}`} />
                            )}
                            <span className={isDone ? 'text-gray-300' : isCurrent ? 'text-primary animate-pulse' : 'text-gray-600'}>
                                {step}
                            </span>
                        </div>
                    );
                })}
            </div>
        </motion.div>
    );
}
