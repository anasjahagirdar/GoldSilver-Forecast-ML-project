# 🪙 GoldSilver-Forecast-ML-project
An AI-powered web application that predicts **Gold and Silver prices** using **Linear Regression** and real-time market data from Yahoo Finance.

The application allows users to select a metal and a future date to get a predicted price along with visual charts and statistical insights.

---

## 📌 Features

* 📈 Predict **Gold or Silver prices**
* 📅 Select a **future date** for prediction
* 🔄 Fetch **real-time market data** using Yahoo Finance
* 🧠 Machine Learning prediction using **Linear Regression**
* 📊 Interactive charts using **Chart.js**
* 💰 Prices displayed in **INR**
* 🎨 Clean and modern UI dashboard

---

## 📸 Screenshots

### Dashboard

<img src="screenshots/homepage.png" width="900">

### Prediction Result

<img src="screenshots/prediction.png" width="900">

### Price Trend Chart

<img src="screenshots/charts.png" width="900">

---

## 🧠 Machine Learning Model

This project uses **Linear Regression** to model the relationship between time and metal prices.

### Workflow

1. Fetch historical metal prices from **Yahoo Finance**
2. Convert date values into numerical **day values**
3. Train a **Linear Regression model**
4. Predict price for a selected future date
5. Convert predicted USD price into **INR**

The model also calculates:

* **R² Score**
* **Price Trend**
* **Historical Regression Line**

---

## 🛠 Tech Stack

### Backend

* Python
* Flask
* Scikit-learn
* Pandas
* NumPy
* yfinance

### Frontend

* HTML
* CSS
* JavaScript
* Chart.js

---

## 📂 Project Structure

GoldSilver-Prophet
│
├── app.py
├── model.py
├── requirements.txt
├── README.md
│
├── templates
│   └── index.html
│
├── screenshots
│   ├── homepage.png
│   ├── prediction.png
│   ├── charts.png

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

git clone https://github.com/yourusername/goldsilver-prophet.git

cd goldsilver-prophet

---

### 2️⃣ Create Virtual Environment

python -m venv venv

---

### 3️⃣ Activate Environment

Windows

venv\Scripts\activate

Mac / Linux

source venv/bin/activate

---

### 4️⃣ Install Dependencies

pip install -r requirements.txt

---

### 5️⃣ Run the Application

python app.py

---

### 6️⃣ Open in Browser

http://127.0.0.1:5000

---

## 📊 Output

The application provides:

* Predicted metal price
* Last known market price
* Regression trend
* Historical price chart
* Scatter plot showing regression fit

---

## ⚠️ Disclaimer

This project is created **for educational purposes only**.

Market prices are unpredictable and this tool **should not be used for financial investment decisions**.

---

## 👨‍💻 Author

Developed by **Anas**

If you like this project, consider giving it a ⭐ on GitHub!
