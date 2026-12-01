
from data_processor import clean_candidate_data, get_data_summary


candidates = [
    {
        "Name": "Rahul",
        "Email": "rahul@gmail.com",
        "Phone": "9876543210"
    },
    {
        "Name": "Amit",
        "Email": "amit@gmail.com",
        "Phone": None
    },
    {
        "Name": "Rahul Duplicate",
        "Email": "rahul@gmail.com",
        "Phone": "9876543210"
    },
    {
        "Name": None,
        "Email": "priya@gmail.com",
        "Phone": "9123456780"
    }
]


print("ORIGINAL DATA:")
print(candidates)


cleaned_data = clean_candidate_data(candidates)

print("\nCLEANED DATA:")
print(cleaned_data)


summary = get_data_summary(cleaned_data)

print("\nDATA SUMMARY:")
print(summary)
