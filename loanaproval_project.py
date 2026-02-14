# Sample applicant data
applicant1 = {
    'name': 'sobha',
    'age': 35,
    'income': 40000,
    'credit_score': 700,
    'employed': True,
    'existing_loan': 1
}
applicant2 = {
    'name': 'raj',
    'age': 20,
    'income': 50000,
    'credit_score': 500,
    'employed': True,
    'existing_loan': 0
}
applicant3 =  {
    'name': 'anusha',
    'age': 40,
    'income': 110000,
    'credit_score': 700,
    'employed': False,
    'existing_loan': 3
}

def check_loan_approval(applicant1):
    name = applicant1['name']
    age = applicant1['age']
    income = applicant1['income']
    credit_score = applicant1['credit_score']
    employed = applicant1['employed']
    existing_loan = applicant1['existing_loan']
    print(f"evaluating {name}")
    if age > 21 and age < 65:
        if income > 30000 and credit_score > 650 and employed == True and existing_loan <= 2:
            print("loan approval")
        elif credit_score >= 750 and income > 30000 and employed == True and existing_loan <= 2:
             print("waive employment requirement")
        elif(income > 100000 and credit_score > 650 and existing_loan <= 3):
             print("4th loan approval due more income")
        else:
             print("Conditions not matched")     

    else:
            print("Not approval")
                

    
check_loan_approval(applicant1)
check_loan_approval(applicant2)
check_loan_approval(applicant3)
