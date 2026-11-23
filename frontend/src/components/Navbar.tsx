import { Link, useLocation } from 'react-router-dom';
import { Activity } from 'lucide-react';

export default function Navbar() {
  const location = useLocation();

  return (
    <nav className="sticky top-0 z-50 w-full border-b border-gray-800 bg-background/80 backdrop-blur-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-20">
          <div className="flex items-center gap-3">
            <Activity className="text-primary w-8 h-8 animate-pulse-glow" />
            <Link to="/" className="flex flex-col">
              <span className="font-sans font-bold text-2xl tracking-widest">
                <span className="text-white">RE:</span>
                <span className="text-primary">BOOT</span>
              </span>
              <span className="text-[0.65rem] text-ai tracking-widest hidden sm:block uppercase">
                Electronic Resurrection & Circular Intelligence
              </span>
            </Link>
          </div>
          <div className="hidden md:flex items-center space-x-8 text-sm font-medium">
            <Link to="/" className="text-gray-300 hover:text-white transition-colors">Home</Link>
            <a href="#how-it-works" className="text-gray-300 hover:text-white transition-colors">How It Works</a>
            <a href="#technology" className="text-gray-300 hover:text-white transition-colors">Technology</a>
            <a href="#impact" className="text-gray-300 hover:text-white transition-colors">Impact</a>
            <Link 
              to="/analysis" 
              className={`px-5 py-2 rounded-full font-bold transition-all ${
                location.pathname === '/analysis' 
                  ? 'bg-primary text-background' 
                  : 'bg-white/10 text-white hover:bg-primary hover:text-background border border-primary/30'
              }`}
            >
              Analyze Board
            </Link>
          </div>
        </div>
      </div>
    </nav>
  );
}
