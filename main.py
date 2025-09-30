from quart import Quart
from database import Database

app = Quart(__name__)

@app.route('/')
async def index():
    return "hi"


if __name__ == '__main__':
    db = Database('test.db')
    app.run(debug=True)
