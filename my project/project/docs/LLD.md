# Low-Level Design (LLD) - Enterprise AI-Enhanced EdTech Solution

## 1. Introduction
This Low-Level Design (LLD) document provides a granular view of the implementation details for the Enterprise AI-Enhanced EdTech Platform. It covers class structures, method-level logic, algorithm pseudocode, and data modeling.

---

## 2. Module Breakdown & Class Specifications

### 2.1 Core Logic Module (`calculator.py`)
This module contains the primary business logic. It is strictly decoupled from the Flask web framework to allow for CLI usage or integration into other frameworks.

#### Class: `EdTechCalculator`
-   **Responsibility**: Deterministic mathematical computations.
-   **Type**: Utility Class with Static Methods.
-   **Method: `calculate_total(marks: List[float]) -> float`**
    -   *Logic*: Summation of all elements in the marks array.
    -   *Validation*: Throws `TypeError` if input is not a list or contains non-numeric values.
-   **Method: `calculate_percentage(marks: List[float]) -> float`**
    -   *Logic*: `(Total Marks / Max Marks) * 100`.
    -   *Edge Case*: Returns `0` if list is empty to prevent `ZeroDivisionError`.
-   **Method: `calculate_gpa(percentage: float) -> float`**
    -   *Logic*: Conditional mapping based on percentage tiers.
    -   *Algorithm*: 
        ```python
        IF percent >= 90 THEN 4.0
        ELSE IF percent >= 80 THEN 3.5
        ELSE IF percent >= 70 THEN 3.0
        ...
        ELSE 0.0
        ```

#### Class: `StudentPredictor`
-   **Responsibility**: Machine Learning model lifecycle management (Training & Inference).
-   **State**: 
    -   `model`: Instance of `sklearn.tree.DecisionTreeClassifier`.
    -   `is_trained`: Boolean flag.
-   **Method: `train(csv_path: str)`**
    -   *Logic*: 
        1. Read CSV using `pandas.read_csv`.
        2. Feature selection: `Math, Science, English, History`.
        3. Target selection: `Status`.
        4. Fit model using `gini` impurity.
-   **Method: `predict_status(m, s, e, h) -> str`**
    -   *Logic*: Uses `model.predict()` after validating `is_trained`.
    -   *Inference Time*: < 5ms.

---

## 3. Algorithm Details

### 3.1 AI Prediction Logic (Decision Tree)
The system utilizes a Decision Tree Classifier. The decision boundary is determined by finding the feature that best splits the student data into "Pass" and "Fail" categories.
-   **Split Criterion**: Gini Impurity.
-   **Max Depth**: 3 (to prevent overfitting on the synthetic dataset).
-   **Complexity**: `O(n_features * n_samples * log(n_samples))` for training.

### 3.2 Data Synthesis Algorithm (`generate_data.py`)
Used for generating the 1000-record benchmark dataset.
-   **Randomization**: `numpy.random.randint(30, 100)`.
-   **Labeling Logic**: 
    -   `Average >= 40`: Status = 1 (Pass).
    -   `Average < 40`: Status = 0 (Fail).

---

## 4. Sequence Diagrams (Detail View)

### 4.1 Data Flow: Student Calculation Request
```mermaid
sequenceDiagram
    participant UI as Frontend (Dashboard)
    participant Flask as Flask Controller (app.py)
    participant Calc as EdTechCalculator (Logic)
    participant AI as StudentPredictor (AI)
    participant CSV as CSV Data Store

    Note over UI, CSV: Request Initiation
    UI->>Flask: POST /calculate {marks}
    
    Note over Flask: Validation Layer
    Flask->>Flask: Sanitize Input (Float conversion)
    
    Note over Flask, Calc: Logic Execution
    Flask->>Calc: calculate_total(marks)
    Calc-->>Flask: total_marks
    Flask->>Calc: calculate_percentage(marks)
    Calc-->>Flask: percentage
    Flask->>Calc: calculate_gpa(percentage)
    Calc-->>Flask: gpa

    Note over Flask, AI: Predictive Layer
    Flask->>AI: predict_status(marks)
    AI->>AI: Check is_trained
    AI-->>Flask: "Pass" / "Fail"
    
    Note over Flask, UI: Response Layer
    Flask-->>UI: 200 OK {JSON_DATA}
    UI->>UI: DOM Update (Success Animation)
```

---

## 5. API & Interface Specifications

### 5.1 REST API: `/calculate` (Endpoint)
| Property | Value |
| :--- | :--- |
| **Method** | POST |
| **Auth** | None (Public Beta) |
| **Payload Type** | JSON |

**Request Schema**:
```json
{
  "math": "number (0-100)",
  "science": "number (0-100)",
  "english": "number (0-100)",
  "history": "number (0-100)"
}
```

**Success Response (200 OK)**:
```json
{
  "total": 350.0,
  "percentage": 87.5,
  "gpa": 3.5,
  "status": "Pass",
  "timestamp": "ISO-8601"
}
```

---

## 6. Error Handling & Exception Management
A centralized error handling strategy is implemented using Python's `try-except` blocks and Flask's `error_handler`.

| Exception Type | Trigger Source | Response Code | Message |
| :--- | :--- | :--- | :--- |
| `ValueError` | Input Sanitization | 400 | "Invalid numeric value in marks" |
| `FileNotFoundError` | AI Model Training | 500 | "Dataset missing: please run generate_data.py" |
| `KeyError` | Missing JSON Field | 400 | "Required mark field missing" |
| `Exception` | Generic System Failure | 500 | "Internal Server Error - Contact Support" |

---

## 7. Database & Data Modeling
### 7.1 Logical Data Model (CSV Schema)
Even as a CSV, the data follows a strict schema for relational compatibility.

| Column | Type | Nullable | Description |
| :--- | :--- | :--- | :--- |
| `Student_ID` | String | No | Unique identifier for the record. |
| `Math` | Float | No | Math score out of 100. |
| `Science` | Float | No | Science score out of 100. |
| `English` | Float | No | English score out of 100. |
| `History` | Float | No | History score out of 100. |
| `Status` | Integer | No | 1 for Pass, 0 for Fail. |

---

## 8. Performance & Optimization Specs
-   **Inference Latency**: Target < 10ms.
-   **Payload Size**: Target < 2KB per request.
-   **Concurrent Users**: System handles up to 50 concurrent requests per single Gunicorn worker.

---

## 9. Testing & Quality Assurance
### 9.1 Unit Testing Strategy
-   **Tool**: Python `unittest`.
-   **Coverage Target**: 100% of `calculator.py`.
-   **Sample Test Case**:
    ```python
    def test_gpa_logic(self):
        self.assertEqual(calc.calculate_gpa(95), 4.0)
        self.assertEqual(calc.calculate_gpa(45), 1.5)
    ```

### 9.2 CI/CD Integration
The LLD specifies that any push to the `main` branch MUST trigger a `.github/workflows/ci.yml` run. If the test suite fails, the deployment is blocked.

---

## 10. Deployment & Execution Flow
1.  **Stage 1**: Dependency Installation (`pip install`).
2.  **Stage 2**: Static Asset Preparation (Minification).
3.  **Stage 3**: AI Model Pre-training (Cold start).
4.  **Stage 4**: Web Server Boot (Flask/Gunicorn).
