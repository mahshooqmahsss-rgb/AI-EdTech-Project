# Viva Defense: Questions & Answers

This document prepares you for the academic Viva defense of your "AI-Enhanced CI/CD for EdTech Software" project. It covers technical, theoretical, and architectural questions your examiners might ask.

---

## 1. Project Architecture and CI/CD

**Q1: What is the primary purpose of your project?**
**Answer:** The primary purpose is to demonstrate how modern software development practices—specifically CI/CD (Continuous Integration/Continuous Deployment) and automated testing—can be integrated with an EdTech application that utilizes basic AI for predicting student outcomes.

**Q2: What is CI/CD and why did you use GitHub Actions?**
**Answer:** CI/CD stands for Continuous Integration and Continuous Deployment. It automates the testing and deployment process every time code is changed. I chose GitHub Actions because it integrates natively with GitHub repositories, uses simple YAML configurations (`ci.yml`), and provides a free, scalable runner (like `ubuntu-latest`) to test my Python code automatically on every push.

**Q3: Explain what happens when you push code to your repository.**
**Answer:** When code is pushed to the `main` branch, the GitHub Actions workflow triggers. It checks out the repository, sets up a Python 3.10 environment, installs necessary dependencies from `requirements.txt` (like pandas and scikit-learn), and finally runs `python -m unittest test_calculator.py`. If the tests pass, the pipeline succeeds.

**Q10: What is the difference between Unit Testing and Integration Testing in your project?**
**Answer:** In this project, Unit Testing involves testing individual methods in the `EdTechCalculator` class (like `calculate_gpa`) in isolation. Integration Testing would involve testing the flow between the Flask API and the `StudentPredictor` to ensure they work together to return a result. My `test_calculator.py` focuses on Unit Testing for logic and Mocking for external dependencies.

**Q11: How do you handle "Secrets" (like API keys) in a professional CI/CD pipeline?**
**Answer:** Although this project is open-source, in a professional environment, I would use **GitHub Secrets**. These are encrypted environment variables that can be accessed by the workflow but are never exposed in the source code or logs.

---

## 2. Python Code and Logic

**Q4: Can you explain the EdTechCalculator class?**
**Answer:** The `EdTechCalculator` contains static methods to calculate basic student metrics. `calculate_total` sums up the marks, `calculate_percentage` finds the average, and `calculate_gpa` uses a rule-based system (if/else statements) to map the percentage to a 4.0 GPA scale.

**Q5: Why did you use `unittest` instead of testing manually?**
**Answer:** Manual testing is prone to human error and doesn't scale. Using the `unittest` framework allows me to write test cases (like testing edge cases of 0 marks, or perfect marks) that can run automatically. This ensures that future changes to the calculator don't break existing functionality.

**Q12: What design patterns did you use in your Python code?**
**Answer:** I used the **Utility Pattern** for the `EdTechCalculator` (using `@staticmethod`) because these calculations are pure functions that don't depend on object state. For the `StudentPredictor`, I used a **Wrapper Pattern** around the Scikit-learn model to encapsulate the training and prediction logic.

**Q13: How does your code handle "ZeroDivisionError"?**
**Answer:** In the `calculate_percentage` method, I included a guard clause: `if not marks: return 0`. This prevents the program from crashing if an empty list is passed, which is a critical defensive programming practice.

---

## 3. Data Generation and AI Integration

**Q6: How did you create your dataset and why not use a real one?**
**Answer:** I wrote `generate_data.py` to synthetically create 1,000 student records with random scores in Math, Science, English, and History. I used synthetic data to avoid data privacy issues (FERPA/GDPR compliance) while still providing a robust dataset to train the AI model and generate visualizations (using `matplotlib`).

**Q7: What machine learning algorithm did you use and why?**
**Answer:** I used a `DecisionTreeClassifier` from `scikit-learn` with a `max_depth` of 3. I chose a Decision Tree because it is highly interpretable—meaning we can easily understand the rules it creates to classify a student as "Pass" or "Fail." The `max_depth` restriction prevents the model from overfitting to the synthetic data.

**Q8: How does the AI model integrate into the application?**
**Answer:** The `StudentPredictor` class loads the `dataset.csv`, trains the Decision Tree on the features (the four subject marks) and the target variable (Status: 1 for Pass, 0 for Fail). Once trained, the `predict_status` method takes new marks, feeds them into the trained model, and returns a real-time Pass/Fail prediction.

**Q14: What are "Features" and "Labels" in your AI model?**
**Answer:** The **Features** (X) are the input variables: Math, Science, English, and History scores. The **Label** (y) is the target variable: the "Status" column (Pass or Fail).

**Q15: How would you measure the "Accuracy" of your model?**
**Answer:** I would use an **Accuracy Score** (percentage of correct predictions) or a **Confusion Matrix** to see the balance between False Positives and False Negatives. Given that this is a classification task, a Confusion Matrix would tell us if the model is biased toward passing students.

---

## 4. DevOps and Scalability

**Q16: How would you scale this application to support 100,000 students?**
**Answer:** I would transition from a single Flask instance to a **Dockerized Microservice** architecture managed by **Kubernetes**. I would also move the data from a CSV file to a distributed database like **MongoDB** or **DynamoDB** and use a Load Balancer to distribute traffic.

**Q17: What is "Technical Debt" and did you encounter any in this project?**
**Answer:** Technical debt refers to shortcuts taken during development that require future rework. In this project, using a CSV file instead of a database is a form of technical debt—it's fast for a prototype but wouldn't scale for a production enterprise app.

**Q18: What is "Idempotency" in the context of your CI/CD pipeline?**
**Answer:** Idempotency means that running the pipeline multiple times with the same input should always produce the same result without side effects. My pipeline is idempotent because it creates a fresh environment for every run and doesn't mutate persistent state on the runner.

---

## 5. Potential Improvements

**Q9: If you had 6 more months, how would you improve this project?**
**Answer:** 
1. **Deployment:** I would add a Continuous Deployment (CD) step to deploy the calculator as a web application using Flask or FastAPI, hosted on Heroku or AWS.
2. **Advanced AI:** I would upgrade the AI model to predict exact GPA scores using Regression instead of just a binary Pass/Fail classification.
3. **Database:** Instead of a CSV file, I would integrate a relational database like PostgreSQL or SQLite to store and query student records efficiently.

**Q19: How would you handle model drift in a real-world scenario?**
**Answer:** Model drift occurs when the statistical properties of the target variable change over time. I would implement **Model Monitoring** to track prediction accuracy in production and trigger an automated retraining pipeline if accuracy falls below a certain threshold (e.g., 90%).
