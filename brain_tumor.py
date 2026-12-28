
# Download Brain Tumor MRI Dataset
# Dataset: Masoud Nickparvar - Kaggle



import os
import streamlit as st

st.title("Brain Tumor Detection")

# Check dataset folders
possible_paths = [
    "Training",
    "brain-tumor/Training",
    "data/Training",
    "Brain-Tumor-MRI-Dataset/Training"
]

dataset_path = None

for path in possible_paths:
    if os.path.isdir(path):
        dataset_path = path
        break

if dataset_path is None:
    st.error("Training dataset folder not found!")

    st.write("Current working directory:", os.getcwd())
    st.write("Available files:", os.listdir("."))

    st.stop()

st.success("Training dataset found!")

for class_name in os.listdir(dataset_path):
    class_path = os.path.join(dataset_path, class_name)

    if os.path.isdir(class_path):
        images = [
            f for f in os.listdir(class_path)
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ]

        st.write(f"{class_name}: {len(images)} images")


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
