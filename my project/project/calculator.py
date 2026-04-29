# EdTech Calculator and AI logic
import os
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

class EdTechCalculator:
    @staticmethod
    def calculate_total(marks):
        """Calculate total marks from a list of marks."""
        return sum(marks)
    
    @staticmethod
    def calculate_percentage(marks):
        """Calculate percentage based on 100 marks per subject."""
        if not marks:
            return 0
        return sum(marks) / len(marks)
    
    @staticmethod
    def calculate_gpa(percentage):
        """Simple GPA calculation based on percentage."""
        if percentage >= 90: return 4.0
        if percentage >= 80: return 3.5
        if percentage >= 70: return 3.0
        if percentage >= 60: return 2.5
        if percentage >= 50: return 2.0
        if percentage >= 40: return 1.5
        return 0.0

class StudentPredictor:
    def __init__(self):
        self.model = DecisionTreeClassifier(max_depth=3)
        self.is_trained = False
        
    def train(self, csv_path='dataset.csv'):
        """Train the model using the generated dataset."""
        if not os.path.exists(csv_path):
            raise FileNotFoundError(f"{csv_path} not found. Please generate the dataset first.")
            
        df = pd.read_csv(csv_path)
        # Features: Math, Science, English, History
        X = df[['Math', 'Science', 'English', 'History']]
        # Target: Status (1 = Pass, 0 = Fail)
        y = df['Status']
        
        self.model.fit(X, y)
        self.is_trained = True
        
    def predict_status(self, math, science, english, history):
        """Predict Pass/Fail status for a new student based on their marks."""
        if not self.is_trained:
            raise Exception("Model is not trained yet.")
            
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            prediction = self.model.predict([[math, science, english, history]])
            
        return "Pass" if prediction[0] == 1 else "Fail"

if __name__ == "__main__":
    calc = EdTechCalculator()
    marks = [85, 90, 78, 88]
    total = calc.calculate_total(marks)
    percent = calc.calculate_percentage(marks)
    gpa = calc.calculate_gpa(percent)
    print(f"Marks: {marks}")
    print(f"Total: {total}, Percentage: {percent}%, GPA: {gpa}")
    
    # Try the AI model if dataset exists
    if os.path.exists('dataset.csv'):
        predictor = StudentPredictor()
        predictor.train('dataset.csv')
        status = predictor.predict_status(marks[0], marks[1], marks[2], marks[3])
        print(f"AI Predicted Status: {status}")
    else:
        print("dataset.csv not found. Run generate_data.py to train the AI model.")
