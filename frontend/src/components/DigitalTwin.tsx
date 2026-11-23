import type { ComponentData } from '../services/types';
import { AlertCircle, CheckCircle2, AlertTriangle } from 'lucide-react';

export default function DigitalTwin({ components, highlightComponentId }: { components: ComponentData[], highlightComponentId?: string }) {

  return (
    <div className="w-full flex flex-col gap-6">
      <div className="w-full overflow-x-auto">
        <table className="w-full text-left text-sm text-gray-400">
          <thead className="text-xs text-gray-500 uppercase bg-[#161a22] border-b border-gray-800">
            <tr>
              <th className="px-4 py-3 font-medium">Component / Class</th>
              <th className="px-4 py-3 font-medium">Type</th>
              <th className="px-4 py-3 font-medium">Pos (X,Y)</th>
              <th className="px-4 py-3 font-medium">Confidence</th>
              <th className="px-4 py-3 font-medium">Status</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-800/50">
            {components.length === 0 ? (
              <tr>
                <td colSpan={5} className="px-4 py-8 text-center text-gray-600 italic">Awaiting scan data...</td>
              </tr>
            ) : (
              components.map((comp, idx) => (
                <tr key={idx} className={`transition-colors ${highlightComponentId === comp.name ? 'bg-red-900/10' : 'hover:bg-[#161a22]'}`}>
                  <td className="px-4 py-3 font-medium text-gray-200">{comp.name}</td>
                  <td className="px-4 py-3 capitalize text-gray-400">{comp.type}</td>
                  <td className="px-4 py-3 font-mono text-xs text-gray-500">
                    {comp.position ? `${comp.position[0]}, ${comp.position[1]}` : 'N/A'}
                  </td>
                  <td className="px-4 py-3">
                    <div className="flex items-center gap-2">
                      <div className="w-full bg-gray-800 rounded-full h-1.5 max-w-[50px]">
                        <div className="bg-blue-500/80 h-1.5 rounded-full" style={{ width: `${comp.confidence}%` }}></div>
                      </div>
                      <span className="text-xs text-gray-400">{comp.confidence}%</span>
                    </div>
                  </td>
                  <td className="px-4 py-3 flex items-center gap-2">
                    {comp.status === 'Healthy' && <><CheckCircle2 className="w-4 h-4 text-emerald-500/80"/> <span className="text-emerald-500/90 text-xs font-medium uppercase tracking-wider">Pass</span></>}
                    {comp.status === 'Warning' && <><AlertTriangle className="w-4 h-4 text-amber-500/80"/> <span className="text-amber-500/90 text-xs font-medium uppercase tracking-wider">Warn</span></>}
                    {comp.status === 'Critical' && <><AlertCircle className="w-4 h-4 text-red-500/80"/> <span className="text-red-500/90 text-xs font-medium uppercase tracking-wider">Fail</span></>}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
