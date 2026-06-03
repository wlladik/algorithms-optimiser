# target_files/string_builder.py

def generate_csv_report(data_list):
    """
    Generating CSV.
    Every concatenation += makes Python use the memory.
    Complexity: O(n^2).
    """
    csv_result = ""
    for item in data_list:
        csv_result = csv_result + str(item) + ","

    if csv_result:
        csv_result = csv_result[:-1]

    return csv_result