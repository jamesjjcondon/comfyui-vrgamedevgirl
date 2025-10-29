# 🎮 VRGameDevGirl’s Video / Image & HUMO Workflow Nodes for ComfyUI

Custom ComfyUI nodes for **music video workflows** and **high-quality video/image enhancement**.  
Includes HUMO-based multi-scene workflows, audio splitting, video combining, and realtime-ready enhancement tools.

---

# 🎬 AI Music Video Workflow (ComfyUI)

Turn a **reference image** and an **audio track** into a fully **AI-generated music video**.  
The workflow automatically splits lyrics, generates scene prompts, and syncs everything into a cinematic final video.  

## 🚀 How it Works
1. Upload a **reference image** (your main character).  
2. Import your **audio file** (with lyric syncing).  
3. Set a **folder name** for outputs.  
4. Customize the **Prompt Creator** to define style, mood, and scenes.  

✨ Everything else — transcription, scene building, video chunks, and final rendering — runs automatically.  
The result: a stylized, synced **AI-driven music video**.

---

## 🌟 Features

- 🎞️ **Fast Film Grain** (`FastFilmGrain`)  
  Add controllable, grayscale or color grain for cinematic texture.  
  ➕ *Now includes a `batch_size` setting to reduce out-of-memory (OOM) issues on long or high-res videos. If you have a strong GPU, try `batch_size = 8`. If you hit OOM, lower the value (e.g., to 4 or 2).*

- 🎨 **Color Match to Reference** (`ColorMatchToReference`)  
  Align image tones to a reference image using LAB color matching.  
  ➕ *Also includes a `batch_size` setting to help manage VRAM usage. Start at 8 if your GPU allows — lower it if you get OOM errors.*

- 🎯 **Fast Unsharp Sharpen** (`FastUnsharpSharpen`)  
  Simple and efficient sharpening using unsharp masking.

- 🌀 **Fast Laplacian Sharpen** (`FastLaplacianSharpen`)  
  Edge-based sharpening via Laplacian kernel for crisp detail.

- 📏 **Fast Sobel Sharpen** (`FastSobelSharpen`)  
  Gradient-based edge enhancement using Sobel filters.

- ⚡ Optimized for **image or video workflows** and **per-frame processing** in ComfyUI.

- 💻 Designed to be efficient on modern GPUs.

---

## 📦 Installation

### 🧰 Using ComfyUI Manager (recommended)
1. Open ComfyUI.
2. Go to the **Manager** tab → **Install Custom Nodes**.
3. Search: `vrgamedev` or use this Git URL:  
   ```
   https://github.com/vrgamegirl19/comfyui-vrgamedevgirl
   ```

### 🖐️ Manual Install
1. Clone or download this repo to your `ComfyUI/custom_nodes` directory.
2. Restart ComfyUI.

---

## ✨ Requirements

A `requirements.txt` file is now needed.

To install the required packages, run this from inside the `python_embeded` folder:

```
python.exe -m pip install -r ..\custom_nodes\comfyui-vrgamedevgirl\requirements.txt

```

`requirements.txt` (in the repo) includes:

```

kornia

librosa

imageio

```

## 🧠 Node Details

### ✅ Fast Film Grain (`FastFilmGrain`)
Adds customizable film grain to each frame.  
Grain can be grayscale or saturated RGB, and sized to match your output resolution.

**Inputs:**
- `images`: Frame tensor input.
- `grain_intensity`: Blend amount (0 to 1).
- `saturation_mix`: 0 = grayscale grain, 1 = full RGB noise.

🟢 *Video-safe and very fast.*

---

### 🎨 Color Match to Reference (`ColorMatchToReference`)
Matches image color distribution to a reference image using LAB space normalization.

**Inputs:**
- `images`: Your video frames.
- `reference_image`: A single image to match tone and color against.
- `match_strength`: Blend between original and matched (0.0–1.0).

---

### 🎯 Fast Unsharp Sharpen (`FastUnsharpSharpen`)
Applies unsharp masking to enhance edges with a fast, low-cost blur pass.

**Inputs:**
- `images`: Input image tensor.
- `strength`: Sharpening amount (0.0 to 2.0)

🚀 Lightweight and ideal for subtle sharpening.

---

### 🌀 Fast Laplacian Sharpen (`FastLaplacianSharpen`)
Enhances edges by applying a Laplacian kernel to bring out high-frequency detail.

**Inputs:**
- `images`: Input image tensor.
- `strength`: Sharpening amount (0.0 to 2.0)

🧪 Gives a more "punchy" sharpen effect great for detail recovery.

---

### 📏 Fast Sobel Sharpen (`FastSobelSharpen`)
Uses Sobel filters to detect image gradients and amplify edge contrast.

**Inputs:**
- `images`: Input image tensor.
- `strength`: Sharpening amount (0.0 to 2.0)

🧠 Sharpens by boosting directional edge response — great for outlines and detail clarity.

---

## 🛠️ Roadmap

- [x] 🎞️ Fast Film Grain (`FastFilmGrain`)
- [x] 🎨 Color Match To Reference (`ColorMatchToReference`)
- [x] 📏 Fast Sobel Sharpen (`FastSobelSharpen`)
- [x] 🌀 Fast Laplacian Sharpen (`FastLaplacianSharpen`)
- [x] 🎯 Fast Unsharp Sharpen (`FastUnsharpSharpen`)
- [ ] 🌫️ Local Contrast / Dehaze
- [ ] 🎛️ LUT Loader or Approximate Match

