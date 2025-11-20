import requests
from bs4 import BeautifulSoup
import pandas as pd

def first_scrape():
    url='https://www.allrecipes.com/recipes-a-z-6735880'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    raw_catagories = soup.find_all('a', class_="mntl-link-list__link text-body-100 global-link text-body-100 global-link")
    catagory_links = []
    for e in raw_catagories:
        catagory_links.append(e.get('href'))

    return catagory_links

def scrape_catagory(catagory):
    url_list = catagory
    raw_recipes = []
    recipe_links = []
    for url in url_list:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')

        recipes = soup.find_all('a', class_="comp mntl-card-list-items mntl-universal-card mntl-document-card mntl-card card card--no-image")
        for e in recipes:
            recipe_links.append(e.get('href'))
    
    return recipe_links

def scrape_recipe(recipe):
    url_list = recipe
    recipe_names = []
    ratings = []
    num_reviews = []
    images = []
    details = []
    ingredients_titles = []
    ingredients = []
    directions = []

    for url in url_list:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')

        recipe_names.append(soup.find(class_="article-heading text-headline-400").text)
        try:
            ratings.append(soup.find(id="mm-recipes-review-bar__rating_1-0").text)
        except AttributeError:
            ratings.append('None')
        try:
            num_reviews.append(soup.find(id="mm-recipes-review-bar__rating-count_1-0").text.strip("()"))
        except AttributeError:
            num_reviews.append(0)
        try:
            images.append(soup.find(class_="primary-image__media").img.get('src'))
        except AttributeError:
            images.append('None')
        try:
            details.append(soup.find(class_="mm-recipes-details__content").text)
        except AttributeError:
            details.append('None')
        try:
            ingredients_title_as_list = soup.find_all('p', class_="mm-recipes-structured-ingredients__list-heading text-title-200")
            ingredients_title_as_list_with_text_extracted=[]
            for e in ingredients_title_as_list:
                ingredients_title_as_list_with_text_extracted.append(e.text)
            ingredients_titles.append(ingredients_title_as_list_with_text_extracted)
        except AttributeError:
            ingredients_titles.append('None')
        try:
            ingredients_as_list = soup.find_all('ul', class_="mm-recipes-structured-ingredients__list")
            ingredients_as_list_with_text_extracted = []
            for e in ingredients_as_list:
                ingredients_as_list_with_text_extracted.append(e.text)
            ingredients.append(ingredients_as_list_with_text_extracted)
        except AttributeError:
            ingredients.append('None')
        try:
            directions.append(soup.find(id="mntl-sc-block_1-0").text)
        except AttributeError:
            directions.append('None')
    
    return recipe_names, ratings, num_reviews, images, details, ingredients_titles, ingredients, directions


def recipes_to_csv(data):
    df = pd.DataFrame(data).transpose()
    print(df)
<<<<<<< HEAD
    df.to_csv('../data/recipes_dup.csv', index=False)
=======
    df.to_csv('/../data/recipes_dup.csv', index=False)
>>>>>>> master


if __name__ == '__main__':
    catagories = first_scrape()
<<<<<<< HEAD
    recipes = scrape_catagory(catagories[:1000])
=======
    recipes = scrape_catagory(catagories[:10])
>>>>>>> master
    recipe_data = scrape_recipe(recipes)
    recipes_to_csv(recipe_data)
    