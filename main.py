import requests
from bs4 import BeautifulSoup

# Write your code below this line 👇
URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"
response = requests.get(URL)
soup = BeautifulSoup(response.text, 'html.parser')

movie_list = []
container_div = soup.find_all('div', class_='article-title-description__text')
for div in container_div:
    title_text = div.find('h3', class_='title').text.strip()

    # Try splitting by ')', then fall back to ':'
    title = (
            title_text.partition(')')[2].strip()  # Case: "13) Blade Runner" → "Blade Runner"
            or title_text.partition(':')[2].strip()  # Case: "12: The Godfather..." → "The Godfather..."
            or title_text  # Fallback (unlikely needed)
    )
    year_element = div.find('p', class_='description').find('p')
    year = year_element.find('strong').text if year_element and year_element.find('strong') else "N/A"
    movie_dict = {
        'title': title,
        'year': year
    }
    movie_list.append(movie_dict)


movie_list.reverse()
for i, movie in enumerate(movie_list, 1):
    text = f"{i}) {movie['title']} {movie['year']}\n"
    with open("movies.txt", "a", encoding="utf-8") as file:
        file.write(text)



