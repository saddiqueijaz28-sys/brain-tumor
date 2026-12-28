
import os
import streamlit as st
import kagglehub

st.title("Brain Tumor Detection")

@st.cache_resource
def load_dataset():
    path = kagglehub.dataset_download(
        "masoudnickparvar/brain-tumor-mri-dataset"
    )
    return path

try:
    dataset_path = load_dataset()

    st.success("Dataset downloaded successfully!")

    training_path = os.path.join(dataset_path, "Training")

    if os.path.exists(training_path):
        for class_name in os.listdir(training_path):
            class_path = os.path.join(training_path, class_name)

            if os.path.isdir(class_path):
                images = os.listdir(class_path)
                st.write(
                    f"{class_name}: {len(images)} images"
                )
    else:
        st.error("Training folder not found in downloaded dataset.")

except Exception as e:
    st.error(f"Dataset error: {e}")
