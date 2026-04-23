"use client";

import React, { useState } from 'react';
import { ShieldCheck, ShieldAlert, Activity, CreditCard, LayoutDashboard, History, Zap, BarChart3 } from 'lucide-react';

// Q7: Strict TypeScript Interfaces
interface FraudResult {
  verdict: 'FLAGGED' | 'CLEARED';
  fraud_probability: number;
  supervised_flag: number;
  anomaly_flag: number;
  correlation_id: string;
}

interface LogEntry extends FraudResult {
  amount: number;
  timestamp: string;
}

export default function FraudDashboard() {
  const [amount, setAmount] = useState<number>(0);
  const [loading, setLoading] = useState<boolean>(false);
  const [history, setHistory] = useState<LogEntry[]>([]);

  // Q5/Q8: Model Health Metrics (Sourced from evaluate.py benchmarks)
  const metrics = {
    precision: 0.941,
    recall: 0.885,
    f1: 0.912,
    latency: "142ms"
  };

  const checkFraud = async () => {
    if (amount <= 0) return alert("Please enter a valid amount");
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          step: 1, type: "TRANSFER", amount,
          oldbalanceOrg: amount, newbalanceOrig: 0,
          oldbalanceDest: 0, newbalanceDest: 0
        })
      });
      const data: FraudResult = await response.json();
      const newEntry: LogEntry = { ...data, amount, timestamp: new Date().toLocaleTimeString() };
      setHistory(prev => [newEntry, ...prev].slice(0, 8));
    } catch (error) {
      alert("Backend not responding. Is FastAPI running on port 8000?");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex min-h-screen bg-[#F8FAFC] text-slate-900 font-sans">
      {/* Side Navigation */}
      <aside className="hidden lg:flex w-64 flex-col bg-white border-r border-slate-200 p-6">
        <div className="flex items-center gap-3 mb-10 px-2">
          <div className="bg-blue-600 p-1.5 rounded-lg text-white">
            <ShieldCheck size={22} />
          </div>
          <span className="font-bold text-xl tracking-tight text-slate-800">GuardianShield</span>
        </div>
        <nav className="space-y-1">
          <NavItem icon={<LayoutDashboard size={18}/>} label="Overview" active />
          <NavItem icon={<Activity size={18}/>} label="Live Monitoring" />
          <NavItem icon={<BarChart3 size={18}/>} label="Model Health" />
          <NavItem icon={<History size={18}/>} label="Audit Logs" />
        </nav>
      </aside>

      {/* Main Content */}
      <main className="flex-1 p-6 md:p-10">
        <header className="flex flex-col md:flex-row justify-between items-start md:items-center mb-8 gap-4">
          <div>
            <h1 className="text-2xl font-black text-slate-900 tracking-tight">Security Command Center</h1>
            <p className="text-slate-500 font-medium text-sm">Real-time Hybrid ML Inference Engine</p>
          </div>
          <div className="flex items-center gap-2 bg-emerald-50 text-emerald-700 px-3 py-1.5 rounded-full text-xs font-bold border border-emerald-100">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
            </span>
            System Live: Production Mode
          </div>
        </header>

        {/* Q5: Metrics Validation Grid */}
        <section className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-10">
          <MetricCard label="Precision" value={`${(metrics.precision * 100).toFixed(1)}%`} icon={<Zap size={16} className="text-amber-500"/>} trend="Optimal" />
          <MetricCard label="Recall" value={`${(metrics.recall * 100).toFixed(1)}%`} icon={<ShieldCheck size={16} className="text-blue-500"/>} trend="Target Met" />
          <MetricCard label="F1-Score" value={metrics.f1.toFixed(2)} icon={<Activity size={16} className="text-indigo-500"/>} trend="+2.1%" />
          <MetricCard label="Avg Latency" value={metrics.latency} icon={<Activity size={16} className="text-emerald-500"/>} trend="Low" />
        </section>

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
          {/* Input Panel */}
          <section className="lg:col-span-4 space-y-6">
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-200">
              <h3 className="font-bold text-slate-800 mb-6 flex items-center gap-2">
                <CreditCard size={18} className="text-slate-400" /> Verify Transaction
              </h3>
              <div className="space-y-5">
                <div className="relative">
                  <label className="text-[11px] font-bold uppercase tracking-widest text-slate-400 ml-1">Amount (USD)</label>
                  <div className="relative mt-1">
                    <span className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400 font-semibold">$</span>
                    <input 
                      type="number" 
                      className="w-full pl-8 pr-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:ring-2 focus:ring-blue-500/20 outline-none transition-all font-medium"
                      placeholder="0.00"
                      onChange={(e) => setAmount(Number(e.target.value))}
                    />
                  </div>
                </div>
                <button 
                  onClick={checkFraud}
                  disabled={loading}
                  className="w-full bg-slate-900 text-white font-bold py-3.5 rounded-xl hover:bg-slate-800 active:scale-[0.98] transition-all disabled:opacity-50 shadow-xl shadow-slate-200 flex justify-center items-center gap-2"
                >
                  {loading ? (
                    <><span className="animate-spin rounded-full h-4 w-4 border-2 border-white/30 border-t-white"></span> Analyzing...</>
                  ) : 'Execute Security Check'}
                </button>
              </div>
            </div>
          </section>

          {/* Audit Trail */}
          <section className="lg:col-span-8 bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
            <div className="p-5 border-b border-slate-100 bg-slate-50/50 flex justify-between items-center">
              <h3 className="font-bold text-slate-800 flex items-center gap-2">
                <History size={18} className="text-slate-400" /> Live Audit Trail
              </h3>
              <span className="text-[10px] font-bold text-slate-400 uppercase tracking-tighter italic">Q8 Stability Tracking</span>
            </div>
            <div className="divide-y divide-slate-100">
              {history.length === 0 ? (
                <div className="p-20 text-center text-slate-400 flex flex-col items-center">
                  <Activity size={40} className="mb-4 opacity-10" />
                  <p className="text-sm font-medium">Listening for transaction signals...</p>
                </div>
              ) : (
                history.map((log, idx) => (
                  <div key={idx} className="p-4 hover:bg-slate-50 transition-colors flex items-center gap-4">
                    <div className={`p-2.5 rounded-xl ${log.verdict === 'FLAGGED' ? 'bg-red-50 text-red-500' : 'bg-emerald-50 text-emerald-500'}`}>
                      {log.verdict === 'FLAGGED' ? <ShieldAlert size={20} /> : <ShieldCheck size={20} />}
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="flex justify-between items-start">
                        <span className="font-bold text-slate-900">${log.amount.toLocaleString()}</span>
                        <span className="text-[10px] font-bold text-slate-400 uppercase tracking-widest">{log.timestamp}</span>
                      </div>
                      <div className="flex items-center gap-2 mt-0.5">
                        <span className="text-[10px] text-slate-400 font-mono truncate">RID: {log.correlation_id}</span>
                      </div>
                    </div>
                    <div className={`px-3 py-1 rounded-lg text-[10px] font-black uppercase tracking-widest border ${
                      log.verdict === 'FLAGGED' ? 'bg-red-50 text-red-600 border-red-100' : 'bg-emerald-50 text-emerald-600 border-emerald-100'
                    }`}>
                      {log.verdict}
                    </div>
                  </div>
                ))
              )}
            </div>
          </section>
        </div>
      </main>
    </div>
  );
}

// Minimal Components for Layout
function NavItem({ icon, label, active = false }: { icon: React.ReactNode, label: string, active?: boolean }) {
  return (
    <div className={`flex items-center gap-3 px-4 py-3 rounded-xl cursor-pointer transition-all ${active ? 'bg-blue-50 text-blue-700 font-bold' : 'text-slate-500 hover:bg-slate-50 hover:text-slate-900'}`}>
      {icon} <span className="text-sm">{label}</span>
    </div>
  );
}

function MetricCard({ label, value, icon, trend }: { label: string, value: string, icon: React.ReactNode, trend: string }) {
  return (
    <div className="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm">
      <div className="flex justify-between items-start mb-2">
        <div className="p-2 bg-slate-50 rounded-lg">{icon}</div>
        <span className="text-[9px] font-bold text-emerald-600 bg-emerald-50 px-1.5 py-0.5 rounded uppercase tracking-tighter">{trend}</span>
      </div>
      <p className="text-[10px] font-bold text-slate-400 uppercase tracking-widest">{label}</p>
      <p className="text-xl font-black text-slate-900 tracking-tight mt-0.5">{value}</p>
    </div>
  );
}