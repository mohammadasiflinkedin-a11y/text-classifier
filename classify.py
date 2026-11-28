import numpy as np
from sklearn.datasets import fetch_20newsgroups
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import make_pipeline

cats = ["sci.space", "sci.med", "rec.autos", "comp.graphics"]
strip = ("headers", "footers", "quotes")  # remove clues that would make the task too easy
train = fetch_20newsgroups(subset="train", categories=cats, remove=strip)
test = fetch_20newsgroups(subset="test", categories=cats, remove=strip)
print("Train:", len(train.data), "Test:", len(test.data))

# Baseline: always guess the most common class
baseline = DummyClassifier(strategy="most_frequent").fit(
    np.zeros((len(train.data), 1)), train.target
)
base_pred = baseline.predict(np.zeros((len(test.data), 1)))
print("\nBaseline accuracy:", round(accuracy_score(test.target, base_pred), 3))

# Real model: TF-IDF + logistic regression
model = make_pipeline(
    TfidfVectorizer(stop_words="english", sublinear_tf=True, min_df=2),
    LogisticRegression(max_iter=1000),
)
model.fit(train.data, train.target)
pred = model.predict(test.data)
print("Model accuracy:", round(accuracy_score(test.target, pred), 3))

print("\n", classification_report(test.target, pred, target_names=test.target_names))
print("Confusion matrix (rows = true, columns = predicted):")
print(test.target_names)
print(confusion_matrix(test.target, pred))

# What words does the model rely on?
vec = model.named_steps["tfidfvectorizer"]
clf = model.named_steps["logisticregression"]
words = np.array(vec.get_feature_names_out())
print("\nTop words per class:")
for i, name in enumerate(test.target_names):
    print(f"  {name}: {', '.join(words[np.argsort(clf.coef_[i])[-8:]][::-1])}")

# Error analysis: look at a few mistakes
wrong = [i for i, (p, t) in enumerate(zip(pred, test.target)) if p != t]
print(f"\n{len(wrong)} mistakes. First 3:")
for i in wrong[:3]:
    print(f"\nTRUE: {test.target_names[test.target[i]]} | PREDICTED: {test.target_names[pred[i]]}")
    print(test.data[i][:300].replace("\n", " "))