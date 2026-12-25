
# Real-Time Intelligent Surveillance System

AI-powered surveillance system for suspicious
activity detection using video analysis and
machine learning.

## Internship Progress

### Week 01 – Dataset Collection and Preparation

- Collected labeled surveillance video clips.
- Organized videos into event categories.
- Prepared video metadata.
- Defined event annotation intervals.
- Documented camera identifiers.
- Reviewed dataset privacy and permissions.
- Prepared dataset verification records.

## Technologies
- Python
- OpenCV
- Pandas
- Streamlit
- Machine Learning

## Project Status
Week 01 Completed.

# Week 2 – Video Preprocessing and Frame Extraction

## Project Name
Real-Time Intelligent Surveillance System for Suspicious Activity Detection

## 1. Week 2 Objective

The main objective of Week 2 is to preprocess surveillance videos and prepare them for deep learning models.

This includes frame extraction, video clip generation, image resizing, lighting normalization, timestamp recording and metadata generation.

## 2. Dataset Information

The dataset contains 1,020 surveillance videos collected from DCSASS and Hugging Face.

### Dataset Categories

| Event ID | Category |
|----------|----------|
| E01 | Normal Activity |
| E02 | Theft / Shoplifting |
| E03 | Fighting / Physical Assault |
| E04 | Robbery |
| E05 | Vandalism |
| E06 | Burglary / Break-in |

## 3. Dataset Splitting

The dataset is divided into three parts:

- Training Dataset (70%)
- Validation Dataset (15%)
- Testing Dataset (15%)

| Category | Train | Validation | Test | Total |
|----------|------:|-----------:|-----:|------:|
| Normal | 227 | 49 | 49 | 325 |
| Shoplifting | 136 | 29 | 30 | 195 |
| Fighting | 105 | 22 | 23 | 150 |
| Robbery | 105 | 22 | 23 | 150 |
| Vandalism | 70 | 15 | 15 | 100 |
| Burglary | 70 | 15 | 15 | 100 |
| **Total** | **713** | **152** | **155** | **1020** |

### Purpose of Dataset Splitting

- **Training:** Used to train the deep learning model.
- **Validation:** Used to evaluate and tune the model during development.
- **Testing:** Used to evaluate the final model on unseen data.

## 4. Tools and Technologies

- Python
- OpenCV (cv2)
- NumPy
- Pandas
- Matplotlib
- Jupyter Notebook
- tqdm

## 5. Preprocessing Configuration

| Parameter | Value |
|-----------|-------|
| Target FPS | 5 FPS |
| Image Size | 320 × 320 |
| Clip Duration | 5 seconds |
| Lighting Normalization | CLAHE |
| CLAHE Clip Limit | 2.0 |
| CLAHE Tile Grid Size | 8 × 8 |
| Frame Format | JPG |
| Clip Format | MP4 |

## 6. Work Completed in Week 2

### 6.1 Video Information Extraction

- Read videos using OpenCV.
- Extract original FPS.
- Calculate total frames and duration.
- Check video resolution.

### 6.2 Frame Extraction

- Extract up to 5 frames per second.
- Save frames in JPG format.
- Record frame numbers and timestamps.
- Maintain the original temporal order.

### 6.3 Image Resizing with Padding

- Resize frames to 320 × 320 pixels.
- Maintain the original aspect ratio.
- Add black padding where required.
- Prevent image distortion.

### 6.4 Lighting Normalization

Compared lighting enhancement techniques:

- Original Image
- Histogram Equalization
- CLAHE
- Gamma Correction

CLAHE was selected for the preprocessing pipeline to improve local contrast while preserving image colors as much as possible.

### 6.5 Video Clip Extraction

- Generate 5-second video clips.
- Save processed clips in MP4 format.
- Maintain frame order.
- Record clip start and end timestamps.

### 6.6 Batch Video Preprocessing

- Process videos automatically using loops.
- Extract original and processed frames.
- Generate video clips.
- Handle processing errors.
- Save progress after each video.

