from flask import Flask
from flask import request
from flask import jsonify
from flask_cors import CORS
import requests
import pickle as pl
from sklearn.linear_model import LogisticRegression



app = Flask(__name__)

# enable cross-origin across multiple routes
CORS(app)

# http://localhost:3002/
@app.route('/',methods = ['POST'])
def analyse():
    data = request.get_json()
    with open("M_model.pkl",'rb') as f:
        model = pl.load(f)
        review = [str(data['review'])]
        sentiment = model.predict(review)
    return jsonify({"sentiment":sentiment[0]})



if __name__ == "__main__":
    app.run(host='0.0.0.0',port=3002)