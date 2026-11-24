import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import Navbar from '../components/Navbar';
import HeroSection from '../components/HeroSection';
import ProcessTimeline from '../components/ProcessTimeline';
import SDGImpact from '../components/SDGImpact';
import Footer from '../components/Footer';
import { 
  Eye, Cpu, Activity, Award, ShieldCheck, 
  ArrowRight, FileCode2, Terminal 
} from 'lucide-react';

const TECH_PILLARS = [
  {
    icon: Eye,
    title: "Optical & Neural Vision",
    badge: "YOLOv8 + RapidOCR",
    description: "High-resolution PCB segmentation, 22-class component detection, and PP-OCRv6 neural scene text extraction for silkscreen reference designators (R1, C3, U1) and IC laser etchings."
  },
  {
    icon: FileCode2,
    title: "Semiconductor Knowledge Base",
    badge: "RE-ECD + Datasheets",
    description: "Multi-stage component identification mapped against verified semiconductor datasheets, package pinouts, thermal envelopes, and pin-compatible drop-in alternative matrices."
  },
  {
    icon: Terminal,
    title: "Hardware-in-the-Loop (HIL)",
    badge: "USB-Serial / Physical DMM",
    description: "Direct bench instrumentation acquisition linking optical hypotheses with real electrical rail tolerances, bus integrity checks, and ground short detection across test points."
  },
  {
    icon: Award,
    title: "Resurrection Certification",
    badge: "ELI Engine",
    description: "Mathematically grounded Electronic Life Index (ELI) evaluating post-repair survival probabilities, carbon offset metrics, and auditable Resurrection Certificates."
  }
];

export default function Landing() {
  return (
    <div className="min-h-screen flex flex-col bg-background text-white font-sans selection:bg-primary/30">
      <Navbar />

      <main className="flex-1">
        {/* Hero Section */}
        <HeroSection />

        {/* Process Timeline Section */}
        <ProcessTimeline />

        {/* Technology Architecture Section */}
        <section id="technology" className="py-24 bg-[#05080f] border-b border-gray-800 font-mono relative">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <motion.div 
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              className="flex items-center gap-3 mb-12 border-b border-gray-800 pb-4"
            >
              <Cpu className="text-primary w-6 h-6" />
              <h2 className="text-xl font-bold text-white tracking-widest uppercase">
                Core Architectural Pillars
              </h2>
              <span className="ml-auto text-xs text-primary border border-primary/30 bg-primary/10 px-2.5 py-1 rounded hidden sm:inline-block">
                SYSTEM_SPEC_v9.0
              </span>
            </motion.div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
              {TECH_PILLARS.map((p, idx) => {
                const Icon = p.icon;
                return (
                  <motion.div
                    key={idx}
                    initial={{ opacity: 0, y: 20 }}
                    whileInView={{ opacity: 1, y: 0 }}
                    viewport={{ once: true }}
                    transition={{ delay: idx * 0.1 }}
                    className="bg-black/60 border border-gray-800 p-6 rounded-lg hover:border-primary/50 transition-all flex flex-col justify-between group"
                  >
                    <div>
                      <div className="flex justify-between items-start mb-4">
                        <div className="p-3 bg-primary/10 border border-primary/30 rounded text-primary group-hover:scale-110 transition-transform">
                          <Icon className="w-5 h-5" />
                        </div>
                        <span className="text-[10px] text-gray-400 bg-white/5 border border-white/10 px-2 py-0.5 rounded">
                          {p.badge}
                        </span>
                      </div>
                      <h3 className="text-sm font-bold text-white uppercase tracking-wider mb-2 font-mono group-hover:text-primary transition-colors">
                        {p.title}
                      </h3>
                      <p className="text-xs text-gray-400 leading-relaxed font-sans">
                        {p.description}
                      </p>
                    </div>

                    <div className="mt-6 pt-4 border-t border-gray-900 flex items-center justify-between text-[11px] text-gray-500">
                      <span>Status</span>
                      <span className="text-emerald-400 flex items-center gap-1">
                        <ShieldCheck className="w-3.5 h-3.5" /> Certified
                      </span>
                    </div>
                  </motion.div>
                );
              })}
            </div>
          </div>
        </section>

        {/* Global SDG Impact Matrix */}
        <SDGImpact />

        {/* Call to Action Banner */}
        <section className="py-20 bg-gradient-to-b from-black to-[#05080f] border-b border-gray-800 text-center font-mono">
          <div className="max-w-4xl mx-auto px-4">
            <h2 className="text-3xl md:text-5xl font-bold text-white uppercase tracking-tight mb-4">
              Ready to Triage Electronic Hardware?
            </h2>
            <p className="text-gray-400 text-sm md:text-base mb-8 max-w-xl mx-auto font-sans leading-relaxed">
              Upload a PCB scan or connect bench instrumentation to begin full circuit extraction, diagnostic localization, and second-life planning.
            </p>
            <Link
              to="/analysis"
              className="inline-flex items-center gap-2 px-8 py-4 bg-primary text-black font-bold uppercase tracking-widest text-sm rounded hover:bg-white hover:scale-105 active:scale-95 transition-all shadow-[0_0_30px_rgba(0,229,255,0.4)]"
            >
              <Activity className="w-4 h-4" />
              Launch Diagnostic Center
              <ArrowRight className="w-4 h-4 ml-1" />
            </Link>
          </div>
        </section>
      </main>

      <Footer />
    </div>
  );
}
