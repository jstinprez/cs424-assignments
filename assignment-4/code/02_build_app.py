import json
import pandas as pd

df = pd.read_csv("data/processed/survey_clean.csv")
df["comment"] = df["comment"].fillna("")
cols = ["response_id", "age_range", "visit_freq", "new_items_status", "satisfaction", "food", "service", "atmosphere", "comment", "location"]
topics = pd.read_csv("data/processed/comment_topics.csv")
topics = dict(zip(topics["response_id"], topics["topics"].str.split(";")))
records = json.loads(df[cols].to_json(orient="records"))
for r in records:
    r["topics"] = topics.get(r["response_id"], [])

template = open("code/app_template.html").read()
html = template.replace("__DATA__", json.dumps(records))
open("app.html", "w").write(html)
print("saved app.html with", len(records), "responses")
