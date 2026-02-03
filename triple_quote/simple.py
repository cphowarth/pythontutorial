def file_reader(file_name):
    for row in open(file_name, "r"):
        yield row

file_read = file_reader("input")
row_count = 0

for row in file_read:
    row_count += 1
    print(f"Row contents is {row}")

#mystring = """I don't like. Let's include "some double" quotes"""
#print(mystring)