import csv
import json

# -------------------------------
# 1. Собираем список скомпрометированных пользователей
# -------------------------------

compromised_users = []

# Открываем CSV-файл с паролями
with open("passwords.csv", newline="") as password_file:
    password_reader = csv.DictReader(password_file)

    for row in password_reader:
        compromised_users.append(row["Username"])

# -------------------------------
# 2. Записываем пользователей в текстовый файл
# -------------------------------

with open("compromised_users.txt", "w") as compromised_user_file:
    for user in compromised_users:
        # Каждый пользователь — с новой строки
        compromised_user_file.write(user + "\n")


# -------------------------------
# 3. Создаём сообщение боссу в формате JSON
# -------------------------------

boss_message_dict = {
    "recipient": "The Boss",
    "message": "Mission Success"
}

with open("boss_message.json", "w") as boss_message_file:
    # Записываем Python-словарь в JSON-файл
    json.dump(boss_message_dict, boss_message_file, indent=2)


# -------------------------------
# 4. Перезаписываем файл с паролями
# -------------------------------

slash_null_sig = """
 _  _     ___   __  ____             
/ )( \\   / __) /  \\(_  _)            
) \\/ (  ( (_ \\(  O ) )(              
\\____/   \\___/ \\__/ (__)             
 _  _   __    ___  __ _  ____  ____  
/ )( \\ / _\\  / __)(  / )(  __)(    \\ 
) __ (/    \\( (__  )  (  ) _)  ) D ( 
\\_)(_/\_/\\_/ \\___)(__\\_)(____)(____/ 
        ____  __     __   ____  _  _ 
 ___   / ___)(  )   / _\\ / ___)/ )( \\
(___)  \\___ \\/ (_/\\/    \\\\___ \\) __ (
       (____/\\____/\\_/\\_/(____/\\_)(_)
 __ _  _  _  __    __                
(  ( \\/ )( \\(  )  (  )               
/    /) \\/ (/ (_/\\/ (_/\\             
\\_)__)\\____/\\____/\\____/
"""

with open("new_passwords.csv", "w") as new_passwords_file:
    new_passwords_file.write(slash_null_sig)
