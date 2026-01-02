# Basketball Talent Detection Project Report

## 1. Introduction
Talent identification in sports is a critical factor in athlete development.
This project presents an AI-based system for basketball talent detection using machine learning and computer vision.

## 2. Problem Definition
Choosing the correct basketball position is often subjective.
The goal of this project is to design an intelligent system that recommends a suitable position based on physical attributes.

## 3. Dataset Description
The dataset is a CSV file containing real basketball player data.
Each record includes age, height, weight, and playing position.

## 4. Methodology
A Decision Tree Classifier was trained using age, height, and weight as features.
Label encoding was applied to the target variable.

An optional pose detection module analyzes body landmarks from uploaded images.

## 5. Implementation
The project was implemented in Python and executed in Google Colab.
Gradio was used to create a simple and interactive user interface.

## 6. Results
The system successfully predicts suitable basketball positions.
Pose detection improves decision confidence when an image is provided.

## 7. Conclusion
This project demonstrates the application of AI techniques in sports talent identification.
The system is modular and can be extended to video analysis and match prediction.
