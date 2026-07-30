# 🧥 Invisibility Cloak - Real-Time Optical Camouflage

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green.svg)
![NumPy](https://img.shields.io/badge/NumPy-Array%20Processing-orange.svg)
![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)

An interactive Computer Vision application built using **OpenCV** and **NumPy** that creates a real-time "Invisibility Cloak" effect—inspired by Harry Potter's magical cloak. 

By capturing an initial background frame and detecting a specific color (blue by default) in the webcam feed, the program dynamically overlays the captured background onto the target object, creating the illusion of transparency in real-time.

---

## ✨ Features

- 🎥 **Smart Camera Auto-Detection**: Automatically searches across multiple camera indices (`0`, `1`, `2`) and video backends (`DirectShow`, `MSMF`, `Default`) for a working webcam feed.
- 🎨 **HSV Color Detection**: Converts BGR video frames into the HSV color space for robust color segmenting under changing light conditions.
- 🧹 **Noise Reduction & Morphological Operations**: Uses Gaussian blur, morphological opening, dilation, and connected component analysis to remove noise artifacts and ensure clean masking.
- 🔄 **Dynamic Background Recapture**: Allows users to recapture the background on-the-fly with a single keypress.
- ⌨️ **Interactive Controls**: Simple hotkey controls for seamless user interaction and quick exiting.

---

## ⚙️ How It Works

1. **Background Capture**: When initialized, the script captures a static background image frame without the user or target object present.
2. **Color Segmentation (HSV)**: The video feed converts BGR frames to HSV format. It filters for blue hues (Hue range ~90–130).
3. **Refining the Mask**: 
   - Gaussian Blur smoothens the color transitions.
   - Morphological Opening removes small pixel noise.
   - Morphological Dilation expands the mask edges.
   - Connected Components filters out small isolated areas (`area <= 1000 pixels`).
4. **Frame Replacement**: Pixels corresponding to the mask (where blue is detected) are replaced with the stored background pixels, while the rest of the live camera feed remains untouched.

---

## 📋 Prerequisites

Make sure you have **Python 3.8+** installed on your system.

### Install Dependencies

```bash
pip install opencv-python numpy
```

---

## 🚀 Quick Start

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
   cd YOUR_REPOSITORY_NAME
   ```

2. **Run the Script**:
   ```bash
   python myProject.py
   ```

3. **Follow the On-Screen Prompts**:
   - Move out of the camera view for ~2 seconds when prompted to capture a clean background.
   - Hold up a blue cloth, sheet, or object in front of the camera to activate the invisibility effect!

---

## 🎮 Interactive Controls

| Keypress | Action |
| :--- | :--- |
| `b` | Recapture static background frame (step out of frame before pressing) |
| `q` or `d` or `Esc` | Quit the application safely |

---

## 🛠️ Customization & Troubleshooting

- **Changing the Target Color**:
  If you want to use a **Red** or **Green** cloak instead of **Blue**, update the HSV color range in `myProject.py`:
  ```python
  # Default: Blue Color Range
  lower_blue = np.array([90, 80, 70])
  upper_blue = np.array([130, 255, 255])
  ```
- **Webcam Access Issues**:
  - Ensure no other applications (Zoom, Teams, Skype, Windows Camera App) are actively using the camera.
  - Verify camera permissions in Windows: `Settings > Privacy & Security > Camera`.

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).
