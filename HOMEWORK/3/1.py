#1 method

sentence = input('please input your sentence:')
sentence = sentence.replace(' ', '-')
print(sentence)

#2 method

sentence = input('please input your sentence:')
sentence ='-'.join(sentence.split(' '))
print(sentence)
