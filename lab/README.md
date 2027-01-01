# Diamond Lab | Experiment 001

26 blind audition candidates drawn from three CC0 acoustic sample packs: Frankensnare, Acoustic Snares and Gogodze Seventies. Audizer rendered these recordings from Karoryfer Samples and Versilian Studios sources. See the original license and readme files in licenses/ and the ID-to-source mapping in manifest.json. These are selected medium hits, sometimes different treatments of the same underlying drum, not 26 wholly distinct drums. Sidesticks, brushes and obvious rimshots were excluded to focus on the primary snare. Sources are already stereo mixed and may contain processing; our audition processing adds only a constant gain. No commercial song recordings or synthesized drums.

Preparation: 48 kHz stereo, matched first 200 ms RMS after a 3%-of-peak onset at -22 dBFS, peak headroom >=2 dB; 24-bit FLAC audition copies. Full decay retained. RMS matching is approximate perceptual matching, not a claim of identical perceived loudness. Original archives unchanged and available at the documented source links. Source ZIP and sample SHA-256 hashes are in manifest.json.

Open index.html with audio/ present, served via a static HTTP host. Tap play, then No/Almost/Yes. Votes advance to the next unvoted candidate; Previous permits changes. Votes on this device persist in localStorage where available. Results can be copied to chat or saved as JSON. The page does not upload votes. Source identities are kept out of the main interface but discoverable in the manifest.

Tests: all 26 FLAC files successfully decoded with FFmpeg, all hashes match and all peaks <= -2 dBFS. Node mock DOM/audio validates gated voting, advancement, completion, persistence, change vote, copy, export and reset. Real Chromium launch unavailable in the local environment, so actual browser/iPhone playback and layout still need confirmation. No sample chosen or sound approved.

Next: user auditions round 001, returns verdicts, and shortlisted hits are examined at other velocities and with actual grooves. Final Diamond Drums remains one kit with one snare.
