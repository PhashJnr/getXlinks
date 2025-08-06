# Link Extractor

This script extracts X/Twitter status links from `input.txt` and saves them to `linkstocomment.txt` in another project folder.

## Usage

1. Place your text with links in `input.txt` in the current directory
2. Run the script: `python extract_links.py`
3. The extracted status links will be saved to `linkstocomment.txt` in the specified output directory

## Features

- **Extracts both HTTP and HTTPS links** with proper `https://` prefix
- **Handles x.com links without prefix** - automatically adds `https://`
- **Filters out direct profile links** - only includes links with `/status`
- **Removes duplicates** - each unique link appears only once
- **Clears the output file** before adding new links
- **Creates the output directory** if it doesn't exist
- **Handles various URL formats** including query parameters
- **Provides detailed feedback** on the extraction process

## What the script extracts

✅ **Status links:** `https://x.com/username/status/123456789`
✅ **Links with query parameters:** `https://x.com/username/status/123456789?s=19`
✅ **Links without https:// prefix:** `x.com/username/status/123456789` → `https://x.com/username/status/123456789`

❌ **Direct profile links:** `https://x.com/username` (excluded)
❌ **Duplicate links** (removed)

## Configuration

You can modify the output path in the script by changing this line:

```python
output_file = Path(r"C:\Users\Dell\Documents\codePlayground\xAuto - Copy\xAuto\linkstocomment.txt")
```

Change the path to your desired output directory path.

## Example

If your `input.txt` contains:

```
Check out this post: https://x.com/user/status/123456789
Another one: x.com/another/status/987654321
Profile link: https://x.com/username (will be excluded)
```

The script will create `linkstocomment.txt` with:

```
https://x.com/user/status/123456789
https://x.com/another/status/987654321
```

Note: Direct profile links without `/status` are automatically filtered out.
