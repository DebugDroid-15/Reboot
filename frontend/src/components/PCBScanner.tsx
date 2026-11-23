import { useRef, useState } from 'react';
import { Upload, ScanLine } from 'lucide-react';

interface PCBScannerProps {
  onScanStart: (file?: File) => void;
  isScanning: boolean;
}

export default function PCBScanner({ onScanStart, isScanning }: PCBScannerProps) {
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [preview, setPreview] = useState<string | null>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      const url = URL.createObjectURL(file);
      setPreview(url);
      onScanStart(file);
    }
  };

  const handleDemoScan = () => {
    onScanStart();
  };

  return (
    <div className="relative w-full h-[400px] md:h-[500px] bg-black/60 rounded-xl overflow-hidden border border-primary/30 flex flex-col items-center justify-center group print:h-auto print:border-gray-400">
      
      {/* Background Circuit Pattern */}
      <div className="absolute inset-0 opacity-10 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')] pointer-events-none no-print"></div>

      {isScanning ? (
        <div className="absolute inset-0 flex flex-col items-center justify-center z-20 bg-black/80 backdrop-blur-sm no-print">
            <ScanLine className="w-16 h-16 text-primary animate-pulse mb-4" />
            <h3 className="text-xl font-bold text-white tracking-widest uppercase mb-2">Activating Vision Engine</h3>
            <p className="text-primary text-sm font-mono animate-pulse">Initializing neural pathways...</p>
            
            {/* Animated Scan Line */}
            <div className="absolute left-0 w-full h-1 bg-primary shadow-[0_0_15px_#00e5ff] animate-scan opacity-70"></div>
        </div>
      ) : preview ? (
        <img src={preview} alt="PCB Preview" className="w-full h-full object-cover z-10" />
      ) : (
        <div className="z-10 flex flex-col items-center text-center p-6 no-print">
          <div className="w-20 h-20 rounded-full bg-primary/10 flex items-center justify-center mb-6 group-hover:bg-primary/20 transition-colors cursor-pointer" onClick={() => fileInputRef.current?.click()}>
            <Upload className="w-8 h-8 text-primary" />
          </div>
          <h3 className="text-xl font-bold text-white mb-2 uppercase tracking-widest">Upload PCB Image</h3>
          <p className="text-gray-400 text-sm mb-8 max-w-sm">Drag and drop a high-resolution image of the electronic patient for AI diagnostics.</p>
          
          <div className="flex gap-4">
              <button onClick={() => fileInputRef.current?.click()} className="px-6 py-2 bg-white/5 border border-white/10 hover:bg-white/10 rounded uppercase tracking-widest text-sm transition-colors">
                Browse Files
              </button>
              <button onClick={handleDemoScan} className="px-6 py-2 bg-primary/10 border border-primary text-primary hover:bg-primary hover:text-black rounded uppercase tracking-widest text-sm transition-colors font-bold">
                Run Demo Scan
              </button>
          </div>
          
          <input 
            type="file" 
            ref={fileInputRef} 
            onChange={handleFileChange} 
            accept="image/*" 
            className="hidden" 
          />
        </div>
      )}
    </div>
  );
}
