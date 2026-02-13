D, L = map(int, input().split()) #空白区切りの２つの文字列をそれぞれ整数に変換
print(D // L + D % L)