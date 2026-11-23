import { QrCode } from 'lucide-react';

export default function DigitalPassport() {
  return (
    <section className="font-mono">
      <h2 className="text-xl font-bold text-gray-500 uppercase tracking-widest mb-8 flex items-center gap-3">
        <span className="w-3 h-3 bg-white rounded-sm"></span>
        DIGITAL PASSPORT GENERATION
      </h2>
      
      <div className="flex flex-col md:flex-row items-center justify-between border border-gray-800 bg-[#050814]/80 rounded-xl p-8 md:p-12">
        
        <div className="mb-8 md:mb-0 max-w-md">
          <h3 className="text-white font-bold text-2xl uppercase tracking-wider mb-4">GENERATE RE:BOOT PASSPORT</h3>
          <p className="text-gray-400 text-sm leading-relaxed mb-8">
            Commit the diagnosis, recovery plan, and second-life application to a secure digital passport. This QR code will travel with the board to track its circular lifecycle.
          </p>
          
          <button className="bg-white text-black font-bold tracking-widest text-sm px-8 py-4 uppercase hover:bg-gray-200 transition-colors shadow-[0_0_20px_rgba(255,255,255,0.2)]">
            [ COMMIT TO PASSPORT ]
          </button>
        </div>

        <div className="border border-gray-700 bg-black p-6 rounded-xl flex items-center gap-8 opacity-50 pointer-events-none">
          <QrCode className="w-32 h-32 text-gray-500" />
          <div className="space-y-2 text-xs uppercase tracking-widest text-gray-500">
            <p>ID: RB-0x9A4F2</p>
            <p>HEALTH: 78%</p>
            <p>REPAIR: REQUIRED</p>
            <p>LIFE 2: SMART ENV</p>
          </div>
        </div>

      </div>
    </section>
  );
}
