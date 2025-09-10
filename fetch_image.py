import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Prompt the user for the URL
    url = input("Enter the image URL: ").strip()

    # Create the "Fetched_Images" directory if it doesn't exist
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    try:
        # Try to fetch the image
        response = requests.get(url, timeout=10)  # 10s timeout
        response.raise_for_status()  # Raise an HTTPError if status != 200

        # Extract filename from the URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If URL doesn’t provide a filename, generate one
        if not filename:
            filename = "downloaded_image.jpg"

        # Full save path
        save_path = os.path.join(folder_name, filename)

        # Save the image in binary mode
        with open(save_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully saved as: {save_path}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Failed to fetch the image: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
