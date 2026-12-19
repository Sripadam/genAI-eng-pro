

def generate_article(topic):
     article = f""" {topic} """

     return article

def generate_summary(article):
     summary = article[:100]

     return summary

def generate_title(article):
    title = "Understanding Importance of AI"

    return title


topic = "Artificial Intelligence"

article = generate_article(topic)

summary = generate_summary(article)

title = generate_title(article)

print("\n Topic")
print(topic)

print("\n Article")
print(article)

print("\n Summary")
print(summary)

print("\n Title")
print(title)