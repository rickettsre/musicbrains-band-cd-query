import os
import musicbrainzngs
import pandas as pd
import datetime as dt

REPORT_TIME = dt.datetime.now()

artists = []
albums = []

# Initialize client details globally
musicbrainzngs.set_useragent("Artist_CD_Scraper", "1.0", "your_email@example.com")

def read_artists():
    try:
        with open("band_list.txt", "r") as bands:
            for line in bands:
                clean_line = line.strip()
                if clean_line:
                    artists.append(clean_line)
    except FileNotFoundError:
        print("Error: 'band_list.txt' not found.")

def search_release(my_artist: str):
    try:
        print(f"Fetching official CDs for: {my_artist}")
        
        # Lucene Query: Match artist exactly, format must be CD, and status must be official.
        # Primary type filtering is done locally because MusicBrainz release search handles nested release-group fields inconsistently.
        query_str = f'artist:"{my_artist}" AND format:cd AND status:official'
        
        offset = 0
        limit = 100
        total_processed = 0
        
        while True:
            # Use pagination with offset to retrieve all results
            search = musicbrainzngs.search_releases(query=query_str, limit=limit, offset=offset)
            release_list = search.get("release-list", [])
            
            if not release_list:
                if offset == 0:
                    print(f"No matching CDs found for {my_artist}")
                break
            
            for item in release_list:
                release_group = item.get("release-group", {})
                primary_type = release_group.get("primary-type", "")
                if primary_type not in {"Album", "EP"}:
                    continue

                title = item.get("title", "Unknown Title")
                status = item.get("status", "Official")
                date = item.get("date", "N/A")
                
                # Extract track count safely from the first medium block
                track_count = "N/A"
                if "medium-list" in item and len(item["medium-list"]) > 0:
                    track_count = item["medium-list"][0].get("track-count", "N/A")

                album = {
                    "band": my_artist,
                    "title": title,
                    "date": date,
                    "tracks": track_count,
                    "status": status,
                }
                albums.append(album)
            
            total_processed += len(release_list)
            
            # MusicBrainz release search returns the total count in release-count.
            result_count = search.get("release-count", 0)
            if result_count == 0 or offset + limit >= result_count:
                break
            
            offset += limit
            print(f"  Fetched {total_processed}/{result_count} items...")
            
        print(f"Successfully processed {total_processed} items for {my_artist}")

    except Exception as e:
        print(f"Error pulling data for {my_artist}: {e}")

def output():
    if not albums:
        print("No data collected. Output files skipped.")
        return
        
    os.makedirs("./output", exist_ok=True)
    df = pd.DataFrame(albums)
    
    # MusicBrainz logs regional variations (US CD, UK CD). 
    # This keeps only the earliest version of each unique album/EP title per band.
    df.sort_values(by=["band", "title", "date"], ascending=[True, True, True], inplace=True)
    df.drop_duplicates(subset=["band", "title"], keep="first", inplace=True)
    
    timestamp = REPORT_TIME.strftime('%d%m%y_%H%M')
    df.to_csv(f"./output/album_info_{timestamp}.csv", index=False)
    df.to_excel(f"./output/album_info_{timestamp}.xlsx", index=False)
    print(f"Saved cleaned records to the ./output/ folder.")

def main():
    read_artists()
    print(f"Loaded bands: {artists}")
    for artist in artists:
        search_release(artist)
    output()

if __name__ == "__main__":
    main()