
import requests
import os
from urllib.parse import urlparse

def main():
    print("Dumela, friend!Step into Baobab Fetcher.Strong roots, wide branches,bringing images home from the web to you. 🌳")
    
    url = input("Give us the link, mfethu — let’s fetch your image: ")
    
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch the image
        response = requests.get(url, timeout=20)
        response.raise_for_status()  # Raise exception for bad status codes
    
        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename:
            filename = "downloaded_image.jpg"
            
        # Save the image
        filepath = os.path.join("Fetched_Images", filename)
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        print(f"✓🎉 The image has arrived home in the village: {filename}")
        print(f"✓ Saved safely to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.HTTPError as e:  
        print(f"✗ HTTP error occurred: {e}")   # e.g., 404, 500

    except requests.exceptions.ConnectionError:  
        print("✗ Connection error: Check your internet or the server address.")

    except requests.exceptions.Timeout:  
        print("✗ Timeout: The server took too long to respond.")

    except requests.exceptions.RequestException as e:  
        print(f"✗ Request error: {e}")  # Covers all other request-related issues

    except Exception as e:  
        print(f"✗ An unexpected error occurred: {e}")  # Safety net

if __name__ == "__main__":
    main()