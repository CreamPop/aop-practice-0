#Самостійна робота №3
#Дисципліна:** Алгоритмізація та основи програмування
#Виконав:** студент групи Б2F501ЗОН26 213з Honcharenko Oleh

def max_piece_length(lengths: list[int], k: int) -> int:
    if not lengths or k <= 0:
        return 0

    left = 1
    right = max(lengths)
    best = 0

    while left <= right:
        mid = left + (right - left) // 2
        pieces = 0
        for length in lengths:
            pieces += length // mid

        if pieces >= k:
            best = mid
            left = mid + 1
        else:
            right = mid - 1

    return best


lengths = [10, 15, 20]
k = 5

print(max_piece_length(lengths, k))
