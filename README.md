<div align="center">
  <h1> OpenCV Studio 🖼️ </h1>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge" />
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge" />
  <img src="https://img.shields.io/badge/PIL-000000?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Utility-Image%20Editor-blue?style=for-the-badge" />
</div>

## 📌 Overview

**OpenCV Studio** is a high-performance, web-based image manipulation suite designed for rapid prototyping and creative editing. Leveraging advanced computer vision and AI-driven background removal, it provides a seamless "studio-grade" experience directly in your browser. The application features a handcrafted Gruvbox aesthetic, offering a focused and professional environment for visual experimentation.

## 🎯 Objectives

- Simplify complex OpenCV operations into single-click interactive elements.
- Integrate state-of-the-art AI (`rembg`) for surgical-quality background removal.
- Provide real-time, side-by-side visual feedback for all modifications.

## 🛠 Features

- **Background Removal**: High-accuracy foreground extraction using the U2Net model.
- **Professional Filters**: Instant application of Grayscale, Gaussian Blur, and Canny Edge Detection.
- **Dynamic Adjustments**: Real-time sliders for precise Brightness and Contrast normalization.
- **Smart Transformation**: Intelligent resizing and high-fidelity compression for optimized exports.
- **Thematic Continuity**: Hand-tuned Gruvbox Dark mode that persists across sessions.
- **High-Quality Export**: One-click download support for processed images in original resolution.

## 🎨 Color Palette Reference (Gruvbox Theme)

| Palette     | Background                                              | Primary                                                 | Accent                                                  | Surface                                                 |
| :---------- | :------------------------------------------------------ | :------------------------------------------------------ | :------------------------------------------------------ | :------------------------------------------------------ |
| **Gruvbox** | ![#282828](https://img.shields.io/badge/-282828-282828) | ![#d79921](https://img.shields.io/badge/-d79921-d79921) | ![#689d6a](https://img.shields.io/badge/-689d6a-689d6a) | ![#1d2021](https://img.shields.io/badge/-1d2021-1d2021) |

## 📂 Project Structure

```text
.
├── results/            # Demo results
├── README.md           # Technical documentation and project overview
├── requirements.txt    # List of required Python packages (OpenCV, Rembg, etc.)
└── streamlit_app.py    # Main entry point: Handles UI, State, and Image Logic

```

## 🚀 Working

1. **Source Input**: The user uploads an image via a unified, multi-format uploader (JPG/PNG).
2. **State Management**: The image data is buffered into [`st.session_state`](streamlit_app.py#L26) ensure UI stability during parameter tuning.
3. **Interactive Selection**: Users select from a grid of available operations, triggering dynamic UI components.
4. **Processing Pipeline**: The selected engine (OpenCV Core or Rembg AI) processes the image buffer in real-time.
5. **Visual Comparison**: The system renders a comparative view of the original vs. processed output.
6. **Persistence & Export**: Finalized assets are encoded and served for high-quality local download.

## ⚙️ Installation & Usage

[![Git](https://img.shields.io/badge/Git-F05032?style=plastic)](https://git-scm.com/downloads/)
[![Project](https://img.shields.io/badge/Project-Repository-blue?style=plastic)](https://github.com/akshatjasrotia85/bg-remover)

### 1 Clone the repository

```bash
git clone https://github.com/akshatjasrotia85/opencv-studio.git
cd opencv-studio
```

[![Python](https://img.shields.io/badge/Python-3776AB?style=plastic)](https://www.python.org/)

### 2 Install dependencies

#### Create a virtual environment (optional but recommended)

[![Python](https://img.shields.io/badge/Python-3776AB?style=plastic)](https://www.python.org/downloads/)

```bash
python -m venv venv
```

#### Activate it

```bash
# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

#### Install Libraries

[![Pip](https://img.shields.io/badge/pip-install-blue?style=plastic)](https://pip.pypa.io/en/stable/installation/)
[![numpy](https://img.shields.io/badge/numpy-013243?style=plastic)](https://pypi.org/project/numpy/)
[![Pandas](https://img.shields.io/badge/Pandas-50458?style=plastic)](https://pypi.org/project/pandasshields.io/badge/Scikit--learn-F7931E?style=plastic)
[![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=plastic)](https://pypi.org/project/opecv/)
[![rembg](https://img.shields.io/badge/rembg-5C3EE8?style=plastic)](https://pypi.org/project/rembg/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=plastic)](https://pypi.org/project/streamlit/)

```bash
pip install -r requirements.txt
```

### 3 Run the Streamlit app

```bash
streamlit run streamlit_app.py
```

## 📽️ Visuals & Results

### 🏠 App Interface

<p align="center">
  <img src="results/ui.png" width="45%" />
  <img src="results/upload.png" width="45%" />
</p>

### 📊 Results

<p align="center">
  <img src="results/result.png" width="45%" />
</p>

### 🎬 Demo Video

[results/video.mp4](results/video.mp4)

## 🔮 Future Improvements

> Implement batch processing for large image datasets.

## ☁️ Deployment

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=plastic)](https://share.streamlit.io/)
[![Site](https://img.shields.io/badge/Site-URL-FF4B4B?style=plastic)](https://opencv-studio-6hfptrhjdqgy6onjvmubx2.streamlit.app/)

1. Push your code to a GitHub.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Click **New app** and enter your repository URL.
4. Click **Deploy** and your app will be live!

## 👤 Author

[![Email](https://img.shields.io/badge/Email-D14836?style=plastic)](mailto:akshatjasrotia85@gmail.com)
[![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=plastic)](https://youtube.com/@akshatjasrotia85)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=plastic)](https://instagram.com/akshatjasrotia85)
[![X](https://img.shields.io/badge/X-000000?style=plastic)](https://x.com/akshatj85)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=plastic)](https://linkedin.com/in/akshat-jasrotia-6b4445418)
[![Unstop](https://img.shields.io/badge/Unstop-1C4980?style=plastic)](https://unstop.com/u/skenatwz97640)
[![LeetCode](https://img.shields.io/badge/LeetCode-FFA116?style=plastic)](https://leetcode.com/u/akshatjasrotia85/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=plastic)](https://github.com/akshatjasrotia85)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=plastic)](https://hub.docker.com/u/akshatj85)
[![Portfolio](https://img.shields.io/badge/Portfolio-FF6B35?style=plastic)](https://akshatjasrotia85.github.io/akshatjasrotia85/)
