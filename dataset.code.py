import pandas as pd

import matplotlib.pyplot as plt

 



data = pd.read_csv("AI_Job_Market_Trends_2026.csv")

 



data['job_title'].value_counts().plot(kind='bar')

plt.title("Job Title Distribution")

plt.show()

 



data['hiring_urgency'].value_counts().plot(kind='pie')

plt.title("Hiring Urgency")

plt.show()

 



data['job_posting_month'].plot()

plt.title("Job Posting Month Trend")

plt.show()

 


plt.scatter(data['years_experience'], data['salary'])

plt.title("Experience vs Salary")

plt.xlabel("Years of Experience")

plt.ylabel("Salary")

plt.show()

