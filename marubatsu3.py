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
print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)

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




print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)

##ターン2
k = "k"
while k != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i" or j:
    k =input("×の番です。置きたい場所を選んでください。")
    if k == "a" and a == " ":
        a = "×"
        break
    elif k == "b" and b ==" ":
        b = "×"
        break
    elif k == "c" and c ==" ":
        c = "×"
        break
    elif k == "d" and d ==" ":
        d = "×"
        break
    elif k == "e" and e ==" ":
        e = "×"
        break
    elif k == "f" and f ==" ":
        f = "×"
        break
    elif k == "g" and g ==" ":
        g = "×"
        break
    elif k == "h" and h ==" ":
        h = "×"
        break
    elif k == "i" and i ==" ":
        i = "×"
        break

print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)

##ターン3
l = "l"
while l != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i" or j or k:
    l =input("◯の番です。置きたい場所を選んでください。")
    if l == "a" and a == " ":
        a = "◯"
        break
    elif l == "b" and b ==" ":
        b = "◯"
        break
    elif l == "c" and c ==" ":
        c = "◯"
        break
    elif l == "d" and d ==" ":
        d = "◯"
        break
    elif l == "e" and e ==" ":
        e = "◯"
        break
    elif l == "f" and f ==" ":
        f = "◯"
        break
    elif l == "g" and g ==" ":
        g = "◯"
        break
    elif l == "h" and h ==" ":
        h = "◯"
        break
    elif l == "i" and i ==" ":
        i = "◯"
        break

print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)

##ターン4
m = "m"
while m != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i" or j or k or l:
    m = input("×の番です。置きたい場所を選んでください。")
    if m == "a" and a == " ":
        a = "×"
        break
    elif m == "b" and b ==" ":
        b = "×"
        break
    elif m == "c" and c ==" ":
        c = "×"
        break
    elif m == "d" and d ==" ":
        d = "×"
        break
    elif m == "e" and e ==" ":
        e = "×"
        break
    elif m == "f" and f ==" ":
        f = "×"
        break
    elif m == "g" and g ==" ":
        g = "×"
        break
    elif m == "h" and h ==" ":
        h = "×"
        break
    elif m == "i" and i ==" ":
        i = "×"
        break

print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)

##ターン5
n = "n"
while n != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i" or j or k or l or m:
    n =input("◯の番です。置きたい場所を選んでください。")
    if n == "a" and a == " ":
        a = "◯"
        break
    elif n == "b" and b ==" ":
        b = "◯"
        break
    elif n == "c" and c ==" ":
        c = "◯"
        break
    elif n == "d" and d ==" ":
        d = "◯"
        break
    elif n == "e" and e ==" ":
        e = "◯"
        break
    elif n == "f" and f ==" ":
        f = "◯"
        break
    elif n == "g" and g ==" ":
        g = "◯"
        break
    elif n == "h" and h ==" ":
        h = "◯"
        break
    elif n == "i" and i ==" ":
        i = "◯"
        break

print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)


#勝利判定
if a == "◯" and b == "◯" and c == "◯":
    print("◯の勝ち！")
    exit()

if d == "◯" and e == "◯" and f == "◯":
    print("◯の勝ち！")
    exit()

if g == "◯" and h == "◯" and i == "◯":
    print("◯の勝ち！")
    exit()

if a == "◯" and d == "◯" and g == "◯":
    print("◯の勝ち！")
    exit()

if b == "◯" and e == "◯" and h == "◯":
    print("◯の勝ち！")
    exit()

if c == "◯" and f == "◯" and i == "◯":
    print("◯の勝ち！")
    exit()

if a == "◯" and e == "◯" and i == "◯":
    print("◯の勝ち！")
    exit()

if c == "◯" and e == "◯" and g == "◯":
    print("◯の勝ち！")
    exit()


##ターン6
o = "o"
while o != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i" or j or k or l or m or n:
    o =input("×の番です。置きたい場所を選んでください。")
    if o == "a" and a == " ":
        a = "×"
        break
    elif o == "b" and b ==" ":
        b = "×"
        break
    elif o == "c" and c ==" ":
        c = "×"
        break
    elif o == "d" and d ==" ":
        d = "×"
        break
    elif o == "e" and e ==" ":
        e = "×"
        break
    elif o == "f" and f ==" ":
        f = "×"
        break
    elif o == "g" and g ==" ":
        g = "×"
        break
    elif o == "h" and h ==" ":
        h = "×"
        break
    elif o == "i" and i ==" ":
        i = "×"
        break

print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)

#勝利判定
if a == "×" and b == "×" and c == "×":
    print("×の勝ち！")
    exit()

if d == "×" and e == "×" and f == "×":
    print("×の勝ち！")
    exit()

if g == "×" and h == "×" and i == "×":
    print("×の勝ち！")
    exit()

if a == "×" and d == "×" and g == "×":
    print("×の勝ち！")
    exit()

if b == "×" and e == "×" and h == "×":
    print("×の勝ち！")
    exit()

if c == "×" and f == "×" and i == "×":
    print("×の勝ち！")
    exit()

