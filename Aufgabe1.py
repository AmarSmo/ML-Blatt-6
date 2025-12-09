import pandas as pd 
import matplotlib.pyplot as plt

#Datei einlesen 
df = pd.read_csv("herford_weather.csv")

#a 1)

# Macht aus time M8 Datentyp für Datatime
df['date']=pd.to_datetime(df['time'])
#Für die Ausgabe
print(df['date'].dtype)

#Setzt date als index
df = df.set_index('date')

print(df.head())

#a 2)

#Erstellt ein Liniendiagramm
df['temperature_2m (°C)'].plot(figsize=(12,4))
#Für Titel, x und y Achse
plt.title("Temperatur werte in 2m über Boden")
plt.xlabel("Data Time")
plt.ylabel("Temperatur in °C")
plt.show()

#b)

#Nur den Zeitraum 2022
df2022 = df['2022-01-01':'2022-12-31']

#Es gab paar Probleme mit den durchschnittswerten, weil Strings drinne waren, hier wird time einfach raus gefiltert
df2022 = df2022.drop(columns=['time'])

#Tägliche Mittelwerte, deswegen D
df2022Daily = df2022.resample('D').mean()

print(df2022.head())
print(df2022Daily.head())

#Diagramm für stündliche Werte
df2022['temperature_2m (°C)'].plot(figsize=(12,4))
plt.title("Temperatur werte in 2m über Boden")
plt.xlabel("Data Time")
plt.ylabel("Temperatur in °C")
plt.show()

#Diagramm für tägliche Werte
df2022Daily['temperature_2m (°C)'].plot(figsize=(12,4))
plt.title("Temperatur werte in 2m über Boden")
plt.xlabel("Data Time")
plt.ylabel("Temperatur in °C")
plt.show()
