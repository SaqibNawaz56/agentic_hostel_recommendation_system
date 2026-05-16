from tools.scraper import scrape_rooms


def _matches_location(room, location):
    if not location:
        return True

    text = f"{room.get('title', '')} {room.get('raw_text', '')}".lower()
    terms = [term for term in location.lower().split() if term]

    return all(term in text for term in terms)


def search_agent(budget, location):
    rooms = scrape_rooms(location)

    filtered = []

    for room in rooms:
        if room["price"] <= budget and _matches_location(room, location):
            filtered.append(room)

    return filtered
