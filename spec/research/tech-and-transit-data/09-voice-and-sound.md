> Research › [UFRJway — Technical research for the product spec](../tech-and-transit-data.md) › §9. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: [sources.md](sources.md), group "Voice and sound for the promo video (§9, 2026-11-14)".

## 9. Voice and sound for the promo video (researched 2026-11-14)

Context: `apps/video` (Remotion) was silent; spec/10 §8 now bakes a pt-BR narrator and sound effects into the full renders.

### 9.1 Composition
- Remotion 4 mixes any number of `<Audio>` layers from `@remotion/media` (start frame, trim, per-frame volume curves) and encodes AAC with H.264; the vendored skills cover it (`.claude/skills/remotion-markup/audio.md`, `voiceover.md`, `sfx.md`). No framework change needed. HeyGen's HyperFrames (Apache-2.0, HTML-based, built for agents) is the main alternative; it brings nothing for audio.

### 9.2 Text-to-speech quality in Brazilian Portuguese
- Voice Arena's pt-BR human-preference leaderboard (Elo, read 2026-11-14): Gemini 3.8 Flash-Lite TTS 1127, Gemini 3.8 Flash TTS 1097, Gemini 3.1 Flash TTS 1089, Cartesia Sonic-3.6 1078, ElevenLabs Eleven v4 1070 (2nd–5th statistically tied), Eleven v3 1034, OpenAI gpt-4o-mini-tts 940, Azure Dragon HD Omni 885. No open-weight model is on the board, so Kokoro, OmniVoice, Qwen3-TTS etc. have no pt-BR rating.
- ElevenLabs: `/v1/text-to-speech/{voice}/with-timestamps` returns per-character timings; `previous_text`/`next_text` keep intonation across per-line clips; `/v1/sound-generation` makes 0.5–30 s effects. Free plan: no commercial use, attribution required; Starter (about US$5–6/month, sources disagree) adds a commercial licence that covers content generated while subscribed, indefinitely (help-centre text).
- Gemini TTS (`gemini-3.8-flash-tts`, `-flash-lite-tts`): style set in natural language plus inline tags (`<short pause>`); 24 kHz mono WAV; no word timestamps (a Whisper pass would be needed). GA status and pricing not confirmed on Google's pages (**unverified**).

### 9.3 VoiceStudio (debpalash/VoiceStudio)
- AGPL-3.0 Electron app with a local backend (`http://localhost:3900`, OpenAPI at `/openapi.json`, OpenAI-compatible `/v1/audio/speech`, native `POST /generate` with `language`, `instruct`, `seed`, `speed`, `effect_preset`), an MCP endpoint, Apple Silicon (MPS) support. ~110k GitHub stars, created 2026-04, daily pre-releases (v0.5.8 stable on 2026-11-12). Installed here from the official Homebrew tap (`debpalash/tap/voicestudio`).
- Default engine k2-fsa/OmniVoice (600+ languages, 24 kHz mono): code Apache-2.0, **weights CC-BY-NC**, audio tokenizer under Boson/Higgs Audio terms. VoiceStudio's own model inventory clears no model for commercial use yet. Apache-2.0 engines it can install: Kokoro-82M (its Portuguese voices are Brazilian), Qwen3-TTS VoiceDesign, VoxCPM2, CosyVoice3.
- OmniVoice voice design takes only a fixed attribute set (gender, age, pitch, whisper, English accents, Chinese dialects) and is trained on English and Chinese; without a reference clip the Portuguese accent is whatever the model produces. "Portuguese accent" in that vocabulary means English spoken with a Portuguese accent, not Portuguese.
- No sound effects or music in VoiceStudio.

### 9.4 Sound effects
- Kenney Interface Sounds (1.0, 2020): CC0, credit optional (pack `License.txt`). Mirrored as `.ogg` in kapishdima/soundcn (`assets/kenney_interface-sounds/`); soundcn's World of Warcraft folder is Blizzard's, not CC0.
- Remotion's hosted set (`https://remotion.media/*.wav`): contributor rules require CC0; `whoosh.wav` (1bob, Freesound 831936) and `whip.wav` (JW_Audio, Freesound 838766) are CC0 per their pages. Meme sounds in that list (bruh, vine-boom…) are not free and are off-brand.

### 9.5 Music
- FreePD (public-domain music, 2008–2025) is closed, checked 2026-11-14. Kevin MacLeod's incompetech is CC-BY 4.0 (attribution in every post); Pixabay's licence allows commercial use but some tracks are registered in Content ID. Chosen instead: a bed synthesised in code (`apps/video/scripts/compose-sound.mjs`), original to the project.

### 9.6 Posting rules
- Instagram: business accounts are reportedly limited to Meta's Sound Collection (royalty-free, commercial use allowed), and its licence reportedly does not travel to other platforms (vendor blogs, **unverified** against Meta's terms).
- TikTok: AI-generated content that looks or sounds real must be labelled; sources conflict on whether a generic (non-cloned) TTS narrator needs it, and ads are stricter (**unverified** against the policy text).

---
