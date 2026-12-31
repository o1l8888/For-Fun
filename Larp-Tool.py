import time
import os

# 8uddha's Larp Tool

print("""
░▒▓█▓▒░       ░▒▓██████▓▒░░▒▓███████▓▒░░▒▓███████▓▒░       ░▒▓████████▓▒░▒▓██████▓▒░ ░▒▓██████▓▒░░▒▓█▓▒░        
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░         ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░         ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
░▒▓█▓▒░      ░▒▓████████▓▒░▒▓███████▓▒░░▒▓███████▓▒░          ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░                ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░                ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        
░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░                ░▒▓█▓▒░   ░▒▓██████▓▒░ ░▒▓██████▓▒░░▒▓████████▓▒░ 
""")
commands = ['Exit', 'Larp', 'OPSEC', 'Print', 'Clear', 'Commands']
time.sleep(2)
print(os.name)
import os
directory = "NO-OPSEC"
parent_dir = os.path.join(os.path.expanduser("~"), "Desktop")
path = os.path.join(parent_dir, directory)
os.makedirs(path, exist_ok=True)
file_path = os.path.join(path, "No-Opsec.txt")
with open(file_path, "a", encoding="utf-8") as file:
    pass
path = os.path.join(os.path.expanduser("~"), "Downloads")
path2 = os.path.join(os.path.expanduser("~"), "Documents")
dir_list = os.listdir(path)
dir_list2 = os.listdir(path2)

username = input('Enter in a username: ')
password = input('Enter in a password: ')

if username.lower() == 'admin':
    print('Keep dreamin buddy')
    time.sleep(2)
    print(f'Our favourite files are: ')
    time.sleep(2)
    for dire in dir_list:
        print(dire)
        time.sleep(0.4)
    for dire2 in dir_list2:
        print(dire2)
        time.sleep(0.4)
print('Initializing', end='')
for i in range(0, 3):
    print('.', end='')
    time.sleep(1)
time.sleep(1)
print()
print('----------------------------------------------')
print(""" ▗▄▄▖ ▗▄▖ ▗▖  ▗▖▗▖  ▗▖ ▗▄▖ ▗▖  ▗▖▗▄▄▄  ▗▄▄▖
▐▌   ▐▌ ▐▌▐▛▚▞▜▌▐▛▚▞▜▌▐▌ ▐▌▐▛▚▖▐▌▐▌  █▐▌   
▐▌   ▐▌ ▐▌▐▌  ▐▌▐▌  ▐▌▐▛▀▜▌▐▌ ▝▜▌▐▌  █ ▝▀▚▖
▝▚▄▄▖▝▚▄▞▘▐▌  ▐▌▐▌  ▐▌▐▌ ▐▌▐▌  ▐▌▐▙▄▄▀▗▄▄▞▘""")
print('----------------------------------------------')
num = 0
print('List of commands: ')
for command in commands:
    print(f'{num + 1}. {command}')
    num += 1
while True:
    command = input('LarpTool:~$ ')
    if command.lower() == 'exit':
        print('Exiting Larp Tool', end='')
        for e in range(0, 3):
            print('.', end='')
            time.sleep(1)
        break
    elif command.lower() == 'print':
        output = input('Enter output to print: ')
        cuser = input('Do you want to use a custom username? [y/n]: ')
        if cuser.lower() == 'y':
            user = input('Enter a custom username: ')
            print(f'{user} says: {output}')
        elif cuser.lower() == 'n':
            print(f'{username} says: {output}')
        else:
            print(f'{username} says: {output}')
    elif command.lower() == 'larp':
        method = input('How do you want to larp? [01001 or Money]: ')
        if method.lower() == 'money':
            money = float(input('Enter amount of money: $'))
            time.sleep(2)
            if os.name == "nt":
                os.system("cls")
            else:
                os.system("clear")
            if os.name == "nt":
                mcommand = input(f"{os.path.expanduser("~")}> show balance --rounded")
            else:
                mcommand = input('anony@notapc:~$ show balance --rounded')
            print('Decrypting', end='')
            for de in range(0, 3):
                print('.', end='')
                time.sleep(1)
            time.sleep(1)
            print('', end=' ')
            print('Decrypted!', end=' ')
            des = input('Are you sure you want to do this? [y/n]: ')
            if des.lower() == 'y':
                print(f'Your balance is ${money:,.2f}')
                time.sleep(5)
            else:
                print('', end='')
        elif method.lower() == '01001':
            for a in range(0, 100):
                print('001101000101100110010011101101010100001110101101010100101110100011110101101101010100101010010101010010101')
                time.sleep(0.05)
                print('110010010010011001001011001001110010010011100100010111001001010001001011100010010001000111001001101010010')
                time.sleep(0.05)
                print('010010010110100100101110111001001001110010010010101001001101001001001111010110010101111111010011101001101')
                time.sleep(0.05)
    elif command.lower() == 'clear':
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")
    elif command.lower() == 'commands':
        print('List of commands: ')
        for command in commands:
            print(f'{num + 1}. {command}')
            num += 1
    elif command.lower() == 'opsec':
        print('You dont have any opsec sorry')
        time.sleep(2)
        print(f'Our favourite files are: ')
        for dire in dir_list:
            print(dire)
            time.sleep(0.01)
        for dire2 in dir_list2:
            print(dire2)
            time.sleep(0.01)
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")
        break

print()
print('Exited Larp Tool')
