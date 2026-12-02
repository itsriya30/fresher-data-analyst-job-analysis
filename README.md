\# Fresher Data Analyst Job Market Analysis (India)



\## Problem

Which skills and roles appear most in fresher-level analyst job postings in India?



\## Data

\- Source: \[Indian Job Market Dataset 2025](https://www.kaggle.com/datasets/shivamshrivastava21/indian-job-market-dataset-2025-2026) on Kaggle

\- Licence: CC BY-NC-SA 4.0 (credit the creator, share cleaned data under the same licence, non-commercial use)

\- Size: 97,929 postings; 107 matched my filter

\- Source websites and posting dates are not stated by the dataset creator, so I could not verify them.

\- The dataset is not included in this repo. Download it from Kaggle to run the scripts.



\## Method



Step	 	   File	                                                What it does

1		    filter\_jobs.py	                                 		 Kept analyst titles with minimum experience of 0-1 years

2		    check\_data.py, inspect\_data.py		                Checked missing values and duplicates

3		    clean\_data.py	                                   	Removed 1 repeated jobId, labelled roles, blanked hidden salaries

4	    	check\_duplicates.py		                        		Treated same title, company, location and description as likely reposts; removed 3 rows (assumption, as job IDs differed)

5	    	skills.py, clean\_skills.py	                    		Split skill tags, merged Excel and SQL variants, removed general words

6	    	clean\_company.py                            				Standardised the HSBC spelling only

7	    	charts.py			                              				Made the charts

8		    analysis.sql		                            				MySQL queries on role, company and location counts
  
9  	    	Excel 					                              		Built a bar chart and PivotTables, and cross-checked role counts with COUNTIF



Final sample: 103 jobs (55 Business Analyst, 48 Data Analyst).



\## Findings

\- In 48 Data Analyst jobs, Power BI was the most frequently tagged skill (33.3%), then Excel (27.1%), SQL (25.0%), Python (20.8%) and Tableau (16.7%).

\- JPMorgan Chase Bank had the most postings (5), then Amazon (4). Most companies had 1-3.

\- Bengaluru was the most common single-city location for Data Analyst jobs (10), then Gurugram (5). Some postings listed several cities in one field, so counts are approximate.

\- Role counts matched across Python, MySQL and Excel.



!\[Top skills](top\_skills.png)

!\[Jobs by role](job\_roles.png)

!\[Excel skills chart](excel\_skills\_chart.png)

!\[Excel roles chart](excel\_roles\_chart.png)



\## What this means for freshers

\- In this sample, Power BI, Excel, SQL and Python were the most frequently tagged tools, so they are reasonable skills to practise first.

\- Many tags were general (e.g. data management, data collection), so reading full job descriptions would give a clearer picture.

\- Next step: analyse the job description text to confirm these skill patterns.



\## Limitations

\- Results describe only this filtered sample, not the whole job market.

\- I used skill tags, not full job descriptions.

\- Source websites and posting dates are unverified.

\- The 0-1 year filter uses minimum experience, so some ranges go higher.

\- Skill percentages show how often a skill was tagged, not how advanced it must be.



\## Tools

Python (pandas, matplotlib), MySQL, Excel (PivotTable, PivotChart, COUNTIF, charts)



