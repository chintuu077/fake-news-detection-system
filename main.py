# AI-Powered Fake News Detection System

def check_news(news):
    news = news.lower()

    suspicious_words = ["shocking", "secret", "unbelievable", "miracle"]

    for word in suspicious_words:
        if word in news:
            return "Warning: This news may need further verification."

    return "No suspicious keywords found. Verify the source."


print("================================")
print("   FAKE NEWS DETECTION SYSTEM")
print("================================")

news = input("Enter a news headline: ")

result = check_news(news)

print("\nAnalysis Result:")
print(result)
