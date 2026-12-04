from src.classifier import ComplaintClassifier

def main() -> None:

    classifier = ComplaintClassifier()

    complaint = input("Enter customer complaint: ")

    category = classifier.classify(complaint)

    print(f"Category: {category}")

if __name__ == '__main__':
    main()