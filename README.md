## Image Colorization Simulator

A Python-based Image Processing Tiny Project using **OpenCV DNN**, a **pre-trained Caffe colorization model**, **NumPy**, and **Streamlit**.

The application accepts a grayscale/black-and-white image and predicts plausible colors using a pre-trained neural network. It displays the original and colorized results side-by-side.

---

## 🚀 How to Run the Project

### 1. Open the project

Open the `ImageColorizationSimulator` folder in VS Code.

### 2. Open Terminal

In VS Code, select:

```text
Terminal → New Terminal
```

### 3. Check Python installation

Make sure Python is installed:

```powershell
python --version
```

The project uses Python with the packages listed in `requirements.txt`.

### 4. Create a virtual environment

Run:

```powershell
py -m venv .venv
```

### 5. Activate the virtual environment

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If activation is successful, the terminal should show:

```text
(.venv)
```

If PowerShell blocks the activation script, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate the environment again:

```powershell
.venv\Scripts\Activate.ps1
```

### 6. Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### 7. Install project dependencies

```powershell
pip install -r requirements.txt
```

The main dependencies are:

- Streamlit
- OpenCV
- NumPy
- Pillow
- Requests

### 8. Check the OpenCV installation

The Caffe model requires a compatible OpenCV version.

Run:

```powershell
python -c "import cv2; print(cv2.__version__); print(hasattr(cv2.dnn, 'readNetFromCaffe'))"
```

Expected output:

```text
4.11.0
True
```

If the version is incorrect or `False` is displayed, reinstall OpenCV:

```powershell
pip uninstall opencv-python opencv-contrib-python opencv-python-headless opencv-contrib-python-headless -y
pip install opencv-python==4.11.0.86
```

Then verify again:

```powershell
python -c "import cv2; print(cv2.__version__); print(hasattr(cv2.dnn, 'readNetFromCaffe'))"
```

### 9. Check the model files

The required files are:

```text
models/
├── colorization_deploy_v2.prototxt
├── colorization_release_v2.caffemodel
└── pts_in_hull.npy
```

The large Caffe model file should not be committed to GitHub.

The application can download/cache the required model assets through the model manager when supported. If automatic downloading fails, place the required model files manually inside the `models/` folder.

### 10. Run the application

Start Streamlit with:

```powershell
python -m streamlit run app.py
```

### 11. Open the application

After starting Streamlit, the terminal will show a local address, normally:

```text
http://localhost:8501
```

Open that address in your web browser.

### 12. Stop the application

To stop Streamlit, press:

```text
Ctrl + C
```

### 13. Deactivate the virtual environment

When finished:

```powershell
deactivate
```

---

## 🖼️ How to Use

1. Start the Streamlit application.
2. Check **Model Status** in the sidebar.
3. Click **Upload**.
4. Select a JPG, JPEG, PNG, BMP, or WEBP image.
5. Wait for the preview.
6. Run the colorization action provided by the application.
7. Compare the **Original** and **Colorized** images.
8. Download the generated image if the download control is available.

> **Important:** The model predicts plausible colors. It cannot guarantee the exact original colors of a historical photograph.

---

## 📌 Problem Statement

Grayscale images contain brightness information but do not directly contain the original color information. Manually adding colors is time-consuming and requires artistic effort.

**Problem:** Develop an image-processing application that automatically estimates plausible colors for a grayscale image using a pre-trained neural network and provides an interactive interface for viewing the result.

---

## 🎯 Objectives

- Develop an image colorization application in Python.
- Use OpenCV for image processing.
- Use OpenCV DNN for neural-network inference.
- Use a pre-trained Caffe colorization model.
- Demonstrate LAB color-space processing.
- Accept image uploads through a web interface.
- Display original and colorized images side-by-side.
- Provide a practical academic Image Processing project.
- Keep the project database-free.

---

## ⚙️ How the Project Works

```text
                 INPUT IMAGE
                      │
                      ▼
              Read Uploaded Image
                      │
                      ▼
             Convert to Grayscale Input
                      │
                      ▼
                   BGR → LAB
                      │
                      ▼
               Extract L Channel
                 (Luminance)
                      │
                      ▼
              Resize for the DNN
                      │
                      ▼
             Pre-trained Caffe DNN
                      │
                      ▼
             Predict a* and b* Channels
                  (Chrominance)
                      │
                      ▼
          Combine L + predicted a* + b*
                      │
                      ▼
                   LAB → BGR
                      │
                      ▼
              Colorized Image
                      │
                 ┌────┴────┐
                 ▼         ▼
              Display   Download
```

