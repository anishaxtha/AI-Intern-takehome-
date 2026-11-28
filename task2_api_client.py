
import requests
import logging  

API_URL = "https://jsonplaceholder.typicode.com/posts"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def get_fallback_documents():

    logging.warning("Returning fallback documents.")

    return [
        {
        "doc_id": 1,
        "title": "Fallback document one",
        "content": "Sample content for testing.",
        "word_count": 4
    },
    {
        "doc_id": 2,
        "title": "Fallback document two",
        "content": "Another sample document for testing.",
        "word_count": 5
    }
    ]




def fetch_posts(API_URL):
    try:
        logging.info("Starting API request...")
        response = requests.get(API_URL, timeout=10)

        response.raise_for_status()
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

        logging.info(
            "API request successfully completed. Retrieved %d documents.",
            len(documents)
        )

        return documents

    except requests.exceptions.Timeout:
        logging.error("API request failed: Request timed out.")

    except requests.exceptions.ConnectionError:
        logging.error("API request failed: Connection error.")

    except requests.exceptions.HTTPError as error:
        logging.error("API request failed: HTTP error: %s", error)

    except requests.exceptions.RequestException as error:
        logging.error("API request failed: %s", error)

    except (ValueError, KeyError, TypeError) as error:
        logging.error("Failed to process API response: %s", error)

    return get_fallback_documents()


def main():

    documents = fetch_posts()
    for document in documents:
        print(document)


if __name__ == "__main__":
    main()
