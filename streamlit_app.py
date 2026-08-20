import streamlit as st
import cv2
import numpy as np
from PIL import Image
from rembg import remove
import io

st.set_page_config(page_title="OpenCV Studio", page_icon="🎨", layout="wide")

# Gruvbox theme
GRUVBOX_THEMES = {
    "Gruvbox Dark": {
        "bg": "#1d2021",
        "sidebar": "#1d2021",
        "secondary": "#504945",
        "primary": "#d79921",
        "accent": "#689d6a",
        "text": "#ebdbb2",
        "muted": "#928374",
        "border": "#3c3836",
        "card": "#282828",
    }
}

# Initialize Session State
if 'uploaded_img_data' not in st.session_state:
    st.session_state.uploaded_img_data = None
if 'choice' not in st.session_state:
    st.session_state.choice = "None"

# Parameter persistence
params = {
    'blur_val': 5,
    'canny_1': 100,
    'canny_2': 200,
    'contrast': 1.0,
    'brightness': 0,
    'target_kb': 100,
    'maintain_aspect': True
}
for k, v in params.items():
    if k not in st.session_state:
        st.session_state[k] = v

theme = GRUVBOX_THEMES["Gruvbox Dark"]

css = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@600;800&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{
    font-family: 'Inter', sans-serif;
    background-color: {theme['bg']};
    color: {theme['text']};
}}

.stApp p, .stApp label, .stApp span, .stApp div, .stApp small, [data-testid="stFileUploadDropzone"] div, .stMarkdown p {{
    color: {theme['text']} !important;
}}

/* Hide all Streamlit header elements */
[data-testid="stAppDeployButton"], #MainMenu {{
    display: none !important;
}}

[data-testid="stSidebar"], button[data-testid="stSidebarCollapseButton"] {{
    display: none !important;
}}

footer {{
    visibility: hidden;
    height: 0;
}}

.v-align {{
    display: flex;
    align-items: center;
    gap: 1rem;
}}

h1 {{
    font-family: 'Outfit', sans-serif;
    color: {theme['primary']} !important;
    font-size: 3rem !important;
    margin-bottom: 0px !important;
    padding-bottom: 0px !important;
}}

div[data-baseweb="input"], div[data-baseweb="select"], div[data-baseweb="number-input"] {{
    background-color: {theme['card']} !important;
    border-color: {theme['border']} !important;
}}

input {{
    color: {theme['text']} !important;
}}

/* Checkbox fix */
[data-testid="stCheckbox"] div[role="checkbox"] {{
    background-color: {theme['card']} !important;
    border-color: {theme['primary']} !important;
}}

/* Professional Card Style */
.pro-card {{
    background-color: {theme['card']};
    border: 1px solid {theme['border']};
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 24px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}}

/* Toolbar Buttons Alignment */
div.stButton > button {{
    background: {theme['card']};
    border: 1px solid {theme['primary']}44;
    border-radius: 8px;
    color: {theme['text']} !important;
    font-weight: 600;
    padding: 10px 5px;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    width: 100%;
    font-size: 0.9rem;
    white-space: nowrap;
}}

div.stButton > button:hover {{
    background: {theme['primary']};
    color: white !important;
    border-color: {theme['primary']};
    box-shadow: 0 0 15px {theme['primary']}44;
    transform: translateY(-1px);
}}

[data-testid="stFileUploadDropzone"] {{
    border: 2px dashed {theme['primary']}44 !important;
    background-color: {theme['card']} !important;
    border-radius: 16px !important;
    padding: 2rem !important;
    transition: all 0.3s ease !important;
    color: {theme['text']} !important;
}}

[data-testid="stFileUploadDropzone"]:hover {{
    border-color: {theme['primary']} !important;
    background-color: {theme['secondary']}22 !important;
}}

/* Style the 'Browse files' button inside uploader */
[data-testid="stFileUploadDropzone"] button {{
    background-color: {theme['primary']} !important;
    color: white !important;
    border-radius: 8px !important;
    border: none !important;
    font-weight: 600 !important;
}}

footer {{ border-top: 1px solid {theme['border']}; padding-top: 20px; margin-top: 40px; }}

/* Slider contrast fix */
.stSlider [data-baseweb="slider"] {{
    color: {theme['primary']} !important;
}}
</style>
"""
st.markdown(css, unsafe_allow_html=True)

# Header
st.markdown(f"""
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 2rem;">
    <h1 style="margin: 0;">OpenCV Studio</h1>
    <a href="https://github.com/akshatjasrotia85/opencv-studio" target="_blank" style="text-decoration: none;">
        <div style="background: {theme['card']}; border: 1px solid {theme['primary']}44; border-radius: 12px; padding: 10px; display: flex; align-items: center; gap: 8px; transition: all 0.3s ease;" class="github-link">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" fill="{theme['primary']}" viewBox="0 0 16 16">
                <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.012 8.012 0 0 0 16 8c0-4.42-3.58-8-8-8z"/>
            </svg>
            <span style="color: {theme['text']}; font-weight: 600; font-family: 'Inter', sans-serif;">GitHub</span>
        </div>
    </a>
