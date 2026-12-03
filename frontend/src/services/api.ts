import type { ElectronicPatient, SecondLifeRecommendation, DatasheetInfo, ResurrectionCertificate } from './types';

export const API_BASE_URL = (import.meta as any).env?.VITE_API_BASE_URL || 'http://127.0.0.1:8000';
export const WS_BASE_URL = (import.meta as any).env?.VITE_WS_BASE_URL || 'ws://127.0.0.1:8000';

export async function scanBoard(
  file?: File, 
  board_type: string = 'arduino_uno',
  condition: string = 'healthy'
): Promise<ElectronicPatient> {
  const formData = new FormData();
  if (file) {
    formData.append('file', file);
  } else {
    // Satisfy backend with dummy blob when preset/demo scan
    const dummyBlob = new Blob(['dummy content'], { type: 'text/plain' });
    formData.append('file', dummyBlob, 'dummy.txt');
  }
  formData.append('board_type', board_type);
  formData.append('condition', condition);
  
  const response = await fetch(`${API_BASE_URL}/api/analysis/scan`, {
    method: 'POST',
    body: formData,
  });
  if (!response.ok) {
    throw new Error(`Failed to scan board: ${response.statusText}`);
  }
  return response.json();
}

export async function scanSampleBoard(
  board_type: string = 'arduino_uno',
  condition: string = 'power_failure'
): Promise<ElectronicPatient> {
  const formData = new FormData();
  formData.append('board_type', board_type);
  formData.append('condition', condition);

  const response = await fetch(`${API_BASE_URL}/api/analysis/scan-sample`, {
    method: 'POST',
    body: formData,
  });
  if (!response.ok) {
    throw new Error(`Failed to scan sample board: ${response.statusText}`);
  }
  return response.json();
}

export async function listRecentSessions(): Promise<{ sessions: any[]; total: number }> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/sessions`);
  if (!response.ok) {
    throw new Error('Failed to retrieve recent sessions');
  }
  return response.json();
}

export async function getSession(patientId: string): Promise<ElectronicPatient> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/session/${encodeURIComponent(patientId)}`);
  if (!response.ok) {
    throw new Error(`Patient session '${patientId}' not found`);
  }
  return response.json();
}

export async function getModelStatus(): Promise<{
  vision_mode: string;
  model_available: boolean;
  yolo_model_path: string;
  confidence_threshold: number;
  rapid_ocr_available: boolean;
  ocr_engine: string;
  status: string;
}> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/model-status`);
  if (!response.ok) {
    throw new Error('Failed to query model status');
  }
  return response.json();
}

export async function getComponentDatasheet(partNumber: string): Promise<DatasheetInfo> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/datasheet/${encodeURIComponent(partNumber)}`);
  if (!response.ok) {
    throw new Error(`Datasheet for ${partNumber} not found`);
  }
  return response.json();
}

export async function getHILPorts(): Promise<{
  ports: string[];
  connected_port: string | null;
  is_connected: boolean;
  calibration: Record<string, any>;
}> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/hil/ports`);
  if (!response.ok) {
    throw new Error('Failed to query HIL telemetry ports');
  }
  return response.json();
}

export async function connectHILPort(port: string, baudrate: number = 115200): Promise<any> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/hil/connect`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ port, baudrate }),
  });
  if (!response.ok) {
    throw new Error(`Failed to connect to HIL port ${port}`);
  }
  return response.json();
}

export async function disconnectHILPort(): Promise<any> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/hil/disconnect`, {
    method: 'POST',
  });
  if (!response.ok) {
    throw new Error('Failed to disconnect HIL port');
  }
  return response.json();
}

export async function sampleLiveHardware(boardType: string = 'arduino_uno', isFault: boolean = false): Promise<any> {
  const response = await fetch(
    `${API_BASE_URL}/api/analysis/hil/live-sample?board_type=${encodeURIComponent(boardType)}&is_fault=${isFault}`
  );
  if (!response.ok) {
    throw new Error('Failed to sample hardware telemetry');
  }
  return response.json();
}

export async function evaluateHILMeasurements(
  boardType: string,
  measurements: any[],
  source: string = 'manual_dmm'
): Promise<any> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/hil/evaluate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ board_type: boardType, measurements, source }),
  });
  if (!response.ok) {
    throw new Error('Failed to evaluate HIL measurements');
  }
  return response.json();
}

export async function verifyPostRepair(
  boardType: string,
  repairedComponent: string,
  preRepairLifeIndex: number,
  measurements: any[],
  source: string = 'manual_dmm',
  patientId?: string
): Promise<{
  resurrection_certificate: ResurrectionCertificate;
  resurrection_status: string;
  is_certified: boolean;
  updated_vitals: any[];
  [key: string]: any;
}> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/hil/post-repair-verify`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      patient_id: patientId,
      board_type: boardType,
      repaired_component: repairedComponent,
      pre_repair_life_index: preRepairLifeIndex,
      measurements,
      source
    }),
  });
  if (!response.ok) {
    throw new Error('Failed to submit post-repair verification');
  }
  return response.json();
}

export async function getSecondLife(boardId: string): Promise<SecondLifeRecommendation> {
  const response = await fetch(`${API_BASE_URL}/api/recommendation/second-life/${encodeURIComponent(boardId)}`);
  if (!response.ok) {
    throw new Error('Failed to get second life recommendation');
  }
  return response.json();
}

export async function diagnosticChat(failure_title: string, board_name: string): Promise<string> {
  const response = await fetch(`${API_BASE_URL}/api/analysis/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ failure_title, board_name }),
  });
  if (!response.ok) {
    throw new Error('Failed to get chat response');
  }
  const data = await response.json();
  return data.response;
}
