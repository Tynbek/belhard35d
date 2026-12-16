# Пользователь вводит предложение, заменить все пробелы на "-" 2-мя
# способами

sentence = input('please input your sentence:')
sentence = '-'.join(sentence.split(' '))
print(sentence)