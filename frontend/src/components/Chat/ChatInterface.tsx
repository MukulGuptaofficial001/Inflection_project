import { useState, useEffect, useRef } from 'react';
import { Send, User, Bot, Box } from 'lucide-react';
import { endpoints, Product } from '../../services/api';

const ChatInterface: React.FC = () => {
  const [messages, setMessages] = useState<{ role: 'user' | 'alex'; text: string }[]>([
    { role: 'alex', text: "Hello! I'm Alex, your expert sales assistant. How can I help you find the perfect tech gear today?" }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [products, setProducts] = useState<Product[]>([]);
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Fetch inventory for sidebar
    endpoints.getProducts()
      .then(res => setProducts(res.data))
      .catch(err => console.error("Failed to fetch products", err));
  }, []);

  useEffect(() => {
    scrollRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim() || isLoading) return;

    const userMsg = input;
    setInput('');
    setMessages(prev => [...prev, { role: 'user', text: userMsg }]);
    setIsLoading(true);

    try {
      const res = await endpoints.chat(userMsg);
      setMessages(prev => [...prev, { role: 'alex', text: res.data.response }]);
    } catch (error) {
        console.error(error);
      setMessages(prev => [...prev, { role: 'alex', text: "I'm having trouble connecting to the server. Please check if the backend is running." }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex h-full gap-6">
      {/* Sidebar - Inventory */}
      <div className="w-80 hidden md:flex flex-col bg-surface rounded-xl border border-zinc-800 p-4">
        <div className="flex items-center gap-2 mb-4 text-primary font-semibold">
          <Box size={20} />
          <h2>Live Inventory</h2>
        </div>
        <div className="flex-1 overflow-y-auto space-y-3 pr-2">
          {products.map((p) => (
            <div key={p.id} className="p-3 bg-zinc-950/50 rounded-lg border border-zinc-800/50 hover:border-primary/50 transition-colors">
              <div className="flex justify-between items-start">
                <h3 className="text-sm font-medium text-zinc-200">{p.name || "Unnamed Product"}</h3>
                {p.is_sponsored && <span className="text-[10px] bg-yellow-500/10 text-yellow-500 px-1.5 py-0.5 rounded">Ad</span>}
              </div>
              <div className="flex justify-between mt-2 text-xs text-secondary">
                <span>${p.price}</span>
                <span className={p.stock > 0 ? "text-emerald-500" : "text-red-500"}>
                  {p.stock > 0 ? `${p.stock} in stock` : "Out of Stock"}
                </span>
              </div>
            </div>
          ))}
          {products.length === 0 && <div className="text-center text-sm text-zinc-500 mt-10">No products found.</div>}
        </div>
      </div>

      {/* Chat Area */}
      <div className="flex-1 flex flex-col bg-surface rounded-xl border border-zinc-800 overflow-hidden relative">
        <div className="flex-1 overflow-y-auto p-6 space-y-6">
          {messages.map((msg, idx) => (
            <div key={idx} className={`flex gap-3 ${msg.role === 'user' ? 'flex-row-reverse' : ''}`}>
              <div className={`w-8 h-8 rounded-full flex items-center justify-center shrink-0 ${msg.role === 'user' ? 'bg-primary text-white' : 'bg-emerald-500 text-white'}`}>
                {msg.role === 'user' ? <User size={16} /> : <Bot size={16} />}
              </div>
              <div className={`max-w-[80%] p-4 rounded-2xl text-sm leading-relaxed ${
                msg.role === 'user' 
                  ? 'bg-primary/10 text-primary-50 rounded-tr-none' 
                  : 'bg-zinc-800/50 text-zinc-200 rounded-tl-none border border-zinc-700/50'
              }`}>
                {msg.text}
              </div>
            </div>
          ))}
          {isLoading && (
             <div className="flex gap-3">
              <div className="w-8 h-8 rounded-full bg-emerald-500 flex items-center justify-center text-white">
                 <Bot size={16} />
              </div>
              <div className="bg-zinc-800/50 p-4 rounded-2xl rounded-tl-none border border-zinc-700/50 flex items-center gap-2">
                 <span className="text-xs text-zinc-400">Alex is typing...</span>
              </div>
             </div>
          )}
          <div ref={scrollRef} />
        </div>

        {/* Input Area */}
        <div className="p-4 bg-zinc-900 border-t border-zinc-800">
          <div className="flex gap-3">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSend()}
              placeholder="Ask Alex about headphones, cameras, etc..."
              className="flex-1 bg-zinc-950 border border-zinc-800 rounded-lg px-4 py-3 text-sm focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary/50 transition-all placeholder:text-zinc-600"
            />
            <button 
              onClick={handleSend}
              disabled={isLoading || !input.trim()}
              className="bg-primary hover:bg-blue-600 text-white px-4 py-2 rounded-lg transition-colors disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center min-w-[3rem]"
            >
              <Send size={18} />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChatInterface;
