"""Build index.html: embeds the cleaned Titanic data into the dashboard template."""
import pandas as pd, json

d = pd.read_csv("data/titanic_cleaned.csv")
rows = [[int(r.Survived), int(r.Pclass), "F" if r.Sex == "female" else "M", float(r.Age), float(r.Fare),
         r.Embarked[0], int(r.Family_Size), int(r.Age_was_missing)] for r in d.itertuples()]
html = open("src/template.html", encoding="utf-8").read().replace("__DATA__", json.dumps(rows, separators=(",", ":")))
open("index.html", "w", encoding="utf-8").write(html)
print(f"Built index.html with {len(rows)} passengers")
