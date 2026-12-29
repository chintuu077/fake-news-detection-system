# AI-Powered Fake News Detection System
# Version 2.0

def check_news(news):

    news = news.strip().lower()

    suspicious_words = [
        "shocking",
        "secret",
        "unbelievable",
        "miracle",
        "guaranteed",
        "click here",
        "you won't believe"
    ]

    found_words = []

    for word in suspicious_words:
        if word in news:
            found_words.append(word)

    if len(found_words) > 0:
        print("\nWarning: Suspicious wording detected!")
        print("Words found:", found_words)
        print("Please verify this news using reliable sources.")

    else:
        print("\nNo suspicious keywords detected.")
        print("Always verify news using reliable sources.")


print("==============================")
print("  FAKE NEWS DETECTION SYSTEM")
print("==============================")

news = input("\nEnter a news headline: ")

if news.strip() == "":
    print("Error: Please enter a news headline.")

else:
    check_news(news)
