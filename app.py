from flask import Flask,render_template, url_for,request
import joblib
model=joblib.load(r"Model\\RandomForestClassifier.lb")
app = Flask(__name__)



@app.route('/')
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/history')
def history():
    return render_template('history.html')

@app.route('/project')
def project():
    return render_template('project.html')
    


@app.route('/predict', methods=['GET','POST'])
def predict():
    
    if request.method=="POST":
        income= int(request.form['income'])
        credit_score= int(request.form['credit_score'])
        loan_amount= int(request.form['loan_amount'])
        years_employed= int(request.form['years_employed'])
               
        
    print(income,credit_score,loan_amount,years_employed)
    print(type(income),type(credit_score),type(loan_amount),type(years_employed))
    
    data=[[income,credit_score,loan_amount,years_employed]]
    pred=model.predict(data)[0]
    print ("Prediction 🤖🤖>>>>",pred)
    
    return render_template('project.html',prediction=pred)
    
    

if __name__ == "__main__":
    app.run(debug=True)