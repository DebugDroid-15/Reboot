import { useMemo } from 'react';
import { motion } from 'framer-motion';
import { useDemo } from '../../../demo/DemoController';
import ReactFlow, { type Node, type Edge, Background, Controls, MiniMap, type NodeTypes } from 'reactflow';
import 'reactflow/dist/style.css';
import { LayoutGrid, Zap as PowerIcon, Cpu as ProcessingIcon, Radio as CommIcon, LayoutGrid as IOIcon } from 'lucide-react';

const subsystemIcons = {
  'Power Subsystem': PowerIcon,
  'Processing Subsystem': ProcessingIcon,
  'Communication Subsystem': CommIcon,
  'Input/Output Subsystem': IOIcon,
};

const getStatusColor = (status: string) => {
  if (status === 'Healthy') return '#22c55e';
  if (status === 'Warning') return '#facc15';
  return '#ef4444';
};

export default function DigitalTwinGraph() {
  const { phase, data } = useDemo();
  const isVisible = ['DIGITAL_TWIN', 'VITALS', 'DIAGNOSIS', 'SURGERY', 'SECOND_LIFE', 'COMPLETE'].includes(phase);
  const isActive = phase === 'DIGITAL_TWIN';

  const { nodes, edges } = useMemo(() => {
    const n: Node[] = [];
    const e: Edge[] = [];
    // Main board node
    n.push({
      id: 'board',
      type: 'board',
      position: { x: 400, y: 80 },
      data: { label: data.boardName || 'Target PCB', status: data.status || 'Analyzed' },
    });
    // subsystem nodes
    const subsystems = data.subsystems || [];
    subsystems.forEach((sys, idx) => {
      const sysId = `sys-${idx}`;
      n.push({
        id: sysId,
        type: 'subsystem',
        position: { x: 100 + idx * 230, y: 240 },
        data: { label: sys.name, status: sys.status, components: sys.components },
      });
      e.push({ id: `e-board-${sysId}`, source: 'board', target: sysId, animated: true, style: { stroke: '#00e5ff', strokeWidth: 2 } });
      // component nodes
      sys.components.forEach((compName, cIdx) => {
        const compId = `${sysId}-comp-${cIdx}`;
        n.push({
          id: compId,
          type: 'component',
          position: { x: 80 + idx * 230 + (cIdx % 2) * 110, y: 360 + Math.floor(cIdx / 2) * 55 },
          data: { label: compName, subsystem: sys.name },
        });
        e.push({ id: `e-${sysId}-${compId}`, source: sysId, target: compId, style: { stroke: '#444', strokeWidth: 1 } });
      });
    });
    return { nodes: n, edges: e };
  }, [data.subsystems, data.boardName, data.status]);

  const nodeTypes: NodeTypes = useMemo(() => ({
    board: ({ data }) => (
      <div className="bg-primary/20 border-2 border-primary rounded-xl px-4 py-2 text-center">
        <div className="font-bold text-white">{data.label}</div>
        <div className="text-xs text-primary">{data.status}</div>
      </div>
    ),
    subsystem: ({ data }) => {
      const Icon = subsystemIcons[data.label as keyof typeof subsystemIcons] || LayoutGrid;
      return (
        <div className={`bg-black/80 border-2 rounded-lg px-3 py-2 min-w-[180px] text-center`} style={{ borderColor: getStatusColor(data.status) }}>
          <div className="flex items-center justify-center gap-2 mb-1">
            <Icon className="w-5 h-5" style={{ color: getStatusColor(data.status) }} />
            <span className="font-mono text-xs text-white uppercase">{data.label}</span>
          </div>
          <div className="text-[10px] text-gray-400">{data.components.length} components</div>
          <div className="w-2 h-2 rounded-full mx-auto mt-1" style={{ backgroundColor: getStatusColor(data.status) }}></div>
        </div>
      );
    },
    component: ({ data }) => (
      <div className="bg-gray-900 border border-gray-700 rounded px-2 py-1 text-[10px] text-gray-300 whitespace-nowrap">
        {data.label}
      </div>
    ),
  }), []);

  if (!isVisible) return null;

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className={`glass-panel p-6 border ${isActive ? 'border-primary shadow-[0_0_20px_rgba(0,229,255,0.3)]' : 'border-gray-800'} col-span-full h-[520px] flex flex-col`}
    >
      <div className="flex justify-between items-center mb-4 border-b border-white/10 pb-4 shrink-0">
        <h2 className="text-xl font-mono text-white tracking-widest uppercase">Digital Twin Network</h2>
        <span className="text-primary font-mono text-sm uppercase animate-pulse">Live Topology</span>
      </div>
      <div className="w-full flex-1 min-h-[380px]">
        <ReactFlow
          nodes={nodes}
          edges={edges}
          nodeTypes={nodeTypes}
          fitView
          attributionPosition="bottom-left"
        >
          <Background color="#00e5ff" gap={20} size={1} style={{ opacity: 0.05 }} />
          <Controls />
          <MiniMap nodeColor={(node) => getStatusColor(node.data?.status || 'Healthy')} />
        </ReactFlow>
      </div>
    </motion.div>
  );
}