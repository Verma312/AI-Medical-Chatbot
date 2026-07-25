import sqlite3 # import modue for databse operation
chat_title = "Health Chat"
def create_table(): # create table in database if not exist
    connection = sqlite3.connect("my_data.db") # create database fie if not exist before
    connection.execute("PRAGMA foreign_keys = ON;") # enable foreign key support
    cursor = connection.cursor() # create cursor to execute sql query
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nlp_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name TEXT NOT NULL,
            summary TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            session_id TEXT NOT NULL,
            title TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    connection.commit() # commit change to the database
    connection.close() # cose to the database connection
 
def save_nlp_results(doc_name, summary_text): # save nlp result in database permanently
    create_table()
    """for save nlp result permanently in database""" 
    create_table() 
    
    connection = sqlite3.connect("my_data.db") # create connection to the database
    cursor = connection.cursor() #  cursor to execute query
    
    query = "INSERT INTO nlp_results (file_name, summary) VALUES (?, ?)" # query to insert nlp result in database
    values = (doc_name, summary_text) # values to insert in database
    
    cursor.execute(query, values) # execute the query to insert nlp result in database
    
    connection.commit() 
    connection.close()

def save_chat_message(session_id, title, role, content): # save chat message in database permanently
    create_table() 
    connection = sqlite3.connect("my_data.db") # create coneection to the databse
    cursor = connection.cursor()
    query = "INSERT INTO chat_messages (session_id, title, role, content) VALUES (?, ?, ?, ?)"
    cursor.execute(query, (session_id, title, role, content))
    connection.commit()
    connection.close()

def get_all_sessions(): # function to get all chats from database 
    connection = sqlite3.connect("my_data.db") 
    cursor = connection.cursor()
    cursor.execute("SELECT session_id, title FROM chat_messages GROUP BY session_id ORDER BY timestamp DESC")
    sessions = cursor.fetchall() # fetch all the session from database
    connection.close()
    return sessions

def get_session_messages(session_id): # function to get all message of particular session from database
    connection = sqlite3.connect("my_data.db")
    cursor = connection.cursor()
    cursor.execute("SELECT role, content FROM chat_messages WHERE session_id = ? ORDER BY timestamp ASC", (session_id,)) # execute query to get all message
    messages = [{"role": row[0], "content": row[1]} for row in cursor.fetchall()] # fetch all the message and store in ist of dis
    connection.close()
    return messages

def check_data(): # function to check the data in database
    connection = sqlite3.connect("my_data.db")
    cursor = connection.cursor()

    print("\nNLP Results:")
    cursor.execute("SELECT * FROM nlp_results") # execute query to get all nlp result from databse
    print(cursor.fetchall())

    print("\nChat Messages:")
    cursor.execute("SELECT * FROM chat_messages")
    print(cursor.fetchall())

    connection.close()


if __name__ == "__main__":
    create_table()
    print("✅ Database and tables created successfully.")
    check_data()