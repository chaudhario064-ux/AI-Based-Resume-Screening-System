
from text_classifier import classify_resume


resume = """
I have experience in Python, SQL, Excel and Power BI.
I have created data analysis dashboards.
I can clean data and generate business reports.
"""


result = classify_resume(resume)

print("RESUME TEXT:")
print(resume)

print("\nPREDICTED CATEGORY:")
print(result)
