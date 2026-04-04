# Repository for final project
Final Project: Emotion Detection Web Application

## Overview
This project is a Emotion Detection application built using **Python** and **Flask**. It allows users to input a text statement and identifies the dominant emotion along with a detailed score for each emotion category. The project leverages the **Hugging Face Transformer models** to analyze English text for the following emotions: 

- Anger
- Disgust
- Fear
- Joy
- Sadness

The application also includes **robust error handling** for blank or invalid inputs.

---

## Features

- Detects dominant emotion and its confidence score.
- Returns detailed scores for all emotion categories.
- Handles empty or invalid input gracefully.
- Simple web interface using Flask templates (`index.html`).
- API-ready backend for integration with other systems.
- Structured and Pylint-compliant Python code.

---

## Requirements

- Python 3.7+
- Flask
- Requests library
- Hugging Face API token

Install dependencies using:

```bash
pip install flask requests
