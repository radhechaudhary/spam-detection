from flask import Flask, jsonify, request
from flask_cors import CORS
from offensive_predict import predict as offensive_predict
from  spam_predict import predict as spam_predict
from text_cleaner import TextCleaner

app = Flask("__name__")
CORS(app)

@app.route('/mail_check', methods=["POST"])
def check_mail():
    request_data = request.get_json()
    spam_prediction = spam_predict(request_data['mail'])
    print(spam_prediction)
    if spam_prediction == "spam":
        return {"status" : "spam"}
    else :return {"status" : "ham"}

@app.route('/offensive_check', methods=["POST"])
def check_offensive():
    request_data = request.get_json()
    offensive_prediction = offensive_predict(request_data['mail'])
    if offensive_prediction == 0:
        return {"status" : "good"}
    else :return {"status" : "bad"}

if __name__ == "__main__":
    app.run(debug=True)



