# 📧 Spam Email Detector

A simple Machine Learning project that detects whether an email or SMS message is **Spam** or **Not Spam (Ham)**.

The project is built with **Python** and **Scikit-learn** using the **Multinomial Naive Bayes** algorithm. It demonstrates the complete machine learning workflow, from loading and preprocessing data to training, testing, evaluating, and making predictions.

---

# 📖 Description

Spam emails often contain words such as **free**, **winner**, **claim**, **offer**, and **click**, while legitimate emails usually contain normal conversational or professional language.

This project trains an AI model on a labeled dataset of spam and non-spam messages so it can classify new messages accurately.

---

# ✨ Features

- Detects Spam and Not Spam messages
- Machine Learning-based classification
- Uses Multinomial Naive Bayes
- Text preprocessing with CountVectorizer
- Automatic train/test split
- Displays model accuracy
- Interactive terminal input for custom message testing
- Retrains on the complete dataset after evaluation for the final model

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn

---

# 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/AnsJavedAi/Spam-Email-Detector.git
```

### 2. Open the project

```bash
cd spam-email-detector
```

### 3. Install dependencies

```bash
pip install pandas numpy scikit-learn
```

---

# ▶️ Usage

Run the program using:

```bash
python spam-email-detector.py
```

Enter any email or message when prompted.

Example:

```
Congratulations!

You have won a FREE iPhone!

Click here to claim your prize.
```

Output:

```
Prediction: SPAM
```

Example:

```
Hi Ahmed,

Can we meet tomorrow at 3 PM?
```

Output:

```
Prediction: NOT SPAM
```

---

# 📂 Project Structure

```
spam-email-detector/
│
├── main.py          # Main Python program
├── spam.csv         # Dataset
├── README.md        # Project documentation
└── .gitignore       # Ignored files
```

---

# 📊 Dataset

This project uses the **SMS Spam Collection Dataset**, a public dataset containing thousands of labeled SMS messages.

Each message is labeled as:

- **Spam**
- **Ham (Not Spam)**

Dataset Source:

https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset

---

# ⚙️ How It Works

The machine learning pipeline follows these steps:

1. Load the dataset
2. Clean and prepare the data
3. Convert labels into numerical values
4. Split the dataset into training and testing sets
5. Convert text into numerical features using CountVectorizer
6. Train a Multinomial Naive Bayes classifier
7. Evaluate the model on unseen data
8. Display the accuracy
9. Retrain using the complete dataset
10. Predict whether new messages are Spam or Not Spam

---

# 📈 Results

The model achieves approximately **97–99% accuracy** on the SMS Spam Collection Dataset (results may vary slightly due to data splitting).

Example prediction:

Input:

```
Congratulations!

Claim your FREE gift today!
```

Prediction:

```
SPAM
```

Input:

```
Hi Ali,

Let's meet after class tomorrow.
```

Prediction:

```
NOT SPAM
```

---

# 🔮 Future Improvements

- Save the trained model using Pickle
- Build a graphical user interface (GUI) with Tkinter
- Create a Flask or Django web application
- Support email (.eml) files
- Improve preprocessing using TF-IDF
- Experiment with advanced ML models
- Deploy the model online

---

# 👨‍💻 Author

**Ans Javed**

GitHub: https://github.com/AnsJavedAi

---

# ⭐ If you found this project useful, consider giving it a star!