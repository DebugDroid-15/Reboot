import React, { createContext, useContext, useState, useEffect } from 'react';
import { DemoEngine, type DemoPhase } from './demoEngine';
import { REALISTIC_PATIENT_DATA, type PatientData } from './realisticPatientData';

interface DemoContextType {
    phase: DemoPhase;
    startDemo: (imageBlob?: string) => void;
    startPresentation: (imageBlob?: string) => void;
    stopDemo: () => void;
    data: PatientData;
    setData: (data: PatientData) => void;
    uploadedImage: string | null;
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
        // create a fast engine (5x speed => ~18s total)
        const fastEngine = new DemoEngine(setPhase, 5);
        setEngine(fastEngine);
        fastEngine.start();
    };

    const stopDemo = () => {
        if (engine) engine.stop();
        setUploadedImage(null);
    };

    return (
        <DemoContext.Provider value={{ phase, startDemo, startPresentation, stopDemo, data: patientData, setData: setPatientData, uploadedImage }}>
            {children}
        </DemoContext.Provider>
    );
};
