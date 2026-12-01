
from evaluation_module import evaluate_model

accuracy, matrix, report, categories = evaluate_model()

print("MODEL ACCURACY:")
print(f"{accuracy * 100:.2f}%")

print("\nCONFUSION MATRIX:")
print(matrix)

print("\nCLASSIFICATION REPORT:")

for category in categories:

    print("\nCategory:", category)

    print(
        "Precision:",
        round(report[category]["precision"], 2)
    )

    print(
        "Recall:",
        round(report[category]["recall"], 2)
    )

    print(
        "F1 Score:",
        round(report[category]["f1-score"], 2)
    )
