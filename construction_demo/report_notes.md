# ConstructionPush report notes

## 1. Repository used
- GitHub repository: `https://github.com/galilai-group/stable-worldmodel`

## 2. Environment adapted
- Primary target: `swm/PushT-v1` (through `stable_worldmodel`).
- Fallback: lightweight synthetic 2D push animation if SWM env dependencies fail on Windows.

## 3. Construction scenario meaning
- A small loader pushes a concrete block/safety barrier into a marked green installation zone.
- The construction theme is applied through naming, overlays, logs, and output media.

## 4. Why this is a world-model assignment
- The demo is based on the SWM ecosystem (world model research framework: environment, data collection, planning-ready interface).
- This is not a photorealistic video generator; it is task/environment-oriented simulation suitable for model-based prediction and planning workflows.

## 5. Hardware used
- Fill with your local machine details (CPU, RAM, optional GPU, OS version).

## 6. Windows setup issues and solutions
- If PowerShell blocks venv activation:
  - `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
- If SWM env fails because of platform-specific dependencies:
  - keep fallback enabled and record the exact traceback from `run_log.txt`.

## 7. What worked / what failed
- Worked:
  - Output generation pipeline (`run_log.txt`, config, screenshots, GIF).
  - Construction-themed labeling and reproducible file layout.
- Potential failure point:
  - Some environment backends may have limited Windows support.

## 8. Limitations
- This is a lightweight rollout/demo, not full world-model training or MPC benchmarking.
- Random-policy rollout is used to keep runtime short and reproducible for assignment delivery.

## 9. Actual run in Codex environment (2026-05-01)
- First run failed with:
  - `ModuleNotFoundError: No module named 'imageio'`
- Fix applied:
  - `python -m pip install imageio pillow numpy`
- Second run succeeded and generated required outputs.
- In this environment, `stable_worldmodel` was not installed, so SWM execution failed with:
  - `ModuleNotFoundError: No module named 'stable_worldmodel'`
- The script correctly fell back to synthetic animation and still produced all required artifacts.

## 10. Stable-worldmodel runtime attempt after installing dependencies
- Installed `stable-worldmodel` successfully.
- Installing `stable-worldmodel[env]` failed in this environment due to `gym==0.21` build metadata error pulled by old `stable-baselines3` resolution.
- Installed minimal PushT dependencies manually: `opencv-python-headless`, `pygame`, `pymunk`, `shapely`.
- Updated demo script to match current SWM API (`World(..., image_shape=(96,96), ...)`) and vectorized rendering return type.
- Result: `swm/PushT-v1` now runs successfully in this environment with `fallback_used=false`.
