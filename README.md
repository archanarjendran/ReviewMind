# ReviewMind – AI-Powered Sentiment Analysis Platform

ReviewMind is an AI-powered web application developed using Python and Django to analyze customer reviews and automatically classify them into Positive, Negative, or Neutral sentiments using Machine Learning and Natural Language Processing (NLP).

The application helps users understand customer feedback through automated sentiment predictions, confidence scores, and an interactive dashboard.

## 🚀 Features

- **User Authentication:** Secure user registration and login.
- **Sentiment Analysis:** Automatically classifies customer reviews into Positive, Negative, and Neutral categories.
- **Machine Learning Integration:** Uses a trained Scikit-learn model for sentiment prediction.
- **Confidence Score:** Displays the prediction confidence percentage for each review.
- **Review Management:** Add, view, and delete customer reviews.
- **Interactive Dashboard:** Displays total reviews and positive, negative, and neutral sentiment statistics.
- **Review History:** Maintains user-specific review records.
- **Dataset Management:** Supports dataset uploads for review-related data management.
- **Responsive UI:** Built with Bootstrap for a user-friendly experience across devices.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| Frontend | HTML5, CSS3, Bootstrap 5 |
| Machine Learning | Scikit-learn |
| NLP | Natural Language Processing |
| Database | SQLite |
| Development Tools | VS Code, Git, GitHub |

## ⚙️ How It Works

1. The user logs into the ReviewMind application.
2. The user submits a customer review.
3. The review text is processed by the sentiment prediction module.
4. The trained Machine Learning model predicts the sentiment.
5. The application identifies the sentiment as Positive, Negative, or Neutral.
6. A confidence score is calculated and displayed.
7. The review and prediction results are stored in the database.
8. The dashboard displays sentiment statistics and recent reviews.

## 📂 Project Structure

```text
ReviewMind/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── analytics/
│   ├── ml_models/
│   │   ├── predict.py
│   │   ├── train_model.py
│   │   ├── evaluate_model.py
│   │   ├── training_data.csv
│   │   └── sentiment_model.pkl
│
├── dashboard/
│   ├── views.py
│   └── urls.py
│
├── reviews/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── templates/
│
├── manage.py
├── requirements.txt
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/archanarjendran/ReviewMind.git
```

### 2. Navigate to the Project Folder

```bash
cd ReviewMind
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

### 8. Open in Browser

```text
http://127.0.0.1:8000/
```

## 🧠 Machine Learning Implementation

ReviewMind integrates a trained Machine Learning model to perform sentiment classification.

The prediction module processes the input review and generates:

- Predicted sentiment: Positive, Negative, or Neutral.
- Confidence score: Indicates the model's confidence in its prediction.

The project also includes separate scripts for model training and evaluation.

## 🎯 Project Objectives

- Automate customer review sentiment classification.
- Apply NLP and Machine Learning concepts to a real-world application.
- Provide meaningful insights into customer feedback.
- Develop practical experience in Django application development and ML integration.

## 🔮 Future Enhancements

- Improve model accuracy using larger and more diverse datasets.
- Add graphical sentiment trend analysis.
- Support bulk review analysis.
- Integrate advanced NLP models.
- Add downloadable sentiment analysis reports.

## 👩‍💻 Developed By

**Archana R Jendran**

Software Developer | Python | Django | NLP | Machine Learning

- GitHub: https://github.com/archanarjendran
- Project Repository: https://github.com/archanarjendran/ReviewMind

---

⭐ If you find this project interesting, feel free to explore the repository!
