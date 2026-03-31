with open('./token', encoding='ISO-8859-1') as f:
    token = f.read().strip()
new_token = ''
for i, c in enumerate(token):
    new_token += chr(ord(c) - i)
print(new_token)