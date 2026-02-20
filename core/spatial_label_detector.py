def find_nearest_label(labels, box):
    x, y, w, h = box
    box_center_y = y + h / 2

    closest_label = None
    min_distance = float("inf")

    for label in labels:
        distance = abs(label["center_y"] - box_center_y)

        if distance < min_distance:
            min_distance = distance
            closest_label = label

    return closest_label
