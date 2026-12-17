/** MU Online Classic Audio Manager (Login BGM + Lorencia BGM + SFX) */

export class AudioManager {
    constructor() {
        this.muted = false;
        this.currentTrack = null;
        this.trackUrls = {
            login: 'assets/audio/bgm_login.mp3',
            lorencia: 'assets/audio/bgm_lorencia.mp3',
        };
        this.tracks = { login: new Audio(), lorencia: new Audio() };
        for (const a of Object.values(this.tracks)) {
            a.preload = 'none';
            a.loop = true;
            a.volume = 0.28;
        }
        this.sfxUrls = {
            jewel: 'assets/audio/sfx_jewel.wav',
            levelup: 'assets/audio/sfx_levelup.wav',
            swing: 'assets/audio/sfx_swing.wav',
            potion: 'assets/audio/sfx_potion.wav',
            zen: 'assets/audio/sfx_zen.wav',
            click: 'assets/audio/sfx_click.wav',
        };
        // Silence everything when the tab is closing/hidden so the host browser
        // doesn't see a still-"audible" tab while it is being destroyed.
        const stopAll = () => this.stopAll();
        window.addEventListener('pagehide', stopAll);
        window.addEventListener('beforeunload', stopAll);
    }

    stopAll() {
        for (const a of Object.values(this.tracks)) {
            try { a.pause(); a.removeAttribute('src'); a.load(); } catch {}
        }
    }

    playBgm(trackName = 'lorencia') {
        if (this.currentTrack === trackName && !this.tracks[trackName]?.paused) return;
        for (const [k, a] of Object.entries(this.tracks)) {
            if (k !== trackName) {
                a.pause();
                a.currentTime = 0;
            }
        }
        this.currentTrack = trackName;
        const track = this.tracks[trackName];
        if (!this.muted && track) {
            if (!track.hasAttribute('src')) track.src = this.trackUrls[trackName];
            track.play().catch(() => {});
        }
    }

    startBgm() {
        this.playBgm(this.currentTrack || 'lorencia');
    }

    toggleMute() {
        this.muted = !this.muted;
        for (const a of Object.values(this.tracks)) {
            if (this.muted) a.pause();
        }
        if (!this.muted && this.currentTrack) this.playBgm(this.currentTrack);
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
