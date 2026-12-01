
from keyword_extractor import extract_keywords


resume_text = """
I have experience in Python programming, SQL database management,
Microsoft Excel, Power BI dashboards, data analysis,
machine learning, data visualization and business reporting.

I have worked on projects involving Python, SQL and data cleaning.
"""


keywords = extract_keywords(resume_text, top_n=10)

print("ORIGINAL RESUME TEXT:")
print(resume_text)

print("\nEXTRACTED KEYWORDS:")

for index, keyword in enumerate(keywords, start=1):

    print(index, keyword)
