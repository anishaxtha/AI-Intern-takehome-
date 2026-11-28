
import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts():

    response = requests.get(API_URL, timeout=10)
    posts = response.json()
    first_five_posts = posts[:5]
    documents = []

    for post in first_five_posts:

        document = {
            "doc_id": post["id"],
            "title": post["title"].strip(),
            "content": post["body"].replace("\n", " ").strip(),
            "word_count": len(post["body"].split())
        }

        documents.append(document)

    return documents


def main():

    documents = fetch_posts()
    for document in documents:
        print(document)


if __name__ == "__main__":
    main()
