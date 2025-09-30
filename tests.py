from database import Database


INGREDIENTS = ["red onion", "white onion", "garlic", "chilli", "tomatoes"]

def main():
    db = Database('test.db')
    """for ing in INGREDIENTS:
        db.insert_ingredient(ingredient_name=ing)"""

    db.insert_substitution(1, 2)


if __name__ == '__main__':
    main()
