import requests

API_URL = "https://screener.git-screener.com/analyze"

def main():
    print("\n=== GITHUB REPO SCREENER CLI ===")
    
    while True:
        url = input("\nEnter GitHub URL (or 'q' to quit): ").strip()
        if url.lower() == 'q':
            break
            
        if not url.startswith("http"):
            print("Invalid URL.")
            continue
            
        print(f"[...] Sending request to Backend...")
        
        try:
            resp = requests.post(API_URL, json={"url": url})
            if resp.status_code == 200:
                print("\n" + resp.json().get("result", "No result"))
            else:
                print(f"Server Error: {resp.status_code}")
                try:
                    print(resp.json())
                except:
                    print(resp.text)
        except Exception as e:
            print(f"Connection Failed: {e}")

if __name__ == "__main__":
    main()