import json

from helpers import generate_dataset

def main():
    dataset = generate_dataset()
    with open("Data/dataset.json", "w") as f:
        json.dump(dataset, f, indent=2)

if __name__ == "__main__":
    main()