### 6.7 Metadata Generation

Generated metadata includes:

- Video name
- Video path
- Dataset split
- Category
- Original frame count
- Extracted frame count
- Total clips
- Clip path
- Start and end timestamps
- Failed video details

### 6.8 Visual Verification

- Compare original and preprocessed frames.
- Display images using Matplotlib.
- Check image quality and contrast.
- Verify the effect of CLAHE.

## 7. Preprocessing Workflow

```text
Raw Surveillance Videos
          |
          v
Train / Validation / Test
          |
          v
Video Property Extraction
          |
          v
Frame Extraction (5 FPS)
          |
          v
Resize with Padding (320 × 320)
          |
          v
Lighting Normalization (CLAHE)
          |
          v
5-Second Clip Generation
          |
          v
Metadata Generation
          |
          v
Verification and Validation
          |
          v
Deep Learning Ready Dataset
```

## 8. Project Folder Structure

```text
Real_Time_Intelligent_Surveillance_System/
│
├── datasets/
│   ├── Train/
│   ├── Validation/
│   └── Test/
│
├── extracted_frames/
│   ├── Train/
│   ├── Validation/
│   └── Test/
│
├── extracted_clips/
│   ├── Train/
│   ├── Validation/
│   └── Test/
│
├── processed/
│   ├── Train/
│   ├── Validation/
│   └── Test/
│
├── notebooks/
│   └── Week_2_Preprocessing.ipynb
│
├── documentation/
│   └── week_2_documentation/
│       ├── lighting_comparison.xlsx
│       ├── video_processing_metadata.csv
│       ├── clip_metadata.csv
│       ├── failed_videos.csv
│       ├── processing_config
│       └── split_summary
│
└── README.md
```

Each dataset split contains the six event categories.

## 9. OpenCV Functions Used

| Function | Purpose |
|----------|---------|
| VideoCapture() | Read video files |
| cap.read() | Read individual frames |
| cap.get() | Get video properties |
| cv2.resize() | Resize images |
| cv2.copyMakeBorder() | Add black padding |
| cv2.cvtColor() | Convert color space |
| cv2.split() | Separate color channels |
| cv2.createCLAHE() | Create CLAHE object |
| cv2.merge() | Merge color channels |
| cv2.imwrite() | Save images |
| cv2.VideoWriter() | Create video clips |
| cap.release() | Release video resources |

## 10. Installation

Install the required Python libraries:

```bash
pip install opencv-python numpy pandas matplotlib tqdm jupyter
```

## 11. How to Run

1. Clone the GitHub repository.
2. Arrange the dataset into Train, Validation and Test folders.
3. Update dataset and output folder paths in the notebook.
4. Install the required libraries.
5. Open Jupyter Notebook.

```bash
jupyter notebook
```

6. Run the preprocessing notebook from top to bottom.
7. Test the pipeline using sample videos.
8. Run batch preprocessing for the complete dataset.
9. Verify generated frames, clips and metadata.

## 12. Output Generated

- Original extracted frames
- Preprocessed frames
- Five-second video clips
- Video processing metadata
- Clip metadata
- Failed video records
- Original vs. preprocessed frame comparison

## 13. Dataset Privacy

- No face recognition or personal identification is performed.
- Dataset sources and privacy checks are documented.
- Original dataset files are not uploaded to GitHub.
- Only permitted documentation, notebooks and sample outputs should be shared.

## 14. Week 2 Outcome

The video preprocessing pipeline prepares surveillance videos for future deep learning model development.

The pipeline supports:

- Consistent frame extraction.
- Standard image dimensions.
- Improved local contrast.
- Temporal information preservation.
- Organized Train, Validation and Test datasets.
- Metadata generation and error tracking.


---

**Project Domain:** Artificial Intelligence and Machine Learning

**Internship:** BrainyBeam Info-Tech Pvt. Ltd.

**Project:** Real-Time Intelligent Surveillance System for Suspicious Activity Detection