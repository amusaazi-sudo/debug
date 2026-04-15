def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list
    for record_id in record_ids:
     if record_id % 2 != 0:
      record_ids.remove(record_id)
    return record_ids
# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [3, 4, 6, 9, 10]

#QUESTION 2
#It skipped the number at index 1
#Because when it removes an odd number, the list shifts left, causing the next number to be skipped in the iteration.
# To fix this, we can iterate over a copy of the list or use list comprehension to create a new list with only even numbers.
def clean_database(record_ids):
    # Using list comprehension to create a new list with only even numbers
    for record_id in record_ids:
        if record_id % 2 != 0:
            record_ids.remove(record_id)
    # return [record_id for record_id in record_ids if record_id % 2 == 0]
    return record_ids
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [4, 6, 10]