---

## 🎨 LAB Color Space

| Channel | Description |
|---|---|
| **L** | Lightness / luminance |
| **a** | Green ↔ Red chrominance |
| **b** | Blue ↔ Yellow chrominance |

The colorization network uses luminance information and predicts the missing chrominance information.

---

## 🤖 Model

Required model files:

```text
models/

├── colorization_deploy_v2.prototxt

├── colorization_release_v2.caffemodel

└── pts_in_hull.npy
```

The large Caffe model should not normally be committed to standard GitHub history. The model manager can download/cache the assets on first run.

If automatic downloading fails, place the required files manually in `models/` and restart the application.

---

## 🛠️ Technology Stack

- Python
- OpenCV
- OpenCV DNN
- NumPy
- Pillow
- Streamlit
- Pre-trained Caffe Model

---

## 📁 Project Structure

```text
ImageColorizationSimulator/

│
├── app.py
├── colorizer.py
├── model_manager.py
├── image_utils.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
├── models/
│   ├── colorization_deploy_v2.prototxt
│   ├── colorization_release_v2.caffemodel
│   └── pts_in_hull.npy
│
└── sample_images/
```

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `colorizer.py` | Colorization and DNN processing |
| `model_manager.py` | Model download/loading support |
| `image_utils.py` | Image conversion and encoding |
| `requirements.txt` | Dependencies |
| `README.md` | Project documentation |

---

## 🖥️ Application Screenshots

### 1. Initial Interface

The first screen provides project information, model status, and image upload.

![Initial Interface](Report_Assets/01_initial_interface.png)

### 2. Colorized Result

After uploading an image, the application displays the image dimensions and the original/colorized images side-by-side.

![Colorized Result](Report_Assets/02_colorized_result.png)

---

## 🧪 Testing

### Tested workflow

- [x] Streamlit interface opens
- [x] Model status shows loaded and ready
- [x] Image upload works
- [x] Image dimensions are displayed
- [x] Original image is displayed
- [x] Colorized result is displayed
- [ ] Download should be checked after final build
- [ ] Invalid-image handling should be checked after final build

---

## ⚠️ Limitations

The generated colors are **predictions**.

A grayscale image does not uniquely contain its original colors. Therefore:

- The result may differ from the original photograph.
- Some objects may receive incorrect colors.
- Historical colors cannot be guaranteed.
- Processing time depends on image size and computer hardware.
- The project is intended for academic demonstration.

---

## 🔧 Troubleshooting

### `readNetFromCaffe` error

Use a compatible OpenCV 4.x package for the Caffe-based implementation and avoid installing multiple OpenCV packages simultaneously.

```powershell
pip uninstall opencv-python opencv-contrib-python opencv-python-headless opencv-contrib-python-headless -y

pip install opencv-python==4.11.0.86
```

Verify:

```powershell
python -c "import cv2; print(cv2.__version__); print(hasattr(cv2.dnn, 'readNetFromCaffe'))"
```

Expected:

```text
4.11.0
True
```

### `pts_in_hull.npy` 404

Place the correct:

```text
pts_in_hull.npy
```

inside:

```text
models/
```

and restart the application.

### Streamlit command not found

Use:

```powershell
python -m streamlit run app.py
```

### Dependencies missing

Run:

```powershell
pip install -r requirements.txt
```

### Virtual environment is not activated

Run:

```powershell
.venv\Scripts\Activate.ps1
```

### Model files are missing

Make sure these files are present inside `models/`:

```text
colorization_deploy_v2.prototxt
colorization_release_v2.caffemodel
pts_in_hull.npy
```

Then restart the application.

---

## 🌟 Advantages

- Easy-to-use interface.
- Demonstrates practical image processing.
- Uses a real pre-trained neural network.
- No database required.
- Suitable for academic demonstration.
- Can be extended into a larger computer-vision application.

---

## 🚀 Future Enhancements

- Before/after comparison slider.
- Batch image colorization.
- Video colorization.
- Old-photo restoration.
- Image enhancement before colorization.
- Optional GPU acceleration.
- Image history.
- More output formats.
- Automatic denoising and sharpening.
