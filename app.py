from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':

        name = request.form['name']
        a = int(request.form['a'])
        b = int(request.form['b'])

        result = a + b

        return render_template(
            'result2.html',
            name=name,
            a=a,
            b=b,
            result=result
        )

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
