/** MU Online Classic Audio Manager (BGM + SFX) */

export class AudioManager {
    constructor() {
        this.muted = false;
        this.bgm = new Audio('assets/audio/bgm_lorencia.mp3');
        this.bgm.loop = true;
        this.bgm.volume = 0.28;
        this.started = false;
        this.sfxUrls = {
            jewel: 'assets/audio/sfx_jewel.wav',
            levelup: 'assets/audio/sfx_levelup.wav',
            swing: 'assets/audio/sfx_swing.wav',
            potion: 'assets/audio/sfx_potion.wav',
            zen: 'assets/audio/sfx_zen.wav',
            click: 'assets/audio/sfx_click.wav',
        };
    }

    startBgm() {
        if (this.started || this.muted) return;
        this.started = true;
        this.bgm.play().catch(() => {
            this.started = false;
        });
    }

    toggleMute() {
        this.muted = !this.muted;
        if (this.muted) {
            this.bgm.pause();
        } else {
            this.bgm.play().catch(() => {});
        }
        return this.muted;
    }

    play(name, volume = 0.45) {
        if (this.muted) return;
        const url = this.sfxUrls[name];
        if (!url) return;
        try {
            const a = new Audio(url);
            a.volume = volume;
            a.play().catch(() => {});
        } catch {}
    }
}
