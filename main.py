from src.classifier import ComplaintClassifier

def main() -> None:

    classifier = ComplaintClassifier()

    complaint = input("Enter customer complaint: ")

    for strategy in ("zero_shot", "few_shot"):
        category = classifier.classify(complaint, strategy)
        print(f"{strategy}: {category}")


if __name__ == '__main__':
    main()