DISTANCES_KM = {
    frozenset({"Podil", "Obolon"}): 7,
    frozenset({"Podil", "Center"}): 3,
    frozenset({"Center", "Obolon"}): 9,
    frozenset({"Center", "Livoberezhna"}): 8,
    frozenset({"Podil", "Livoberezhna"}): 10,
    frozenset({"Obolon", "Livoberezhna"}): 14,
}


def estimate_price(origin, destination):
    """The price of a trip between districts: 60 UAH to start + 15 UAH per km.

    In a real service there would be a slow request to a map API here,
    so we cache the results (Dispatcher.route_price).
    """
    if origin == destination:
        return 60
    return 60 + 15 * DISTANCES_KM[frozenset({origin, destination})]
