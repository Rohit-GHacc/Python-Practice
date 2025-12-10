import pymongo # installing pymongo using : pip3 install pymongo
from bson import ObjectId # string id ko ObjectId me convert krne ke liye kyuki mongodb me aise hee store hoti hai

client = pymongo.MongoClient("mongodb+srv://rohit:youtubepymongo@cluster0.iyndtlu.mongodb.net/", tlsAllowInvalidCertificates = True)

db = client['ytmanager']

video_collection = db['videos']

print(video_collection)

def list_all_videos():
    for video in video_collection.find():
        print(f"ID: {video['_id']}, Name: {video['name']}, Time: {video['time']}")

def add_video(name, time):
    video_collection.insert_one({"name":name, "time": time})

def update_video(video_id, new_name,new_time):
    video_collection.update_one(
        {'_id': ObjectId(video_id)},
        {'$set':{'name':new_name, 'time':new_time}}
    )

def delete_video(video_id):
    video_collection.delete_one({'_id':ObjectId(video_id)})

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
                list_all_videos()
                id = input("Enter video number to update: ")
                name = input("Enter name of udpated video: ")
                time = input("Enter duration of updated video: ")
                update_video(id, name, time)
            case '4':
                list_all_videos()
                id = input("Enter video number to delete: ")
                delete_video(id)
            case '5': 
                break
            case _:
                print("Enter a valid option")

if __name__ == '__main__':
    main()