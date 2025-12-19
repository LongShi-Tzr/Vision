# Simple Hand Tracker

A minimal real-time hand tracker using MediaPipe and OpenCV.

## Summary
- Captures video and detects hand landmarks using MediaPipe.
- Intended to run with the included virtual environment `visonenv`.

## Prerequisites
- Windows (PowerShell shown below) with Python installed.
- Recommended: use the provided virtual environment `visonenv`.

## Setup
Activate the included virtual environment (PowerShell):

```powershell
.\visonenv\Scripts\Activate.ps1
```

Install dependencies (if you want a fresh env):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run
Start the tracker with:

```powershell
python main.py
```

## Notes
- The project expects `main.py` in the repository root.
- If you run into camera or dependency issues, ensure the virtual environment is active and packages are installed from `requirements.txt`.

## Examples & Usage

- **Quick run:** `python main.py` — opens the camera window with on-screen instructions.
  - Press **Q** to quit.
  - Press **S** to take a manual screenshot (saved to `docs/screenshots/`).
  - Hand landmarks are drawn as green circles on detected hands.

- **Taking screenshots:** while the tracker is running, press `S` to capture the current frame. Each screenshot is saved with a timestamp in `docs/screenshots/screenshot_<timestamp>.png`. The console will log the save location.

- **Programmatically save a frame:** inside your capture loop (after you have a `frame`), add:

```python
# inside your video loop after reading a frame as `frame`
import cv2
cv2.imwrite('docs/screenshots/manual_frame.png', frame)
```

- **Screenshot storage:** all manual screenshots are saved to `docs/screenshots/`, which is created automatically on first run.

## Contact
If you want additional README details (examples, config, or usage screenshots), tell me what to add.