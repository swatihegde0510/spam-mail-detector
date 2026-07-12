# ============================================
# Spam Email Detector (Improved Version)
# ============================================

# Step 1: Import Libraries
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# ============================================
# Step 2: Load Dataset
# ============================================

data = pd.read_csv("spam.csv", encoding="latin-1")

# Keep only useful columns
data = data[['v1', 'v2']]
data.columns = ['label', 'message']

# Convert labels into numbers
# ham = 0
# spam = 1
data['label'] = data['label'].map({
    'ham': 0,
    'spam': 1
})

# Separate input and output
X = data['message']
y = data['label']

# ============================================
# Step 3: Split Dataset
# ============================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ============================================
# Step 4: Convert Text into Numbers
# ============================================

vectorizer = CountVectorizer()

# Learn words from training data
X_train_vector = vectorizer.fit_transform(X_train)

# Convert testing data using the same vocabulary
X_test_vector = vectorizer.transform(X_test)

# ============================================
# Step 5: Train AI
# ============================================

model = MultinomialNB()

model.fit(X_train_vector, y_train)

# ============================================
# Step 6: Test AI
# ============================================

predictions = model.predict(X_test_vector)

accuracy = accuracy_score(y_test, predictions)

print("=" * 50)
print("Testing Completed")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("=" * 50)

# ============================================
# Step 7: Retrain Using 100% Dataset
# ============================================

print("\nRetraining AI using the complete dataset...")

# Learn vocabulary from the entire dataset
X_all_vector = vectorizer.fit_transform(X)

# Train again using ALL emails
model.fit(X_all_vector, y)

print("AI has now learned from 100% of the dataset!")

# ============================================
# Step 8: Test Your Own Emails
# ============================================

while True:

    print("\nPaste your email below.")
    print("When finished, press Enter on an empty line.")
    print("Type 'exit' on the first line to quit.\n")

    lines = []

    while True:
        line = input()

        if not lines and line.lower() == "exit":
            print("Goodbye!")
            exit()

        if line == "":
            break

        lines.append(line)

    email = "\n".join(lines)

    email_vector = vectorizer.transform([email])

    result = model.predict(email_vector)

    if result[0] == 1:
        print("\nPrediction: SPAM")
    else:
        print("\nPrediction: NOT SPAM")