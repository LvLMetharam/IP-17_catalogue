from flask import Flask, render_template

app = Flask(__name__)

# Product Data
products = [
    {
        "name": "iPhone 17 Pro",
        "price": "₱74,990",
        "img": "img/pro.png",
        "badge": "NEW",
        "btn": "View More",
        "details": "Powerful and compact, with A17 Bionic and ProMotion display.",
        "colors": [
            {"name": "Blue", "img": "img/colors/pro_blue.png"},
            {"name": "Silver", "img": "img/colors/pro_silver.png"},
            {"name": "Orange", "img": "img/colors/pro_orange.png"},
        ],
        "specs": ["6.1-inch OLED", "A17 Bionic", "108MP Camera", "26hr Battery"]
    },
    {
        "name": "iPhone 17 Pro Max",
        "price": "₱79,990",
        "img": "img/max.png",
        "badge": "NEW",
        "btn": "View More",
        "details": "Bigger display and longer battery life, powered by A17 Bionic.",
        "colors": [
            {"name": "Blue", "img": "img/colors/pro_blue.png"},
            {"name": "Silver", "img": "img/colors/pro_silver.png"},
            {"name": "Orange", "img": "img/colors/pro_orange.png"},
        ],
        "specs": ["6.7-inch OLED", "A17 Bionic", "108MP Camera", "28hr Battery"]
    },
    {
        "name": "iPhone Air",
        "price": "₱72,990",
        "img": "img/air.png",
        "badge": "NEW",
        "btn": "View More",
        "details": "Lightweight design with powerful performance.",
        "colors": [
            {"name": "Black", "img": "img/colors/air_black.png"},
            {"name": "Yellow", "img": "img/colors/air_yellow.png"},
            {"name": "White", "img": "img/colors/air_white.png"},
        ],
        "specs": ["6.1-inch OLED", "A17 Bionic", "64MP Camera", "24hr Battery"]
    },
    {
        "name": "iPhone 17",
        "price": "₱57,990",
        "img": "img/17.png",
        "badge": "NEW",
        "btn": "View More",
        "details": "The base model with excellent performance and style.",
        "colors": [
            {"name": "Green", "img": "img/colors/17_green.png"},
            {"name": "Black", "img": "img/colors/17_black.png"},
            {"name": "White", "img": "img/colors/17_white.png"},
            {"name": "Lavander", "img": "img/colors/17_lavander.png"},
            {"name": "Mint Blue", "img": "img/colors/17_blue.png"},
        ],
        "specs": ["6.1-inch OLED", "A16 Bionic", "48MP Camera", "22hr Battery"]
    }
]

ACCESSORIES = {
    "cases": {
        "title": "Protective Cases",
        "category": "Cases",
        "price": "$49",
        "description": "Durable and stylish cases designed to protect your iPhone from scratches and drops.",
        "image": "case.png"
    },
    "airpods": {
        "title": "AirPods Pro",
        "category": "Audio",
        "price": "$249",
        "description": "Wireless noise-cancelling earbuds with immersive sound and seamless Apple integration.",
        "image": "airpods.png"
    },
    "magsafe": {
        "title": "MagSafe Charger",
        "category": "Chargers",
        "price": "$39",
        "description": "Snap-on magnetic wireless charging for your iPhone. Fast, simple, and reliable.",
        "image": "magsafe.png"
    },
    "speaker": {
        "title": "Bluetooth Speaker",
        "category": "Audio",
        "price": "$129",
        "description": "Portable Bluetooth speaker with deep bass and long battery life.",
        "image": "speaker.png"
    }
}

# Routes
@app.route("/")
def index():
    return render_template("index.html", products=products)

@app.route("/catalogue/<item>")
def catalogue(item):
    accessory_data = ACCESSORIES.get(item, ACCESSORIES["cases"])
    return render_template("catalogue.html", accessory_data=accessory_data)

if __name__ == "__main__":
    app.run(debug=True)