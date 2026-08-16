from csv_handler import load_data
from data_cleaning import clean_data
from data_analysis import summary
from statistics import numeric_statistics

FILE = "sample_data.csv"

def main():
    rows = load_data(FILE)
    rows = clean_data(rows)

    print("\n=== PYTHON DATA ANALYSIS TOOLKIT ===")
    print(f"Records: {len(rows)}")

    print("\n--- Dataset Summary ---")
    for key, value in summary(rows).items():
        print(f"{key}: {value}")

    print("\n--- Numeric Statistics ---")
    for column, stats in numeric_statistics(rows).items():
        print(column)
        for name, value in stats.items():
            print(f"  {name}: {value}")

if __name__ == "__main__":
    main()
