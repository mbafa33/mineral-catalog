from flask import Flask, render_template, request

app = Flask(__name__)

# База данных
catalog = [
    {"id": 1, "name": "Кварц", "type": "Минерал", "hardness": 7, "color": "Прозрачный, розовый", "desc": "Самый распространенный минерал"},
    {"id": 2, "name": "Пирит", "type": "Минерал", "hardness": 6.5, "color": "Золотистый", "desc": "Золото дураков"},
    {"id": 3, "name": "Гранит", "type": "Порода", "hardness": 7, "color": "Серый, розовый", "desc": "Магматическая порода"},
    {"id": 4, "name": "Мрамор", "type": "Порода", "hardness": 3, "color": "Белый, черный", "desc": "Метаморфическая порода"},
    {"id": 5, "name": "Алмаз", "type": "Минерал", "hardness": 10, "color": "Прозрачный", "desc": "Самый твердый минерал"},
    {"id": 6, "name": "Базальт", "type": "Порода", "hardness": 6, "color": "Темно-серый", "desc": "Вулканическая порода"}
]

@app.route('/')
def index():
    return render_template('index.html', minerals=catalog)

@app.route('/search')
def search():
    q = request.args.get('q', '').lower()
    results = [m for m in catalog if q in m['name'].lower() or q in m['type'].lower() or q in m['desc'].lower()]
    return render_template('index.html', minerals=results)

@app.route('/filter/<type>')
def filter_type(type):
    if type == 'all':
        return render_template('index.html', minerals=catalog)
    results = [m for m in catalog if m['type'] == type]
    return render_template('index.html', minerals=results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)