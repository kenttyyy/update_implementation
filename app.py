from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/works')
def works():
    return render_template('works.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/touppercase', methods=['GET', 'POST'])
def touppercase():
    result = None
    if request.method == 'POST':
        input_string = request.form.get('inputString', '')
        result = input_string.upper()
    return render_template('touppercase.html', result=result)

@app.route('/areaOfCircle', methods=['GET', 'POST'])
def area_of_circle():
    result = None
    radius = None
    if request.method == 'POST':
        try:
            radius = float(request.form.get('radius', 0))
            result = 3.141592653589793 * radius * radius
        except ValueError:
            result = "Invalid input"
    return render_template('areaOfCircle.html', result=result, radius=radius)

@app.route('/areaOfTriangle', methods=['GET', 'POST'])
def area_of_triangle():
    result = None
    base = None
    height = None
    if request.method == 'POST':
        try:
            base = float(request.form.get('base', 0))
            height = float(request.form.get('height', 0))
            result = 0.5 * base * height
        except ValueError:
            result = "Invalid input"
    return render_template('areaOfTriangle.html', result=result, base=base, height=height)

@app.route('/infixToPostfix', methods=['GET', 'POST'])
def infix_to_postfix():
    result = None
    if request.method == 'POST':
        infix = request.form.get('infix', '')
        precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
        stack = []
        output = []
        for char in infix.replace(" ", ""):
            if char.isalnum():
                output.append(char)
            elif char == '(':
                stack.append(char)
            elif char == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                stack.pop()
            else:
                while stack and stack[-1] != '(' and precedence.get(stack[-1], 0) >= precedence.get(char, 0):
                    output.append(stack.pop())
                stack.append(char)
        while stack:
            output.append(stack.pop())
        result = " ".join(output)
    return render_template('infixToPostfix.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)
