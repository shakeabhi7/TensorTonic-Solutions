def min_max_scaling(data):
    """
    Scale each column of the data matrix to the [0, 1] range.
    """
    rows = len(data)
    cols = len(data[0])

    #step 1: column -wise min & max
    col_min =[float('inf')]*cols
    col_max = [float('-inf')]*cols

    for row in data:
        for j in range(cols):
            col_min[j] = min(col_min[j],row[j])
            col_max[j] = max(col_max[j],row[j])
    # step 2: scaling
    result = []

    for row in data:
        new_row = []
        for j in range(cols):
            min_val = col_min[j]
            max_val = col_max[j]

            if max_val == min_val:
                new_row.append(0.0)
            else:
                scaled = (row[j] - min_val) / (max_val - min_val)
                new_row.append(float(scaled))
        result.append(new_row)
    return result