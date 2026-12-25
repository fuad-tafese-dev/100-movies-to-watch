# 100 Movies to Watch

This is a small Python web-scraping exercise. The script downloads an archived Empire Online page listing the 100 greatest movies, uses BeautifulSoup to pull out all the movie titles, reverses the list so it starts from number 1, and writes the titles into a text file called `movies.txt`.

I practiced making requests to a web page, parsing HTML, selecting elements by their CSS class, and writing the results to a file.

## How to run it

```
pip install requests beautifulsoup4
python main.py
```

After it runs, you will find the ranked list in `movies.txt`.

Fuad Tafese — github.com/fuad-tafese-dev
