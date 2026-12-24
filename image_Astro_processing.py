# Import the necessary libraries
from PIL import Image, ImageFilter

# Path to save the resized image
# import os
# save_path = os.path.join('images', 'yy_blur.png')

###############################################################
###############################################################

# Open the image
img_path = './images/astro.jpg'
img = Image.open(img_path)
print(img.size)

# Resize the image- in a new image
resize = img.resize((400, 400))
resize.save("./img_action_astro/resize_astronaot.png", 'png')
print("yes")

###############################################################
###############################################################
#*************************************************************#

# it's never going to go over 400 400 hundred,
# but thumbnail is going to 
#automatically do anything within the range up to 400,
#but keeping the aspect ratio.

img.thumbnail((400,400))#it doesn't return a new image, but just modifies the current one.
img.save("./img_action_astro/thumbnail_astronaot.png", 'png')
print("yes", img.size)# (400, 381)

# we have a thumbnail, but it keeps the aspect ratio.
# So even though I said 400 by 200, it's going to try and do its best to keep that aspect ratio
# not always the exact output that I want.

#*************************************************************#
###############################################################
###############################################################

# Convert the image to grayscale mode
#img = img.convert('L')#gray..

###############################################################
###############################################################

# Apply the blur filter
filtered_image = resize.filter(ImageFilter.BLUR)
# Save the filtered image
filtered_image.save("./img_action_astro/filterTogrey_astronaot.png", 'png')

print("yes")

###############################################################
###############################################################

# Display the original and resized,filterd images
img.show()
resize.show()
filtered_image.show()

print("yes")

###############################################################
###############################################################

# Print information about the images
print("*******************************************************************************")
print("Original image:", img)
print("Filtered image:", filtered_image)
print("*******************************************************************************")
print("Original image:", img)
print("resized image:", resize)
print("*******************************************************************************")