import re
import os
from pathlib import Path

def extract_links_from_text(text):
    """Extract URLs from text using regex pattern"""
    # Regex pattern to match URLs with https:// prefix
    url_pattern_with_prefix = r'https?://(?:[-\w.])+(?:[:\d]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:[\w.])*)?)?'
    
    # Regex pattern to match x.com links without https:// prefix
    x_com_pattern = r'\bx\.com/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:[\w.])*)?'
    
    # Find all matches
    links_with_prefix = re.findall(url_pattern_with_prefix, text)
    x_com_links = re.findall(x_com_pattern, text)
    
    # Add https:// prefix to x.com links that don't have it
    all_links = links_with_prefix.copy()
    for link in x_com_links:
        if not link.startswith('http'):
            all_links.append('https://' + link)
    
    # Filter out links that don't have /status (direct profile links)
    status_links = []
    for link in all_links:
        if '/status' in link:
            status_links.append(link)
    
    # Remove duplicates while preserving order
    seen = set()
    unique_links = []
    for link in status_links:
        if link not in seen:
            seen.add(link)
            unique_links.append(link)
    
    return unique_links

def main():
    # Path to input file (in current directory)
    input_file = Path("input.txt")
    
    # Path to output file (in another project folder)
    # You can modify this path as needed
    output_file = Path(r"C:\Users\Dell\Documents\codePlayground\xAuto - Copy\xAuto\linkstocomment.txt")
    
    # Check if input file exists
    if not input_file.exists():
        print(f"Error: {input_file} not found!")
        return
    
    try:
        # Read content from input.txt
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract links
        links = extract_links_from_text(content)
        
        if not links:
            print("No links found in input.txt")
            return
        
        # Create output directory if it doesn't exist
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Clear and write links to output file
        with open(output_file, 'w', encoding='utf-8') as f:
            for link in links:
                f.write(link + '\n')
        
        print(f"Successfully extracted {len(links)} links to {output_file}")
        print("Extracted links:")
        for i, link in enumerate(links, 1):
            print(f"{i}. {link}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main() 