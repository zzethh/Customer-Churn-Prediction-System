# Customer Churn Prediction

## Note: For Dataset, No manual download needed — the dataset auto-downloads during execution ( Through Drive Link ); only customers.csv is required for app.py.

## 1. File Structure
```
Churn Prediction/
├── Code/
│   ├── app.py        # Streamlit web application
│   ├── EDA.ipynb    # Data exploration notebook
│   └── main.ipynb   # Model training notebook
│   └── optimized_rf_churn_model.pkl  # Generated model file
├── customers.csv    # Customer database
└── requirements.txt # Required packages
```

## Required Files for Web App
1. **Model File** (`optimized_rf_churn_model.pkl`):
   - Must be in Code/ folder
   - Generated after running main.ipynb
   - Required for predictions

2. **Customer Database** (`customers.csv`):
   - Contains columns:
     - CustomerID, Name, Age, Gender
     - Tenure, Usage Frequency
     - Support Calls, Payment Delay
     - Subscription Type, Contract Length
     - Total Spend, Last Interaction
   - Auto-creates if not exists

## 2. Project Setup
1. Install Python 3.8 or higher
2. Create virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate environment:
   ```bash
   .\venv\Scripts\activate    
   source venv/bin/activate  
   ```
4. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

## 3. Running the Project
Follow these steps in sequence:

1. First, analyze the data:
   ```bash
   jupyter notebook Code/EDA.ipynb
   ```

2. Then, train the model:
   ```bash
   jupyter notebook Code/main.ipynb
   ```
   - Run all cells to generate the model
   - This creates optimized_rf_churn_model.pkl

3. Finally, start the web app:
   ```bash
   streamlit run Code/app.py
   ```
   - App starts at http://localhost:8501
   - Features available:
     - Add new customer records
     - View existing customers
     - Predict churn probability
     - Visualize customer data

   If you get errors:
   - Check if model file exists in Code/ folder
   - Verify customers.csv is accessible
   - Ensure all required packages are installed

## 4. Additional Info
- Python version: 3.8+
- Key packages: streamlit, scikit-learn, pandas
- Model: Random Forest Classifier
- Data: customer database with features like age, usage, etc.