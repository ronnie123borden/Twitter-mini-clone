users = {}
posts = []
post_id = 1

def create_user():
    print("hello")
    username = input("Choose a user:")
    bio = input("Write your bio:")
    if username in users:
        print("that username already exists, please choose a new one")
        return
    users[username] = {"bio": bio, "followers": 0}
    print("User created:", username)
def write_post():
        global post_id
        user = input("who is posting")
        if user not in users:
            print("that user does not exist create one")
            return
        text = input("what do you want to post")
        new_post = {"id": post_id, "user": user, "text": text, "likes": 0}
        posts.append(new_post)
        print("post created")
        print()
        post_id += 1
def veiw_feed():
        if len(posts) == 0:
            print("no posts")
            return
            for post in post:
                print("id:{post['id']}{post['user']}:{pots['text']}likes:{post['likes']}")
def like_post():
                post_id_to_like = int(input("enter post id to like:"))
                for post in post:
                    if post ["id"] == post_id_to_like:
                        post["likes"] += 1
                        print("liked")
                    print("post nott found")
def menu():
                    while True:
                        print("1 create user")
                        print("2 write post")
                        print("3 veiw feed")
                        print("4like post")
                        print("5 exit")
                        if choice == '1':
                            create_user()
                        elif choice == '2':
                            write_post()
                        elif choice == '3':
                            view_feed()
                        elif choice == '4':
                            like_post()
                        elif choice == '5':
                            break
menu()

                        
        

    
        

    
    

   
    

