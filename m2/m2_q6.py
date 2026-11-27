def fukuri(ganpon, nenri, nensu): # 複利
    zandaka = ganpon * 10000 # 元本は万円単位なので10000をかける
    for i in range(nensu): # 年数分繰り返す
        zandaka += zandaka * nenri # (30)図1の複利を参照
    return int(zandaka) # 複利での残高

def tanri(ganpon, nenri, nensu): # 単利
    zandaka = ganpon * 10000
    for i in range(nensu):
        zandaka += ganpon * 10000 * nenri # (31)図1の単利を参照。また元本は万円単位なので10000をかける
    return int(zandaka)

def hikaku(ganpon, nenri, nensu): # 複利のほうがいくら高くなるか比較
    print(f'元本{ganpon}万円、年利{nenri:.0%}で{nensu}年間預けた場合') # :.0%は小数点以下を0桁にして、パーセント表示する
    fu = fukuri(ganpon, nenri, nensu) / 10000 # ◯◯万円という出力にするため10000で割っている
    ta = tanri(ganpon, nenri, nensu) / 10000 # ◯◯万円という出力にするため10000で割っている
    print(f'複利のほうが{fu - ta:.1f}万円多く受け取ることができます。') # (32)関数の仕様に「小数第1位まで表示する」とあるので:.1fというフォーマット指定している

def hitsuyou_nensu(ganpon, nenri, uketori): # 必要年数
    print(f'年利{nenri:.0%}で利子を{uketori}万円うけとるには')
    kaku_f = 0 # 複利計算の一時変数(利子)
    year_f = 0 # 複利の年数
    while kaku_f < uketori * 10000: # (33)目標とする利子(万円)よりも小さい間繰り返す
        kaku_f = fukuri(ganpon, nenri, year_f + 1) - ganpon * 10000 # year_fの初期値は0なので+1して引数としている
        year_f +=1 # 年数を1年増やす
    kaku_t = 0 # 単利計算の一時変数(利子)
    year_t = 0 # 単利の年数
    while kaku_t < uketori * 10000: # (33)目標額は複利も単利も同じなので
        kaku_t = tanri(ganpon, nenri, year_t + 1) - ganpon * 10000 # (34)year_tの初期値は0なので+1して引数としている
        year_t +=1 # 年数を1年増やす
    print(f'複利で{year_f}年、単利で{year_t}年かかります。')

hikaku(100, 0.05, 10) # 100万円を10年預けた場合の比較
hitsuyou_nensu(100, 0.05, 300) # 100万円を預けた際、利子を300万円に受け取るには