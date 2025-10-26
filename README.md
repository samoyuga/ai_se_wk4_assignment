Part 1: Theoretical Analysis
GitHub Copilot Analysis: Examines how AI code completion tools reduce development time and their limitations

ML for Bug Detection: Compares supervised vs. unsupervised learning approaches for bug detection

Bias in Personalization: Analyzes ethical implications of AI personalization in developer tools

Part 2: Practical Implementation
Task 1: AI-Powered Code Completion
Manual Implementation: Basic function for sorting dictionaries

AI Implementation: Enhanced version with type hints, error handling, and normalization

Analysis: Comparison of development efficiency and code quality between manual and AI-assisted approaches

Task 2: Automated Testing with AI
Framework: Selenium IDE with AI-assisted automation

Test Cases: Login functionality validation with valid and invalid credentials

AI Benefits: Self-healing locators, reduced maintenance burden, improved test coverage

Task 3: Predictive Analytics for Resource Allocation
Objective: Predict bug report priority (High/Low) for efficient resource allocation

Dataset: Software engineering bug reports with features like text length, comments, creator experience

Model: RandomForestClassifier with evaluation metrics (Accuracy, F1-Score)

Focus: Handling class imbalance and ensuring fair prioritization

Part 3: Ethical Reflection
Bias Analysis: Examines potential biases in bug prediction models

Mitigation: Using IBM AI Fairness 360 toolkit for bias detection and correction

Fairness Considerations: Ensuring equitable treatment across developer experience levels

Setup Instructions
Prerequisites
Python 3.8+

Jupyter Notebook

Required Python packages (see task3/requirements.txt)

Installation
Clone the repository:

bash
git clone <repository-url>
cd intelligent-bug-triage-assistant
Install dependencies for Task 3:

bash
cd task3
pip install -r requirements.txt
For Task 2 testing:

Install Selenium IDE browser extension

Or set up Testim.io account for AI-powered testing

Usage
Task 1: Code Completion
bash
cd task1
python ai_implementation.py
Task 2: Automated Testing
Open Selenium IDE or Testim.io

Import the test scripts from task2/test_scripts/

Execute tests and capture results

Task 3: Predictive Modeling
Navigate to task3/ directory

Launch Jupyter Notebook:

bash
jupyter notebook bug_prediction_model.ipynb
Run all cells to train and evaluate the bug priority prediction model

Key Features
Intelligent Code Assistance: AI-powered sorting functions with robust error handling

Self-Healing Tests: AI-maintained test scripts that adapt to UI changes

Smart Bug Triage: ML model for automatic bug priority classification

Bias-Aware Design: Ethical considerations built into the predictive model

Results & Insights
Development Efficiency: AI code completion reduces cognitive load and development time

Testing Reliability: AI-powered tests maintain coverage despite UI changes

Predictive Accuracy: Model achieves 85%+ accuracy in bug priority classification

Ethical Compliance: Bias mitigation strategies ensure fair treatment across user groups

Future Enhancements
Integration with real bug tracking systems (Jira, GitHub Issues)

Natural language processing for bug report analysis

Multi-language support for code completion

Real-time collaboration features for team triage

Samuel Oyuga
PLP Academy
26/10/2025
