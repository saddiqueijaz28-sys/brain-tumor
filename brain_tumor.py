
# Download Brain Tumor MRI Dataset
# Dataset: Masoud Nickparvar - Kaggle


import os
import streamlit as st

dataset_path = "Training"

if os.path.exists(dataset_path):
    st.success("Dataset found!")

    classes = os.listdir(dataset_path)

    for class_name in classes:
        folder = os.path.join(dataset_path, class_name)

        if os.path.isdir(folder):
            st.write(
                class_name,
                len(os.listdir(folder)),
                "images"
            )
else:
    st.error("Training dataset folder not found!")



print("Downloading Brain Tumor MRI Dataset...")

dataset_path = kagglehub.dataset_download(
    "masoudnickparvar/brain-tumor-mri-dataset"
)

print("\nDownload completed!")
print("Dataset location:", dataset_path)

print("\nDataset folders:")

for folder in os.listdir(dataset_path):
    full_path = os.path.join(dataset_path, folder)

    if os.path.isdir(full_path):
        print(f"\n{folder}")

        for class_name in os.listdir(full_path):
            class_path = os.path.join(full_path, class_name)

            if os.path.isdir(class_path):
                count = len([
                    f for f in os.listdir(class_path)
                    if os.path.isfile(os.path.join(class_path, f))
                ])
                print(f"  {class_name}: {count} images")
