export class SonicBolide {
    private ctx: AudioContext | null = null;
    private oscillator: OscillatorNode | null = null;
    private gainNode: GainNode | null = null;

    init() {
        this.ctx = new (window.AudioContext || (window as any).webkitAudioContext)();
        this.oscillator = this.ctx.createOscillator();
        this.gainNode = this.ctx.createGain();

        this.oscillator.type = 'sine';
        this.oscillator.connect(this.gainNode);
        this.gainNode.connect(this.ctx.destination);

        this.gainNode.gain.value = 0;
        this.oscillator.start();
    }

    playMagnitude(magnitude: number, velocity: number) {
        if (!this.ctx || !this.oscillator || !this.gainNode) return;

        // Convert magnitude to volume (lower magnitude = brighter = louder)
        // Magnitude scale: -5 is very bright, 5 is dim.
        const volume = Math.max(0, Math.min(1, (5 - magnitude) / 10));

        // Map velocity to frequency (higher velocity = higher pitch)
        // 11km/s to 72km/s mapped to 200Hz to 800Hz
        const freq = 200 + ((velocity - 11) / (72 - 11)) * 600;

        const now = this.ctx.currentTime;
        this.gainNode.gain.setTargetAtTime(volume * 0.5, now, 0.05);
        this.oscillator.frequency.setTargetAtTime(freq, now, 0.05);
    }

    stop() {
        if (this.gainNode && this.ctx) {
            this.gainNode.gain.setTargetAtTime(0, this.ctx.currentTime, 0.1);
        }
    }
}
