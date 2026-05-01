# ConstructionPush Demo (Windows PowerShell)

## 1) Setup from a fresh Windows PowerShell terminal

```powershell
cd E:\WorldModel_Assignment3
py -3.12 -m venv .venv312

# If script activation is blocked:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

.\.venv312\Scripts\Activate.ps1
python -m pip install -U pip

# CPU PyTorch (recommended for lightweight local demo)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# stable-worldmodel + environment/training extras
pip install "stable-worldmodel[env,train]"

# Demo utilities
pip install opencv-python-headless imageio pillow

# Clone repository and run demo
# (skip clone if you already copied this project folder)
git clone https://github.com/galilai-group/stable-worldmodel
cd stable-worldmodel

python construction_demo\run_construction_push_demo.py
```

## 2) Expected output folder

`construction_demo\outputs\`

- `run_log.txt`
- `demo_config.json`
- `initial_state.png`
- `intermediate_state.png`
- `final_state.png`
- `construction_push_demo.gif`

## 3) Notes

- Preferred path: `E:\WorldModel_Assignment3`
- This script first tries `swm/PushT-v1` through `stable_worldmodel`.
- If that environment fails on Windows, it automatically generates a synthetic fallback animation while keeping the same ConstructionPush narrative.
