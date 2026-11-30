import pandas as pd

def main():
    n = int(input().strip())
    records = []

    for _ in range(n):
        parts = input().strip().split()
        name = parts[0]
        marks = int(parts[1])
        attendance = int(parts[2])
        records.append({"Name": name, "Marks": marks, "Attendance": attendance})

    df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])

    if df.empty:
        print("No Eligible Students")
        return

    # Filter: marks >= 60 and attendance >= 75
    eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

    if eligible.empty:
        print("No Eligible Students")
        return

    # Sort: marks descending, name ascending on tie
    eligible = eligible.sort_values(by=["Marks", "Name"], ascending=[False, True])

    print(eligible.to_string(index=False))
    print(f"Total Eligible Students: {len(eligible)}")

if __name__ == "__main__":
    main()
