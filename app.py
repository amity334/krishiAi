
import streamlit as st

# KRISHI AI - Worldwide Crop Catalog

crop_groups = {
    "Cereals": [
        "Wheat", "Rice", "Maize", "Barley",
        "Oats", "Sorghum", "Pearl Millet",
        "Finger Millet", "Rye"
    ],

    "Vegetables": [
        "Tomato", "Potato", "Chilli",
        "Onion", "Brinjal", "Cabbage",
        "Cauliflower", "Okra", "Spinach",
        "Carrot", "Cucumber", "Pumpkin",
        "Broccoli", "Lettuce"
    ],

    "Fruits": [
        "Mango", "Banana", "Apple", "Grapes",
        "Papaya", "Orange", "Lemon",
        "Guava", "Pomegranate", "Peach",
        "Pear", "Pineapple", "Watermelon",
        "Strawberry"
    ],

    "Pulses": [
        "Chickpea", "Lentil", "Peas",
        "Soybean", "Kidney Bean", "Pigeon Pea",
        "Black Gram", "Green Gram"
    ],

    "Cash Crops": [
        "Cotton", "Sugarcane", "Coffee",
        "Tea", "Cocoa", "Jute"
    ],

    "Oilseeds": [
        "Mustard", "Sunflower", "Groundnut",
        "Sesame", "Rapeseed", "Castor"
    ],

    "Other Crops": [
        "Cassava", "Sweet Potato", "Tobacco",
        "Rubber", "Vanilla"
    ]
}

category = st.selectbox(
    "🌾 Select Crop Category",
    list(crop_groups.keys())
)

crop = st.selectbox(
    "🌱 Select Your Crop",
    crop_groups[category]
)

st.success(f"Selected Crop: {crop}")



