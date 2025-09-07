# import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.datasets import load_files
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
import pickle as pl

file_name = r"IMDB Dataset 2.csv"
mydata=pd.read_csv(file_name)
X = mydata['review']
Y = mydata['sentiment']
X_train, X_test, Y_train, Y_test = train_test_split(X,Y,test_size=0.2, random_state=2 )
model = make_pipeline(TfidfVectorizer(stop_words='english'),LogisticRegression())
model = model.fit(X_train,Y_train)
with open("M_model.pkl",'wb') as pp:
    pl.dump(model,pp)
    print("Model Saved!")
print("Test Accuracy: ",model.score(X_test,Y_test))
