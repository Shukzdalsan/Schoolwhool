# Define factorial(n): base case returns 1 when n <= 1; otherwise n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# Define total_size(folder): recursively sum file sizes inside nested folder dicts
def total_size(folder):
    # Start running total at 0
    size = 0
    # Loop over each value (subfolder dict or file size int) in folder
    for value in folder.values():
        # If value is a subfolder dict, add its recursive total_size
        if isinstance(value, dict):
            size += total_size(value)
        # Otherwise value is a file size number, so add it directly
        else:
            size += value
    # Return the total size
    return size


# Import both functions from review_stats/recursion_tools.py into your notebook
# from review_stats.recursion_tools import factorial, total_size
