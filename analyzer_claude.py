"""
AnalyzerClaude - A simple tool for checking website stability.
"""

import requests
import time


def check_website_stability(url, attempts=3, delay=2):
    """
    Check the stability of a website by making multiple HTTP requests.
    
    Args:
        url (str): The URL to check.
        attempts (int): Number of attempts to make (default: 3).
        delay (int): Delay in seconds between attempts (default: 2).
    
    Returns:
        dict: A dictionary with 'status' and either 'url' or 'reason' keys.
              - {"status": "stable", "url": url} if all attempts succeed.
              - {"status": "unstable", "reason": "HTTP error or connection failed"} if any attempt fails.
    """
    for attempt in range(attempts):
        try:
            response = requests.get(url, timeout=5)
            
            if response.status_code != 200:
                return {
                    "status": "unstable",
                    "reason": f"HTTP error or connection failed"
                }
            
            # Add delay between attempts (except after the last attempt)
            if attempt < attempts - 1:
                time.sleep(delay)
        
        except (requests.ConnectionError, requests.Timeout, requests.RequestException):
            return {
                "status": "unstable",
                "reason": "HTTP error or connection failed"
            }
    
    # All attempts succeeded
    return {"status": "stable", "url": url}


if __name__ == "__main__":
    # Example usage
    result = check_website_stability("https://www.google.com", attempts=3, delay=1)
    print(result)
