import type { PatientData } from '../demo/realisticPatientData';

const API_BASE_URL = 'http://127.0.0.1:8000';

export const rebootAPI = {
    async uploadPCBImage(file: File, condition: string = 'healthy'): Promise<PatientData> {
        const formData = new FormData();
        formData.append('file', file);
        formData.append('board_type', 'arduino_uno');
        formData.append('condition', condition);
        
        const res = await fetch(`${API_BASE_URL}/api/analysis/scan`, {
            method: 'POST',
            body: formData,
        });
        if (!res.ok) {
            throw new Error('Failed to scan board');
        }
        return await res.json();
    },

    async getAnalysisResult(_patientId: string): Promise<PatientData> {
        throw new Error('Not implemented');
    },
    
    generateReport() {
        window.print();
    }
};
