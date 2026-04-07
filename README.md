# ML-Based Blood Donation and Tracking System

## Overview
This project presents an intelligent blood donation management system that
leverages machine learning techniques to predict donor eligibility and forecast
blood demand in healthcare environments.

The system aims to improve emergency blood availability by enabling data-driven
decision support for hospitals and blood banks.

## Motivation
Blood shortages during emergencies remain a major challenge due to unpredictable
demand and lack of real-time donor information. Traditional systems are largely
manual and reactive. This project addresses these challenges by introducing
predictive analytics and intelligent donor matching.

## Features
- Donor registration and management
- Machine learning-based donor eligibility prediction
- Blood demand forecasting using time-series models
- Synthetic dataset generation to ensure data privacy
- RESTful backend APIs using FastAPI

## Project Structure
blood-donation-ml/
├── backend/ # FastAPI backend
├── ml/ # Machine learning models
├── data/ # Synthetic datasets
├── diagrams/ # Architecture diagrams
└── README.md

## Technologies Used
- Python 3
- FastAPI
- Pandas
- Scikit-learn
- Prophet (for time-series forecasting)
- SQLite

## Dataset
The project uses a synthetically generated dataset to simulate donor demographics
and donation behavior. No real personal or medical data is used, ensuring privacy
and ethical compliance for academic research.

## How to Run the Project
1. Install dependencies:
   ```bash
   python -m pip install pandas scikit-learn fastapi uvicorn matplotlib prophet
2. Generate synthetic dataset:

    python ml/dataset_generator.py
3. Start the backend server:

    uvicorn backend.main:app --reload
4. Access API documentation:

    http://127.0.0.1:8000/docs

Research Contribution

This project demonstrates the feasibility of applying machine learning techniques
for predictive analytics in healthcare resource management, particularly for
emergency blood supply optimization.

Limitations

Uses synthetic data instead of real hospital datasets

Evaluation is limited to simulated scenarios

Methodology section

A Random Forest classifier was trained on a synthetically generated dataset. Controlled label noise was introduced to simulate real-world uncertainty in donor eligibility assessment.

Results section

The eligibility prediction model achieved an accuracy of 85%, demonstrating reliable predictive performance while accounting for data variability.

Discussion section

The obtained results indicate that the model generalizes well despite the presence of noise, making it suitable for decision-support in healthcare systems.

Future Work

Integration with real hospital databases

Deployment on cloud infrastructure

Advanced deep learning models

Mobile application integration

Secure authentication and authorization

Authors

Aman Yadav,Satyam kumar
B.Tech – Computer Science