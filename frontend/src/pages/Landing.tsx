import { motion } from 'framer-motion';
import { useNavigate } from 'react-router-dom';
import { useDemo } from '../demo/DemoController';

export default function Landing() {
  const navigate = useNavigate();
  const { startPresentation } = useDemo();

  const handleStartPresentation = () => {
    navigate('/analysis');
    // slight delay to allow route mount
    setTimeout(() => startPresentation(), 100);
  };

  return (
    <div className="min-h-screen flex flex-col items-center justify-center relative bg-background text-white font-sans overflow-hidden">
      <div className="absolute inset-0 bg-[linear-gradient(to_right,#00e5ff05_1px,transparent_1px),linear-gradient(to_bottom,#00e5ff05_1px,transparent_1px)] bg-[size:50px_50px] pointer-events-none"></div>
      
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] bg-primary/10 rounded-full blur-[120px] pointer-events-none -z-10"></div>

      <main className="z-10 flex flex-col items-center text-center px-4">
        <motion.div 
          initial={{ scale: 0.8, opacity: 0 }}
          animate={{ scale: 1, opacity: 1 }}
          transition={{ duration: 1.5, ease: "easeOut" }}
          className="mb-8"
        >
          <h1 className="text-7xl md:text-9xl font-black tracking-tighter text-transparent bg-clip-text bg-gradient-to-r from-primary to-white drop-shadow-[0_0_20px_rgba(0,229,255,0.5)]">
            RE:BOOT
          </h1>
        </motion.div>
        
        <motion.p 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 1, duration: 1 }}
          className="text-xl md:text-3xl font-light mb-16 tracking-wide text-gray-300"
        >
          Every discarded circuit has a second chance.
        </motion.p>

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 2, duration: 0.5 }}
        >
          <button 
            onClick={handleStartPresentation}
            className="group relative inline-flex items-center justify-center px-8 py-4 font-bold text-background bg-primary rounded-full hover:scale-105 active:scale-95 transition-all shadow-[0_0_30px_rgba(0,229,255,0.4)] hover:shadow-[0_0_50px_rgba(0,229,255,0.7)] uppercase tracking-widest text-sm md:text-base"
          >
            <span className="absolute inset-0 w-full h-full rounded-full ring-2 ring-primary ring-offset-2 ring-offset-background group-hover:animate-ping opacity-20"></span>
            Start RE:BOOT Experience
          </button>
        </motion.div>
      </main>
    </div>
  );
}
