from PIL import Image, ImageFilter
#import os
#save_path = os.path.join('images', 'yy_blur.png')
####https://unsplash.com/s/photos/astronaut###
##############################################################

# Open the image
img_path = './images/yy.png'
img = Image.open(img_path)

###############################################################
###############################################################

# Convert the image to l mode
img = img.convert('L')
###############################################################

# Apply the blur filter
filtered_image = img.filter(ImageFilter.SMOOTH)
# Save the filtered image
filtered_image.save("grey.png", 'png')

###############################################################

crooked = filtered_image.rotate(180)
# Save the filtered crooked image
crooked.save("grey_rotate.png", 'png')

###############################################################

resize = filtered_image.resize((500,500))
# Save the filtered resized image
resize.save("grey_resize.png", 'png')

###############################################################
box = (100,100,400,400)
# we will see a part of the img - a area that we aimed in the: box.
region = filtered_image.crop(box)
# Save the filtered region image
region.save("grey_region.png", 'png')

###############################################################
###############################################################

region.show()
resize.show()
crooked.show()
filtered_image.show()

###############################################################
###############################################################

print("Original image:", img)
print("Filtered image:", filtered_image)
print("Filtered rotated image:", crooked)
print("Filtered resize image:", resize)
print("Filtered resize image:", region)
