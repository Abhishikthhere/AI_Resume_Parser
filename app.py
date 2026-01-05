from flask import Flask, request, render_template
import os
from parser import parse_resume

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'resume' not in request.files:
        return 'No file uploaded.'
    
    file = request.files['resume']
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(file_path)
    
    result = parse_resume(file_path)
    return render_template('result.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
