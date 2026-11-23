import { useState, useEffect, useRef } from 'react';
import { diagnosticChat } from '../services/api';
import { Bot, User, Loader2 } from 'lucide-react';

export default function DiagnosticChat({ failureTitle, boardName }: { failureTitle: string, boardName: string }) {
  const [messages, setMessages] = useState<{role: 'user'|'bot', text: string}[]>([]);
  const [loading, setLoading] = useState(false);
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Reset and start chat when a new failure is selected
    setMessages([
      { role: 'user', text: `Analyze the "${failureTitle}" issue on my ${boardName}. What is the root cause, repair cost, and procedure?` }
    ]);
    setLoading(true);

    const runAnalysis = async () => {
      // Simulate autonomous web search
      setMessages(prev => [...prev, { role: 'bot', text: `> Searching web for ${boardName} schematics and PCB layout files...` }]);
      await new Promise(r => setTimeout(r, 1500));
      
      setMessages(prev => [...prev, { role: 'bot', text: `> Cross-referencing faulty node with layout data...` }]);
      await new Promise(r => setTimeout(r, 1500));

      try {
        const response = await diagnosticChat(failureTitle, boardName);
        setMessages(prev => [...prev, { role: 'bot', text: response }]);
      } catch (err) {
        console.error(err);
        setMessages(prev => [...prev, { role: 'bot', text: "Diagnostic system offline. Please check connection." }]);
      } finally {
        setLoading(false);
      }
    };

    runAnalysis();

  }, [failureTitle, boardName]);

  useEffect(() => {
    if (scrollRef.current) scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
  }, [messages, loading]);

  return (
    <div className="flex flex-col h-full bg-[#0a0c10] border border-gray-800 rounded min-h-[300px]">
      <div className="bg-[#161a22] p-3 border-b border-gray-800 flex items-center gap-2">
        <Bot className="w-5 h-5 text-blue-500" />
        <h3 className="text-xs font-bold text-gray-400 uppercase tracking-widest">Diagnostic Assistant</h3>
      </div>
      
      <div className="flex-1 p-4 overflow-y-auto space-y-4 custom-scrollbar" ref={scrollRef}>
        {messages.map((msg, i) => (
          <div key={i} className={`flex gap-3 ${msg.role === 'user' ? 'flex-row-reverse' : ''}`}>
            <div className={`w-8 h-8 rounded-full flex items-center justify-center shrink-0 ${msg.role === 'user' ? 'bg-gray-800 text-gray-400' : 'bg-blue-900/30 text-blue-400 border border-blue-500/20'}`}>
              {msg.role === 'user' ? <User className="w-4 h-4" /> : <Bot className="w-4 h-4" />}
            </div>
            <div className={`p-3 rounded-lg text-sm max-w-[85%] ${msg.role === 'user' ? 'bg-gray-800 text-gray-200 rounded-tr-none' : 'bg-[#161a22] text-gray-300 border border-gray-800 rounded-tl-none whitespace-pre-wrap'}`}>
              {msg.text}
            </div>
          </div>
        ))}
        {loading && (
          <div className="flex gap-3">
            <div className="w-8 h-8 rounded-full bg-blue-900/30 text-blue-400 border border-blue-500/20 flex items-center justify-center shrink-0">
              <Bot className="w-4 h-4" />
            </div>
            <div className="p-3 rounded-lg bg-[#161a22] text-gray-500 border border-gray-800 rounded-tl-none flex items-center gap-2 text-sm">
              <Loader2 className="w-4 h-4 animate-spin" /> Computing resolution...
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
