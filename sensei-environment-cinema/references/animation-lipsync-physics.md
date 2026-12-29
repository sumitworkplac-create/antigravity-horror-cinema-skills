# Animation, Lip-Sync, Realistic Audio, Physics & 15–20 Min Render Pipeline

## 1. Realistic Human-Like Audio (Narrator + Character Voices)
- **Voice Separation:** Assign distinct voice profiles for:
  1. **The Narrator:** Deep, calm, slightly raspy, unhurried storytelling tone (slow pacing, dramatic pauses).
  2. **Each Human Character:** Distinct pitch, age, gender, and emotional delivery (fear, whisper, trembling breath, shouting).
  3. **The Ghost / Entity:** Layered whispered/echoed vocal processing (subtle reverse reverb, low-pass/band-pass layering).
- **Recommended TTS Engines:**
  - *Cloud/Studio Quality:* ElevenLabs API (Hindi/English/Multilingual v2).
  - *Local/Free Neural TTS:* Kokoro-TTS, Coqui XTTS-v2 (voice cloning), or `edge-tts` (`hi-IN-MadhurNeural`, `hi-IN-SwaraNeural`, `en-IN-PrabhatNeural`, `en-IN-NeerjaNeural`) with SSML pauses (`<break time="600ms"/>`) and pitch/rate control.
- **Audio Assembly:** Export per-line `.wav` files (48 kHz, 16-bit) named `dialogue/<scene>_<line>_<character>.wav` so both Lip-Sync and the Video Editor stay frame-accurate.

---

## 2. Automated Lip-Sync & Facial Animation in Blender
- **Tooling:**
  - **Rhubarb Lip Sync CLI:** https://github.com/danielswolf/rhubarb-lip-sync
  - **Blender Rhubarb Lipsync Add-on:** https://github.com/scaredyfish/blender-rhubarb-lipsync
- **Required Facial Shape Keys on Every Speaking Character:**
  - `Basis` (neutral), `viseme_A` (open/ah), `viseme_B` (closed M/B/P), `viseme_C` (E/I), `viseme_D` (wide O), `viseme_E` (rounded U/O), `viseme_F` (F/V teeth-lip), `viseme_G` (L/tongue), `viseme_H` (rest/slight open), plus `blink_L`, `blink_R`, `fear_brow`, `scream_jaw`.
- **Workflow:**
  1. Run `rhubarb -f json dialogue/<line>.wav -o dialogue/<line>.json`.
  2. Map Rhubarb cues (`A`–`H`, `X`) to Blender Shape Key keyframes at 24 fps with smooth interpolation.
  3. Layer automatic eye blinks every 3–5 seconds and subtle head/neck micro-motion.

---

## 3. Physics & Zero Ground-Clipping (No Sinking Into Floor!)
- **Reference:**
  - Stop foot sliding & ground sinking in Blender: https://blender.stackexchange.com/questions/328285/keep-foots-on-the-ground
  - Floor Constraint & Surface Snapping: https://www.youtube.com/shorts/xihLZBRCH5o
- **Mandatory Rules:**
  1. **IK Foot Rigging:** Use IK targets for both feet (`foot_IK.L`, `foot_IK.R`). During walk/run contact frames, lock the planted foot's world Z to the floor height (`0.0` or raycast hit Z).
  2. **Floor Constraint:** Add a **Limit Location** / **Floor** constraint on `foot_IK.L`, `foot_IK.R`, and `root` bone targeting the Floor/Terrain mesh (`Offset = sole_thickness`, `Use Rotation` if sloped).
  3. **Cloth & Hair Physics:** Set Floor & Character Body as **Collision** objects (`Thickness Outer: 0.01–0.02 m`). For Rigid Body props, set `Scene > Rigid Body World > Steps Per Second = 120` and `Solver Iterations = 20` so props never fall through floors.
  4. **Automated Verification:** Run `scripts/ground_check.py` before Gate 2 and Gate 3 approvals.

---

## 4. 15–20 Minute Episodic Rendering Pipeline (Blender + Unity Option)
- **Target Specs (Default 16:9):** Aspect ratio **`16:9` (`1920x1080` Full HD or `3840x2160` 4K UHD, pixel aspect `1:1`)**, 24 fps (`21,600 frames` = 15 min, `28,800 frames` = 20 min), `Filmic` or `AgX` color management with `Medium High Contrast`.
- **Chunked Rendering (Never render 25,000 frames in one blind run):**
  1. Split Part 1 into **12–18 Scene `.blend` shots** (each 45–90 seconds = 1,080–2,160 frames).
  2. Render each shot as **PNG image sequence** (`renders/ep01/shot_01/frame_####.png`) so a crash never loses progress.
  3. Stitch shots + mixed 48 kHz audio (Dialogue + Narration + Ambience + SFX + Score) using **FFmpeg**:
     ```bash
     ffmpeg -framerate 24 -i frame_%04d.png -i shot_audio.wav -c:v libx264 -pix_fmt yuv420p -crf 16 -c:a aac -b:a 320k shot_01.mp4
     ```
  4. Concatenate all shots into the final 15–20 min episode `.mp4`.
- **Unity HDRP/URP Option:** If rendering in Unity for real-time speed, export the 360° set + rigged characters as `.fbx` (1 unit = 1m, Y-up conversion checked, baked PBR textures, humanoid rig) and drive Timeline + Cinemachine + AudioSource tracks.
