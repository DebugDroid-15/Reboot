export type DemoPhase = 
    | 'IDLE'
    | 'SCANNING' // 0-15s
    | 'INTELLIGENCE' // 15-30s
    | 'DIGITAL_TWIN' // 30-45s
    | 'VITALS' // 45-60s
    | 'DIAGNOSIS' // 60-75s
    | 'SURGERY' // 75-90s
    | 'SECOND_LIFE'; // 90s+

type PhaseConfig = { phase: DemoPhase; startTime: number };

const TIMELINE: PhaseConfig[] = [
    { phase: 'SCANNING', startTime: 0 },
    { phase: 'INTELLIGENCE', startTime: 15000 },
    { phase: 'DIGITAL_TWIN', startTime: 30000 },
    { phase: 'VITALS', startTime: 45000 },
    { phase: 'DIAGNOSIS', startTime: 60000 },
    { phase: 'SURGERY', startTime: 75000 },
    { phase: 'SECOND_LIFE', startTime: 90000 },
];

export class DemoEngine {
    private isRunning: boolean = false;
    private startTime: number = 0;
    private animationFrameId: number | null = null;
    private onPhaseChange: (phase: DemoPhase) => void;
    private currentPhase: DemoPhase = 'IDLE';
    private speed: number = 1;

    constructor(onPhaseChange: (phase: DemoPhase) => void, speed: number = 1) {
        this.onPhaseChange = onPhaseChange;
        this.speed = speed;
    }

    start() {
        if (this.isRunning) return;
        this.isRunning = true;
        this.startTime = Date.now();
        this.tick();
    }

    stop() {
        this.isRunning = false;
        if (this.animationFrameId) {
            cancelAnimationFrame(this.animationFrameId);
            this.animationFrameId = null;
        }
        this.currentPhase = 'IDLE';
        this.onPhaseChange('IDLE');
    }

    jumpTo(phase: DemoPhase) {
        this.isRunning = false;
        if (this.animationFrameId) {
            cancelAnimationFrame(this.animationFrameId);
            this.animationFrameId = null;
        }
        this.currentPhase = phase;
        this.onPhaseChange(phase);
    }

    private tick = () => {
        if (!this.isRunning) return;

        const elapsed = (Date.now() - this.startTime) * this.speed;
        
        let newPhase: DemoPhase = 'SCANNING';
        for (let i = TIMELINE.length - 1; i >= 0; i--) {
            if (elapsed >= TIMELINE[i].startTime) {
                newPhase = TIMELINE[i].phase;
                break;
            }
        }

        if (newPhase !== this.currentPhase) {
            this.currentPhase = newPhase;
            this.onPhaseChange(newPhase);
        }

        if (this.currentPhase !== 'SECOND_LIFE') {
            this.animationFrameId = requestAnimationFrame(this.tick);
        }
    }
}
