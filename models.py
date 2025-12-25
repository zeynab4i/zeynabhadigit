from peewee import SqliteDatabase, Model, IntegerField, CharField, DateField , FloatField

db = SqliteDatabase("weather.db")

class Weather(Model):
    temp = FloatField()
    humidity = IntegerField()
    pressure = IntegerField()
    data = DateField
    descriotion = CharField(max_length=20)
    icon = CharField(max_length=20)
    city = CharField(max_length=20)


    class Meta:
        database = db
        db_table = "weather"

Weather.create_table()