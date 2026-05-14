import string
symbols = string.printable 

#Welcome user
print('Welcome to the Caesar Cipher')
#Request for either Encryption, Decryption or Bruteforce using 1,2,3...
#while loop to ensure user selects between 0 1 and 2
mode = input('Enter your number \n Select \n 0 -- Encryption \n 1 -- Decryption \n 2 -- Brute force \n' )
mode = int(mode)
message = input('\n put your message here , i.e message to work with \n')
while mode not in [0, 1, 2]:
	mode = input('\n Enter your number \n Select \n 0 -- Encryption \n 1 -- Decryption \n 2 -- Brute force \n' )
	mode = int(mode)

#Request shift value for encryption or decryption
if mode == 0 :
	print('\n You have selected Encryption: input your Encryption key, ensure it is an integer ')
	key = input('\n')
	key = int(key)
	encrypted = ''
	
	for char in message:
		if char in symbols:
			old_index = symbols.index(char)
			new_index = (old_index + key) % len(symbols)
			encrypted += symbols[new_index]
		else:
			encrypted += char
	print('Encrypted message:', encrypted)
	print('Message sEncrypted')
elif mode == 1:
	print('\n You have selected Decryption: input your Decryption key, ensure it is an integer')
	key = input('\n')
	key = int(key)
	decrypted = ''
	
	for char in message:
		if char in symbols:
			old_index = symbols.index(char)
			new_index = (old_index - key) % len(symbols)
			decrypted += symbols[new_index]
		else :
			decrypted += char
	print('Decrypted message:', decrypted)
	print('Message Decrypted')
elif mode == 2:
	print('\nYou have selected Brute force, you are a hacker')
	print('\n Trying all possible key... \n')
	
	for key in range(len(symbols)):
		decrypted=''
		
		for char in message:
			if char in symbols:
				old_index = symbols.index(char)
				new_index = (old_index - key) % len(symbols)
				decrypted += symbols[new_index]
			else :
				decrypted += char
		print('key %s: %s' %(key,decrypted))
		print('Message Decrypted\n\n\n')
