import os
import uuid
from flask import Flask, request, render_template
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'user_uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods = ["GET", "POST"])
def create():
    myid = uuid.uuid1()
    if request.method == "POST":
        print(request.files.keys())
        rec_id = request.form.get("uuid")
        desc = request.form.get("text")
        input_files = []

        for key, value in request.files.items():
            print(key, value)

            # upload file
            file = request.files[key]
            if file:
                filename = secure_filename(file.filename)
                if (not(os.path.exists(os.path.join(app.config['UPLOAD_FOLDER'], rec_id)))):
                    os.mkdir(os.path.join(app.config['UPLOAD_FOLDER'], rec_id))
                file.save(os.path.join(app.config['UPLOAD_FOLDER'],rec_id, filename))
                input_files.append(filename)
 
            # upload description
            with open(os.path.join(app.config['UPLOAD_FOLDER'],rec_id,"desc.txt"), "w") as desc_file:
                desc_file.write(desc)
                desc_file.close()
        
        for f in input_files:
            with open(os.path.join(app.config['UPLOAD_FOLDER'],rec_id, 'input.txt'), 'a') as input_file:
                input_file.write(f"file '{f}'\nduration 2\n") 
    return render_template("create.html", myid=myid)

@app.route("/gallery")
def gallery():
    
    return render_template("gallery.html")

app.run(debug=True)