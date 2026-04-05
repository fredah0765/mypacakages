def top_n (items, n):
    """Return the top n items in an array, in desc order.
    Args:
        items: The array of items.
        n: The number of top items to return.
    Returns:
        The top n items in the array, in desc order.

    Examples:
        >>> top_n([3, 1, 4, 1, 5], 3)
        [5, 4, 3]
    """
    for i in range(n):
        for j in range(len(items)-1-i):
            if items[j] < items[j+1]:
                items[j], items[j+1] = items[j+1], items[j]

    top_n_items = items[:n]
    return top_n[ ::-1]


