
dimensions = [
    "Factual Accuracy",
    "Instruction Following",
    "Relevance",
    "Completeness",
    "Clarity",
    "Reasoning Quality"
]

scores = {}

print("=" * 40)
print("       OPENEVAL SCORE CALCULATOR")
print("=" * 40)

print("\nEnter a score between 1 and 5.")
print("Enter N/A if a dimension does not apply.\n")

for dimension in dimensions:
    while True:
        answer = input(f"{dimension}: ").strip()

        if answer.lower() == "n/a":
            scores[dimension] = None
            break

        try:
            score = int(answer)

            if 1 <= score <= 5:
                scores[dimension] = score
                break

            print("Please enter a number between 1 and 5.")

        except ValueError:
            print("Invalid entry. Enter 1-5 or N/A.")

valid_scores = [
    score for score in scores.values()
    if score is not None
]

print("\n" + "=" * 40)
print("           EVALUATION RESULTS")
print("=" * 40)

for dimension, score in scores.items():
    result = str(score) + "/5" if score is not None else "N/A"
    print(f"{dimension}: {result}")

if valid_scores:
    average = sum(valid_scores) / len(valid_scores)

    print("\nOverall Score: {:.2f}/5".format(average))

    if average >= 4.5:
        print("Assessment: Excellent")
    elif average >= 3.5:
        print("Assessment: Good")
    elif average >= 2.5:
        print("Assessment: Acceptable")
    elif average >= 1.5:
        print("Assessment: Poor")
    else:
        print("Assessment: Very Poor")

else:
    print("\nNo applicable scores were entered.")

print("\nThank you for using OpenEval Lab.")
