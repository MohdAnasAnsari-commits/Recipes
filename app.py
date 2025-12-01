import requests
from flask import Flask, render_template, request

app = Flask(__name__)

API_KEY = '664563fb4a1543c9ab613aa285d41dda'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    ingredients = request.form['ingredients']
    url = f'https://api.spoonacular.com/recipes/findByIngredients?ingredients={ingredients}&number=5&apiKey={API_KEY}'

    response = requests.get(url)
    if response.status_code != 200:
        return render_template('index.html', recipes=[], error="API error. Please try again.")

    data = response.json()
    recipes = []

    for item in data:
        recipe_id = item['id']
        details_url = f'https://api.spoonacular.com/recipes/{recipe_id}/information?apiKey={API_KEY}'
        details_response = requests.get(details_url)
        details = details_response.json()

        recipe = {
            'title': item.get('title'),
            'image': item.get('image'),
            'ingredients': [ingredient['name'] for ingredient in item.get('missedIngredients', [])],
            'instructions': details.get('instructions', 'No instructions available.')
        }
        recipes.append(recipe)

    return render_template('index.html', recipes=recipes)

if __name__ == '__main__':
    app.run(debug=True)
