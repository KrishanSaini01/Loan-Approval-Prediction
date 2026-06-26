# Loan Approval Prediction

This project is a Machine Learning-based web application that predicts whether a loan application is likely to be approved based on the applicant's financial and personal details. The model is trained on historical loan application data and provides quick and accurate predictions to assist in the loan approval process.

## Features

* Predicts loan approval status instantly.
* Simple and user-friendly web interface.
* Machine Learning model trained using Scikit-learn.
* Supports multiple applicant details for prediction.
* Fast and reliable loan approval estimation.

## Technologies Used

* Python
* Flask
* Pandas
* NumPy
* Scikit-learn
* Joblib
* HTML
* CSS

## Input Parameters

* Applicant Income
* Coapplicant Income
* Loan Amount
* Credit History

## Output

* Loan Approval Status (Approved / Rejected)

## Project Structure

```text
Loan-Approval-Prediction/
│── Data/
│   └── loan_approval.csv
│
│── Model/
│   └── loan_prediction_model.lb
│
│── static/
│   ├── css/
│       └──style.css
│── templates/
│   ├── index.html
│   ├── about.html
│   ├── history.html
│   ├── contact.html
│   └── project.html
│
│── app.py
│── requirements.txt
│── README.md
```

## How to Run

1. Clone the repository.
2. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```
3. Run the Flask application:

   ```bash
   python app.py
   ```
4. Open your browser and visit:

   ```
   http://127.0.0.1:5000/
   ```

## Author

**Krishan**
