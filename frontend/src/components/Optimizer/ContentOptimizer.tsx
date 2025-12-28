import { useState } from 'react';
import { endpoints } from '../../services/api';
import { Sparkles, ArrowRight, Eraser } from 'lucide-react';

const ContentOptimizer: React.FC = () => {
    const [input, setInput] = useState('');
    const [output, setOutput] = useState('');
    const [loading, setLoading] = useState(false);

    const handleOptimize = async () => {
        if (!input) return;
        setLoading(true);
        try {
            const res = await endpoints.optimize(input);
            setOutput(res.data.optimized_description);
        } catch (error) {
            console.error(error);
            setOutput("Error optimizing content. Is the backend online?");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="h-full flex flex-col items-center justify-center p-4">
             <div className="max-w-4xl w-full grid grid-cols-1 md:grid-cols-2 gap-6 h-[600px]">
                {/* Input Card */}
                <div className="bg-surface border border-zinc-800 rounded-xl p-6 flex flex-col">
                    <div className="flex items-center gap-2 mb-4 text-zinc-400">
                        <small className="uppercase tracking-widest font-semibold">Original</small>
                    </div>
                    <textarea 
                        className="flex-1 bg-zinc-900 border border-zinc-700 rounded-lg p-4 resize-none focus:outline-none focus:border-zinc-500 transition-colors text-sm leading-relaxed"
                        placeholder="Paste your boring product description here..."
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                    />
                    <div className="flex gap-2 mt-4 justify-end">
                        <button 
                             onClick={() => { setInput(''); setOutput(''); }}
                             className="text-zinc-500 hover:text-zinc-300 px-4 py-2 transition-colors"
                        >
                            <Eraser size={18} />
                        </button>
                    </div>
                </div>

                {/* Controls (Desktop Center) */}
                <div className="hidden md:flex flex-col items-center justify-center gap-4 absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 pointer-events-none">
                     <div className="p-2 bg-zinc-900 rounded-full border border-zinc-800 text-zinc-600">
                         <ArrowRight size={20} />
                     </div>
                </div>

                {/* Output Card */}
                <div className="bg-gradient-to-br from-indigo-900/20 to-purple-900/20 border border-indigo-500/20 rounded-xl p-6 flex flex-col relative overflow-hidden">
                    <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-indigo-500 to-purple-500" />
                    <div className="flex items-center justify-between mb-4">
                        <small className="uppercase tracking-widest font-semibold text-indigo-400">Marvelous Version</small>
                        <Sparkles size={16} className="text-purple-400 animate-pulse" />
                    </div>
                    
                    <div className="flex-1 bg-zinc-950/40 rounded-lg p-4 border border-indigo-500/10 text-sm leading-relaxed text-indigo-100 overflow-y-auto">
                        {loading ? (
                            <div className="h-full flex items-center justify-center gap-2 text-indigo-300/50">
                                <Sparkles size={20} className="animate-spin" />
                                <span>Enhancing logic...</span>
                            </div>
                        ) : output ? (
                            output
                        ) : (
                            <span className="text-zinc-600 italic">AI magic will appear here...</span>
                        )}
                    </div>

                    <div className="mt-4 flex justify-end">
                        <button 
                            onClick={handleOptimize}
                            disabled={loading || !input}
                            className="bg-indigo-600 hover:bg-indigo-500 text-white px-6 py-2 rounded-lg font-medium transition-all shadow-[0_0_20px_-5px_rgba(79,70,229,0.5)] flex items-center gap-2 disabled:opacity-50 disabled:shadow-none pointer-events-auto"
                        >
                           <Sparkles size={18} />
                           Optimize
                        </button>
                    </div>
                </div>
             </div>
        </div>
    );
};

export default ContentOptimizer;
