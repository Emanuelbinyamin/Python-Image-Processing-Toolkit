# This file can now convert, as long as you give it a folder with images.
# You can give it hundreds of images, thousands of images of JPG and it's going to convert them to PNG.


# It's going to look through all the images here that in jpg,
# and convert them into a png and put them in a new folder called: New.
#C:\Users\User\OneDrive\מסמכים\Script_with_python\image_processing>python3 JPGtoPNG_converter.py images/ new/

# Import the necessary libraries
from PIL import Image, ImageFilter
import sys
import os #OS module to grab the path. So that you can say, Hey, I want these files in "image_processing" and I want to write to this "new"-  file.

###############################################################################################################################################################################

# using sys: grab first and second arguments: " images/ new/ " - making a new folder.
image_folder =sys.argv[1]
output_folder = sys.argv[2]

# check if new/ exsist, if not: create it- so we could put the images in.
if not (os.path.exists(output_folder)):
	os.makedirs(output_folder)

# loop through "image_processing".
for filename in os.listdir(image_folder):
	img = Image.open(f'{image_folder}{filename}')# assuming , that got in input with  '/' after the folder of the images : image_processing/
	
	claen_name =os.path.splitext(filename)[0]
	# giving a tuple, that going to split the text between the name:"astro", and the extention :"jpg" 
	# because we cant add: '.png' if it had : ".jpg" --> now we could "delete" the extention!, by access the clean name .
	
	img.save(f"{output_folder}{claen_name}.png",'png')
	print("all done!")

# convert images to png.
# save to the new folder.

###############################################################
###############################################################


###############################################################


###############################################################
###############################################################

# Print information about the images
print("*******************************************************************************")
#print("Original image:", img)
print("*******************************************************************************")