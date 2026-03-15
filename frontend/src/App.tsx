import React, { useState, useEffect } from 'react';
import { Canvas } from '@react-three/fiber';
import { OrbitControls, Stars, PerspectiveCamera } from '@react-three/drei';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Search, Info, Layers, Play, Settings, Share2, Radio, Zap } from 'lucide-react';

// Mock components for now
const Earth = () => (
    <mesh>
        <sphereGeometry args={[5, 64, 64]} />
        <meshStandardMaterial color="#1a1a2e" wireframe />
    </mesh>
);

const Trajectory = ({ points }: { points: any[] }) => (
    <line>
        <lineBasicMaterial color="#ff007f" linewidth={2} />
        {/* Implementation of ray drawing */}
    </line>
);

export default function App() {
    const [activeTab, setActiveTab] = useState('explore');
    const [selectedEvent, setSelectedEvent] = useState(null);

    return (
        <div className="flex h-screen w-screen overflow-hidden bg-black text-lavender font-sans">
            {/* Sidebar */}
            <nav className="w-16 flex flex-col items-center py-8 border-r border-white/10 glass-panel z-50">
                <div className="mb-12 text-rose-accent animate-pulse">
                    <Radio size={32} />
                </div>
                <div className="space-y-8 flex-1">
                    <NavItem icon={<Search size={24} />} active={activeTab === 'explore'} onClick={() => setActiveTab('explore')} />
                    <NavItem icon={<Layers size={24} />} active={activeTab === 'reconstruct'} onClick={() => setActiveTab('reconstruct')} />
                    <NavItem icon={<Zap size={24} />} active={activeTab === 'compare'} onClick={() => setActiveTab('compare')} />
                </div>
                <NavItem icon={<Settings size={24} />} />
            </nav>

            {/* Main Content */}
            <main className="flex-1 relative flex flex-col">
                {/* 3D Global View */}
                <div className="absolute inset-0 z-0">
                    <Canvas>
                        <PerspectiveCamera makeDefault position={[10, 10, 10]} />
                        <OrbitControls enablePan={true} />
                        <ambientLight intensity={0.5} />
                        <pointLight position={[10, 10, 10]} />
                        <Stars radius={100} depth={50} count={5000} factor={4} saturation={0} fade speed={1} />
                        <Earth />
                        <gridHelper args={[20, 20, '#333', '#111']} rotation={[Math.PI / 2, 0, 0]} />
                    </Canvas>
                </div>

                {/* Overlay Headers */}
                <header className="relative z-10 p-6 flex justify-between items-start pointer-events-none">
                    <div>
                        <h1 className="text-3xl font-bold tracking-tighter text-glow">ASTRATHON <span className="text-white/30">v1.0</span></h1>
                        <p className="text-white/50 text-sm mt-1">Multi-Station Meteor Trajectory RECON</p>
                    </div>
                    <div className="pointer-events-auto flex gap-4">
                        <button className="glass-panel px-4 py-2 flex items-center gap-2 hover:bg-white/5 transition-colors">
                            <Share2 size={16} /> Export Data
                        </button>
                        <button className="btn-primary flex items-center gap-2">
                            <Play size={16} /> Run Pipeline
                        </button>
                    </div>
                </header>

                {/* Dashboard Panels */}
                <div className="relative z-10 mt-auto p-6 grid grid-cols-12 gap-6 items-end pointer-events-none">
                    {/* Event Catalogue / List */}
                    <div className="col-span-3 glass-panel p-4 h-96 overflow-y-auto pointer-events-auto">
                        <h3 className="text-sm font-semibold mb-4 flex items-center gap-2">
                            <Radio size={14} className="text-rose-accent" /> LIVE EVENT STREAM
                        </h3>
                        {[1, 2, 3, 4, 5].map((i) => (
                            <div key={i} className="mb-2 p-3 rounded-lg border border-white/5 hover:border-rose-accent/50 cursor-pointer transition-all bg-black/40">
                                <div className="flex justify-between text-xs text-white/50 mb-1">
                                    <span>2026-03-14 19:30:11</span>
                                    <span className="text-green-500 font-mono">GMN</span>
                                </div>
                                <div className="text-sm font-bold">EVENT_SIGMA_{i}822</div>
                                <div className="mt-2 flex gap-2">
                                    <span className="text-[10px] px-1.5 py-0.5 rounded bg-white/10 uppercase">Hrvatska</span>
                                    <span className="text-[10px] px-1.5 py-0.5 rounded bg-rose-accent/20 text-rose-accent uppercase">3 Stations</span>
                                </div>
                            </div>
                        ))}
                    </div>

                    {/* Velocity Profile */}
                    <div className="col-span-6 glass-panel p-4 h-64 pointer-events-auto">
                        <h3 className="text-xs font-semibold mb-2 uppercase tracking-widest text-white/30">Velocity Profile (km/s vs sec)</h3>
                        <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={mockChartData}>
                                <CartesianGrid strokeDasharray="3 3" stroke="#222" />
                                <XAxis dataKey="time" stroke="#555" fontSize={10} />
                                <YAxis stroke="#555" fontSize={10} />
                                <Tooltip contentStyle={{ backgroundColor: '#000', border: '1px solid #444' }} />
                                <Line type="monotone" dataKey="v" stroke="#ff007f" strokeWidth={2} dot={false} />
                            </LineChart>
                        </ResponsiveContainer>
                    </div>

                    {/* Metrics Card */}
                    <div className="col-span-3 glass-panel p-6 h-64 flex flex-col justify-between pointer-events-auto">
                        <div>
                            <div className="text-white/30 text-[10px] uppercase font-bold mb-1">Radiant J2000</div>
                            <div className="text-2xl font-mono text-glow">RA 281.2° | DEC +12.4°</div>
                        </div>
                        <div className="mt-4 grid grid-cols-2 gap-4">
                            <div>
                                <div className="text-white/30 text-[10px] uppercase">Entry Velocity</div>
                                <div className="text-lg font-mono">24.12 <span className="text-xs">km/s</span></div>
                            </div>
                            <div>
                                <div className="text-white/30 text-[10px] uppercase">Est. Mass</div>
                                <div className="text-lg font-mono">1.24 <span className="text-xs">kg</span></div>
                            </div>
                        </div>
                        <div className="mt-4 pt-4 border-t border-white/10">
                            <div className="flex justify-between items-center text-xs">
                                <span className="text-white/50">Convergence Angle Q</span>
                                <span className="text-rose-accent font-bold">4.2°</span>
                            </div>
                        </div>
                    </div>
                </div>
            </main>
        </div>
    );
}

function NavItem({ icon, active = false, onClick }: any) {
    return (
        <button
            onClick={onClick}
            className={`p-3 rounded-xl transition-all ${active ? 'bg-rose-accent text-white shadow-[0_0_15px_rgba(255,0,127,0.5)]' : 'text-white/40 hover:text-white hover:bg-white/5'}`}
        >
            {icon}
        </button>
    );
}

const mockChartData = [
    { time: 0, v: 24.1 },
    { time: 0.1, v: 24.05 },
    { time: 0.2, v: 23.98 },
    { time: 0.3, v: 23.8 },
    { time: 0.4, v: 23.5 },
    { time: 0.5, v: 22.9 },
    { time: 0.6, v: 21.8 },
];
