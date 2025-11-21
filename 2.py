from operator import is_

def dec2hex(n):
    """将十进制数转换为十六进制字符串（不带0x前缀）"""
    return hex(int(n))[2:].upper()

def hex2dec(hex_str):
    """将十六进制字符串转换为十进制数"""
    if hex_str.startswith('0x') or hex_str.startswith('0X'):
        return int(hex_str, 16)
    else:
        return int(hex_str, 16)

def is_same(lst):
    for i in range(len(lst)-1):
        for j in range(i+1, len(lst)):
            if(lst[i] == lst[j]):
                print(i, j)

def print_list(string, lst):
    print(string, '***************************************************************************')
    for i in range(len(lst)):
        if(i <= 9):
            print(str(i), '', lst[i], str(i))
        else:
            print(str(i), lst[i], str(i))

def decryped(num, string, string2):
    c, a, count = [], '', 0
    for i in range(len(string)):
        a += string[i]
        count += 1
        if(count % 2 == 0):
            count = 0
            c.append(a)
            a = ''
    for i in c:
        a += chr(int(i.upper(), 16))
    print('Part', num, '---->', a)

def fun(x, n, N):
    '''快速模取幂算法'''
    res = 1
    while n > 0:
        if(n & 1):
            res = (res * x) % N
        x = (x * x) % N
        n >>= 1
    return res

def match(allkinds, n, e, c, num_of_Frame):
    a = ''
    for i in range(len(allkinds)):
       a += dec2hex(ord(allkinds[i]))

    n2 = int(hex2dec(n))

    a2 = int(hex2dec('0x9876543210ABCDEF' + dec2hex(num_of_Frame).zfill(8) + '0'*88 + a))

    e2 = int(hex2dec(e))

    un_c = fun(a2, e2, n2)
    un_c2 = dec2hex(str(un_c))

    if(un_c2 == c):
        return 1
    else:
        return 0

m, N, e, c = [], [], [], []
filename = ['Frame' + str(i) for i in range(21)]
for i in range(21):
    try:
        fd = open(filename[i], 'r')
        m.append(fd.read())
        fd.close()
    except FileNotFoundError:
        print(f"文件 {filename[i]} 不存在，创建空字符串")
        m.append("")

for frame in m:
    if len(frame) >= 768:
        N.append(frame[0:256])
        e.append(frame[256:512])
        c.append(frame[512:768])
    else:
        N.append("")
        e.append("")
        c.append("")

print_list('N=', N)
print_list('e=', e)
print_list('c=', c)

decryped(0, '4D79207365637265', 'From Frame 0 and 4')
decryped(1, '7420697320612066', 'From Frame 3,8,12,16 and 20')
decryped(5, '696E737465696E2E', 'From Frame 19')
decryped(6, '2054686174206973', 'From Frame 2')
decryped(7, '20224C6F67696320', 'From Frame 6')
decryped(8, '77696C6C20676574', 'From Frame 10')
decryped(9, '20796F752066726F', 'From Frame 14')
decryped(10, '6D204120746F2042', 'From Frame 18')
decryped(11, '2E20496D6167696E', 'From Frame 1')

#print(match('m A to B', N[18], e[18], c[18], 10))

# def final_match(mingwen):
#     for i in range(20):
#         if i < len(N) and i < len(e) and i < len(c):
#             for j in range(20):
#                 if(match(mingwen, N[i], e[i], c[i], j)):
#                     print('seccessful', 'Result is right!!', 'Frame', i, '<======>', 'Part', j)
#
# '''
# 以下都是我们的猜测字符串，然后进行匹配
# '''
# mingwen2 = ['ll take ', 'you ever', 'ywhere. ']
# for i in mingwen2:
#     final_match(i)