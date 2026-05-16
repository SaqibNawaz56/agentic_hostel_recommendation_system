def analysis_agent(rooms, budget=None, location=""):

    analyzed = []

    for room in rooms:
        room = room.copy()
        price = room["price"]

        if budget:
            room["price_score"] = max(1, round((budget - price) / budget * 10, 1))
        else:
            room["price_score"] = max(1, round(10 - (price / 10000), 1))

        room_text = f"{room.get('title', '')} {room.get('raw_text', '')}".lower()
        location_terms = [term for term in location.lower().split() if term]
        matched_terms = sum(1 for term in location_terms if term in room_text)

        if location_terms:
            room["location_score"] = round((matched_terms / len(location_terms)) * 10, 1)
        else:
            room["location_score"] = 5

        room["safety_score"] = 8

        room["total_score"] = (
            room["price_score"] +
            room["location_score"] +
            room["safety_score"]
        )

        analyzed.append(room)

    return analyzed
