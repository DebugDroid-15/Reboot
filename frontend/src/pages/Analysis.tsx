import { useDemo } from '../demo/DemoController';
import { exportElectronicMedicalRecord } from '../services/exportPDF';
import Navbar from '../components/Navbar';
import PatientAdmission from '../modules/analysis/admission/PatientAdmission';
import VisionScanner from '../modules/analysis/scanner/VisionScanner';
import PCBIntelligence from '../modules/analysis/intelligence/PCBIntelligence';
import DigitalTwinGraph from '../modules/analysis/digitalTwin/DigitalTwinGraph';
import VitalsMonitor from '../modules/analysis/healthIndex/VitalsMonitor';
import MedicalReport from '../modules/analysis/diagnosis/MedicalReport';
import SurgeryPlan from '../modules/analysis/recovery/SurgeryPlan';
import FutureEngine from '../modules/analysis/secondLife/FutureEngine';

export default function Analysis() {
  const { data } = useDemo();

  const handleExport = async () => {
    await exportElectronicMedicalRecord(data as any, 'analysis-page');
  };

  return (
    <div className="min-h-screen bg-background text-white font-sans selection:bg-primary/30 pb-32">
      {/* Background ambient lighting for mission control feel */}
      <div className="fixed top-0 left-0 w-full h-full pointer-events-none -z-10 overflow-hidden">
        <div className="absolute top-[-20%] left-[-10%] w-[50%] h-[50%] bg-primary/5 rounded-full blur-[150px]"></div>
        <div className="absolute bottom-[-20%] right-[-10%] w-[50%] h-[50%] bg-success/5 rounded-full blur-[150px]"></div>
        <div className="absolute inset-0 bg-[linear-gradient(to_right,#00e5ff05_1px,transparent_1px),linear-gradient(to_bottom,#00e5ff05_1px,transparent_1px)] bg-[size:40px_40px]"></div>
      </div>

      <Navbar />

      <main id="analysis-page" className="w-full max-w-[1400px] mx-auto px-4 sm:px-6 lg:px-8 py-8 flex flex-col gap-8">
        
        {/* Top Header */}
        <header className="flex justify-between items-end border-b border-white/10 pb-4 mb-4">
            <div>
                <h1 className="text-3xl font-black tracking-widest uppercase text-transparent bg-clip-text bg-gradient-to-r from-white to-gray-500">
                    Diagnostic Command Center
                </h1>
                <p className="text-primary font-mono text-sm uppercase mt-1">Live Telemetry Feed</p>
            </div>
            <div className="hidden md:flex items-center gap-2">
                <span className="w-2 h-2 rounded-full bg-success animate-pulse"></span>
                <span className="text-xs font-mono text-gray-400 uppercase tracking-widest">System Nominal</span>
                <button 
                  onClick={handleExport}
                  className="ml-4 px-3 py-1 text-xs font-mono bg-primary/20 border border-primary rounded hover:bg-primary/30 transition"
                >
                  Export EMR
                </button>
            </div>
        </header>

        {/* Phase 1 & 2: Admission & Scanning */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <PatientAdmission />
            <VisionScanner />
        </div>

        {/* Phase 3: PCB Intelligence */}
        <PCBIntelligence />

        {/* Phase 4: Digital Twin */}
        <DigitalTwinGraph />

        {/* Phase 5: Vitals Monitor */}
        <VitalsMonitor />

        {/* Phase 6 & 7: Diagnosis & Surgery */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <MedicalReport />
            <SurgeryPlan />
        </div>

        {/* Phase 8: Second Life */}
        <FutureEngine />

      </main>
    </div>
  );
}
