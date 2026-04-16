from flask import Flask

app = Flask(__name__)


@app.route('/')
def glav():
    return "Миссия Колонизация Марса"


@app.route('/index')
def index():
    return "И на Марсе будут яблони цвести!"


@app.route('/promotion')
def promotion():
    countdown_list = []
    countdown_list.append('Человечество вырастает из детства.')
    countdown_list.append('Человечеству мала одна планета.')
    countdown_list.append('Мы сделаем обитаемыми безжизненные пока планеты.')
    countdown_list.append('И начнем с Марса!')
    countdown_list.append('Присоединяйся!')
    return '</br>'.join(countdown_list)



if __name__ == '__main__':
    app.run(port=8080, host='127.0.0.1')