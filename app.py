from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    message = ""
    if request.method == 'POST':
        # Get data from the form
        name = request.form.get('name')
        email = request.form.get('email')
        role = request.form.get('role')

        # Save to a text file (acting as a simple database)
        with open("volunteers.txt", "a") as f:
            f.write(f"Name: {name}, Email: {email}, Role: {role}\n")

        message = "Thank you for joining the movement!"
    return render_template('index.html', message=message)


if __name__ == '__main__':
    app.run(debug=True)
