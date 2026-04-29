import csv
import random
import matplotlib.pyplot as plt

def generate_dataset():
    records = []
    for i in range(1, 1001):
        math = random.randint(20, 100)
        science = random.randint(20, 100)
        english = random.randint(20, 100)
        history = random.randint(20, 100)
        
        total = math + science + english + history
        percent = total / 4.0
        
        # Simple rule: if percentage >= 40, pass, else fail
        status = 1 if percent >= 40 else 0
        
        records.append([i, math, science, english, history, total, percent, status])
    
    with open('dataset.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Student_ID', 'Math', 'Science', 'English', 'History', 'Total', 'Percentage', 'Status'])
        writer.writerows(records)
    print("dataset.csv generated with 1000 records!")
    return records

def create_charts(records):
    statuses = [r[7] for r in records]
    passes = sum(statuses)
    fails = len(statuses) - passes
    
    plt.figure(figsize=(6,6))
    plt.pie([passes, fails], labels=['Pass', 'Fail'], autopct='%1.1f%%', colors=['#4CAF50', '#F44336'])
    plt.title('Pass vs Fail Ratio')
    plt.savefig('pass_fail_chart.png')
    plt.close()
    
    percentages = [r[6] for r in records]
    plt.figure(figsize=(8,5))
    plt.hist(percentages, bins=20, color='skyblue', edgecolor='black')
    plt.title('Marks Distribution (Percentage)')
    plt.xlabel('Percentage')
    plt.ylabel('Number of Students')
    plt.savefig('marks_distribution.png')
    plt.close()
    print("Charts generated: pass_fail_chart.png, marks_distribution.png")

if __name__ == "__main__":
    data = generate_dataset()
    create_charts(data)
