# Leaflet cluster map of talk locations
#
# Run from the repository root. Reads the `location` field from every
# _talks/*.md file, geocodes each distinct location once with
# geopy/Nominatim, and uses getorg to write talkmap/map.html and
# talkmap/org-locations.js for the cluster map at /talkmap.html.
#
# Run automatically by .github/workflows/scrape_talks.yml whenever a talk
# file changes.
import glob
import sys
import time

import frontmatter
import getorg
from geopy import Nominatim

TIMEOUT = 10          # seconds per request
PAUSE = 1.1           # Nominatim allows at most 1 request per second
RETRIES = 3

geocoder = Nominatim(user_agent="entomologist.ca talk map (github.com/irvinejeremy)")
cache = {}            # location text -> geopy Location, so each place is looked up once


def geocode(place):
    if place in cache:
        return cache[place]
    result = None
    for attempt in range(1, RETRIES + 1):
        try:
            time.sleep(PAUSE)
            result = geocoder.geocode(place, timeout=TIMEOUT)
            break
        except Exception as ex:  # timeouts, rate limits, network errors
            print(f"  attempt {attempt} failed for '{place}': {ex}")
            time.sleep(PAUSE * 3 * attempt)
    cache[place] = result
    return result


location_dict = {}
skipped = []

for file in sorted(glob.glob("_talks/*.md")):
    data = frontmatter.load(file).to_dict()
    place = str(data.get("location") or "").strip()
    if not place:
        continue

    title = str(data.get("title") or "").strip()
    venue = str(data.get("venue") or "").strip()
    description = f"{title}<br />{venue}; {place}"

    found = geocode(place)
    if found is None:
        skipped.append(f"{file} ({place})")
        print(f"NOT FOUND: {place}  [{file}]")
        continue
    location_dict[description] = found
    print(f"{place} -> {found.latitude:.4f}, {found.longitude:.4f}")

if not location_dict:
    sys.exit("No talk locations could be geocoded; leaving the existing map unchanged.")

getorg.orgmap.output_html_cluster_map(location_dict, folder_name="talkmap", hashed_usernames=False)
print(f"\nMapped {len(location_dict)} talks across {sum(1 for v in cache.values() if v)} places.")
if skipped:
    print("Skipped (location not found):\n  " + "\n  ".join(skipped))
