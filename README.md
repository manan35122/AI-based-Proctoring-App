# Browser-based proctoring prototype

This experiment combines YOLO11n object detection with MediaPipe Face Mesh to flag possible phone use, additional people in frame and changes in gaze. The browser builds an event timeline and can export a PDF for review.

## Try it locally

1. Clone the repository and open its root directory. Keep [the ONNX model](yolo11n.onnx) next to [index.html](index.html).
2. Run `python serve.py` with Python 3 on a trusted network. The included server listens on all interfaces and sets the cross-origin isolation headers used by the WebAssembly runtime.
3. Open [localhost:8000](http://localhost:8000/) and wait for the model and face landmarks to load. An internet connection is needed for external libraries.
4. Select **Start Camera** and allow webcam access. Use your own test footage or get consent from participants. Stop the server with Ctrl+C when finished.

## Interpreting the timeline

A flag is a cue for human review. Lighting, camera angle and occlusion can all affect detection. Looking away from a screen does not establish misconduct. Avoid using the output for automated disciplinary decisions and treat exported reports as sensitive.
