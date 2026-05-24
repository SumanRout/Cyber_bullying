from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load your pre-trained model
with open('SVM_linear.pkl', 'rb') as f:
    model = joblib.load(f)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    user_input = ""
    
    if request.method == 'POST':
        # Check which button was pressed
        if 'check' in request.form:
            user_input = request.form.get('user_text', '')
            if user_input.strip():
                # Predict using the loaded pkl file
                prediction = model.predict([user_input])[0]
                result = "Bullying" if prediction == 1 else "Non-Bullying"
        
        elif 'clear' in request.form:
            user_input = ""
            result = None

    return render_template('home.html', result=result, user_input=user_input)

if __name__ == '__main__':
    app.run(debug=True)