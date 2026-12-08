from flask import Flask, render_template, redirect, url_for
import os
import sys
from PIL import Image, ImageDraw, ExifTags

app = Flask(__name__)

@app.route('/create')
def create():
    img = Image.new("RGB", (400, 300), color="skyblue")
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 250, 600, 300], fill="white")
    draw.rectangle([175, 200, 200, 280], fill="#57230C")
    draw.polygon([100, 220, 188, 120, 280, 220], fill="green")
    draw.polygon([120, 160, 188, 80, 255, 160], fill="green")
    draw.polygon([140, 100, 188, 40, 230, 100], fill="green")
    draw.polygon([175, 55, 177, 43, 170, 35, 182, 34, 187, 25, 194, 34, 205, 35, 197, 43, 200, 55, 187, 47], fill="gold")
    draw.ellipse([150, 90, 170, 110], fill="red")
    draw.ellipse([190, 100, 210, 120], fill="red")
    draw.ellipse([200, 140, 220, 160], fill="red")
    draw.ellipse([110, 210, 130, 230], fill="red")
    draw.ellipse([210, 90, 230, 110], fill="gold")
    draw.ellipse([130, 140, 150, 160], fill="gold")
    draw.ellipse([190, 170, 210, 190], fill="gold")
    draw.ellipse([240, 200, 260, 220], fill="gold")
    draw.ellipse([180,70 ,200 ,90 ], fill="white")
    draw.ellipse([170 ,130 ,190 ,150 ], fill="white")
    draw.ellipse([150 ,180 ,170 ,200 ], fill="white")
    draw.ellipse([280 ,30 ,360 ,110 ], fill="gold")
    draw.text((20 ,10 ), "Merry christmas", fill="black")
    image_path = os.path.join(app.root_path, 'static', 'image.png')
    img.save(image_path)
    return redirect(url_for('hello_world'))

@app.route('/clear')
def clear():
    image_path = os.path.join(app.root_path, 'static', 'image.png')
    if os.path.exists(image_path):
        os.remove(image_path)
    return redirect(url_for('hello_world'))

@app.route('/')
def hello_world():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)