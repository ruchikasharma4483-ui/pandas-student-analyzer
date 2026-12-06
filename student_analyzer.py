import pandas as pd


def main() -> None:
    while True:
        first_line = input().strip()
        if first_line:
            n = int(first_line)
            break

    records = []
    count = 0
    while count < n:
        line = input().strip()
        if not line:
            continue
        parts = line.split()
        name = parts[0]
        m1 = float(parts[1])
        m2 = float(parts[2])
        m3 = float(parts[3])
        attendance = float(parts[4])
        records.append({
            "name": name,
            "mark1": m1,
            "mark2": m2,
            "mark3": m3,
            "attendance": attendance,
        })
        count += 1

    df = pd.DataFrame(
        records,
        columns=["name", "mark1", "mark2", "mark3", "attendance"],
    )
    for col in ["mark1", "mark2", "mark3", "attendance"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["average"] = df[["mark1", "mark2", "mark3"]].mean(axis=1)

    passed_mask = (
        (df["mark1"] >= 40)
        & (df["mark2"] >= 40)
        & (df["mark3"] >= 40)
        & (df["attendance"] >= 75)
    )
    df["result"] = ["Pass" if p else "Fail" for p in passed_mask]

    class_avg = float(df["average"].mean())
    top_idx = int(df["average"].idxmax())
    top_name = str(df.loc[top_idx, "name"])
    top_avg = float(df.loc[top_idx, "average"])

    pass_count = int(passed_mask.sum())
    failed_names = df.loc[~passed_mask, "name"].tolist()
    failed_display = ", ".join(failed_names) if failed_names else "None"

    print(f"Class Average: {class_avg:.2f}")
    print(f"Top Student: {top_name} ({top_avg:.2f})")
    print(f"Passed Students: {pass_count}")
    print(f"Failed Students: {failed_display}")

    report_df = df.copy()
    report_df["average"] = report_df["average"].map(lambda x: f"{x:.2f}")
    report_df.to_csv("student_report.csv", index=False)


if __name__ == "__main__":
    main()
