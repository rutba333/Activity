import os

# Function to simulate AI caption generation
def generate_caption(image_name):
    # In real AI, this would call an API
    return f"This image likely shows something related to {image_name.split('.')[0]}."

def process_images(folder_path):
    captions = []

    # supported image formats
    valid_formats = (".jpg", ".jpeg", ".png", ".gif")

    for file in os.listdir(folder_path):
        if file.lower().endswith(valid_formats):
            caption = generate_caption(file)
            captions.append((file, caption))
            print(f"Image: {file}")
            print(f"Caption: {caption}\n")

    return captions

def save_report(captions):
    with open("caption_report.txt", "w") as report:
        for image, caption in captions:
            report.write(f"{image} : {caption}\n")

    print("Report saved as caption_report.txt")

# MAIN PROGRAM
folder = input("Enter the image folder path: ")

if os.path.exists(folder):
    captions = process_images(folder)
    save_report(captions)
else:
    print("Folder not found. Please check the path.")