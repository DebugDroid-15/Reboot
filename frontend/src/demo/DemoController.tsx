import React, { createContext, useContext, useState, useEffect } from 'react';
import { DemoEngine, type DemoPhase } from './demoEngine';
import { REALISTIC_PATIENT_DATA, type PatientData } from './realisticPatientData';
import { rebootAPI } from '../services/rebootAPI';

interface DemoContextType {
    phase: DemoPhase;
    startDemo: (imageBlob?: string) => void;
    startPresentation: (imageBlob?: string) => void;
    stopDemo: () => void;
    jumpToPhase: (phase: DemoPhase) => void;
    data: PatientData;
    setData: (data: PatientData) => void;
    uploadedImage: string | null;
    submitPostRepairVerification: (measurements: any[], source?: string) => Promise<any>;
}

const DemoContext = createContext<DemoContextType | null>(null);

export const useDemo = () => {
    const context = useContext(DemoContext);
    if (!context) {
        throw new Error('useDemo must be used within a DemoProvider');
    }
    return context;
};

export const DemoProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
    const [phase, setPhase] = useState<DemoPhase>('IDLE');
    const [engine, setEngine] = useState<DemoEngine | null>(null);
    const [uploadedImage, setUploadedImage] = useState<string | null>(null);
    const [patientData, setPatientData] = useState<PatientData>(REALISTIC_PATIENT_DATA);

    useEffect(() => {
        const newEngine = new DemoEngine(setPhase);
        setEngine(newEngine);
        return () => newEngine.stop();
    }, []);

    const startDemo = (imageBlob?: string) => {
        if (imageBlob) setUploadedImage(imageBlob);
        if (engine) engine.start();
    };

    const startPresentation = (imageBlob?: string) => {
        if (imageBlob) setUploadedImage(imageBlob);
        // Fast engine (5x speed => ~18s total progression)
        const fastEngine = new DemoEngine(setPhase, 5);
        setEngine(fastEngine);
        fastEngine.start();
    };

    const stopDemo = () => {
        if (engine) engine.stop();
        setUploadedImage(null);
    };

    const jumpToPhase = (targetPhase: DemoPhase) => {
        if (engine) {
            engine.jumpTo(targetPhase);
        } else {
            setPhase(targetPhase);
        }
    };

    const submitPostRepairVerification = async (measurements: any[], source: string = 'manual_dmm') => {
        const boardName = patientData.boardName.toLowerCase();
        const boardType = boardName.includes('mega') ? 'arduino_mega' : 
                          boardName.includes('esp32') ? 'esp32_devkit' : 
                          boardName.includes('pico') ? 'raspberry_pi_pico' : 'arduino_uno';
        const affectedComp = patientData.diagnosis?.affectedComponent || 'AMS1117-5.0';
        
        const result = await rebootAPI.verifyPostRepair(
            boardType,
            affectedComp,
            patientData.lifeIndex,
            measurements,
            source,
            patientData.patientId
        );

        if (result) {
            setPatientData(prev => {
                const updated = { ...prev };
                if (result.resurrection_certificate) {
                    updated.resurrectionCertificate = result.resurrection_certificate;
                }
                if (result.is_certified) {
                    updated.status = "Resurrected";
                    if (result.resurrection_certificate?.post_repair_life_index) {
                        updated.lifeIndex = result.resurrection_certificate.post_repair_life_index;
                    }
                    if (result.updated_vitals) {
                        updated.vitals = result.updated_vitals;
                    }
                }
                return updated;
            });
        }
        return result;
    };

    return (
        <DemoContext.Provider value={{ 
            phase, 
            startDemo, 
            startPresentation, 
            stopDemo, 
            jumpToPhase, 
            data: patientData, 
            setData: setPatientData, 
            uploadedImage,
            submitPostRepairVerification
        }}>
            {children}
        </DemoContext.Provider>
    );
};
