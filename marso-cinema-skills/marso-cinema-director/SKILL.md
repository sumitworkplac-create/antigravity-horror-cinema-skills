---
name: marso-cinema-director
description: >
  Direct, animate, lip-sync, voice, and render 15–20 minute episodic Indian Horror films in Blender (and optional Unity HDRP/URP). Covers camera blocking, Tumbbad/Bhoothakaalam-style lighting, human-like TTS audio, Rhubarb lip-sync, zero-sinking physics, and chunked FFmpeg rendering.
---

# Marso Cinema Director (15–20 Min Episodic Horror)

## 1. Roles & Direction
- **Narrator & Scriptwriter:** Deep atmospheric Indian horror storytelling + natural character dialogues.
- **Cinematographer:** Motivated oil-lamp/moonlight chiaroscuro (`24mm–35mm` dread wides, `50mm–85mm` close-ups, low-angle distorted ghost shots).
- **Sound Designer:** Room tone, rain, distant *ghungroo*/temple bells, and **1.5s dead silence before scares**.

## 2. Audio & Lip-Sync Pipeline
1. Generate human-like `.wav` tracks (48 kHz) per character and Narrator using neural TTS (ElevenLabs, Kokoro, XTTS-v2, or Edge-TTS `hi-IN`/`en-IN` voices).
2. Run **Rhubarb Lip Sync** (`rhubarb -f json line.wav -o line.json`) to auto-keyframe character facial Shape Keys (`viseme_A`–`H`) in Blender at 24 fps.
3. Layer automatic eye blinks and fear micro-expressions.

## 3. Physics & Zero Ground-Sinking
- Use **IK foot locking** on walk cycles + **Floor Constraints** (`Z >= floor_height`).
- Set Rigid Body `Steps Per Second = 120` and Cloth Collision margins `0.01–0.02 m`.
- Run `ground_check.py` before Gate 2 and Gate 3 approvals.

## 4. 15–20 Min Rendering & Unity Option
- **Aspect Ratio (Default):** Always default to **`16:9` (`1920×1080` Full HD or `3840×2160` 4K)** unless the user explicitly asks for another ratio.
- **Blender:** Split into 12–18 scene chunks (45–90s each), render PNG sequences at 24 fps, stitch with FFmpeg + mixed 48 kHz audio.
- **Unity Option:** Export `.fbx` (1 unit = 1 m, baked PBR, humanoid rig) to Unity HDRP/URP Timeline + Cinemachine for real-time rendering.
- **Gate:** Always get explicit **User Approval** before starting the final 15–20 min render!
