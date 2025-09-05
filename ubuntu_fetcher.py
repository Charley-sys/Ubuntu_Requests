import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    print("🌍 The Wisdom of Ubuntu: 'I am because we are'")
    print("This program fetches and organizes images from the global community.\n")

    # Prompt user for URL
    url = input("Please enter the URL of the image you want to fetch: ").strip()

    # Directory for fetched images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise exception for HTTP errors

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no valid filename, generate one
        if not filename or "." not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        file_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(file_path, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"✅ Image successfully fetched and saved as: {file_path}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Unable to fetch image. Reason: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
