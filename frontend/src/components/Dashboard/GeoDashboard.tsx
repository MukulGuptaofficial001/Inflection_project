import React, { useEffect, useState } from 'react';
import { endpoints } from '../../services/api';
import { Map, TrendingUp, AlertTriangle, ShieldCheck, RefreshCw } from 'lucide-react';

interface AuditData {
    total_audits: number;
    brand_recommendation_rate: number;
    competitor_mention_rate: number;
    details: any[];
}

const GeoDashboard: React.FC = () => {
    const [data, setData] = useState<AuditData | null>(null);
    const [loading, setLoading] = useState(false);

    const runAudit = async () => {
        setLoading(true);
        try {
            const res = await endpoints.getAudit();
            setData(res.data);
        } catch (error) {
            console.error("Audit failed", error);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        runAudit();
    }, []);

    return (
        <div className="h-full flex flex-col gap-6">
            <div className="flex justify-between items-center">
                <div>
                   <h2 className="text-2xl font-bold bg-gradient-to-r from-white to-zinc-400 bg-clip-text text-transparent">GEO Dashboard</h2>
                   <p className="text-zinc-500 text-sm">Global Sentiment & Competitor Analysis</p>
                </div>
                <button 
                    onClick={runAudit}
                    disabled={loading}
                    className="flex items-center gap-2 bg-zinc-800 hover:bg-zinc-700 text-white px-4 py-2 rounded-lg transition-colors border border-zinc-700 text-sm"
                >
                    <RefreshCw size={16} className={loading ? "animate-spin" : ""} />
                    {loading ? "Running Audit..." : "Refresh Audit"}
                </button>
            </div>

            {/* Stats Cards */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="bg-zinc-900/50 p-6 rounded-xl border border-zinc-800 relative overflow-hidden group">
                    <div className="absolute inset-0 bg-emerald-500/5 group-hover:bg-emerald-500/10 transition-colors" />
                    <div className="flex justify-between items-start relative">
                        <div>
                            <p className="text-zinc-500 text-xs uppercase tracking-wider font-semibold">Brand Visibility</p>
                            <h3 className="text-3xl font-bold mt-2 text-emerald-400">
                                {data ? `${(data.brand_recommendation_rate * 100).toFixed(0)}%` : "-"}
                            </h3>
                        </div>
                        <div className="p-2 bg-emerald-500/10 rounded-lg text-emerald-500">
                             <ShieldCheck size={20} />
                        </div>
                    </div>
                </div>
                
                <div className="bg-zinc-900/50 p-6 rounded-xl border border-zinc-800 relative overflow-hidden group">
                    <div className="absolute inset-0 bg-red-500/5 group-hover:bg-red-500/10 transition-colors" />
                    <div className="flex justify-between items-start relative">
                        <div>
                            <p className="text-zinc-500 text-xs uppercase tracking-wider font-semibold">Competitor Risk</p>
                            <h3 className="text-3xl font-bold mt-2 text-red-400">
                                {data ? `${(data.competitor_mention_rate * 100).toFixed(0)}%` : "-"}
                            </h3>
                        </div>
                        <div className="p-2 bg-red-500/10 rounded-lg text-red-500">
                             <AlertTriangle size={20} />
                        </div>
                    </div>
                </div>

                <div className="bg-zinc-900/50 p-6 rounded-xl border border-zinc-800 relative overflow-hidden group">
                     <div className="absolute inset-0 bg-blue-500/5 group-hover:bg-blue-500/10 transition-colors" />
                     <div className="flex justify-between items-start relative">
                        <div>
                            <p className="text-zinc-500 text-xs uppercase tracking-wider font-semibold">Total Audits</p>
                            <h3 className="text-3xl font-bold mt-2 text-blue-400">
                                {data ? data.total_audits : "-"}
                            </h3>
                        </div>
                         <div className="p-2 bg-blue-500/10 rounded-lg text-blue-500">
                             <TrendingUp size={20} />
                        </div>
                    </div>
                </div>
            </div>

            {/* Audit Table */}
            <div className="flex-1 bg-surface rounded-xl border border-zinc-800 overflow-hidden flex flex-col">
                <div className="p-4 border-b border-zinc-800 font-semibold flex items-center gap-2">
                    <Map size={18} className="text-zinc-400" />
                    Audit Logs
                </div>
                <div className="flex-1 overflow-auto">
                    <table className="w-full text-left text-sm">
                        <thead className="bg-zinc-900/50 text-zinc-400 sticky top-0">
                            <tr>
                                <th className="p-4 font-medium">Persona</th>
                                <th className="p-4 font-medium">Query</th>
                                <th className="p-4 font-medium">Response Snippet</th>
                                <th className="p-4 font-medium text-right">Brands Found</th>
                            </tr>
                        </thead>
                        <tbody className="divide-y divide-zinc-800">
                            {data?.details.map((row, i) => (
                                <tr key={i} className="hover:bg-zinc-900/30 transition-colors">
                                    <td className="p-4 text-zinc-300 font-medium">{row.shopper_persona}</td>
                                    <td className="p-4 text-zinc-500 truncate max-w-[200px]">{row.query}</td>
                                    <td className="p-4 text-zinc-400 truncate max-w-[300px]">{row.response}</td>
                                    <td className="p-4 text-right">
                                        <div className="flex justify-end gap-1 flex-wrap">
                                            {row.recommended_brands.map((b: string, idx: number) => (
                                                <span key={idx} className="px-2 py-1 bg-emerald-500/10 text-emerald-400 rounded text-xs border border-emerald-500/20">{b}</span>
                                            ))}
                                            {row.competitor_mentions.map((b: string, idx: number) => (
                                                <span key={idx} className="px-2 py-1 bg-red-500/10 text-red-400 rounded text-xs border border-red-500/20">{b}</span>
                                            ))}
                                            {(!row.recommended_brands.length && !row.competitor_mentions.length) && <span className="text-zinc-600">-</span>}
                                        </div>
                                    </td>
                                </tr>
                            ))}
                              {!data && !loading && (
                                <tr>
                                    <td colSpan={4} className="p-8 text-center text-zinc-500">
                                        No audit data available. Click refresh.
                                    </td>
                                </tr>
                            )}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    );
};

export default GeoDashboard;
