filepath = "2025/2-dec/input.txt"

with open(filepath, 'r') as file:
    ranges = file.read().split(',')

    sum_of_invalid_id = 0

    for r in ranges:
        low, high = r.split('-')
        start = int(low)
        end = int(high) + 1

        for id in range(start, end):
            id_str = str(id)
            print()
            if len(id_str) % 2 == 0:
                left_half, right_half = id_str[: len(id_str)//2], id_str[len(id_str)//2 :]
                if left_half == right_half:
                    sum_of_invalid_id += int(id_str)

    print(sum_of_invalid_id)
        
    
