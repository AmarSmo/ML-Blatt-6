import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np

#Datei einlesen 
df = pd.read_csv("herford_weather.csv")

#2 a)

# Macht aus time M8 Datentyp für Datatime
df['date']=pd.to_datetime(df['time'])

#Setzt date als index
df = df.set_index('date')

#Zeitraum (loc für Zeilen)
dfAug22 = df.loc['2022-08-01']

dfAug22['temperature_2m (°C)'].plot(figsize=(12,4))
plt.title("Temperatur werte in 2m über Boden")
plt.xlabel("Data Time")
plt.ylabel("Temperatur in °C")
plt.show()

#2 b) 

# neues dfAug22Entf erstellen
dfAug22Entf = dfAug22.copy()
# 18 uhr raus nehmen
dfAug22Entf.loc['2022-08-01 18:00:00', 'temperature_2m (°C)'] = np.nan

dfAug22Entf['temperature_2m (°C)'].plot(figsize=(12,4))
plt.title("Temperatur werte in 2m über Boden")
plt.xlabel("Data Time")
plt.ylabel("Temperatur in °C")
plt.show()

#2 c)

dfAug22Mittelwert = dfAug22Entf.copy()
#wir füllen die lücke mit dem mittelwert aus dem tag
dfAug22Mittelwert['temperature_2m (°C)'] = dfAug22Mittelwert['temperature_2m (°C)'].fillna(value=dfAug22Mittelwert['temperature_2m (°C)'].mean())

dfAug22Mittelwert['temperature_2m (°C)'].plot(figsize=(12,4))
plt.title("Temperatur werte in 2m über Boden")
plt.xlabel("Data Time")
plt.ylabel("Temperatur in °C")
plt.show()

#2 d)

dfAug22Lag = dfAug22Entf.copy()
#wir nemmen den fehleden wert und füllen mit ersten lag
dfAug22Lag['temperature_2m (°C)'].fillna(method='ffill', inplace=True) #inplace, also muss nicht nochmal in einen df gespcihert werden

dfAug22Lag['temperature_2m (°C)'].plot(figsize=(12,4))
plt.title("Temperatur werte in 2m über Boden")
plt.xlabel("Data Time")
plt.ylabel("Temperatur in °C")
plt.show()