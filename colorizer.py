import cv2
import numpy as np
import streamlit as st

@st.cache_resource
def load_colorization_model(prototxt_path, caffemodel_path, points_path):
    """
    Loads and initializes the OpenCV DNN colorization model.
    Uses st.cache_resource so it's only loaded once.
    """
    try:
        net = cv2.dnn.readNetFromCaffe(prototxt_path, caffemodel_path)
        pts = np.load(points_path)
        
        # Format the points
        class8 = net.getLayerId("class8_ab")
        conv8 = net.getLayerId("conv8_313_rh")
        
        pts = pts.transpose().reshape(2, 313, 1, 1)
        
        # Add the points to the model
        net.getLayer(class8).blobs = [pts.astype("float32")]
        net.getLayer(conv8).blobs = [np.full([1, 313], 2.606, dtype="float32")]
        
        return net
    except Exception as e:
        raise RuntimeError(f"Failed to load colorization model: {e}")

def colorize_image(net, image):
    """
    Colorizes a grayscale BGR image using the provided loaded model.
    """
    try:
        # Scale to 0-1 and convert BGR -> LAB
        scaled = image.astype("float32") / 255.0
        lab = cv2.cvtColor(scaled, cv2.COLOR_BGR2LAB)
        
        # Resize LAB to 224x224 and extract L
        resized = cv2.resize(lab, (224, 224))
        L = cv2.split(resized)[0]
        
        # Subtract 50 from the resized L channel
        L -= 50
        
        # Predict a* and b* channels
        net.setInput(cv2.dnn.blobFromImage(L))
        ab = net.forward()[0].transpose((1, 2, 0))
        
        # Resize predicted ab to original dimensions
        ab = cv2.resize(ab, (image.shape[1], image.shape[0]))
        
        # Combine original L + predicted ab
        L_original = cv2.split(lab)[0]
        output = np.concatenate((L_original[:, :, None], ab), axis=2)
        
        # Convert LAB -> BGR, clip to 0-1, convert to uint8
        output = cv2.cvtColor(output, cv2.COLOR_LAB2BGR)
        output = np.clip(output, 0, 1)
        output = (output * 255).astype("uint8")
        
        return output
    except Exception as e:
        raise RuntimeError(f"Colorization process failed: {e}")
