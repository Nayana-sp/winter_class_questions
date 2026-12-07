
from collections import Counter
from datetime import datetime, timedelta

posts = []

while True:

    print("\n===== TRENDING HASHTAG DETECTION =====")
    print("1. Add Post")
    print("2. Show Trending Hashtags")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        post = input("Enter your social media post: ")

        timestamp = datetime.now()

        posts.append((post, timestamp))

        print("Post added successfully!")

    elif choice == "2":

        current_time = datetime.now()

        # Keep only posts from the last 60 minutes
        posts = [
            (post, timestamp)
            for post, timestamp in posts
            if current_time - timestamp <= timedelta(minutes=60)
        ]

        hashtag_count = Counter()

        # Extract hashtags
        for post, timestamp in posts:

            words = post.split()

            for word in words:

                if word.startswith("#") and len(word) > 1:
                    hashtag_count[word.lower()] += 1

        # Display top five hashtags
        print("\n===== TOP 5 TRENDING HASHTAGS =====")

        if not hashtag_count:
            print("No hashtags found!")

        else:
            for tag, count in hashtag_count.most_common(5):
                print(tag, ":", count, "posts")

        print("\nTotal posts:", len(posts))

    elif choice == "3":

        print("Thank you!")
        break

    else:
        print("Invalid choice!")