---

## 📁 Folder Structure

```
comfyui-vrgamedevgirl/
│
├── init.py
├── nodes.py
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

---

## 🧑‍💻 Author

**VRGameDevGirl**  
✨ Custom tools for cinematic AI workflows  
💌 Questions or collabs? Reach out via GitHub

---

## 📜 License

This project is licensed under the MIT License.

---

## 🩺 Men’s Health: Transcript → Video (New)

End-to-end plan to turn a 30–60s scientific transcript into a short educational video about men’s health, built to run inside ComfyUI with your RTX 3080.

### What’s included here
- New utility nodes:
  - `VRGDG_ParseASSBeats`: load a `.ass` file and output beats JSON.
  - `VRGDG_BuildStoryboard`: convert transcript/beats to a storyboard with per-shot prompts and strategies.
  - `VRGDG_StoryboardToPromptList`: extract per-shot prompts from the storyboard for batch generation.
- A simple SDXL stills workflow you can load in ComfyUI: `Workflows/comfyui/MensHealth_SDXL_Stills.json`.
- Python helpers (optional outside ComfyUI): `lib/socials_adapter.py`, `lib/storyboard.py`, `lib/edit.py`, `lib/enhance.py`.

### Models you’ll want to download
- Checkpoints (place in `ComfyUI/models/checkpoints/`):
  - `sd_xl_base_1.0.safetensors` (SDXL base) — required for stills
  - Optional: `sd_xl_refiner_1.0.safetensors` (SDXL refiner)
  - Optional (AnimateDiff): a SD 1.5 base like `v1-5-pruned-emaonly.safetensors`
- Upscalers (place in `ComfyUI/models/upscale_models/`):
  - `RealESRGAN_x4plus.pth` (photo)
  - Optional: `RealESRGAN_x4plus_anime_6B.pth`
- Interpolation (place in `ComfyUI/models/rife/`):
  - `rife47.pth` (RIFE 4.x)
- Optional identity/likeness (advanced):
  - IP-Adapter FaceID: `ip-adapter-faceid-plus_sd15.safetensors`, `ip-adapter-faceid-plus_sdxl.safetensors`
  - InstantID: `instantid.safetensors` + `antelopev2` face model folder
  - Face swap: `inswapper_128.onnx` (InsightFace)
- Optional image-to-video (if you install a SVD node):
  - Diffusers folder: `stabilityai/stable-video-diffusion-img2vid-xt-1-1` → `ComfyUI/models/diffusers/stable-video-diffusion-img2vid-xt-1-1/`

### Recommended custom nodes for ComfyUI
- ComfyUI-Manager (to install everything easily)
- Video Helper Suite (VHS) — combine frames → video
- ESRGAN upscalers — built-in loader supports models above
- RIFE interpolation node
- AnimateDiff (for motion b‑roll)
- Optional: IP-Adapter Plus, InstantID, InsightFace/ROOP for identity
- Optional: SVD (Stable Video Diffusion) node

### CUDA and Torch (RTX 3080)
1. Confirm your CUDA toolkit/runtime:
   - `nvidia-smi` (driver + runtime)
   - `nvcc --version` (toolkit, if installed)
2. Install PyTorch matching your CUDA:
   - Visit pytorch.org/get-started and pick CUDA 11.8 or 12.1 for 3080.
3. Install node dependencies for this repo:
   - `pip install -r requirements.txt`

Note: This repo doesn’t pin Torch to keep it compatible with your ComfyUI install. Install Torch once at the ComfyUI environment level.

### Using the new nodes (inside ComfyUI)
1. Transcript only path:
   - Add `VRGDG_BuildStoryboard` → paste transcript → choose profile (Draft/Quality/Ultra), aspect, identity flag.
   - Add `VRGDG_StoryboardToPromptList` → set `scene_count` (e.g., 8) and `index` (0 for first chunk).
   - Feed the prompt outputs into your SDXL graph (e.g., `CLIPTextEncode` → `KSampler`).
2. Existing video path using `/socials` outputs:
   - Drop your `.ass` into disk.
   - Add `VRGDG_ParseASSBeats` → provide `.ass` path → get beats JSON.
   - Pipe the beats JSON into `VRGDG_BuildStoryboard` (optional transcript for context).
   - Continue as above with `VRGDG_StoryboardToPromptList`.

### Provided ComfyUI workflow template
- Load `Workflows/comfyui/MensHealth_SDXL_Stills.json` and replace the prompt text or wire the prompt pins from `VRGDG_StoryboardToPromptList`.
- For image‑to‑video, install an SVD node and follow its README to wire your SDXL stills into SVD. We’ll add a ready‑made SVD JSON once you confirm CUDA and which SVD node you prefer.

### Unit tests (Python helpers)
- Run: `pytest -q`
- Tests cover `.ass` parsing and storyboard construction.

### Quality profiles (RTX 3080)
- Draft: SDXL stills at 768–1024, upscale to 1080p, 30→60 fps via RIFE.
- Quality: SDXL stills 1024, mix short SVD/AnimateDiff shots at 576–720h, upscale to 1440p, RIFE 60 fps.
- Ultra: More SVD segments per shot, two‑pass upscale toward 4K, identity on select shots.
