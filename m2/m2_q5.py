names = ['鈴木太郎', '田中花子']
print(names[-2]) # 鈴木太郎

list_a = [2, 9, 13, 3, 7, 10]
list_b = [] # 空のリスト
for i in list_a:
    list_b.append(int(i / 2 + 4)) 
print(f'私は{list_b[4]}歳です。') # int(7 / 2 + 4) = 7

month = 0
for i in list_a[-4:-2]: # [13, 3]
    month += int(i / 2) # int(13/2) + int(3/2) = 6 + 1 = 7
day = (list_a[2] + 30) // 2 # (13 + 30) // 2 = 21
print(f'{names[1]}の誕生日：{month}月{day}日') # 田中花子の誕生日：7月21

list_c = []
for i in range(0, 12, 2): # 0, 2, 4, 6, 8, 10の6回繰り返す
    if i % 3 == 2: # 3で割ったあまりが2の場合、つまり2と8
        list_c.pop() # 最後の要素をリストから削除する（戻り値は使っていない）
    else: 
        list_c.append(i)
print(f'{names[-1][-2:]}の誕生日：{list_c[0]}月{list_c[1]}日') # 花子の誕生日：4月10日

names.append(names[1][0:2] + names[0][2:]) # '田中太郎'が追加される
names += ['小山田明子', '小森鈴太郎']
total = 0
for s in names:
    if s.startswith('田'): # '田'から始まればTrue。つまり田中花子と田中太郎
        total += 1
    elif s.find('鈴') > 0: # '鈴'が見つかるインデックスが0よりも大きい場合True。つまり小森鈴太郎
        total += s.find('鈴') # 2加算される
    elif len(s) > 4: # 文字数が4よりも大きい。つまり小山田明子
        total += len(s) # 5加算

print(total)# 1+1+2+5 = 9






'''計算欄（ノートがある方はそちらを利用しましょう）
list_cの計算。繰り返し処理のiは0, 2, 4, 6, 8, 10
[0]→[]→[4]→[4, 6]→[4]→[4, 10]  

メモ
・startswithメソッド
指定した文字列で文字列が始まっていたらTrue
そうでなければFalseを返す（戻り地はbool型）

・findメソッド
文字列の中から指定した部分文字列を返し、最初に見つかったインデックス（整数）を返す。
みつからなければ-1を返す。

'''