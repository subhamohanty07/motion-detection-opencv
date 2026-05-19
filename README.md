# Motion Detection Security System using OpenCV

## Overview

This project is a Motion Detection Security System built using Python and OpenCV. The system processes CCTV/surveillance video footage, detects movement in real-time, highlights motion using bounding boxes, and saves both processed videos and detected motion frames.

The project demonstrates important computer vision concepts such as:

* Video processing
* Frame differencing
* Background subtraction
* Thresholding
* Morphological operations
* Contour detection
* Motion tracking
* Video writing using OpenCV

---

# Features

* Detects motion from surveillance videos
* Draws bounding boxes around moving objects
* Saves processed output videos
* Saves frames when motion is detected
* Displays multiple processing stages:

  * Original Video
  * Difference Frame
  * Threshold Frame
  * Dilated Frame
* Uses Gaussian Blur for noise reduction
* Uses contour filtering to reduce false detections
* Generates timestamps on video frames

---

# Project Structure

```plaintext
motion-detection/
│
├── data/
│   ├── surveillance_videomp_.mp4
│   └── video_cctv.mp4
│
├── output/
│   ├── original_video.mp4
│   ├── difference_video.mp4
│   ├── threshold_video.mp4
│   ├── dilated_video.mp4
│   └── output_motion_detection.avi
│
├── src/
│   └── motion_detection.py
│
├── detected_frames/
│
├── requirements.txt
│
└── README.md
```

---

# Technologies Used

* Python
* OpenCV
* NumPy

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/motion-detection.git
```

## Move into the Project Folder

```bash
cd motion-detection
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Required Libraries

Create a `requirements.txt` file with:

```plaintext
opencv-python
numpy
```

---

# How to Run

Move into the `src` folder:

```bash
cd src
```

Run the Python script:

```bash
python motion_detection.py
```

---

# Output

The project generates:

* Motion detected output video
* Difference video
* Threshold video
* Dilated video
* Saved motion frames

All outputs are stored inside the `output/` and `detected_frames/` folders.

---

# Core Computer Vision Concepts Used

## 1. Gaussian Blur

Used to reduce noise and smooth the frame before motion analysis.

## 2. Frame Differencing

Compares consecutive frames to identify motion.

## 3. Thresholding

Converts grayscale difference frames into binary images.

## 4. Dilation

Expands white regions to strengthen detected motion areas.

## 5. Contours

Detects boundaries of moving objects.

## 6. Bounding Rectangles

Draws rectangles around detected motion regions.

---

# Future Improvements

* Real-time webcam motion detection
* Human detection using YOLO
* Object tracking
* Email/alert system
* Intrusion detection
* Cloud storage support
* Motion heatmaps
* Multi-camera support

---

# Learning Outcome

This project helped in understanding:

* Video frame processing
* Real-time computer vision pipelines
* Motion segmentation techniques
* Noise reduction methods
* Contour analysis in OpenCV
* Video saving using VideoWriter

---

# Author

Subham Mohanty

GitHub: [https://github.com/subhamohanty07](https://github.com/subhamohanty07)
