import asyncio
from crawl4ai import AsyncWebCrawler
from datetime import datetime
import os

async def main():
    try:
        url = input("Enter the URL: ")
        
        # Validate URL input
        if not url.strip():
            print("Error: URL cannot be empty")
            return
        
        try:
            async with AsyncWebCrawler() as crawler:
                try:
                    result = await crawler.arun(url)
                    
                    # Getting current date and time
                    now = datetime.now()
                    date_folder = now.strftime("%Y-%m-%d")  
                    time_str = now.strftime("%H-%M-%S")     
                    
                    # Creating folder structure: scraped_data/2025-11-17/
                    folder_path = os.path.join("scraped_data", date_folder)
                    
                    try:
                        os.makedirs(folder_path, exist_ok=True)
                    except Exception as e:
                        print(f"Error': {e}")
                        return
                    
                    # Base filename without extension
                    base_filename = os.path.join(folder_path, f"data_{time_str}")
                    
                    # Write data in HTML and TXT formats
                    try:
                        # Save as HTML with clean table format
                        html_file = f"{base_filename}.html"
                        with open(html_file, 'w', encoding='utf-8') as f:
                            f.write(f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Scraped Data</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; padding: 20px; background: #f5f5f5; }}
        .info {{ background: #fff; padding: 15px; margin-bottom: 20px; border-left: 4px solid #0066cc; }}
        .content {{ background: #fff; padding: 20px; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; background: white; }}
        th {{ background: #0066cc; color: white; padding: 12px; text-align: left; font-weight: bold; }}
        td {{ padding: 12px; border-bottom: 1px solid #ddd; }}
        tr:hover {{ background: #f9f9f9; }}
        a {{ color: #0066cc; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        h2, h3 {{ color: #333; border-bottom: 2px solid #0066cc; padding-bottom: 5px; }}
        img {{ display: none; }}  /* Hide logos and images */
    </style>
</head>
<body>
    <div class="info">
        <strong>Source:</strong> <a href="{url}">{url}</a> | 
        <strong>Scraped:</strong> {date_folder} {time_str.replace('-', ':')}
    </div>
    <div class="content">
{result.html}
    </div>
</body>
</html>""")
                        
                        # Save as TXT
                        txt_file = f"{base_filename}.txt"
                        with open(txt_file, 'w', encoding='utf-8') as f:
                            f.write(f"URL: {url}\n")
                            f.write(f"Date: {date_folder}\n")
                            f.write(f"Time: {time_str.replace('-', ':')}\n")
                            f.write("="*80 + "\n\n")
                            f.write(result.markdown)
                        
                        print(f"\n✓ Data saved successfully!")
                        print(f"Files created:")
                        print(f"  • {os.path.basename(html_file)} (open in browser)")
                        print(f"  • {os.path.basename(txt_file)} (plain text)")
                        print(f"Location: scraped_data/{date_folder}/")
                        print(f"Total characters: {len(result.markdown)}")
                    
                  
                    except Exception as e:
                        print(f"Error': {e}")
                
                except Exception as e:
                    print(f"Error': {e}")
        
        except Exception as e:
            print(f"Error': {e}")
        
    
    except Exception as e:
        print(f"Error': {e}")
        

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
       print(f"Error': {e}")
        


        