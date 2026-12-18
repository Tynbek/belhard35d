# Пользователь вводит предложение, заменить все пробелы на "-" 2-мя
# способами

#1 способ:
sentence = input('please input your sentence:')
sentence = '-'.join(sentence.split(' '))
print(sentence)

#2 способ:

sentence = input('please input your sentence:')
sentence = sentence.replace(' ', '-')
print(sentence)