def XOR_starter():
    label = "label"
    mask='13'
    mask= bin(int(mask,10))[2:] #lấy giá trị binary của 13
    li_binary_string=[] #list lưu giá trị bin của label

    for x in range(0,5):
        binary_string = bin(ord(label[x]))[2:] 
        #lấy từng kí tự trong label -> chuyển thành kí tự unicode -> chuyển thành binary
        li_binary_string.append(binary_string)  # lưu từng kí tự vào list
    flag=""

    for x in li_binary_string:
    #xor từng chuỗi binary của list với 13
        tmp=int(x,2)^int(mask,2)
        flag+=chr(tmp)
    print(flag)

from pwn import *
def XOR_properties():
    KEY1 ='a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313'
    key1=bytes.fromhex(KEY1) #decode key1 từ hex thành bytes
    mask='37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e'
    mask=bytes.fromhex(mask)

    key2=bytearray() 
    #tìm key2 
    for i in range(len(key1)):
        key2.append(key1[i]^ mask[i])
        #print(hex(key2[i]))


    mask2='c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1'
    mask2=bytes.fromhex(mask2)
    key3=bytearray()
    #tìm key3
    for i in range(len(key2)):
        key3.append(key2[i]^mask2[i])
        #print(key3[i])
    mask3='04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf'
    mask3=bytes.fromhex(mask3) 

    #tìm flag
    flag=bytearray()

    for x in range(len(key1)):
        flag.append(key1[x]^key2[x]^key3[x])

    for x in range(len(flag)):
        flag[x]=mask3[x]^flag[x]
    print("".join(chr(x) for x in flag))

def FB():
    bytes_string= bytearray.fromhex('73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d')
    bytes=0x00
    for i in range(256):
        flag=xor(bytes_string, bytes).decode("utf-8")
        if("crypto" in flag):
            print(flag)
            break
        bytes+=0x01 

def XOR_you_dont():
    out = bytes.fromhex('0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526220f27342e175d0e077e263451150104')
    flag_part = b'crypto{'
    # ##
    # key = xor(flag_part,out)
    # print(key)
    # Missing the 'y' at the end
    # ## add 'y' to the key
    key = b'myXORkey'
    print(xor(key,out))

import cv2
import numpy as np
from PIL import Image
def lemur():
    img = cv2.imread(r"D:\Cryptohack\GENERAL\XOR\lemurlemur_ed66878c338e662d3473f0d98eedbd0d.png", cv2.IMREAD_UNCHANGED)
    img2= cv2.imread(r"D:\Cryptohack\GENERAL\XOR\lemur\flag_7ae18c704272532658c10b5faad06d74.png", cv2.IMREAD_UNCHANGED)
    height, width = img.shape[:2]
    img3 = Image.new('RGB', (width, height), color='white')
    for y in range(height):
        for x in range(width):
            flag=""
            b, g, r= img[y, x]
            b2,g2,r2=img2[y,x]
            b3=b^b2 
            g3=g^g2
            r3=r^r2
            img3.putpixel((x, y), (r3, g3, b3))
    img3.save('flag.png')

XOR_you_dont()