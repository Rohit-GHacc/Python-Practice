import sqlite3
conn = sqlite3.connect('youtube_videos.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS videos(
               id INTEGER PRIMARY KEY,
               name TEXT NOT NULL,
               time TEXT NOT NULL
               )
               ''')
def list_all_videos():
    cursor.execute(' SELECT * FROM videos')
    data = cursor.fetchall()
    if(len(data)==0):
        print("\n________Empty Database________")
    else:
        print('\n')
        print('*'*70)
        print('\n')
        for row in data:
            print(row)
        print('\n')
        print('*'*70)

def add_video(name, time):
    cursor.execute('INSERT INTO videos(name, time) VALUES (?,?)',(name,time))
    conn.commit()
    print('*'*70)
    print("\nVideo added\n")
    print('*'*70)

def update_video(id, new_name, new_time):
    cursor.execute('UPDATE videos SET name = ?, time = ? WHERE id = ?',(new_name,new_time,id))
    conn.commit()
    print('*'*70)
    print("\nVideo Updated\n")
    print('*'*70)

def delete_video(id):
    cursor.execute('DELETE FROM videos WHERE id = ?',(id,))
    conn.commit()
    print('*'*70)
    print("\nVideo deleted\n")
    print('*'*70)

def main():
    while True:
        print("""
              
    YouTube Manager using DB
              
1. List all videos
2. Add a video
3. Update a video
4. Delete a video
5. Exit app
              """)
        choice = input("Enter your choice: ")
        match choice:
            case '1':
                list_all_videos()
            case '2':
                name = input("Enter the name of the video: ")
                time = input("Enter the duration of the video: ")
                add_video(name, time)
            case '3':
                id = int(input("Enter video number to update: "))
                name = input("Enter name of udpated video: ")
                time = input("Enter duration of updated video: ")
                update_video(id, name, time)
            case '4':
                list_all_videos()
                id = int(input("Enter video number to delete: "))
                delete_video(id)
            case '5': 
                break
            case _:
                print("Enter a valid option")

if __name__ == '__main__':
    main()