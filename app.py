from flask import Flask, render_template, request, redirect
import boto3
import os

app = Flask(__name__)

# ⚠️ आपकी बाल्टी का असली नाम
BUCKET_NAME = 'my-unique-cloud-drive-2026'

# S3 Client Setup (यह अब बिना एरर के सीधे IAM Role से परमिशन उठा लेगा)
s3 = boto3.client('s3')

@app.route('/')
def home():
    files = []
    try:
        response = s3.list_objects_v2(Bucket=BUCKET_NAME)
        if 'Contents' in response:
            for item in response['Contents']:
                files.append(item['Key'])
    except Exception as e:
        print(f"S3 Error: {e}")
        
    return render_template('index.html', files=files)

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return redirect('/')
    
    file = request.files['file']
    if file.filename == '':
        return redirect('/')
    
    if file:
        try:
            s3.upload_fileobj(file, BUCKET_NAME, file.filename)
        except Exception as e:
            print(f"S3 Upload Error: {e}")
            
        return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
