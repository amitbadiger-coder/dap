import requests

def get_india_news():
    api_key = "cd161a42b92c4daf8b673f593201e88d"
    url = f"https://newsapi.org/v2/everything?q=India&language=en&sortBy=publishedAt&pageSize=5&apiKey={api_key}"

    response = requests.get(url)
    data = response.json()

    print("Status Code:", response.status_code)
    print("Response JSON:", data)

    if response.status_code == 200 and data.get('articles'):
        top_news = data['articles'][:3]
        headlines = [article['title'] for article in top_news]
        result = "Here are the top news headlines about India:\n" + "\n".join(headlines)
        return result
    else:
        return f"Sorry, no news articles were found. Error: {data.get('message', 'Unknown issue')}"
