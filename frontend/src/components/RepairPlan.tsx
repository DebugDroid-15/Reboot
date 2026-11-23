export default function RepairPlan() {
  const steps = [
    { num: "01", title: "Replace damaged voltage regulator", status: "PENDING" },
    { num: "02", title: "Verify power stability", status: "PENDING" },
    { num: "03", title: "Retest MCU subsystem", status: "PENDING" },
    { num: "04", title: "Validate communication", status: "PENDING" },
    { num: "05", title: "Restore operation", status: "PENDING" },
  ];

  return (
    <section className="font-mono">
      <h2 className="text-xl font-bold text-gray-500 uppercase tracking-widest mb-8 flex items-center gap-3">
        <span className="w-3 h-3 bg-white rounded-sm"></span>
        RECOVERY PROCEDURE
      </h2>
      
      <div className="border border-gray-800 bg-[#050814]/80 rounded-xl p-8 md:p-12">
        <div className="relative pl-6 border-l border-gray-800 space-y-10">
          {steps.map((step, idx) => (
            <div key={idx} className="relative">
              <div className="absolute -left-[30px] top-1 w-4 h-4 bg-black border border-gray-600 rounded-full"></div>
              
              <span className="text-gray-600 text-[10px] uppercase tracking-widest block mb-1">STEP {step.num}</span>
              <h3 className="text-white font-bold text-base mb-2 tracking-wider">{step.title}</h3>
              <span className="text-gray-500 text-[9px] uppercase tracking-widest border border-gray-700 px-2 py-0.5 rounded">
                STATUS: {step.status}
              </span>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
