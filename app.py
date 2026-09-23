import streamlit as st
import cv2
import numpy as np
import io

from model_manager import ensure_models
from image_utils import load_image
from colorizer import load_colorization_model, colorize_image

st.set_page_config(page_title="Image Colorization Simulator", layout="wide")

def main():
    st.title("■ Image Colorization Simulator")
    st.write("Upload a grayscale or black-and-white image, and let the neural network colorize it for you!")
    
    # Sidebar
    st.sidebar.title("Project Information")
    st.sidebar.info("This is an academic Image Processing Tiny Project utilizing OpenCV's DNN module and a pre-trained Caffe model for image colorization.")
    
    st.sidebar.subheader("Model Status")
    model_status_placeholder = st.sidebar.empty()
    
    # Check and download models
    try:
        progress_bar = st.sidebar.progress(0.0)
        status_text = st.sidebar.empty()
        
        def update_progress(progress, text=""):
            progress_bar.progress(progress)
            status_text.text(text)
            
        paths = ensure_models(update_progress)
        progress_bar.empty()
        status_text.empty()
        
        model_status_placeholder.success("Models loaded and ready.")
    except Exception as e:
        model_status_placeholder.error(f"Model Error: {e}\n\nPlease place the required files manually in the 'models/' folder.")
        st.stop()
        
    # Load model
    try:
        net = load_colorization_model(paths["prototxt"], paths["caffemodel"], paths["points"])
    except Exception as e:
        st.error(f"Error initializing model: {e}")
        st.stop()
        
    # File uploader
    uploaded_file = st.file_uploader("Upload an image (JPG, JPEG, PNG, BMP, WEBP)", type=["jpg", "jpeg", "png", "bmp", "webp"])
    
    if uploaded_file is not None:
        try:
            # Check file size (approx 10 MB limit)
            if uploaded_file.size > 10 * 1024 * 1024:
                st.error("File is too large. Please upload an image under 10 MB.")
                return
                
            image_bgr = load_image(uploaded_file)
            image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
            
            st.write(f"**Image Dimensions:** {image_bgr.shape[1]} x {image_bgr.shape[0]}")
            
            if "colorized" not in st.session_state:
                st.session_state.colorized = False
                st.session_state.colorized_bgr = None
                
            # Layout
            col1, col2 = st.columns(2)
            
            with col1:
                st.image(image_rgb, caption="Original Image", use_container_width=True)
                
            with col2:
                if not st.session_state.colorized:
                    if st.button("■ Colorize Image"):
                        with st.spinner("Colorizing image..."):
                            try:
                                colorized_bgr = colorize_image(net, image_bgr)
                                st.session_state.colorized_bgr = colorized_bgr
                                st.session_state.colorized = True
                                st.rerun()
                            except Exception as e:
                                st.error(f"Error during colorization: {e}")
                else:
                    colorized_rgb = cv2.cvtColor(st.session_state.colorized_bgr, cv2.COLOR_BGR2RGB)
                    st.image(colorized_rgb, caption="Colorized Image", use_container_width=True)
                    
                    # Prepare download
                    is_success, buffer = cv2.imencode(".png", st.session_state.colorized_bgr)
                    if is_success:
                        io_buf = io.BytesIO(buffer)
                        st.download_button(
                            label="Download Colorized Image",
                            data=io_buf,
                            file_name="colorized.png",
                            mime="image/png"
                        )
            
            # Reset button
            if st.button("Reset/Clear"):
                st.session_state.colorized = False
                st.session_state.colorized_bgr = None
                st.rerun()
                
        except Exception as e:
            st.error(f"Error loading image: {e}")
    else:
        st.info("Please upload an image to begin.")
        # Reset state if file is removed
        if "colorized" in st.session_state:
            st.session_state.colorized = False
            st.session_state.colorized_bgr = None

if __name__ == "__main__":
    main()
