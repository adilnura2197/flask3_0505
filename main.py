from flask import Flask

app = Flask(__name__)

@app.route('/school')
def school():
    return f"Men universitetda oqiyman"

@app.route('/course')
def course():
    return f"Python kursida oqiyman"
 
    
if __name__ == '__main__':
    app.run(debug=True)
