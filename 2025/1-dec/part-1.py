filename = '2025/1-dec/input.txt'

def get_password():
    dail: int = 50
    password: int = 0    # Initialize number of times arrow point to 0

    def get_pos(turn: str):
        move, num = turn[0:1], int(turn[1:])
        
        if move == 'L':
            result = (dail - num + 100) % 100
        else:
            result = dail + num
            if result > 99:
                result = result % 100
            
        return result
        
    with open(filename, 'r') as file:
        lines = file.readlines()

        for line in lines:
            turn = line.removesuffix(str("\n"))

            pos = get_pos(turn=turn)
            if pos == 0:
                password += 1
            dail = pos

    print(password)

    
get_password()

