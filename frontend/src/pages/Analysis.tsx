import { useState, useEffect } from 'react';
import { useDemo } from '../demo/DemoController';
import type { DemoPhase } from '../demo/demoEngine';
import { exportElectronicMedicalRecord } from '../services/exportPDF';
import { getModelStatus } from '../services/api';
import Navbar from '../components/Navbar';
import PatientAdmission from '../modules/analysis/admission/PatientAdmission';
import VisionScanner from '../modules/analysis/scanner/VisionScanner';
import PCBIntelligence from '../modules/analysis/intelligence/PCBIntelligence';
import DigitalTwinGraph from '../modules/analysis/digitalTwin/DigitalTwinGraph';
import SystemMap from '../modules/analysis/digitalTwin/SystemMap';
import VitalsMonitor from '../modules/analysis/healthIndex/VitalsMonitor';
import MedicalReport from '../modules/analysis/diagnosis/MedicalReport';
import SurgeryPlan from '../modules/analysis/recovery/SurgeryPlan';
import FutureEngine from '../modules/analysis/secondLife/FutureEngine';
import { 
  Play, RotateCcw, Download, Cpu, Activity, Wrench, 
  Sparkles, Network, FileText, ScanLine, LayoutGrid, CheckCircle2
} from 'lucide-react';

const PHASE_TABS: Array<{ id: DemoPhase; label: string; icon: any; targetId: string }> = [
  { id: 'IDLE', label: 'Admission', icon: Cpu, targetId: 'phase-admission' },
  { id: 'SCANNING', label: 'Optical Scan', icon: ScanLine, targetId: 'phase-scanning' },
  { id: 'INTELLIGENCE', label: 'Components & OCR', icon: LayoutGrid, targetId: 'phase-intelligence' },
  { id: 'DIGITAL_TWIN', label: 'Digital Twin & HIL', icon: Network, targetId: 'phase-digital-twin' },
  { id: 'VITALS', label: 'Vitals & ELI', icon: Activity, targetId: 'phase-vitals' },
  { id: 'DIAGNOSIS', label: 'Diagnostic Triage', icon: FileText, targetId: 'phase-diagnosis' },
  { id: 'SURGERY', label: 'Surgery & Rework', icon: Wrench, targetId: 'phase-surgery' },
  { id: 'SECOND_LIFE', label: 'Second Life', icon: Sparkles, targetId: 'phase-second-life' },
];

