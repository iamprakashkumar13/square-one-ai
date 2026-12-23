# Square One — IITG.ai Recruitment Challenge

## Participant Details

- Name: PRAKASH KUMAR
- Roll Number: 260107057

## Task 1: Chess Elo Rating Prediction

The objective is to predict the Elo ratings of both White
and Black players using chess move sequences and game metadata.

## Methodology

- Exploratory data analysis and anomaly detection.
- Data cleaning, duplicate removal and rating sanitization.
- Normalization of game results and time controls.
- Chess feature engineering using UCI and SAN move sequences.
- Opening patterns, piece development, captures, castling,
  material balance and game-phase analysis.
- Machine learning models and ensemble techniques.
- Group-based cross-validation to prevent data leakage.
- Model evaluation using Mean Absolute Error (MAE).

## Repository Structure

    task1/
    ├── solution.ipynb
    ├── submission.csv
    └── requirements.txt

## Evaluation

The submission contains 14,732 Elo predictions for
7,366 test games.

## Reproducibility

Install the required Python libraries from requirements.txt
and execute solution.ipynb in a Kaggle notebook with the
competition dataset attached.