if a == "×" and e == "×" and i == "×":
    print("×の勝ち！")
    exit()

if c == "×" and e == "×" and g == "×":
    print("×の勝ち！")
    exit()


##ターン7
p = "p"
while p != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i" or j or k or l or m or n or o:
    p =input("◯の番です。置きたい場所を選んでください。")
    if p == "a" and a == " ":
        a = "◯"
        break
    elif p == "b" and b ==" ":
        b = "◯"
        break
    elif p == "c" and c ==" ":
        c = "◯"
        break
    elif p == "d" and d ==" ":
        d = "◯"
        break
    elif p == "e" and e ==" ":
        e = "◯"
        break
    elif p == "f" and f ==" ":
        f = "◯"
        break
    elif p == "g" and g ==" ":
        g = "◯"
        break
    elif p == "h" and h ==" ":
        h = "◯"
        break
    elif p == "i" and i ==" ":
        i = "◯"
        break

print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)

#勝利判定
if a == "◯" and b == "◯" and c == "◯":
    print("◯の勝ち！")
    exit()

if d == "◯" and e == "◯" and f == "◯":
    print("◯の勝ち！")
    exit()

if g == "◯" and h == "◯" and i == "◯":
    print("◯の勝ち！")
    exit()

if a == "◯" and d == "◯" and g == "◯":
    print("◯の勝ち！")
    exit()

if b == "◯" and e == "◯" and h == "◯":
    print("◯の勝ち！")
    exit()

if c == "◯" and f == "◯" and i == "◯":
    print("◯の勝ち！")
    exit()

if a == "◯" and e == "◯" and i == "◯":
    print("◯の勝ち！")
    exit()

if c == "◯" and e == "◯" and g == "◯":
    print("◯の勝ち！")
    exit()


##ターン8
q = "q"
while q != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i" or j or k or l or m or n or o or p:
    q =input("×の番です。置きたい場所を選んでください。")
    if q == "a" and a == " ":
        a = "×"
        break
    elif q == "b" and b ==" ":
        b = "×"
        break
    elif q == "c" and c ==" ":
        c = "×"
        break
    elif q == "d" and d ==" ":
        d = "×"
        break
    elif q == "e" and e ==" ":
        e = "×"
        break
    elif q == "f" and f ==" ":
        f = "×"
        break
    elif q == "g" and g ==" ":
        g = "×"
        break
    elif q == "h" and h ==" ":
        h = "×"
        break
    elif q == "i" and i ==" ":
        i = "×"
        break

print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)

#勝利判定
if a == "×" and b == "×" and c == "×":
    print("×の勝ち！")
    exit()

if d == "×" and e == "×" and f == "×":
    print("×の勝ち！")
    exit()

if g == "×" and h == "×" and i == "×":
    print("×の勝ち！")
    exit()

if a == "×" and d == "×" and g == "×":
    print("×の勝ち！")
    exit()

if b == "×" and e == "×" and h == "×":
    print("×の勝ち！")
    exit()

if c == "×" and f == "×" and i == "×":
    print("×の勝ち！")
    exit()

if a == "×" and e == "×" and i == "×":
    print("×の勝ち！")
    exit()

if c == "×" and e == "×" and g == "×":
    print("×の勝ち！")
    exit()


##ターン9
r = "r"
while r != "a" or "b" or "c" or "d" or "e" or "f" or "g" or "h" or "i" or j or k or l or m or n or o or p or q:
    r =input("◯の番です。置きたい場所を選んでください。")
    if r == "a" and a == " ":
        a = "◯"
        break
    elif r == "b" and b ==" ":
        b = "◯"
        break
    elif r == "c" and c ==" ":
        c = "◯"
        break
    elif r == "d" and d ==" ":
        d = "◯"
        break
    elif r == "e" and e ==" ":
        e = "◯"
        break
    elif r == "f" and f ==" ":
        f = "◯"
        break
    elif r == "g" and g ==" ":
        g = "◯"
        break
    elif r == "h" and h ==" ":
        h = "◯"
        break
    elif r == "i" and i ==" ":
        i = "◯"
        break

print(" " + a + " | " + b +" | " + c)
print("---+---+---")
print(" " + d + " | " + e +" | " + f)
print("---+---+---")
print(" " + g + " | " + h +" | " + i)



#勝利判定
if a == "◯" and b == "◯" and c == "◯":
    print("◯の勝ち！")
    exit()

if d == "◯" and e == "◯" and f == "◯":
    print("◯の勝ち！")
    exit()

if g == "◯" and h == "◯" and i == "◯":
    print("◯の勝ち！")
    exit()

if a == "◯" and d == "◯" and g == "◯":
    print("◯の勝ち！")
    exit()

if b == "◯" and e == "◯" and h == "◯":
    print("◯の勝ち！")
    exit()

if c == "◯" and f == "◯" and i == "◯":
    print("◯の勝ち！")
    exit()

if a == "◯" and e == "◯" and i == "◯":
    print("◯の勝ち！")
    exit()

if c == "◯" and e == "◯" and g == "◯":
    print("◯の勝ち！")
    exit()