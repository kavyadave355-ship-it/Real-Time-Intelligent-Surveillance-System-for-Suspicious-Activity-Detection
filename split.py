
import os
import shutil
from sklearn.model_selection import train_test_split

# Main dataset path
DATASET_PATH = r"E:\mca 4 project\Real_Time_Intelligent_Surveillance_System\datasets"

# Category folders
categories = {
    "E01_Normal": 325,
    "E02_Theft": 195,
    "E03_Fighting": 150,
    "E04_Robbery": 150,
    "E05_Vandalism": 100,
    "E06_Burglary": 100
}

extensions = (".mp4", ".avi", ".mov", ".mkv", ".dav")

splits = ["Train", "Validation", "Test"]

# Create destination folders
for split in splits:
    for category in categories:
        os.makedirs(
            os.path.join(DATASET_PATH, split, category),
            exist_ok=True
        )

# Split and copy videos
for category in categories:

    source_folder = os.path.join(DATASET_PATH, category)

    videos = [
        f for f in os.listdir(source_folder)
        if f.lower().endswith(extensions)
    ]

    if len(videos) != categories[category]:
        raise ValueError(
            f"{category}: Expected {categories[category]} videos, "
            f"but found {len(videos)}. Check the source folder."
        )

    # 70% training, 30% remaining
    train_videos, remaining = train_test_split(
        videos,
        test_size=0.30,
        random_state=42
    )

    # Divide remaining equally into validation and test
    validation_videos, test_videos = train_test_split(
        remaining,
        test_size=0.50,
        random_state=42
    )

    split_data = {
        "Train": train_videos,
        "Validation": validation_videos,
        "Test": test_videos
    }

    for split, files in split_data.items():

        destination = os.path.join(
            DATASET_PATH, split, category
        )

        for file in files:
            shutil.copy2(
                os.path.join(source_folder, file),
                os.path.join(destination, file)
            )

        print(category, split, len(files))

print("\nDataset splitting completed!")
print("Original category folders are unchanged.")
