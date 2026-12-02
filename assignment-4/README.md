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

### Finding 1

### Finding 2

### Finding 3

### What the data couldn't answer
