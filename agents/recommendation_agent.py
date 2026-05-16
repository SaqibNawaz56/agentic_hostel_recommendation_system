def recommendation_agent(rooms):

    sorted_rooms = sorted(
        rooms,
        key=lambda x: x["total_score"],
        reverse=True
    )

    return sorted_rooms[:5]