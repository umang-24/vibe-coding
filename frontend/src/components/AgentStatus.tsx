import React from 'react';

type Step = 'refinement' | 'analysis' | 'generation' | 'validation' | 'testing' | 'deployment';

interface AgentStatusProps {
    currentStep: Step | 'start' | 'completed';
    logs: string[];
}

const steps: { key: Step; label: string }[] = [
    { key: 'refinement', label: 'Prompt Refinement' },
    { key: 'analysis', label: 'Q&A Analysis' },
    { key: 'generation', label: 'Agent Generation' },
    { key: 'validation', label: 'Governance Check' },
    { key: 'testing', label: 'Automated Testing' },
    { key: 'deployment', label: 'Deployment' },
];

export function AgentStatus({ currentStep, logs }: AgentStatusProps) {
    const getStepStatus = (stepKey: Step) => {
        if (currentStep === 'completed') return 'completed';
        if (currentStep === 'start') return 'pending';

        const currentIndex = steps.findIndex(s => s.key === currentStep);
        const stepIndex = steps.findIndex(s => s.key === stepKey);

        if (stepIndex < currentIndex) return 'completed';
        if (stepIndex === currentIndex) return 'active';
        return 'pending';
    };

    return (
        <div className="bg-white/5 backdrop-blur-lg border border-white/10 rounded-xl p-6 shadow-2xl">
            <h3 className="text-xl font-semibold text-white mb-6">Agent Creation Lifecycle</h3>
            <div className="space-y-4">
                {steps.map((step) => {
                    const status = getStepStatus(step.key);
                    return (
                        <div key={step.key} className="flex items-center space-x-4">
                            <div
                                className={`w-8 h-8 rounded-full flex items-center justify-center border-2 transition-all duration-500
                  ${status === 'completed' ? 'bg-green-500 border-green-500 text-black' :
                                        status === 'active' ? 'bg-blue-500 border-blue-500 animate-pulse text-white' :
                                            'bg-transparent border-gray-600 text-gray-400'}`}
                            >
                                {status === 'completed' ? '✓' : ''}
                            </div>
                            <span className={`text-lg ${status === 'active' ? 'text-blue-400 font-bold' : 'text-gray-300'}`}>
                                {step.label}
                            </span>
                        </div>
                    );
                })}
            </div>

            <div className="mt-8 bg-black/40 rounded-lg p-4 h-48 overflow-y-auto font-mono text-sm border border-white/5">
                <h4 className="text-gray-400 mb-2 sticky top-0 bg-black/40">System Logs</h4>
                {logs.length === 0 ? (
                    <span className="text-gray-600 italic">Waiting for input...</span>
                ) : (
                    logs.map((log, i) => (
                        <div key={i} className="text-gray-300 mb-1">
                            <span className="text-blue-500 mr-2">[{new Date().toLocaleTimeString()}]</span>
                            {log}
                        </div>
                    ))
                )}
            </div>
        </div>
    );
}
