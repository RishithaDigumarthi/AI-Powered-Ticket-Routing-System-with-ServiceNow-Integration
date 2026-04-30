import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import pickle

data = pd.read_csv("tickets.csv")

model = Pipeline([
    ('tfidf', TfidfVectorizer()),
    ('clf', MultinomialNB())
])

model.fit(data['description'], data['category'])

pickle.dump(model, open("ticket_model.pkl", "wb"))

print("Model trained successfully")