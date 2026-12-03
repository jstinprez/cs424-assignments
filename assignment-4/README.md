# Assignment 4: Who is trying the new menu items at Beggars Pizza?
Data: the Beggars Pizza customer survey, 46 responses from September 21 to November 24, 2026 (41 Lansing, 4 West Loop, 1 didn't say). A3 used the first 40.

## How to run

Open `app.html` in a browser. It's one file with no dependencies and works offline.

To rebuild it you need Python 3 and pandas (`pip install pandas`). From inside the `assignment-4` folder:

```
python code/01_clean.py       # cleans the survey -> data/processed/survey_clean.csv
python code/02_build_app.py   # fills code/app_template.html with the data -> app.html
```

## Task 1: The interface

![The final interface](figures/final-app.png)

Every dot is one survey respondent, grouped by age. Black means they tried a new item, red means they know about the items but haven't tried one, and grey means they've never heard of them. A bigger dot is a happier visit, and a ring means they left a comment. The right side shows how the people you pick rated their visit and what they wrote. The "What does this say?" bar at the bottom opens a short reading of the current selection.

| Requirement | Where it is |
|---|---|
| Two complementary views | The dots show who has tried the items. The side panel shows how those people rated their visit and what they wrote. |
| Coordinated interaction | Clicking an age group updates the ratings, the comments and the headline. Filters fade non-matching dots and change the side panel too. |
| Analytical interactions | Filter by visit frequency, by new-item status and by comment topic. Select one or more groups. Regroup by age or visit frequency. Hover a dot for that person's details. |
| New since A3 | One dot per person, a linked side panel, comments I tagged by topic, and a reading of the current selection written from the data. |
| One interface | One page. A click or filter in one place changes the others. |

**What I changed because of the A3 study**

1. *People compared counts when asked about shares.* Only 5 of 20 answers to the "larger share" question were right, and all 15 wrong ones picked the group with more people. Before, the groups were stacked bars of different lengths (below). Now each group shows its number of people, each dot is one person, and the headline gives shares in words ("8 of 8"). The rows still differ in length, so comparing shares by eye is still hard. The words carry that part.
2. *Some people read the wrong color in the interactive version.* All 4 wrong interactive answers in Task 2 took under 9 seconds, and two of them (17) came from the wrong category. Before, you matched a bar color to a separate legend. Now the colors sit next to their names in the "Show only" filter, hovering a dot spells out the status, and the headline says what a filter is showing ("Showing the 9 people who tried a new item").

![Before: the A3 static chart](figures/a3-static-chart.png)

**Example.** Click 45-54. All 8 dots are red: everyone knows about the new items and none have tried one (`figures/final-app-45-54.png`). One comment says "That's why I've never had a chance to try anything else". Click 25-34 and the dots are mostly grey, so most of that group has never heard of them. Those are two different problems, visible in a few clicks.

**Limits**
- Most ratings are 4 or 5 (34 of 46 gave a 5), so ratings barely separate groups.
- Some groups are tiny (Under 18 has 2 people). The written reading skips groups under 5.
- It's one snapshot, mostly from Lansing.
- I tagged the comment topics myself.



## Task 2: Findings

All 46 responses are counted. Almost everyone rated their visit a 4 or 5 (34 of 46 gave a 5), so ratings couldn't separate groups and no finding rests on them. The numbers come from `code/03_findings.py`.

### Finding 1: Most people haven't tried the new items, and the reason depends on age

**Question:** who hasn't tried the new items, and is it because they haven't heard of them or haven't gotten around to it? I turned the survey's checkbox answers into three groups (tried one, know about them but haven't tried, never heard of them) and counted them by age. Anyone who checked both "haven't tried" and "haven't heard" went under never heard.

Only 9 of 46 have tried a new item. 22 know about them and haven't tried, and 15 have never heard of them.

| Age | Tried | Know, haven't tried | Never heard | People |
|---|---|---|---|---|
| Under 18 | 0 | 1 | 1 | 2 |
| 18-24 | 1 | 2 | 2 | 5 |
| 25-34 | 2 | 0 | 5 | 7 |
| 35-44 | 4 | 4 | 3 | 11 |
| 45-54 | 0 | 8 | 0 | 8 |
| 55+ | 2 | 7 | 4 | 13 |

All 8 people aged 45-54 know about the items and none have tried one. In the 25-34 group, 5 of 7 have never heard of them. I read these as two different problems: the 45-54 group is already reached, so more advertising probably won't help, while the 25-34 group mostly hasn't been reached. The groups are small and the answers are self-reported, so one or two answers can change the picture.

### Finding 2: Even regular customers often haven't heard of the new items

**Question:** do people who visit more often know about the new items and try them more? I counted the same three groups by visit frequency.

| Visits | Tried | Know, haven't tried | Never heard | People |
|---|---|---|---|---|
| First time | 0 | 3 | 1 | 4 |
| Sometimes | 2 | 9 | 4 | 15 |
| Regularly | 7 | 10 | 10 | 27 |

Regulars are a bit more likely to have tried one (7 of 27 against 2 of 15 for "sometimes"), but 10 of the 27 have never heard of the items. Beggars promotes them on TV screens, in emails and on the online order page, so my guess is those channels miss some customers, such as people who don't order online, and more in-person promotion could help. The survey doesn't ask whether people saw the screens or emails, so this is a guess, not something the data shows. There are only 4 first-time visitors.

### Finding 3: People write about the pizza itself, not the new items

**Question:** what do customers write when asked what Beggars could improve, and does it connect to the new items? I read all 27 comments and tagged each by hand (`data/processed/comment_topics.csv`), then checked which new-item group each person was in.

10 comments are praise, 6 are about the food (seasoning, sauce, salt, portions), 4 about service or ordering, and 4 about price. Only 2 are about other menu items, such as "That's why I've never had a chance to try anything else." All 4 people who mention price have tried a new item, and nobody who hasn't tried one mentions price. I read this as customers thinking about the pizza first. It doesn't show that price keeps people from trying new items. With only 27 comments and my own tagging, it's a rough picture, and the question asks what to improve, so happy customers often leave it blank.

### What the data couldn't answer

**Why don't people who know about the new items try them?** 22 people know about them and haven't. My guess is they stick to what they know, and a new item costs more, so it feels like a risk. The survey never asked, so the data can't say. I'd add a question like "What kept you from trying them?" (price, I prefer my usual order, nothing looked good, I didn't see them) and compare it with what people actually ordered.

I also can't compare Lansing and West Loop. There are 41 Lansing responses and only 4 from West Loop, so any difference would be noise.
