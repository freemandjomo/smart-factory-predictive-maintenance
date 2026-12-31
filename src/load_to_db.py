import sqlite3
import pandas as pd

# 1. CSV-Datei mit Pandas laden
df = pd.read_csv("data/ai4i2020.csv")

# 2. Kurz prüfen, ob die Daten sauber da sind
print("Größe (Zeilen, Spalten):", df.shape)
print(df.head())

# 3. Verbindung zur SQLite-Datenbank öffnen (Datei wird automatisch erstellt)
conn = sqlite3.connect("data/maintenance.db")

# 4. DataFrame als Tabelle "machine_data" in die Datenbank schreiben
df.to_sql("machine_data", conn, if_exists="replace", index=False)

# 5. Verbindung sauber schließen
conn.close()



print("Fertig! Daten wurden erfolgreich in data/maintenance.db gespeichert.")