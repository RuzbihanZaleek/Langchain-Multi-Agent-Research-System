from src.tools.tools import web_search, scrape_url

output = web_search.invoke("Latest news on AI Research")
print(output)


result = scrape_url.invoke("https://nyvoraai.github.io/ai-news/ai-research-this-week.html")
print(result)