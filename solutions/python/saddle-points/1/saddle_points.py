def saddle_points(matrix):
    if not matrix:
        return []

    rows_count = len(matrix)
    cols_count = len(matrix[0])
    
    t_matrix = [[] for _ in range(cols_count)]    
    
    for row in matrix:
        if len(row) != cols_count:
            raise ValueError("irregular matrix")
        for index, element in enumerate(row):
            t_matrix[index].append(element)

    sorted_points = []
    for i in range(rows_count):
        for j in range(cols_count):
            if matrix[i][j] == max(matrix[i]) and matrix[i][j] == min(t_matrix[j]):
                sorted_points.append({"row": i + 1, "column": j + 1})

    return sorted_points
    
    
