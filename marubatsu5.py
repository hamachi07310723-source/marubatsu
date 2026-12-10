square = {1:"１",2:"２",3:"３",4:"４",5:"５",6:"６",7:"７",8:"８",9:"９",10:"⚪︎",11:"×"}
def board():
    print(" " + square[1] + " | " + square[2] +" | " + square[3])
    print("----+----+----")
    print(" " + square[4] + " | " + square[5] +" | " + square[6])
    print("----+----+----")
    print(" " + square[7] + " | " + square[8] +" | " + square[9])

board()

def write(icon):
    while True:
        number = input("数字を選べ！")
        if number.isdigit() == True and square[int(number)].isdigit() == True:
            square[int(number)] = icon
            board()
            break




def judge(icon):
    if (square[1] == square[2] == square[3] == icon or square[4] == square[5] == square[6] == icon or square[7] == square[8] == square[9]
 == icon or square[1] == square[4] == square[7] == icon or square[2] == square[5] == square[8] == icon or square[3] == square[6] == square[9]
 == icon or square[1] == square[5] == square[9]
 == icon or square[3] == square[5] == square[7] == icon):
        print(icon + "の勝ち！")
        exit()

for i in range(4):
    write("⚪︎")
    judge("⚪︎")
    write("×")
    judge("×")

write("⚪︎")
judge("⚪︎")

print("引き分け")
