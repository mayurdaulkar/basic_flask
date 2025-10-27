from flask import Flask , request ,jsonify
app = Flask(__name__)
def add(a,b):
    return a+b


@app.route("/add", methods = ["GET"])
def addition():
    num1 = request.args.get("num1",type = float)
    num2 = request.args.get("num2",type = float)
    
    if num1 is None or num2 is None:
        return jsonify({"error:one of the number is being missing"}),400
    result = add(num1,num2)
    
    return jsonify ({
        "number1":num1,
        "number2":num2,
        "result":result,
        "operation":"addition"
    })
    
if __name__== "__main__":
    app.run(debug = True, port = 5000)    



# from flask import Flask , request , jsonify
# app = Flask(__name__)
# def sub(a,b):
#     return a-b
# @app.route("/subtraction",methods = ["GET"])
# def subtraction():
#     num1 = request.args.get("num1",type = float)
#     num2 = request.args.get("num2",type = float)
#     if num1 is None or num2 is None:
#         return jsonify({"error:one of the number is being missing"}),400
#     result = sub(num1,num2)
#     return jsonify ({
#         "number1":num1,
#         "number2":num2,
#         "result":result,
#         "operation":"subtraction"
#     })

# if __name__ =="__main__": # it is used to start the flask application
#     app.run(debug = True, port = 5000)  


