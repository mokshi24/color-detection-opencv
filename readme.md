# Color Detection using OpenCV (Python)

This project is an interactive computer vision application that detects and identifies colors in an image using RGB distance calculation.

## 🔍 Overview
The application builds a color reference by computing the average RGB values from a labeled image dataset. When the user clicks on any pixel in the image, the system compares the pixel’s RGB values with the reference colors and displays the closest match in real time.

## 🛠️ Technologies Used
- Python
- OpenCV
- NumPy

## 📂 Dataset
The dataset consists of color-labeled image folders (e.g., red, blue, green). Each folder contains images representing that color.

## ⚙️ How It Works
1. Reads images from each color folder
2. Computes average RGB value for each color
3. Loads a test image
4. Detects RGB value of clicked pixel
5. Identifies closest color using distance calculation
6. Displays color name and RGB values on screen

## ▶️ How to Run
```bash
pip install opencv-python numpy
python color_detection.py

