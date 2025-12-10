import json # json ke 2 hee methods hote hn load aur dump load mtlb file load aur dump mtlb file update

def load_data():
    try:
        with open('youtube.txt','r') as file:
            return json.load(file) # string format me data lia tha json me convert kar dia
    except FileNotFoundError:
        return []

# data update/add/delete kuch bhi karo, file me save karne ke liye ek helper method:
def save_data_helper(videos):
    with open('youtube.txt','w') as file:
        json.dump(videos,file) # dump method 2 arguments leta hai: kya likhna hai, kahaan pe likhna hai
    

def list_all_videos(videos):
    for index, video in enumerate(videos, start = 1): # enumerate indexing karta h data ki aur start = 1 parameter indexing ko 0 ki jgh 1 se start krwane ke liye hai
        # print(type(video))
        # print(type(index))
        print(f"{index}. {video['name']}, Duration: {video['time']}")


def add_video(videos):
    name = input("Enter video name : ")
    time = input("Enter video time : ")
    videos.append({'name': name,'time' : time})
    save_data_helper(videos)

def update_video(videos):
    list_all_videos(videos)
    print(videos)
    index = int(input("Enter the video number to update : "))
    if 0 < index <= len(videos):
        name = input("Enter the name of the video : ")
        time = input("Enter the duration of the video : ")
        videos[index-1] =  {'name': name, 'time' : time}
        save_data_helper(videos)
    else:
        print("Enter a valid number.")

def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter video number to delete : "))
    if 0 < index <= len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("Enter valid number")


def main():
    videos = load_data()
    print("\n       Youtube Manager         ")
    while True :
        print("""
1.) List all youtube videos.
2.) Add a youtube video.
3.) Update a youtube video.
4.) Delete a youtube video.
5.) Exit the app.
              """)
        option = input("Enter your choice: ")
        match option:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _ :
                print('Enter a valid option.')

if __name__ == '__main__':
    main()