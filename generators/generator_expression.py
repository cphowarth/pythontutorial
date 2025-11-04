csv_gen = (row for row in open("techcrunch.csv"))
row_count = 0

for row in csv_gen:
    row_count += 1

print(f"Row count is {row_count}")