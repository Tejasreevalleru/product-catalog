from flask import Flask, render_template, request

app = Flask(__name__)

products = []

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None

    if request.method == 'POST':
        if 'search' in request.form:
            search = request.form['search']
            result = [p for p in products if p['name'].lower() == search.lower()]
        else:
            name = request.form['name']
            products.append({'name': name})

    return render_template('index.html', products=products, result=result)

if __name__ == '__main__':
   app.run(debug=True, host='0.0.0.0')