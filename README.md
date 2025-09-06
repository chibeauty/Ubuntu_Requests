# Image Downloader

A robust Python script for downloading images from URLs with advanced features including duplicate detection, error handling, and security precautions.

## Features

- **Single & Multiple URL Support**: Download images from single URLs or process multiple URLs concurrently
- **Duplicate Detection**: Prevents downloading duplicate images using MD5 hashing
- **Security Features**: 
  - Content-Type validation to ensure URLs point to images
  - File size limits (10MB maximum)
  - Input validation for URLs
- **Error Handling**: Comprehensive error handling with retry mechanisms
- **Caching**: Built-in caching system to avoid re-downloading images
- **Progress Tracking**: Visual progress bars for batch downloads
- **Logging**: Detailed logging for monitoring and debugging

## Requirements

### Python Dependencies

Install the required packages using pip:

```bash
pip install requests requests-cache validators tqdm tenacity
```

### Required Packages:
- `requests` - HTTP library for downloading images
- `requests-cache` - Caching mechanism for downloaded content
- `validators` - URL validation
- `tqdm` - Progress bars
- `tenacity` - Retry mechanisms
- `urllib3` - URL parsing utilities

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the script:
   ```bash
   python script.py
   ```

## Usage

### Basic Usage

Run the script and enter a URL when prompted:

```bash
python script.py
```

The script will:
1. Prompt you for an image URL
2. Create a `Fetched_Images` directory if it doesn't exist
3. Download and save the image with an appropriate filename
4. Display success/error messages

### Advanced Features

The script includes several advanced features:

#### Duplicate Detection
- Automatically detects and skips duplicate images using MD5 hashing
- Prevents unnecessary downloads and saves bandwidth

#### Security Precautions
- **Content-Type Validation**: Ensures URLs point to actual images
- **File Size Limits**: Prevents downloading files larger than 10MB
- **URL Validation**: Validates URLs before attempting downloads
- **Timeout Protection**: 10-second timeout to prevent hanging requests

#### Error Handling & Retry Logic
- Automatic retry with exponential backoff for failed requests
- Comprehensive error logging
- Graceful handling of network errors, timeouts, and HTTP errors

#### Caching System
- Built-in SQLite-based caching
- 24-hour cache expiration
- Reduces redundant downloads

## File Structure

```
WEEK-6/
├── script.py              # Main script file
├── Fetched_Images/        # Directory for downloaded images (created automatically)
├── image_cache.sqlite     # Cache database (created automatically)
└── README.md             # This file
```

## Configuration

### Modifying Settings

You can modify these settings in the script:

- **File Size Limit**: Change the `10 * 1024 * 1024` value in line 113
- **Cache Duration**: Modify `expire_after=86400` in line 76 (seconds)
- **Timeout**: Adjust `timeout=10` in line 102
- **Retry Attempts**: Change `total=5` in line 77

### Logging

The script uses Python's built-in logging module. Log levels include:
- `INFO`: General information about downloads
- `WARNING`: Non-critical issues (large files, non-image URLs)
- `ERROR`: Download failures and errors

## Error Handling

The script handles various error scenarios:

- **Network Errors**: Connection timeouts, DNS failures
- **HTTP Errors**: 404 Not Found, 403 Forbidden, server errors
- **Invalid URLs**: Malformed or non-existent URLs
- **Non-Image Content**: URLs that don't point to images
- **Large Files**: Files exceeding size limits
- **File System Errors**: Permission issues, disk space problems

## Security Considerations

When downloading files from unknown sources, this script implements several security measures:

1. **Content-Type Validation**: Only downloads files with image MIME types
2. **File Size Limits**: Prevents downloading extremely large files
3. **URL Validation**: Ensures URLs are properly formatted
4. **Timeout Protection**: Prevents hanging connections
5. **Error Isolation**: Failures don't crash the entire process

## Examples

### Download a Single Image
```bash
python script.py
# Enter URL: https://example.com/image.jpg
# Output: Image successfully downloaded and saved as Fetched_Images/image.jpg
```

### Handle Multiple URLs
The script can be extended to handle multiple URLs by modifying the main execution block to accept a list of URLs and process them concurrently.

## Troubleshooting

### Common Issues

1. **Permission Denied**: Ensure you have write permissions in the current directory
2. **Network Timeout**: Check your internet connection and try again
3. **Invalid URL**: Verify the URL is correct and accessible
4. **Large File**: The script has a 10MB limit; modify if needed

### Debug Mode

Enable debug logging by modifying the logging level:
```python
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
```

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool.

## Version History

- **v1.0**: Basic image download functionality
- **v2.0**: Added duplicate detection, security features, and advanced error handling
- **v2.1**: Implemented caching and retry mechanisms
