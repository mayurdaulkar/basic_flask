from flask import Flask , request , render_template_string

app = Flask(__name__)
def add(a,b):
    return a + b

HTML = """
<h1>Add Two Numbers</h1>
<form method ="POST"  action = " /add">
<input type = "number" , name  = "num1", placeholder = "Enter number 1" required>
<input type = "number" , name  = "num2", placeholder = "Enter number 2" required>
<button type = "submit"> Add </button>
</form>
"""
@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/add" , methods = ["POST"])
def addition():
    num1 = float(request.form.get("num1"))
    num2 = float(request.form.get("num2"))
    
    result = add(num1,num2)
    return f"""
    <h1>result</h1>
    <p>{num1}+{num2} = {result}</p>
    <a href = "/"> Go Back </a>
    """
if __name__ == "__main__":
    app.run(debug = True, port = 5000)
