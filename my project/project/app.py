from flask import Flask, render_template, request, jsonify
from calculator import EdTechCalculator, StudentPredictor
import os

app = Flask(__name__)

# Initialize Predictor
predictor = StudentPredictor()
dataset_path = os.path.join(os.path.dirname(__file__), 'dataset.csv')
if os.path.exists(dataset_path):
    predictor.train(dataset_path)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        math = float(request.form.get('math', 0))
        science = float(request.form.get('science', 0))
        english = float(request.form.get('english', 0))
        history = float(request.form.get('history', 0))
        
        marks = [math, science, english, history]
        calc = EdTechCalculator()
        
        total = calc.calculate_total(marks)
        percentage = calc.calculate_percentage(marks)
        gpa = calc.calculate_gpa(percentage)
        
        status = "N/A"
        if predictor.is_trained:
            status = predictor.predict_status(math, science, english, history)
            
        return jsonify({
            'total': total,
            'percentage': round(percentage, 2),
            'gpa': gpa,
            'status': status
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
