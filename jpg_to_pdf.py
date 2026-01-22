from PIL import Image

# input and output files
input_jpg = "Image.jpg"  
output_pdf = "image_pdf.pdf"  

# Open the image
image = Image.open(input_jpg)

# conversion to rbg
if image.mode != "RGB":
    image = image.convert("RGB")

# save as pdf
image.save(output_pdf, "PDF", resolution=100.0)


