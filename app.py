from flask import Flask, render_template, request
from models import Weather
import requests
import datetime
app = Flask(__name__)

@app.route("/", methods=['POST', 'GET'])
def index():
    if request.method =="POST":
        q = request.form['city']
        appid = '6ad934a76186d5d2fb596a8e925a0cae'
        units = 'metric'
        try:
            res = requests.get(
                f"https://api.openweathermap.org/data/2.5/weather?q={q}&appid={appid}&units={units}").json()
            temp = res['main']['temp']
            pressure = res['main']['pressure']
            humidity = res['main']['humidity']
            date = datetime.datetime.now()
            city = q
            description = res['weather'][0]['description']
            icon = res['weather'][0]['icon']
            Weather.create(temp=temp, pressure=pressure, humidity=humidity,
                            city=city, icon=icon, description=description, date=date)
        
        except KeyError:
            error = 'city not found'
            return render_template('index.html', error=error)
        return render_template('index.html', date=date, res=res)
    return render_template('index.html')


if __name__ == "__main__":
    app.run(debug=True)