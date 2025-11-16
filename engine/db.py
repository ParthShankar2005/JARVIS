# import csv
# import re
# import sqlite3

# con = sqlite3.connect('Jarvis.db')
# cursor = con.cursor()

# # System or software addition 
# query='CREATE TABLE IF NOT EXISTS sys_commands (id INTEGER PRIMARY KEY , name VARCHAR(100), path VARCHAR(1000))'
# cursor.execute(query)

# query="INSERT INTO sys_commands VALUES(null,'android studio','C:\\ProgramDat\\Microsoft\Windows\\Start Menu\\Programs\\Android Studio.exe')"
# cursor.execute(query)
# con.commit()

# query="INSERT INTO sys_commands VALUES(null,'free fire max','C:\\Users\\PRENEEL\\OneDrive\\Desktop\\Free Fire MAX.lnk')"
# cursor.execute(query)
# con.commit()


# # Web addition
# query='CREATE TABLE IF NOT EXISTS web_commands (id INTEGER PRIMARY KEY , name VARCHAR(100), url VARCHAR(1000))'
# cursor.execute(query)

# query="INSERT INTO web_commands VALUES(null,'canva','https://www.canva.com/')"
# cursor.execute(query)
# con.commit()

# query="INSERT INTO web_commands VALUES(null,'youtube','https://www.youtube.com/')"
# cursor.execute(query)
# con.commit()

# query="INSERT INTO web_commands VALUES(null,'google','https://www.google.com/')"
# cursor.execute(query)
# con.commit()

# query="INSERT INTO web_commands VALUES(null,'vidhyadeep university','https://www.vidhyadeep.org/')"
# cursor.execute(query)
# con.commit()

# query="INSERT INTO web_commands VALUES(null,'whatsapp','https://web.whatsapp.com/')"
# cursor.execute(query)
# con.commit()

# # # create a table with the desired colums
# cursor.execute('''CREATE TABLE IF NOT EXISTS contacts (id integer primary key, name VARCHAR(200), mobile_no VARCHAR(200));''')


# # # Specify the column indices you want to import (0-based index) # Example: Importing the 1st and 3rd columns 
# desired_columns_indices = [0, 1] 
# # # Read data from CSV and insert into SQLite table for the desired columns 
# with open('contacts.csv', 'r', encoding='utf-8') as csvfile:
#     csvreader = csv.reader(csvfile)
#     for row in csvreader:
#         selected_data = [row[i] for i in desired_columns_indices]
#         cursor.execute('''INSERT INTO contacts (name, mobile_no) VALUES (?, ?);''',tuple(selected_data))
# # Commit the changes to the database
# con.commit()
# con.close()

# Singel number addition 
# query = "INSERT INTO contacts VALUES (null,'Mummy', '9429014866','NULL');"
# cursor.execute(query)
# con.commit()


# find the number using name
# query = "mahesh"
# query = query.strip().lower()

# cursor.execute("SELECT mobile_no  FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?", ('%' + query + '%', query + '%'))
# results = cursor.fetchall()
# for row in results:
#     print(row[0])