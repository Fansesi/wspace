# Explanation
Given a long paragraph, hide another given word(s) into the rendered 
paragraph using spaces.

![Example Image](example_image.png)

# Usage
```bash
uv pip install -r requirements.txt
python main.py
```

# Implementation Steps
* Get a paragraph and a word in a main.py file.
* Initialize a numpy canvas (array) with '0'. 
* Create the hidden text's image by using texttoimage module. 
* Save and loadsthe image as a numpy array.
* Use the image as a mask and fill the canvas with '?' where the each pixel is black.
* You may convert the canvas into a 1D array for easier processing.   
* Then get the length of each block of unfilled area (only initialized with '0') 
into a list and use textwrap.shorten function to put paragraph texts into the 
blanks. Do this in a loop by first placing some of the text and giving the rest 
of the nonplaced text.
* As a result, we should be able to have the new paragraph modified with 
whitespaces as both text and image. 
