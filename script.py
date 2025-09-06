""" Create a Python script that:

Prompts the user for a URL containing an image

Creates a directory called "Fetched_Images" if it doesn't exist

Downloads the image from the provided URL

Saves it to the Fetched_Images directory with an appropriate filename

Handles errors gracefully, respecting that not all connections succeed

Requirements
"""

import os
import requests

def fetch_image(url):
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    try:
        response = requests.get(url)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename from URL or generate one
        filename = os.path.basename(url) or "downloaded_image.jpg"
        filepath = os.path.join("Fetched_Images", filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"Image successfully downloaded and saved as {filepath}")

    except requests.RequestException as e:
        print(f"Error fetching image: {e}")

if __name__ == "__main__":
    image_url = input("Enter the URL of the image: ")
    fetch_image(image_url)


# Modify the program to handle multiple URLs at once.

import os
import requests
from urllib.parse import urlparse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List
import logging
import sys
import validators
import time
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry
from tqdm import tqdm
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from requests.exceptions import RequestException, HTTPError, ConnectionError, Timeout
from requests_cache import CachedSession



# Implement precautions that you should  take when downloading files from unknown sources.

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)



# Implement a feature that prevents downloading duplicate images.

def create_session():
    session = CachedSession('image_cache', backend='sqlite', expire_after=86400)  # Cache for 1 day
    retries = Retry(total=5, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retries)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    return session
session = create_session()
downloaded_hashes = set()
def get_image_hash(content):
    import hashlib
    return hashlib.md5(content).hexdigest()
def is_duplicate(content):
    image_hash = get_image_hash(content)
    if image_hash in downloaded_hashes:
        return True
    downloaded_hashes.add(image_hash)
    return False
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10), retry=retry_if_exception_type(RequestException))
def fetch_image(url: str, session: requests.Session):
    

# Implement what HTTP headers might be important to check before saving the response content.
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    try:
        response = session.get(url, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

        # Check Content-Type header
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image/'):
            logger.warning(f"URL does not point to an image: {url}")
            return

        # Check Content-Length header
        content_length = response.headers.get('Content-Length')
        if content_length and int(content_length) > 10 * 1024 * 1024:  # 10 MB limit
            logger.warning(f"Image too large to download: {url}")
            return

        # Check for duplicate images
        if is_duplicate(response.content):
            logger.info(f"Duplicate image found, skipping download: {url}")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or f"downloaded_image_{int(time.time())}.jpg"
        filepath = os.path.join("Fetched_Images", filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        logger.info(f"Image successfully downloaded and saved as {filepath}")

    except (HTTPError, ConnectionError, Timeout) as e:
        logger.error(f"Network error fetching image from {url}: {e}")
    except RequestException as e:
        logger.error(f"Error fetching image from {url}: {e}")
    except Exception as e:
        logger.error(f"Unexpected error: {e}")



