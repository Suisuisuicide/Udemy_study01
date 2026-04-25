#  This is a comment
x = 1  # Inline comment
3 + 2
2 - 3
x = [1, 2, 3, 4, 5]
print (x[3])

x[4] = 10
print(x[4])

type(x)

x.append(1000)

x

## ビルドイン関数
dir(x)
len(x)

x.remove(1000)

x1 =1
x2 = 1.5
x3 = '10'

type(x1)
type(x2)
type(x3)

flag = True
type(flag)

x1 + x2

int(x3) + x1
#intやstrで型変換ができる
text = 'Helo, world!'
print(str(x1) + ' ' + text)

#タプル型　リストと似ているが、変更できない（イミュータブル）データ型
X = (1, 2, 3, 4, 5)
type(X)

X[4] = 10

X[-2:]

X.count(3)

fruits = ('りんご', 'みかん', 'バナナ', 'みかん')
fruits.count('みかん')
fruits.index('バナナ')

#辞書型 Key　と Valueのペアでデータを管理する
x = {
    'age': 30,
    'name': 'Alice', 
    'score': [90, 85, 92]
    }
type(x)

x['age']

x['nationality'] = '日本'
print(x)

x.keys()
x.values()
x.items() #キーと値のペアをタプルのリストで返す

#インデントのお勉強
