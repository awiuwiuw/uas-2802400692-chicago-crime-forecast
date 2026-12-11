# Predictive Analytics for Urban Crime: Incident Trends and Resource Planning

**Name:** Andrew Joey Willar  
**NIM:** 2802400692  
**Class:** LA18  
**Course:** Enterprise Analytics (ISYS6933003), UAS take-home project

## Case summary
Chicago police district commanders must decide each week how many patrol hours each district receives, but demand is uneven and changes with the season and weekday. This project forecasts the number of *reported* crime incidents per police district for the next seven days (Random Forest Regression, compared with a naive rule and Linear Regression) and turns the forecast into a patrol-hour allocation and surge-alert recommendation, evaluated by scenario simulation on a chronological test period.

## Dataset
- City of Chicago. (2001-Present). *Crimes - 2001 to Present*. Chicago Data Portal. https://data.cityofchicago.org/Public-Safety/Crimes-2001-to-Present/ijzp-q8t2
- License: the dataset page lists "See Terms of Use", i.e. the City of Chicago Data Terms of Use (https://www.chicago.gov/city/en/narr/foia/data_disclaimer.html). The data are provided "as is"; applications built on them must show the City's disclaimer, which the dashboard footer does:
  > This site provides applications using data that has been modified for use from its original source, www.cityofchicago.org, the official website of the City of Chicago. The City of Chicago makes no claims as to the content, accuracy, timeliness, or completeness of any of the data provided at this site. The data provided at this site is subject to change at any time. It is understood that the data provided at this site is being used at one’s own risk.
- Raw data: export of the Chicago Data Portal dataset (554,222 rows, downloaded 4 Dec 2026). The export stopped with a server error after the record of 4 Aug 2024 14:00, so it holds the most recent 554,217 incidents (4 Aug 2024 - 26 Nov 2026) plus the five lines of the error message, which the notebook removes, reduced to the columns used and stored as `data/raw/chicago_crimes_raw.csv.gz` (the full export is 156 MB, above GitHub's 50 MB warning level). If the file is missing, the notebook re-downloads a similar window (from 1 Aug 2024) through the public API; results can differ slightly because the portal revises records.

## Key questions
1. **Descriptive:** How are reported incidents distributed across districts, months, weekdays and hours, and which crime types dominate?
2. **Predictive:** Can previous incident counts, calendar features and police district forecast 7-day incidents per district better than a naive "same as last week" rule?
3. **Prescriptive:** If patrol hours are allocated in proportion to the forecast, how many hours are misallocated compared with equal or last-week allocation, and which districts should be flagged for a surge?

## Dashboard
`dashboard/dashboard.html` (standalone, no login; open it in a browser). Public link (GitHub Pages): https://awiuwiuw.github.io/uas-2802400692-chicago-crime-forecast/dashboard/dashboard.html
**Slides:** `slides/Chicago_Patrol_Analytics.pdf`

## How to run the notebook
```bash
pip install -r requirements.txt
cd notebook
jupyter notebook 2802400692_analysis.ipynb   # Kernel > Restart & Run All
```
The raw data file is included, so no download is needed. The notebook writes `data/processed/*.csv` and `dashboard/dashboard.html`. The random seed is fixed (42).

## Repository structure
`report/` final report | `notebook/` analysis | `dashboard/` HTML dashboard and screenshots | `slides/` presentation (PDF) | `data/raw`, `data/processed` | `pipeline/data_pipeline.png`

## Use of AI tools
Claude (Anthropic, chat interface) was used to draft and debug the notebook code, suggest the 7-day target design and the scenario simulation, and edit report language. Example prompts: "Build a Python notebook that forecasts 7-day crime counts per Chicago district with Random Forest"; "Create a standalone Plotly dashboard with KPI cards and a district filter". Claude Code (Claude desktop app) was used at the end to check the report, slides and dashboard against the exam guide and the notebook outputs. I reviewed the code, ran it myself, and all numbers in the report come from my own notebook run. What I changed: I reworked the dashboard design several times and decided which information to turn into charts, so that each view answers one key question; I checked the dashboard for layout problems and had them corrected; and after the final check I approved the corrections to the report, notebook text, README and slides (the explanation of the stopped export, the license and disclaimer, and the table and chart fixes). Details are in Appendix A of the report.
