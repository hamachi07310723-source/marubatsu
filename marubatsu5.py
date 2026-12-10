a = "a"
b = "b"
c = "c"
d = "d"
e = "e"
f = "f"
g = "g"
h = "h"
i = "i"
j = "j"
def board():
    print(" " + a + " | " + b +" | " + c)
    print("---+---+---")
    print(" " + d + " | " + e +" | " + f)
    print("---+---+---")
    print(" " + g + " | " + h +" | " + i)

def write(icon):
    global j, a, b, c, d, e, f, g, h, i
    while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
        j = input(icon + "の番です。置きたい場所を選んでください。")
        if j == "a" and a == " ":
            a = icon  #マスを空白から◯に置き換え
            break
        elif j == "b" and b == " ":
            b = icon
            break
        elif j == "c" and c == " ":
            c = icon
            break
        elif j == "d"  and d == " ":
            d = icon
            break
        elif j == "e"  and e == " ":
            e = icon
            break
        elif j == "f" and f == " ":
            f = icon
            break
        elif j == "g" and g == " ":
            g = icon
            break
        elif j == "h" and h == " ":
            h = icon
            break
        elif j == "i" and i == " ":
            i = icon
            break

def judge(icon):
    if a == b == c == icon or d == e == f == icon or g == h == i == icon or a == d == g == icon or b == e == h == icon or c == f == i == icon or a == e == i == icon or c == e == g == icon:
        print(icon + "の勝ち！")
        exit()

###ここから本編###

print("先行が◯のまるバツゲームです")
board()

a = " "
b = " "
c = " "
d = " "
e = " "
f = " "
g = " "
h = " "
i = " "
j = "j"

for x in range(4):
    write("◯")
    board()
    judge("◯")
    write("×")
    board()
    judge("×")

write("◯")
board()
judge("◯")
print("ひきわけ")