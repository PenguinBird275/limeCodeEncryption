rkt=["ahov","bipw","cjqx","dkry","elsz","fmt","gnu"]
ccs=["[NUL]","[SOH]","[STX]","[ETX]","[EOT]","[ENQ]","[ACK]","[BEL]","[BS]","[HT]","[LF]","[VT]","[FF]","[CR]","[SO]","[SI]","[DLE]","[DC1]","[DC2]","[DC3]","[DC4]","[NAK]","[SYN]","[ETB]","[CAN]","[EM]","[SUB]","[ESC]","[FS]","[GS]","[RS]","[US]","[DEL]"]
print("Welcome to the auto Lime Code encrypter and decoder!")
ed=input("Would you like to encrypt or decode a message? (input e or d):\t").lower()
while ed!="e" and ed!="d":
	ed=input('Please input "e" or "d":\t').lower()
if ed=="e":
	message=input("Please input the message you would like to encrypt:")
	key=input("Please input the rotation key you would like to use (letters only):\t").lower()
	nkey=""
	for i in key:
		for j in rkt:
			if i in j:
				nkey+=str(rkt.index(j)+1)
				break
	nmessage=""
	for i in range(len(message)):
		bnum=format(ord(message[i]),"b")
		while len(bnum)<7:
			bnum="0"+bnum
		for j in range(int(nkey[i%len(nkey)])):
			bnum=bnum[6]+bnum[:6]
		dnum=int(bnum,2)
		if dnum<32:
			nmessage+=("\033[1m"+ccs[dnum]+"\033[0m")
		elif dnum==127:
			nmessage+="\033[1m[DEL]\033[0m"
		else:
			nmessage+=chr(dnum)
	print("The encoded message is:")
	print(nmessage)
else:
	print("When inputting control characters, put two or three characters between brackets to represent each one.")
	print("For example, Null, with ASCII code 0, should be represented as [NUL], and Carriage Return, with ASCII code 13, should be represented as [CR].")
	print("For more help, visit the following link: https://web.alfredstate.edu/faculty/weimandn/miscellaneous/ascii/ascii_index.html")
	cchar=input("Please input the encoded message:")
	mcoded=[]
	skip=0
	for i in range(len(cchar)):
		if skip>0:
			skip-=1
		else:
			ccchar=cchar[i]
			if (ccchar=="["):
				if (cchar[i+3]=="]") and (cchar[i:i+4] in ccs):
					mcoded.append(cchar[i:i+4])
					skip=3
				elif (cchar[i+4]=="]") and (cchar[i:i+5] in ccs):
					mcoded.append(cchar[i:i+5])
					skip=4
				else:
					mcoded.append("[")
			else:
				mcoded.append(ccchar)
	key=input("Please input the rotation key used to encrypt the message (letters only):\t").lower() 
	nkey=""
	for i in key:
		for j in rkt:
			if i in j:
				nkey+=str(rkt.index(j)+1)
				break
	message=""
	for i in range(len(mcoded)):
		character=mcoded[i]
		if character.upper() in ccs:
			if character.upper()=="[DEL]":
				bnum="1111111"
			else:
				bnum=format(ccs.index(character.upper()),"b")
		else:
			bnum=format(ord(character),"b")
		while len(bnum)<7:
			bnum="0"+bnum
		for j in range(int(nkey[i%len(nkey)])):
			bnum=bnum[1:]+bnum[0]
		dnum=int(bnum,2)
		if dnum<32:
			message+=("\033[1m"+ccs[dnum]+"\033[0m")
		elif dnum==127:
			message+="\033[1m[DEL]\033[0m"
		else:
			message+=chr(dnum)
	print("The decoded message is:")
	print(message)