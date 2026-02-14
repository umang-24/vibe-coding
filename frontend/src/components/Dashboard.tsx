"use client";

import React, { useState } from 'react';
import { AgentStatus } from './AgentStatus';
import { createAgent } from '@/lib/api';

export function Dashboard() {
    const [input, setInput] = useState('');
    const [isProcessing, setIsProcessing] = useState(false);
    const [logs, setLogs] = useState<string[]>([]);
    const [currentStep, setCurrentStep] = useState<any>('start');

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        if (!input.trim()) return;

        setIsProcessing(true);
        setLogs(prev => [...prev, `Starting workflow for: "${input}"`]);
        setCurrentStep('refinement');

        try {
            // In a real app with WebSockets, we'd get real-time updates.
            // For PoC, we'll simulate the steps locally for visual effect mostly, 
            // but fetch the final result.

            // Simulate steps for demo purposes (since backend implementation is synchronous/fast in PoC)
            setTimeout(() => { setCurrentStep('analysis'); setLogs(p => [...p, "Refining prompt..."]); }, 1500);
            setTimeout(() => { setCurrentStep('generation'); setLogs(p => [...p, "Analyzing requirements..."]); }, 3000);
            setTimeout(() => { setCurrentStep('validation'); setLogs(p => [...p, "Generating agent code..."]); }, 4500);
            setTimeout(() => { setCurrentStep('testing'); setLogs(p => [...p, "Validating safety constraints..."]); }, 6000);
            setTimeout(() => { setCurrentStep('deployment'); setLogs(p => [...p, "Running test suite..."]); }, 7500);

            const result = await createAgent(input);

            setTimeout(() => {
                setCurrentStep('completed');
                setLogs(p => [...p, "Agent deployed successfully!", `ID: ${result.final_state.deployment_status}`]);
                setIsProcessing(false);
            }, 9000);

        } catch (error) {
            console.error(error);
            setLogs(p => [...p, "Error: Failed to create agent."]);
            setIsProcessing(false);
        }
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-gray-900 via-black to-gray-900 text-white p-8">
            <header className="mb-12 flex justify-between items-center">
                <div>
                    <h1 className="text-4xl font-extrabold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-600">
                        AIDLC System
                    </h1>
                    <p className="text-gray-400 mt-2">AI Development Lifecycle Orchestrator</p>
                </div>
                <div className="flex space-x-4">
                    <div className="bg-green-500/10 text-green-400 px-4 py-2 rounded-full border border-green-500/20">
                        System Online
                    </div>
                </div>
            </header>

            <main className="grid grid-cols-1 lg:grid-cols-2 gap-12">
                <section className="space-y-8">
                    <div className="bg-white/5 backdrop-blur-md border border-white/10 rounded-xl p-8 shadow-xl">
                        <h2 className="text-2xl font-bold mb-4">Create New Agent</h2>
                        <form onSubmit={handleSubmit}>
                            <div className="mb-6">
                                <label className="block text-gray-300 mb-2 font-medium">Agent Description</label>
                                <textarea
                                    className="w-full bg-black/50 border border-gray-700 rounded-lg p-4 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all h-32"
                                    placeholder="Describe the agent you want to build (e.g., 'A research assistant that scrapes news about AI and summarizes it')..."
                                    value={input}
                                    onChange={(e) => setInput(e.target.value)}
                                    disabled={isProcessing}
                                />
                            </div>
                            <button
                                type="submit"
                                disabled={isProcessing}
                                className={`w-full py-4 rounded-lg font-bold text-lg transition-all transform hover:scale-[1.02] 
                  ${isProcessing
                                        ? 'bg-gray-600 cursor-not-allowed'
                                        : 'bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 shadow-lg shadow-blue-500/20'}`}
                            >
                                {isProcessing ? 'Orchestrating...' : 'Initialize Agent Creation'}
                            </button>
                        </form>
                    </div>

                    <div className="grid grid-cols-2 gap-6">
                        <div className="bg-white/5 p-6 rounded-xl border border-white/10">
                            <div className="text-3xl font-bold text-blue-400 mb-1">12</div>
                            <div className="text-gray-400 text-sm">Active Agents</div>
                        </div>
                        <div className="bg-white/5 p-6 rounded-xl border border-white/10">
                            <div className="text-3xl font-bold text-purple-400 mb-1">98.5%</div>
                            <div className="text-gray-400 text-sm">Success Rate</div>
                        </div>
                    </div>
                </section>

                <section>
                    <AgentStatus currentStep={currentStep} logs={logs} />
                </section>
            </main>
        </div>
    );
}