</div>
<style>
.github-link:hover {{
    background: {theme['primary']} !important;
    transform: translateY(-2px);
    box-shadow: 0 4px 12px {theme['primary']}44;
}}
.github-link:hover span, .github-link:hover svg {{
    color: white !important;
    fill: white !important;
}}
</style>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"], accept_multiple_files=False)
if uploaded_file:
    st.session_state.uploaded_img_data = uploaded_file.getvalue()

if st.session_state.uploaded_img_data:
    image = Image.open(io.BytesIO(st.session_state.uploaded_img_data))
    image_rgb = image.convert('RGB')
    img_array = np.array(image_rgb)
    img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

    choice = st.session_state.choice
    img_w, img_h = image.size
    aspect_ratio = img_h / img_w

    # Operations Toolbar
    options = ["None", "Grayscale", "Blur", "Edge Detection", "Brightness/Contrast", "Resize", "Compress", "Background Removal"]
    
    row1_cols = st.columns(4)
    row2_cols = st.columns(4)
    for i, opt in enumerate(options):
        col = row1_cols[i] if i < 4 else row2_cols[i-4]
        if col.button(opt, key=f"toolbar_{opt}", use_container_width=True):
            st.session_state.choice = opt
            st.rerun()

    # Dynamic Controls
    processed_img = None
    is_rgba = False

    with st.container():
        if choice == "Blur":
            st.session_state.blur_val = st.slider("Blur Intensity", 1, 99, st.session_state.blur_val, step=2, key="blur_slider")
            blur = cv2.GaussianBlur(img_bgr, (st.session_state.blur_val, st.session_state.blur_val), 0)
            processed_img = Image.fromarray(cv2.cvtColor(blur, cv2.COLOR_BGR2RGB))
        elif choice == "Edge Detection":
            c1, c2 = st.columns(2)
            st.session_state.canny_1 = c1.slider("Min Threshold", 0, 500, st.session_state.canny_1, key="canny1")
            st.session_state.canny_2 = c2.slider("Max Threshold", 0, 500, st.session_state.canny_2, key="canny2")
            edges = cv2.Canny(img_bgr, st.session_state.canny_1, st.session_state.canny_2)
            processed_img = Image.fromarray(edges)
        elif choice == "Brightness/Contrast":
            c1, c2 = st.columns(2)
            st.session_state.contrast = c1.slider("Contrast", 0.5, 3.0, st.session_state.contrast, key="contrast_slider")
            st.session_state.brightness = c2.slider("Brightness", -100, 100, st.session_state.brightness, key="bright_slider")
            adj = cv2.convertScaleAbs(img_bgr, alpha=st.session_state.contrast, beta=st.session_state.brightness)
            processed_img = Image.fromarray(cv2.cvtColor(adj, cv2.COLOR_BGR2RGB))
        elif choice == "Resize":
            c1, c2, c3 = st.columns([1, 1, 1])
            with c1:
                st.markdown("<div style='height: 32px;'></div>", unsafe_allow_html=True)
                st.session_state.maintain_aspect = st.checkbox("Lock Aspect Ratio", value=st.session_state.maintain_aspect, key="aspect_lock")
            
            target_w = c2.number_input("Width (px)", value=img_w, min_value=1)
            
            if st.session_state.maintain_aspect:
                target_h = int(target_w * aspect_ratio)
                c3.number_input("Height (px) [Locked]", value=target_h, disabled=True)
            else:
                target_h = c3.number_input("Height (px)", value=img_h, min_value=1)
            
            processed_img = image.resize((int(target_w), int(target_h)), Image.LANCZOS)
        elif choice == "Compress":
            st.session_state.target_kb = st.number_input("Max Size (KB)", value=st.session_state.target_kb, key="kb_input")
            q = 95
            while q > 5:
                buf = io.BytesIO()
                image_rgb.save(buf, format="JPEG", quality=q)
                if buf.tell() / 1024 <= st.session_state.target_kb: break
                q -= 5
            buf.seek(0)
            processed_img = Image.open(buf)
        elif choice == "Background Removal":
            with st.spinner('Removing Background...'):
                processed_img = remove(image).convert("RGBA")
                is_rgba = True
        elif choice == "Grayscale":
            gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
            processed_img = Image.fromarray(gray)
        else:
            processed_img = image_rgb

    # Display Images in comparison
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"**Original Image** ({img_w}x{img_h})")
        st.image(image, use_container_width=True)

    with col2:
        if processed_img:
            pw, ph = processed_img.size
            st.markdown(f"**Processed Result** ({pw}x{ph})")
            st.image(processed_img, use_container_width=True)

    # Download Button
    if processed_img:
        buf = io.BytesIO()
        if is_rgba:
            processed_img.save(buf, format="PNG")
            mime, ext = "image/png", "png"
        else:
            # Convert to RGB if saving as JPEG
            final_img = processed_img
            if final_img.mode in ("RGBA", "P"):
                final_img = final_img.convert("RGB")
            final_img.save(buf, format="JPEG", quality=95)
            mime, ext = "image/jpeg", "jpg"
        
        st.download_button(
            label="Download Result",
            data=buf.getvalue(),
            file_name=f"processed.{ext}",
            mime=mime,
            use_container_width=True
        )

else:
    st.info("Upload an image to start processing.")