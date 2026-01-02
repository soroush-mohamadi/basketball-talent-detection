# Basketball Talent Detection 🏀

## Overview
This project is an AI-based basketball talent identification system developed as a university final project.
The system analyzes age, height, and weight, and optionally an uploaded image, to recommend the most suitable basketball position.

## Features
- Uses a real Iranian CSV dataset
- Machine Learning based recommendation
- Optional Pose Detection using MediaPipe
- Lightweight and fast
- Implemented in Google Colab with Gradio UI

## Project Structure


## Dataset
The dataset includes:
- age
- height (cm)
- weight (kg)
- position (PG, SG, SF, PF, C)

## Model
A Decision Tree Classifier is used due to its simplicity, speed, and interpretability.

## How to Run
Install dependencies:
pip install -r requirements.txt

Run the app:
python app.py

## Future Work
- Video-based pose analysis
- Match outcome prediction
- Performance scoring

## Reports
- 📄 English Report: report_en.md
- 📄 گزارش فارسی: report_fa.md
