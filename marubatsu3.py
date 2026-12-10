#ゲームを直感的にわかりやすく
a = "a"
b = "b"
c = "c"
d = "d"
e = "e"
f = "f"
g = "g"
h = "h"
i = "i"

print("先行が◯のまるバツゲームです")

def board():
    print(" " + a + " | " + b +" | " + c)
    print("---+---+---")
    print(" " + d + " | " + e +" | " + f)
    print("---+---+---")
    print(" " + g + " | " + h +" | " + i)

board()

#空白のマスにし直す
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


##ターン1
#正しくマスが選ばれるまで繰り返す
while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
    j = input("◯の番です。置きたい場所を選んでください。")
    if j == "a":
        a = "◯"  #マスを空白から◯に置き換え
        break
    elif j == "b":
        b = "◯"
        break
    elif j == "c":
        c = "◯"
        break
    elif j == "d":
        d = "◯"
        break
    elif j == "e":
        e = "◯"
        break
    elif j == "f":
        f = "◯"
        break
    elif j == "g":
        g = "◯"
        break
    elif j == "h":
        h = "◯"
        break
    elif j == "i":
        i = "◯"
        break

board()

##ターン2
while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
    j =input("×の番です。置きたい場所を選んでください。")
    if j == "a" and a == " ":
        a = "×"
        break
    elif j == "b" and b ==" ":
        b = "×"
        break
    elif j == "c" and c ==" ":
        c = "×"
        break
    elif j == "d" and d ==" ":
        d = "×"
        break
    elif j == "e" and e ==" ":
        e = "×"
        break
    elif j == "f" and f ==" ":
        f = "×"
        break
    elif j == "g" and g ==" ":
        g = "×"
        break
    elif j == "h" and h ==" ":
        h = "×"
        break
    elif j == "i" and i ==" ":
        i = "×"
        break

board()

##ターン3
while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
    j =input("◯の番です。置きたい場所を選んでください。")
    if j == "a" and a == " ":
        a = "◯"
        break
    elif j == "b" and b ==" ":
        b = "◯"
        break
    elif j == "c" and c ==" ":
        c = "◯"
        break
    elif j == "d" and d ==" ":
        d = "◯"
        break
    elif j == "e" and e ==" ":
        e = "◯"
        break
    elif j == "f" and f ==" ":
        f = "◯"
        break
    elif j == "g" and g ==" ":
        g = "◯"
        break
    elif j == "h" and h ==" ":
        h = "◯"
        break
    elif j == "i" and i ==" ":
        i = "◯"
        break

board()

##ターン4
while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
    j = input("×の番です。置きたい場所を選んでください。")
    if j == "a" and a == " ":
        a = "×"
        break
    elif j == "b" and b ==" ":
        b = "×"
        break
    elif j == "c" and c ==" ":
        c = "×"
        break
    elif j == "d" and d ==" ":
        d = "×"
        break
    elif j == "e" and e ==" ":
        e = "×"
        break
    elif j == "f" and f ==" ":
        f = "×"
        break
    elif j == "g" and g ==" ":
        g = "×"
        break
    elif j == "h" and h ==" ":
        h = "×"
        break
    elif j == "i" and i ==" ":
        i = "×"
        break

board()

##ターン5
while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
    j =input("◯の番です。置きたい場所を選んでください。")
    if j == "a" and a == " ":
        a = "◯"
        break
    elif j == "b" and b ==" ":
        b = "◯"
        break
    elif j == "c" and c ==" ":
        c = "◯"
        break
    elif j == "d" and d ==" ":
        d = "◯"
        break
    elif j == "e" and e ==" ":
        e = "◯"
        break
    elif j == "f" and f ==" ":
        f = "◯"
        break
    elif j == "g" and g ==" ":
        g = "◯"
        break
    elif j == "h" and h ==" ":
        h = "◯"
        break
    elif j == "i" and i ==" ":
        i = "◯"
        break

board()


#勝利判定
def judge_maru():
    if a == b == c == "◯" or d == e == f == "◯" or g == h == i == "◯" or a == d == g == "◯" or b == e == h == "◯" or c == f == i == "◯" or a == e == i == "◯" or c == e == g == "◯":
        print("◯の勝ち！")
        exit()

judge_maru()

##ターン6
while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
    j =input("×の番です。置きたい場所を選んでください。")
    if j == "a" and a == " ":
        a = "×"
        break
    elif j == "b" and b ==" ":
        b = "×"
        break
    elif j == "c" and c ==" ":
        c = "×"
        break
    elif j == "d" and d ==" ":
        d = "×"
        break
    elif j == "e" and e ==" ":
        e = "×"
        break
    elif j == "f" and f ==" ":
        f = "×"
        break
    elif j == "g" and g ==" ":
        g = "×"
        break
    elif j == "h" and h ==" ":
        h = "×"
        break
    elif j == "i" and i ==" ":
        i = "×"
        break

board()

#勝利判定
def judge_batsu():
    if a == b == c == "×" or d == e == f == "×" or g == h == i == "×" or a == d == g == "×" or b == e == h == "×" or c == f == i == "×" or a == e == i == "×" or c == e == g == "×":
        print("×の勝ち！")
        exit()

judge_batsu()

##ターン7
while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
    j =input("◯の番です。置きたい場所を選んでください。")
    if j == "a" and a == " ":
        a = "◯"
        break
    elif j == "b" and b ==" ":
        b = "◯"
        break
    elif j == "c" and c ==" ":
        c = "◯"
        break
    elif j == "d" and d ==" ":
        d = "◯"
        break
    elif j == "e" and e ==" ":
        e = "◯"
        break
    elif j == "f" and f ==" ":
        f = "◯"
        break
    elif j == "g" and g ==" ":
        g = "◯"
        break
    elif j == "h" and h ==" ":
        h = "◯"
        break
    elif j == "i" and i ==" ":
        i = "◯"
        break

board()

#勝利判定
judge_maru()


##ターン8
while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
    j =input("×の番です。置きたい場所を選んでください。")
    if j == "a" and a == " ":
        a = "×"
        break
    elif j == "b" and b ==" ":
        b = "×"
        break
    elif j == "c" and c ==" ":
        c = "×"
        break
    elif j == "d" and d ==" ":
        d = "×"
        break
    elif j == "e" and e ==" ":
        e = "×"
        break
    elif j == "f" and f ==" ":
        f = "×"
        break
    elif j == "g" and g ==" ":
        g = "×"
        break
    elif j == "h" and h ==" ":
        h = "×"
        break
    elif j == "i" and i ==" ":
        i = "×"
        break

board()
#勝利判定
judge_batsu()


##ターン9
while j != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i":
    j =input("◯の番です。置きたい場所を選んでください。")
    if j == "a" and a == " ":
        a = "◯"
        break
    elif j == "b" and b ==" ":
        b = "◯"
        break
    elif j == "c" and c ==" ":
        c = "◯"
        break
    elif j == "d" and d ==" ":
        d = "◯"
        break
    elif j == "e" and e ==" ":
        e = "◯"
        break
    elif j == "f" and f ==" ":
        f = "◯"
        break
    elif j == "g" and g ==" ":
        g = "◯"
        break
    elif j == "h" and h ==" ":
        h = "◯"
        break
    elif j == "i" and i ==" ":
        i = "◯"
        break

board()


#勝利判定
judge_maru()

pint("引き分けやね")