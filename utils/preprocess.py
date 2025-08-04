
import pandas as pd

def preprocess_input(gender, married, dependents, education, self_employed,
                     applicant_income, coapplicant_income, loan_amount,
                     loan_term, credit_history, property_area):
    input_dict = {
        'Gender': [gender],
        'Married': [married],
        'Dependents': [dependents],
        'Education': [education],
        'Self_Employed': [self_employed],
        'ApplicantIncome': [applicant_income],
        'CoapplicantIncome': [coapplicant_income],
        'LoanAmount': [loan_amount],
        'Loan_Amount_Term': [loan_term],
        'Credit_History': [credit_history],
        'Property_Area': [property_area]
    }
    input_df = pd.DataFrame(input_dict)

    # Encode categorical variables like training (simplified)
    input_df.replace({'3+': 3, 'Yes': 1, 'No': 0, 'Male': 1, 'Female': 0,
                      'Graduate': 1, 'Not Graduate': 0,
                      'Urban': 2, 'Semiurban': 1, 'Rural': 0}, inplace=True)

    return input_df
