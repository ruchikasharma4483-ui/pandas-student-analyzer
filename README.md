# Student Marks & Attendance Analyzer (Pandas)

Reads student records (`name mark1 mark2 mark3 attendance`) into a Pandas DataFrame, computes unrounded averages for comparisons and formatted two-decimal averages for display and `student_report.csv`, checks pass criteria (each subject mark >= 40 and attendance >= 75), identifies the top student (first student wins on ties), displays pass count and failed students in input order (or `None`), and writes `student_report.csv`.

## Sample Input / Output Pairs

### 1. Topper Tie & Attendance Fail Case
Input:
4
Aarav 90 90 90 85
Diya 90 90 90 92
Kabir 80 85 75 70
Meera 60 65 70 80

Output:
Class Average: 81.25
Top Student: Aarav (90.00)
Passed Students: 3
Failed Students: Kabir

### 2. All Students Pass Case
Input:
2
Rohan 75 80 85 90
Simran 60 55 50 75

Output:
Class Average: 67.50
Top Student: Rohan (80.00)
Passed Students: 2
Failed Students: None

### 3. Subject Mark Below 40 & Decimal Average Case
Input:
3
Ananya 70 71 71 88
Vikram 39 95 90 95
Tara 50 52 53 74.5

Output:
Class Average: 65.67
Top Student: Vikram (74.67)
Passed Students: 1
Failed Students: Vikram, Tara
