# MusicBrainz Band CD Query

A Python tool that queries the MusicBrainz database to retrieve official CD releases for a list of musical artists. This script automatically fetches album information, removes duplicates (regional variations), and exports the results to CSV and Excel formats.

## Project Description

This project automates the process of gathering official CD discography data for multiple artists from the MusicBrainz API. It's useful for:
- Building comprehensive music libraries
- Researching artist discographies
- Creating album inventories
- Generating reports of official releases

The tool:
- Reads artist names from a text file
- Queries MusicBrainz for official CD releases matching Albums and EPs
- Filters out regional duplicates (e.g., US CD, UK CD variants)
- Exports results to both CSV and Excel formats with timestamps

## Requirements

- Python 3.x
- Dependencies listed in `requirements.txt`:
  - `musicbrainzngs` - MusicBrainz API client
  - `pandas` - Data processing and export
  - `openpyxl` - Excel file support

## Installation

1. Clone the repository
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Prepare the Artist List

Edit `band_list.txt` and add artist names, one per line. Example:
```
AC/DC
Metallica
Guns N' Roses
```

### 2. Run the Script

```bash
python main_test.py
```

The script will:
- Load all artist names from `band_list.txt`
- Query MusicBrainz for each artist's official CD releases
- Display progress in the console
- Generate output files in the `./output/` folder

### 3. View Results

The script generates two output files with timestamps:
- `album_info_DDMMYY_HHMM.csv` - Comma-separated values format
- `album_info_DDMMYY_HHMM.xlsx` - Excel spreadsheet format

Both files contain the following columns:
- **band** - Artist name
- **title** - Album/EP title
- **date** - Release date
- **tracks** - Number of tracks
- **status** - Release status (Official)

## Example Output

| band | title | date | tracks | status |
|------|-------|------|--------|--------|
| AC/DC | Back in Black | 1980-07-25 | 10 | Official |
| AC/DC | For Those About to Rock We Salute You | 1981-11-23 | 10 | Official |

## Features

- **Pagination Support** - Automatically handles large result sets from MusicBrainz
- **Duplicate Removal** - Filters regional variations to keep only the earliest release date per album
- **Error Handling** - Gracefully handles missing files and API errors
- **Progress Tracking** - Displays fetching progress for large queries
- **Batch Processing** - Processes multiple artists efficiently
