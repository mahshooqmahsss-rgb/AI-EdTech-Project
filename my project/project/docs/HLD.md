# High-Level Design (HLD) - Enterprise AI-Enhanced EdTech Solution

## 1. Document Control
| Version | Date | Author | Status | Description |
| :--- | :--- | :--- | :--- | :--- |
| 1.0 | 2026-04-28 | Senior Architect | Final | Initial Release for Industrial Reference |
| 1.1 | 2026-04-28 | Senior Architect | Draft | Expanded for Comprehensive Enterprise Audit |

---

## 2. Introduction & Project Scope
### 2.1 Problem Statement
In the contemporary educational landscape, administrators and educators are overwhelmed by data. Traditional grading systems are reactive rather than proactive. This project addresses the gap by providing a predictive analytics engine that identifies student risk factors before they lead to failure.

### 2.2 Project Goals
-   **Automation**: Reduce grading manual effort by 90%.
-   **Prediction**: Provide a 95% accurate "Risk Score" using Machine Learning.
-   **Quality Assurance**: Implement a zero-defect policy through rigorous CI/CD.
-   **Accessibility**: Provide a responsive dashboard for multi-device access.

### 2.3 Target Audience
-   K-12 Educational Institutions.
-   Higher Education Universities.
-   EdTech Startups looking for a reference architecture for AI integration.

---

## 3. System Architecture (The "Macro" View)
The system is built on a **Cloud-Native 4-Tier Architecture** designed for high availability and low latency.

### 3.1 Presentation Layer (Client Side)
-   **Web Dashboard**: Built using modern ES6+ JavaScript and CSS3 Grid/Flexbox.
-   **Responsiveness**: Uses mobile-first design principles (Media Queries).
-   **State Management**: Client-side state handling via Fetch API and local DOM manipulation.

### 3.2 Application Layer (Business Logic)
-   **Flask API Gateway**: Acts as the primary entry point for all client requests.
-   **Service Layer**: Decoupled Python classes (`EdTechCalculator`) for deterministic logic.
-   **AI Inference Layer**: `StudentPredictor` module using Scikit-Learn for probabilistic outcomes.

### 3.3 Data Layer (Persistence & Intelligence)
-   **File-Based Storage**: Initial implementation using `dataset.csv` for high-speed local training.
-   **Future Migration**: Roadmap includes PostgreSQL for relational data and Redis for session caching.

### 3.4 Infrastructure & DevOps Layer
-   **CI/CD**: GitHub Actions workflows for automated build, test, and audit.
-   **Security**: TLS 1.3 encryption, Environment Secret Management.

---

## 4. Detailed Component Design

### 4.1 System Architecture Diagram
```mermaid
graph TD
    subgraph "External World"
        User[Student/Admin]
        Mobile[Mobile Device]
    end

    subgraph "Public Subnet (DMZ)"
        LB[AWS Application Load Balancer]
        WAF[Web Application Firewall]
    end

    subgraph "Private Subnet (Application)"
        Flask[Flask Cluster - Gunicorn]
        Predictor[AI Prediction Service]
        Calc[Calculation Engine]
    end

    subgraph "Storage Layer"
        CSV[(CSV Dataset)]
        Logs[(CloudWatch Logs)]
    end

    subgraph "CI/CD Pipeline"
        GitHub[GitHub Source]
        Actions[GitHub Actions Runner]
        PyPI[Dependencies - Requirements.txt]
    end

    User --> LB
    Mobile --> LB
    LB --> WAF
    WAF --> Flask
    Flask --> Predictor
    Flask --> Calc
    Predictor --> CSV
    GitHub --> Actions
    Actions -->|Unit Tests| Calc
    Actions -->|Integration Tests| Predictor
```

---

## 5. Technology Stack & Rationale

| Category | Technology | Rationale |
| :--- | :--- | :--- |
| **Language** | Python 3.9 | Industry standard for AI/ML and rapid API development. |
| **Web Framework** | Flask | Lightweight, micro-service ready, and highly extensible. |
| **Data Processing** | Pandas | High-performance data manipulation and CSV handling. |
| **Machine Learning** | Scikit-Learn | Robust implementation of Decision Tree algorithms with optimized Gini metrics. |
| **Frontend** | Vanilla JS / CSS3 | Zero-dependency, high performance, and future-proof. |
| **CI/CD** | GitHub Actions | Native integration with source control and cost-effective automation. |
| **Environment** | Virtualenv / Docker | Isolation of dependencies to prevent "Works on my machine" syndrome. |

---

## 6. Security & Compliance Architecture
### 6.1 Data Privacy (GDPR/FERPA)
The system is designed with "Privacy by Design" principles:
-   **Data Minimization**: Only necessary marks are stored; no PII (Personally Identifiable Information) like names or IDs is mandatory.
-   **Anonymization**: Student records in the training set use synthetic IDs.

### 6.2 Authentication & Authorization (Future State)
-   **OIDC/OAuth2**: Integration with Google/Microsoft Education accounts.
-   **JWT**: Stateless token-based authentication for the API.

### 6.3 Network Security
-   **HTTPS**: Forced redirection from HTTP to HTTPS using TLS 1.3.
-   **Rate Limiting**: Implementation of Flask-Limiter to prevent Brute Force and DoS attacks.

---

## 7. Infrastructure Scalability & High Availability
### 7.1 Horizontal Scaling
The Flask application is stateless. This allows us to run multiple instances behind a Load Balancer (Round Robin or Least Connections strategy).

### 7.2 Performance Optimization
-   **Model Caching**: The AI model is trained once on startup and stored in memory for microsecond inference times.
-   **Asset Minification**: All CSS/JS is minified to reduce page load time (< 500ms target).

---

## 8. Monitoring, Logging & Error Handling
### 8.1 Centralized Logging
-   **Format**: Standardized JSON logging for ingestion into ELK (Elasticsearch, Logstash, Kibana) or Datadog.
-   **Trace IDs**: Every request is assigned a unique Correlation ID for distributed tracing.

### 8.2 Health Checks
-   **Endpoint**: `/health` (Returns 200 OK if Logic Engine and AI Model are initialized).

---

## 9. Disaster Recovery (DR) Plan
-   **RTO (Recovery Time Objective)**: < 1 Hour.
-   **RPO (Recovery Point Objective)**: < 24 Hours (Daily dataset snapshots).
-   **Strategy**: Multi-region deployment in GitHub Pages (Static) and AWS/Heroku (API).

---

## 10. Future Roadmap
1.  **V2.0**: Transition from CSV to PostgreSQL.
2.  **V2.1**: Implement Neural Networks (PyTorch/TensorFlow) for complex pattern recognition.
3.  **V2.2**: Voice-activated AI grading via Web Speech API.
4.  **V2.3**: Native Mobile App using React Native or Flutter.
