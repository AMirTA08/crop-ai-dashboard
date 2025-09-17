# 🌱 Crop AI Dashboard  

🚀 An AI-powered **Flask web application** that helps farmers and agricultural researchers by:  
1. Recommending the **best crop** to grow based on soil & weather conditions.  
2. Predicting the **expected yield** for a given crop with agricultural inputs.  

---  

## ✨ Features  
- 🌾 **Crop Recommendation** using soil nutrients & weather factors.  
- 📈 **Yield Prediction** based on crop, season, state, rainfall, fertilizer & pesticide use.  
- 🧠 Machine Learning models integrated with **Flask**.  
- 🖥️ Simple & interactive **web interface**.  

---  

## 📷 Screenshots  

### 🌾 Crop Recommendation  
<img src="assets/screenshot-recommendation.png" alt="Crop Recommendation UI" width="700"/>  

### 📈 Crop Yield Prediction  
<img src="assets/screenshot-yield.png" alt="Crop Yield Prediction UI" width="700"/>  

---  

## 🛠️ Tech Stack  
- **Frontend**: HTML, CSS (via Flask templates)  
- **Backend**: Python, Flask  
- **ML Models**: Scikit-learn (saved with `joblib`)  
- **Data Handling**: Pandas  

---  

## ⚙️ Installation & Setup  

1. **Clone this repo**  
   ```bash
   git clone https://github.com/your-username/crop-ai-dashboard.git
   cd crop-ai-dashboard
   ```

2. **Create & activate virtual environment**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Mac/Linux
   venv\Scripts\activate      # On Windows
   ```

3. **Install dependencies**  
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**  
   ```bash
   python app.py
   ```

5. **Open in your browser**  
   ```
   http://127.0.0.1:5000/
   ```

---  

## 📊 Usage  
- **Crop Recommendation**: Input soil nutrients (N, P, K), temperature, humidity, pH, and rainfall → Get the best crop suggestion.  
- **Yield Prediction**: Provide crop, season, state, rainfall, fertilizer, pesticide, production & area → Get yield estimation.  

---  

## 📂 Project Structure  
```
├── app.py                         # Main Flask app
├── templates/
│   └── index.html                 # Frontend UI
├── static/                        # CSS/JS (if any)
├── models/
│   ├── crop_recommendation_model.pkl
│   ├── crop_yield_model.pkl
│   └── label_encoder.pkl
├── assets/                        # Screenshots for README
│   ├── screenshot-recommendation.png
│   └── screenshot-yield.png
├── requirements.txt                # Dependencies
└── README.md                       # Project documentation
```

---  

## 🚀 Future Improvements  
- 🌍 Add support for **real-time weather APIs**.  
- 📡 Deploy on **Heroku / AWS / Render**.  
- 📊 Improve yield prediction with larger datasets.  
- 📱 Make UI mobile-friendly.  

---  

## 🤝 Contributing  
Pull requests are welcome! For major changes, please open an issue first to discuss.  

---  

## 📜 License  
This project is licensed under the **MIT License**.  