export default function Analysis() {
  const { data, phase, jumpToPhase, startPresentation, stopDemo } = useDemo();
  const [twinView, setTwinView] = useState<'both' | 'graph' | 'telemetry'>('both');
  const [modelStatus, setModelStatus] = useState<{ model_available: boolean; rapid_ocr_available: boolean } | null>(null);

  useEffect(() => {
    getModelStatus()
      .then((res) => setModelStatus(res))
      .catch(() => setModelStatus(null));
  }, []);

  const handlePhaseClick = (tab: typeof PHASE_TABS[number]) => {
    jumpToPhase(tab.id);
    setTimeout(() => {
      const el = document.getElementById(tab.targetId);
      if (el) {
        el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }, 120);
  };

  const handleExport = async () => {
    await exportElectronicMedicalRecord(data as any, 'analysis-page');
  };

  const showDigitalTwin = ['DIGITAL_TWIN', 'VITALS', 'DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);

  return (
    <div className="min-h-screen bg-background text-white font-sans selection:bg-primary/30 pb-32">
      {/* Background ambient lighting for mission control feel */}
      <div className="fixed top-0 left-0 w-full h-full pointer-events-none -z-10 overflow-hidden">
        <div className="absolute top-[-20%] left-[-10%] w-[50%] h-[50%] bg-primary/5 rounded-full blur-[150px]"></div>
        <div className="absolute bottom-[-20%] right-[-10%] w-[50%] h-[50%] bg-success/5 rounded-full blur-[150px]"></div>
        <div className="absolute inset-0 bg-[linear-gradient(to_right,#00e5ff05_1px,transparent_1px),linear-gradient(to_bottom,#00e5ff05_1px,transparent_1px)] bg-[size:40px_40px]"></div>
      </div>

      <Navbar />

      <main id="analysis-page" className="w-full max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-8 flex flex-col gap-6">
        
        {/* Top Header & Mission Control Bar */}
        <header className="flex flex-wrap justify-between items-center border-b border-white/10 pb-4 gap-4">
            <div>
                <h1 className="text-2xl sm:text-3xl font-black tracking-widest uppercase text-transparent bg-clip-text bg-gradient-to-r from-white via-primary to-gray-400">
                    Diagnostic Command Center
                </h1>
                <div className="flex flex-wrap items-center gap-3 mt-1">
                  <span className="text-primary font-mono text-xs uppercase">
                    Active Patient: <strong className="text-white">{data.patientId}</strong> ({data.boardName})
                  </span>
                  <span className="text-gray-500">•</span>
                  <span className="text-xs font-mono text-emerald-400">
                    Status: {data.status}
                  </span>
                  {modelStatus && (
                    <>
                      <span className="text-gray-500">•</span>
                      <span className="inline-flex items-center gap-1 text-[11px] font-mono text-cyan-300 bg-cyan-950/50 border border-cyan-500/30 px-2 py-0.5 rounded">
                        <CheckCircle2 className="w-3 h-3 text-emerald-400" />
                        {modelStatus.model_available ? 'YOLOv8 Ready' : 'Profile Mode'} • {modelStatus.rapid_ocr_available ? 'RapidOCR Active' : 'OCR Fallback'}
                      </span>
                    </>
                  )}
                </div>
            </div>

            <div className="flex items-center gap-2 flex-wrap">
                <button
                  onClick={() => startPresentation()}
                  className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono bg-primary text-black font-bold rounded hover:bg-white transition shadow-[0_0_15px_rgba(0,229,255,0.3)]"
                  title="Run automated 18-second presentation walkthrough"
                >
                  <Play className="w-3.5 h-3.5 fill-black" />
                  Auto Demo
                </button>
                <button
                  onClick={stopDemo}
                  className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono bg-white/5 border border-white/10 text-gray-300 rounded hover:bg-white/10 transition"
                  title="Reset session to Admission"
                >
                  <RotateCcw className="w-3.5 h-3.5" />
                  Reset
                </button>
                <button 
                  onClick={handleExport}
                  className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono bg-cyan-950/60 border border-primary/40 text-primary rounded hover:bg-primary/20 transition"
                >
                  <Download className="w-3.5 h-3.5" />
                  Export EMR
                </button>
            </div>
        </header>

        {/* Interactive Phase Stepper / Jump Navigation */}
        <nav aria-label="Diagnostic Phases" className="overflow-x-auto pb-2 custom-scrollbar sticky top-20 z-30">
          <div className="flex items-center gap-1.5 min-w-max bg-black/85 backdrop-blur-md p-1.5 rounded-lg border border-gray-800 shadow-lg">
            {PHASE_TABS.map((tab) => {
              const Icon = tab.icon;
              const isCurrent = phase === tab.id;
              return (
                <button
                  key={tab.id}
                  onClick={() => handlePhaseClick(tab)}
                  className={`flex items-center gap-2 px-3 py-2 rounded text-xs font-mono tracking-wider transition-all ${
                    isCurrent
                      ? 'bg-primary text-black font-bold shadow-[0_0_15px_rgba(0,229,255,0.4)]'
                      : 'text-gray-400 hover:text-white hover:bg-white/5'
                  }`}
                >
                  <Icon className={`w-3.5 h-3.5 ${isCurrent ? 'text-black' : 'text-primary'}`} />
                  <span>{tab.label}</span>
                </button>
              );
            })}
          </div>
        </nav>

        {/* Phase 1 & 2: Admission & Scanning */}
        <section id="phase-admission" className="scroll-mt-36">
          <PatientAdmission />
        </section>
        <section id="phase-scanning" className="scroll-mt-36">
          <VisionScanner />
        </section>

        {/* Phase 3: PCB Component Intelligence & OCR Markings */}
        <section id="phase-intelligence" className="scroll-mt-36">
          <PCBIntelligence />
        </section>

        {/* Phase 4: Digital Twin Graph & Structural Hardware-in-the-Loop Telemetry */}
        {showDigitalTwin && (
          <section id="phase-digital-twin" className="space-y-4 scroll-mt-36">
            <div className="flex justify-end gap-2 text-xs font-mono">
              <span className="text-gray-400 self-center uppercase text-[10px] tracking-wider mr-2">Digital Twin View:</span>
              <button
                onClick={() => setTwinView('both')}
                className={`px-2.5 py-1 rounded border ${twinView === 'both' ? 'border-primary bg-primary/20 text-white' : 'border-gray-800 text-gray-400'}`}
              >
                Unified Stack
              </button>
              <button
                onClick={() => setTwinView('graph')}
                className={`px-2.5 py-1 rounded border ${twinView === 'graph' ? 'border-primary bg-primary/20 text-white' : 'border-gray-800 text-gray-400'}`}
              >
                Graph Only
              </button>
              <button
                onClick={() => setTwinView('telemetry')}
                className={`px-2.5 py-1 rounded border ${twinView === 'telemetry' ? 'border-primary bg-primary/20 text-white' : 'border-gray-800 text-gray-400'}`}
              >
                System Map & HIL
              </button>
            </div>

            {(twinView === 'both' || twinView === 'graph') && (
              <DigitalTwinGraph />
            )}

            {(twinView === 'both' || twinView === 'telemetry') && (
              <SystemMap />
            )}
          </section>
        )}

        {/* Phase 5: Vitals Monitor & Electronic Life Index */}
        <section id="phase-vitals" className="scroll-mt-36">
          <VitalsMonitor />
        </section>

        {/* Phase 6 & 7: Clinical Diagnosis & Hardware Surgery */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <section id="phase-diagnosis" className="scroll-mt-36">
            <MedicalReport />
          </section>
          <section id="phase-surgery" className="scroll-mt-36">
            <SurgeryPlan />
          </section>
        </div>

        {/* Phase 8: Second Life & Circular Valuation */}
        <section id="phase-second-life" className="scroll-mt-36">
          <FutureEngine />
        </section>

      </main>
    </div>
  );
}
