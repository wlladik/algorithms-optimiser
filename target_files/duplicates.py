# target_files/duplicates.py

def find_all_duplicates(items):
    """
    Function searching for duplicates.
    Complexity O(n^2) - 'not in' .
    """
    duplicates = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                if items[i] not in duplicates:
                    duplicates.append(items[i])
    return duplicates