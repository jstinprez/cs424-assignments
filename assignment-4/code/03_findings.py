import pandas as pd

df = pd.read_csv("data/processed/survey_clean.csv")
topics = pd.read_csv("data/processed/comment_topics.csv")
topics["topics"] = topics["topics"].str.split(";")

df["status"] = df["new_items_status"]
print("everyone:", len(df))
print(df["status"].value_counts().to_string(), "\n")

print("by age group")
print(pd.crosstab(df["age_range"], df["status"], margins=True).to_string(), "\n")

print("by how often they visit")
print(pd.crosstab(df["visit_freq"], df["status"], margins=True).to_string(), "\n")

print("overall satisfaction")
print(df["satisfaction"].value_counts().sort_index().to_string(), "\n")

exploded = topics.explode("topics").merge(df[["response_id", "status", "age_range"]], on="response_id")
print("comment topics (27 comments, some have more than one)")
print(exploded["topics"].value_counts().to_string(), "\n")
print("new item status of the people in each topic")
print(pd.crosstab(exploded["topics"], exploded["status"]).to_string(), "\n")

print("comments with no topic:", len(df[df["comment"].notna()]) - len(topics))
print("locations:", df["location"].value_counts().to_dict())
