# Real-Time Object Tracker (Eyego Technical Task)

## Overview
A real-time object tracking system built with Python and OpenCV. It allows users to manually select an object in the first frame using a bounding box and tracks its movement continuously across subsequent frames.

## Deployment Instructions
1. Clone this repository or download the files.
2. It is recommended to run this project inside a virtual environment:
   `python -m venv venv`
   `.\venv\Scripts\activate` (Windows)
3. Install the required dependencies:
   `pip install opencv-python opencv-contrib-python`
4. Run the script:
   `python tracker_app.py`
*(Note: Press 'r' to re-select a target during runtime, and 'q' to quit).*

## Implementation Details
* **Algorithm Choice:** Implemented the **CSRT** (Channel and Spatial Reliability Tracker) algorithm via OpenCV. While algorithms like KCF are faster, CSRT was chosen for its superior accuracy and robustness in handling object scaling and rotation, ensuring stable tracking without relying on heavy deep learning models.
* **Real-time Validation:** Integrated a live FPS counter using CPU tick counts to validate that the system processes frames efficiently in real-time without latency.
* **Handling Tracker Drift:** Added boundary detection logic (Margin). If the tracked object approaches the frame's edges, the system proactively halts tracking and displays a "Target Lost (Out of Bounds)" warning. This prevents the tracker from erroneously latching onto background noise if the subject leaves the frame.
* **Error Recovery:** Implemented a quick re-initialization feature. Users can press `r` at any time to freeze the frame, clear the tracker's internal memory, and reselect the target without needing to restart the entire script.
