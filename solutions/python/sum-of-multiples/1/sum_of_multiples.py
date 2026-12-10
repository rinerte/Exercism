def sum_of_multiples(limit, multiples):
    points = set([0])

    for item in multiples:
        if item == 0:
            continue
        for point in range(item, limit, item):
            points.add(point)

    return sum(points)
