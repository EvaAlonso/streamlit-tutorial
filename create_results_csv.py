import pandas as pd

data = [
    # Fase de grupos (ejemplo, puedes añadir más partidos si lo deseas)
    {"date": "2024-06-14", "home_team": "Germany", "away_team": "Scotland", "home_score": 5, "away_score": 1, "tournament": "Euro 2024", "city": "Munich", "country": "Germany", "neutral": True},
    {"date": "2024-06-15", "home_team": "Hungary", "away_team": "Switzerland", "home_score": 1, "away_score": 3, "tournament": "Euro 2024", "city": "Cologne", "country": "Germany", "neutral": True},
    {"date": "2024-06-15", "home_team": "Spain", "away_team": "Croatia", "home_score": 3, "away_score": 0, "tournament": "Euro 2024", "city": "Berlin", "country": "Germany", "neutral": True},
    {"date": "2024-06-16", "home_team": "Italy", "away_team": "Albania", "home_score": 2, "away_score": 1, "tournament": "Euro 2024", "city": "Dortmund", "country": "Germany", "neutral": True},
    {"date": "2024-06-16", "home_team": "Poland", "away_team": "Netherlands", "home_score": 1, "away_score": 2, "tournament": "Euro 2024", "city": "Hamburg", "country": "Germany", "neutral": True},
    {"date": "2024-06-16", "home_team": "Slovenia", "away_team": "Denmark", "home_score": 1, "away_score": 1, "tournament": "Euro 2024", "city": "Stuttgart", "country": "Germany", "neutral": True},
    {"date": "2024-06-17", "home_team": "Serbia", "away_team": "England", "home_score": 0, "away_score": 1, "tournament": "Euro 2024", "city": "Gelsenkirchen", "country": "Germany", "neutral": True},
    {"date": "2024-06-17", "home_team": "Romania", "away_team": "Ukraine", "home_score": 3, "away_score": 0, "tournament": "Euro 2024", "city": "Munich", "country": "Germany", "neutral": True},
    {"date": "2024-06-17", "home_team": "Belgium", "away_team": "Slovakia", "home_score": 0, "away_score": 1, "tournament": "Euro 2024", "city": "Frankfurt", "country": "Germany", "neutral": True},
    {"date": "2024-06-17", "home_team": "Austria", "away_team": "France", "home_score": 0, "away_score": 1, "tournament": "Euro 2024", "city": "Düsseldorf", "country": "Germany", "neutral": True},
    # ...añade aquí el resto de partidos de la fase de grupos...
    # Ejemplo de partidos de España en fase de grupos
    {"date": "2024-06-20", "home_team": "Spain", "away_team": "Italy", "home_score": 1, "away_score": 0, "tournament": "Euro 2024", "city": "Gelsenkirchen", "country": "Germany", "neutral": True},
    {"date": "2024-06-24", "home_team": "Albania", "away_team": "Spain", "home_score": 0, "away_score": 1, "tournament": "Euro 2024", "city": "Düsseldorf", "country": "Germany", "neutral": True},
    # Eliminatorias (ejemplo)
    {"date": "2024-06-30", "home_team": "Spain", "away_team": "Georgia", "home_score": 4, "away_score": 1, "tournament": "Euro 2024", "city": "Cologne", "country": "Germany", "neutral": True},
    {"date": "2024-07-05", "home_team": "Spain", "away_team": "Germany", "home_score": 2, "away_score": 1, "tournament": "Euro 2024", "city": "Stuttgart", "country": "Germany", "neutral": True},
    {"date": "2024-07-09", "home_team": "Spain", "away_team": "France", "home_score": 2, "away_score": 1, "tournament": "Euro 2024", "city": "Munich", "country": "Germany", "neutral": True},
    {"date": "2024-07-14", "home_team": "Spain", "away_team": "England", "home_score": 1, "away_score": 0, "tournament": "Euro 2024", "city": "Berlin", "country": "Germany", "neutral": True},
    # ...añade aquí el resto de partidos de eliminatorias...
]

df = pd.DataFrame(data)
df.to_csv("./results.csv", index=False)

""" en terminal poner python create_results_csv.py y creará el archivo results.csv en la carpeta tutorial"""