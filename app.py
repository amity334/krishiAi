
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="KRISHI AI | Smart Farming",
    page_icon="🌱",
    layout="wide"
)

# Modern green theme
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071c16, #102d22);
    color: #f0f7ef;
}
header {visibility: hidden;}
footer {visibility: hidden;}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.hero {
    background: linear-gradient(120deg, #174b32, #28794a);
    padding: 38px;
    border-radius: 22px;
    border: 1px solid #438b5e;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 5px;
}

.hero p {
    color: #d8f5df;
    font-size: 17px;
}

.card {
    background: #153629;
    border: 1px solid #315b43;
    border-radius: 17px;
    padding: 22px;
    min-height: 145px;
    margin-bottom: 12px;
}

.card h3 {color: #b7f28c;}
.card p {color: #d4e7d9;}

div[data-baseweb="select"] > div {
    background-color: #193d2d;
    border-color: #477c56;
}

.stButton button {
    background: #a4e66b;
    color: #10251a;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}

.stTabs [data-baseweb="tab"] {
    color: #d7f2df;
}

h1, h2, h3 {color: #d8f5df;}
</style>
""", unsafe_allow_html=True)

# Crop catalog
crop_groups = {
    "Cereals": [
        "Wheat", "Rice", "Maize", "Barley", "Oats",
        "Sorghum", "Pearl Millet", "Finger Millet", "Rye"
    ],
    "Vegetables": [
        "Tomato", "Potato", "Chilli", "Onion", "Brinjal",
        "Cabbage", "Cauliflower", "Okra", "Spinach",
        "Carrot", "Cucumber", "Pumpkin", "Broccoli", "Lettuce"
    ],
    "Fruits": [
        "Mango", "Banana", "Apple", "Grapes", "Papaya",
        "Orange", "Lemon", "Guava", "Pomegranate",
        "Peach", "Pear", "Pineapple", "Watermelon", "Strawberry"
    ],
    "Pulses": [
        "Chickpea", "Lentil", "Peas", "Soybean",
        "Kidney Bean", "Pigeon Pea", "Black Gram", "Green Gram"
    ],
    "Cash Crops": [
        "Cotton", "Sugarcane", "Coffee", "Tea", "Cocoa", "Jute"
    ],
    "Oilseeds": [
        "Mustard", "Sunflower", "Groundnut",
        "Sesame", "Rapeseed", "Castor"
    ],
    "Other Crops": [
        "Cassava", "Sweet Potato", "Tobacco", "Rubber", "Vanilla"
    ]
}

# Hero section
st.markdown("""
<div class="hero">
    <p>🌍 SMART AGRICULTURE • AI INNOVATION</p>
    <h1>🌱 KRISHI AI</h1>
    <h3>Har Kisan Ka Smart Saathi</h3>
    <p>
        Empowering farmers with intelligent technology.
        Building a smarter and healthier agricultural future.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 🚜 Your Smart Farming Dashboard")

# Navigation
tab1, tab2, tab3, tab4 = st.tabs([
    "🏡 Home",
    "🔬 Disease Scanner",
    "🌾 Farming Tips",
    "ℹ️ About"
])

with tab1:
    st.markdown("### 🌿 Explore Your Crops")

    col1, col2 = st.columns(2)

    with col1:
        category = st.selectbox(
            "🌾 Select Crop Category",
            list(crop_groups.keys())
        )

    with col2:
        crop = st.selectbox(
            "🌱 Select Your Crop",
            crop_groups[category]
        )

    st.success(f"Selected Crop: {crop}")

    st.markdown("### ✨ What KRISHI AI aims to provide")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="card">
        <h3>🔬 Disease Detection</h3>
        <p>AI-powered plant leaf analysis and disease identification.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
        <h3>🌿 Crop Guidance</h3>
        <p>Helpful crop care and preventive farming information.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="card">
        <h3>🎙️ Voice Assistant</h3>
        <p>Future multilingual voice support for farmers.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "AI disease model training is in progress. "
        "Crop names in this catalog do not mean they are "
        "currently supported by a trained detection model."
    )

with tab2:
    st.markdown("## 🔬 Crop Disease Scanner")
    st.write("Upload a clear photograph of your plant leaf.")

    uploaded_file = st.file_uploader(
        "📸 Upload Leaf Photograph",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Uploaded Leaf Image",
                 use_container_width=True)

        st.warning(
            "Disease prediction is not active yet. "
            "The trained AI model will be connected in a future update. "
            "No disease result is being generated currently."
        )
    else:
        st.info("Upload a leaf photograph to preview it here.")

with tab3:
    st.markdown("## 🌾 Smart Farming Tips")

    tips = [
        ("💧 Water Management",
         "Water crops according to their growth stage, soil moisture and local weather."),
        ("🌱 Soil Health",
         "Use soil testing to understand nutrient requirements."),
        ("🔍 Regular Monitoring",
         "Inspect leaves and stems regularly for unusual changes."),
        ("🌿 Preventive Care",
         "Maintain field hygiene and use locally recommended integrated pest management practices.")
    ]

    for title, description in tips:
        st.markdown(
            f'<div class="card"><h3>{title}</h3>'
            f'<p>{description}</p></div>',
            unsafe_allow_html=True
        )

    st.caption(
        "For disease-specific treatment, consult a qualified "
        "local agricultural expert."
    )

with tab4:
    st.markdown("## 🌍 About KRISHI AI")

    st.markdown("""
    **KRISHI AI – Har Kisan Ka Smart Saathi**

    Our mission is to make modern AI technology accessible
    to farmers around the world.

    **Technology Stack**
    - Python
    - Streamlit
    - PyTorch
    - TorchVision
    - MobileNetV2 (planned disease classification model)

    **Our Vision**
    - Multilingual farming support
    - Trained crop disease detection
    - Voice assistance
    - Farming chatbot
    - Future offline AI functionality
    """)

    st.success("Building a smarter future for agriculture 🌱")

st.markdown("---")
st.markdown(
    "<center>🌱 KRISHI AI | Har Kisan Ka Smart Saathi</center>",
    unsafe_allow_html=True
)
