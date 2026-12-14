def count_pieces(lengths, piece_length):
    total = 0
    for log_length in lengths:
        total = total + log_length // piece_length
    return total


def max_piece_length(lengths, k):
    low = 1
    high = max(lengths)
    best = 0
    while low <= high:
        mid = (low + high) // 2
        if count_pieces(lengths, mid) >= k:
            best = mid
            low = mid + 1
        else:
            high = mid - 1
    return best


if __name__ == '__main__':
    lengths = [10, 15, 20]
    k = 5
    print("Максимальна довжина шматка:", max_piece_length(lengths, k))