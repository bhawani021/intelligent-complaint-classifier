import json
from pathlib import Path

def main() -> None:
    complaints = json.loads(
        Path("data/complaints.json").read_text()
    )

    print(f"Total complaints: {len(complaints)}")

    for complaint in complaints:
        print(
            f"{complaint['id']} | "
            f"{complaint['category']} | "
            f"{complaint['complaint']}"
        )

if __name__ == '__main__':
    main()