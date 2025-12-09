import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv("herford_weather.csv")

#3)

# Macht aus time M8 Datentyp für Datatime
df['date']=pd.to_datetime(df['time'])

#Setzt date als index
df = df.set_index('date')

df = df['2022-06-01':'2022-06-03']

#Diagramm für stündliche Werte
df['temperature_2m (°C)'].plot(figsize=(12,4))
plt.title("Temperatur werte in 2m über Boden")
plt.xlabel("Data Time")
plt.ylabel("Temperatur in °C")
plt.show()

#geglättete version mit neuer spalte rm
df['rm'] = df['temperature_2m (°C)'].rolling(window=9, min_periods=3, center=True).mean() #9 werte, 3 mindest werte wegen rand, center wegen wert in der mitte

df['rm'].plot(figsize=(12,4))
plt.title("Temperatur werte in 2m über Boden")
plt.xlabel("Data Time")
plt.ylabel("Temperatur in °C")
plt.show()
