import type { PatientData } from '../demo/realisticPatientData';
import { 
  scanBoard, 
  scanSampleBoard,
  getSession, 
  listRecentSessions, 
  getModelStatus, 
  verifyPostRepair,
  evaluateHILMeasurements,
  sampleLiveHardware,
  getHILPorts,
  connectHILPort,
  disconnectHILPort,
  diagnosticChat,
  getComponentDatasheet,
  API_BASE_URL
} from './api';

export const rebootAPI = {
  async uploadPCBImage(file: File, condition: string = 'healthy', boardType: string = 'arduino_uno'): Promise<PatientData> {
    return (await scanBoard(file, boardType, condition)) as PatientData;
  },

  async scanSamplePCB(condition: string = 'power_failure', boardType: string = 'arduino_uno'): Promise<PatientData> {
    return (await scanSampleBoard(boardType, condition)) as PatientData;
  },

  async scanPresetBoard(condition: string = 'healthy', boardType: string = 'arduino_uno'): Promise<PatientData> {
    return (await scanBoard(undefined, boardType, condition)) as PatientData;
  },

  async getAnalysisResult(patientId: string): Promise<PatientData> {
    return (await getSession(patientId)) as PatientData;
  },

  async listSessions(): Promise<{ sessions: any[]; total: number }> {
    return await listRecentSessions();
  },

  async checkModelStatus() {
    return await getModelStatus();
  },

  async verifyPostRepair(
    boardType: string,
    repairedComponent: string,
    preRepairLifeIndex: number,
    measurements: any[],
    source: string = 'manual_dmm',
    patientId?: string
  ) {
    return await verifyPostRepair(boardType, repairedComponent, preRepairLifeIndex, measurements, source, patientId);
  },

  async evaluateHIL(boardType: string, measurements: any[], source: string = 'manual_dmm') {
    return await evaluateHILMeasurements(boardType, measurements, source);
  },

  async sampleTelemetry(boardType: string = 'arduino_uno', isFault: boolean = false) {
    return await sampleLiveHardware(boardType, isFault);
  },

  async listHILPorts() {
    return await getHILPorts();
  },

  async connectHIL(port: string, baudrate: number = 115200) {
    return await connectHILPort(port, baudrate);
  },

  async disconnectHIL() {
    return await disconnectHILPort();
  },

  async chatWithDiagnosticAI(failureTitle: string, boardName: string): Promise<string> {
    return await diagnosticChat(failureTitle, boardName);
  },

  async getDatasheet(partNumber: string) {
    return await getComponentDatasheet(partNumber);
  },
  
  generateReport() {
    window.print();
  },

  getBaseUrl() {
    return API_BASE_URL;
  }
};
