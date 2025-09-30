CREATE TABLE IF NOT EXISTS ingredients (
    ingredient_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ingredient_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS substitutions (
    substitution_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ingredient_1 INTEGER,
    ingredient_2 INTEGER,
    FOREIGN KEY (ingredient_1) REFERENCES ingredients(ingredient_id),
    FOREIGN KEY (ingredient_2) REFERENCES ingredients(ingredient_id)
);

CREATE TABLE IF NOT EXISTS recipes (
    recipe_id INTEGER PRIMARY KEY AUTOINCREMENT,
    recipe_name TEXT NOT NULL,
    recipe_description TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS recipe_steps (
    step_id INTEGER PRIMARY KEY AUTOINCREMENT,
    recipe_id INTEGER,
    step_name TEXT NOT NULL,
    step_process TEXT NOT NULL,
    FOREIGN KEY (recipe_id) REFERENCES recipes(recipe_id)
);