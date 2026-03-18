# Real-Time EEG Intelligence System for ADHD Detection in Digital Learning Environments

## 📌 Project Overview
This project aims to detect student engagement levels in digital learning environments using Machine Learning and EEG-based features. It helps identify whether a student is Engaged or Not Engaged, which can support ADHD detection and improve learning outcomes.

## 🎯 Objective
- Analyze student behavioral and physiological data  
- Predict engagement level using ML models  
- Provide real-time prediction through a web application  

## 🧠 Features Used

### Behavioral Features
- Attention Level  
- Engagement Level  
- Inattention Duration  
- Reaction Time  
- Correct & Incorrect Responses  

### Physiological Features
- Heart Rate (bpm)  
- Eye Blink Rate  

### EEG Features
- Alpha Power  
- Beta Power  
- Theta Power  
- Delta Power  

### Task & Environment Features
- Task Type  
- Task Difficulty  
- Study Duration  
- Break Frequency & Duration  
- Motivation Level  
- Stress Level  
- Environmental Factors  
- Learning Style  

## 🤖 Machine Learning Models Used
- Random Forest Classifier  
- SGD Classifier  
- Convolutional Neural Network (CNN)  

## 📊 Model Performance
| Model            | Performance |
|------------------|------------|
| Random Forest    | High Accuracy |
| SGD Classifier   | Moderate |
| CNN              | Moderate |

## ⚙️ Technologies Used
- Python  
- Flask  
- Scikit-learn  
- TensorFlow / Keras  
- Pandas, NumPy  
- Matplotlib, Seaborn  

## 🚀 How It Works

### Step 1: Model Training (Google Colab)
- Data preprocessing  
- Model training  
- Model saving using Pickle (.pkl) and .h5  

### Step 2: Flask Web App
- User inputs data  
- Model predicts engagement  
- Output shown (Engaged / Not Engaged)  

## 📁 Project Structure

project/
│
├── app.py
├── rf_model.pkl
├── sgd_model.pkl
├── cnn_model.h5
├── encoders.pkl
├── model_training.ipynb
├── README.md
├── requirements.txt
│
├── templates/
│     ├── form.html
│     └── result.html

## ▶️ How to Run

pip install -r requirements.txt  
python app.py  

Open: http://127.0.0.1:5000/

## 💡 Applications
- ADHD detection  
- Smart learning systems  
- Student monitoring  

## 👨‍💻 Author
- Your Name
