from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        gender = request.form.get("gender")
        mobile = request.form.get("mobile")
        email = request.form.get("email")
        dob = request.form.get("dob")
        message = request.form.get("message")

        print(f"Name: {name}, Gender: {gender}, Mobile: {mobile}, Email: {email}, DOB: {dob}, Message: {message}")

        return "Form Submitted Successfully"
    
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)

