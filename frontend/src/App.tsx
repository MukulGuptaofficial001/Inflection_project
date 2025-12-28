import { useState } from 'react';
import { MessageSquare, LayoutDashboard, Wand2 } from 'lucide-react';
import ChatInterface from './components/Chat/ChatInterface';
import GeoDashboard from './components/Dashboard/GeoDashboard';
import ContentOptimizer from './components/Optimizer/ContentOptimizer';

function App() {
  const [activeTab, setActiveTab] = useState<'chat' | 'dashboard' | 'optimizer'>('chat');

  return (
    <div className="h-screen w-full bg-background flex flex-col font-sans">
      {/* Navbar */}
      <nav className="h-16 border-b border-zinc-800 bg-surface/50 backdrop-blur-sm px-6 flex items-center justify-between shrink-0">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-gradient-to-tr from-blue-600 to-violet-600 rounded-lg flex items-center justify-center text-white font-bold">
            AI
          </div>
          <h1 className="text-lg font-bold bg-gradient-to-r from-white to-zinc-400 bg-clip-text text-transparent">
            Salesman & GEO
          </h1>
        </div>
        
        <div className="flex items-center bg-zinc-900 border border-zinc-800 rounded-lg p-1 gap-1">
          <button 
            onClick={() => setActiveTab('chat')}
            className={`px-4 py-1.5 rounded-md text-sm font-medium transition-all flex items-center gap-2 ${
              activeTab === 'chat' ? 'bg-zinc-800 text-white shadow-sm' : 'text-zinc-500 hover:text-zinc-300'
            }`}
          >
            <MessageSquare size={16} /> Chat
          </button>
          <button 
             onClick={() => setActiveTab('dashboard')}
             className={`px-4 py-1.5 rounded-md text-sm font-medium transition-all flex items-center gap-2 ${
              activeTab === 'dashboard' ? 'bg-zinc-800 text-white shadow-sm' : 'text-zinc-500 hover:text-zinc-300'
            }`}
          >
            <LayoutDashboard size={16} /> Dashboard
          </button>
          <button 
             onClick={() => setActiveTab('optimizer')}
             className={`px-4 py-1.5 rounded-md text-sm font-medium transition-all flex items-center gap-2 ${
              activeTab === 'optimizer' ? 'bg-zinc-800 text-white shadow-sm' : 'text-zinc-500 hover:text-zinc-300'
            }`}
          >
            <Wand2 size={16} /> Optimizer
          </button>
        </div>
      </nav>

      {/* Main Content Area */}
      <div className="flex-1 overflow-hidden p-6">
        <div className="h-full max-w-7xl mx-auto">
          {activeTab === 'chat' && <ChatInterface />}
          {activeTab === 'dashboard' && <GeoDashboard />}
          {activeTab === 'optimizer' && <ContentOptimizer />}
        </div>
      </div>
    </div>
  );
}

export default App;
