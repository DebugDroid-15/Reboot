import type { ElectronicPatient, SecondLifeRecommendation } from './types';

const API_BASE_URL = 'http://127.0.0.1:8000';
export const WS_BASE_URL = 'ws://127.0.0.1:8000';

export async function scanBoard(file?: File, board_type: string = 'arduino_uno'): Promise<ElectronicPatient> {
  const formData = new FormData();
  if (file) {
    formData.append('file', file);
  } else {
    // Create a dummy blob if no file is selected to satisfy backend
    const dummyBlob = new Blob(['dummy content'], { type: 'text/plain' });
    formData.append('file', dummyBlob, 'dummy.txt');
  }
  formData.append('board_type', board_type);
  
  const response = await fetch(`${API_BASE_URL}/api/analysis/scan`, {
    method: 'POST',
    body: formData, // fetch will automatically set Content-Type to multipart/form-data
  });
  if (!response.ok) {
    throw new Error('Failed to scan board');
  }
  return response.json();
}

export async function getSecondLife(boardId: string): Promise<SecondLifeRecommendation> {
  const response = await fetch(`${API_BASE_URL}/api/recommendation/second-life/${boardId}`);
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
