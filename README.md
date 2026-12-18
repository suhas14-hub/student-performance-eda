# Student Performance: Exploratory Data Analysis

What affects students' final maths grades?

**Dataset:** [UCI Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance) (P. Cortez), two Portuguese secondary schools.

**Tools:** Python, Pandas, NumPy, Matplotlib

## How to run
    pip install -r requirements.txt
    python eda.py

## Charts
![Grades](images/grade_distribution.png)
![Study time](images/studytime.png)
![Failures](images/failures.png)
![Absences](images/absences.png)

## Key findings
1. 67% of students passed (265 of 395). The mean grade was 10.4/20 and the median 11.
2. Past failures were linked to lower grades (correlation -0.36), the strongest negative link among numeric factors.
3. Students studying over 5 hours a week averaged about 11.3, compared with about 10.1 for those studying less.
4. Earlier grades were closely linked to the final grade (G2 correlation 0.90).
5. 38 students (about 10%) scored 0. Excluding them raises the mean grade from 10.4 to 11.5.

## Conclusion
Past failures and earlier grades (G1, G2) are the strongest predictors of the final grade. Study time has a smaller effect.

Author: Suhas A M