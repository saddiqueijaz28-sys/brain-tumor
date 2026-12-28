
import streamlit as st
import os
from PIL import Image

st.title("Brain Tumor Detection")

dataset_path = "Training"

if not os.path.exists(dataset_path):
    st.error("Dataset folder not found.")
    st.info("Please upload your MRI dataset to your project storage.")
    st.stop()

st.success("Dataset loaded successfully!")

classes = os.listdir(dataset_path)

for class_name in classes:
    folder = os.path.join(dataset_path, class_name)

    if os.path.isdir(folder):
        images = [
            f for f in os.listdir(folder)
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ]

        st.write(f"{class_name}: {len(images)} images")

