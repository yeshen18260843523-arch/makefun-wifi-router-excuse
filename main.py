"""A router explains, in its own blinking-light voice, why the call died."""


def router_confesses() -> str:
    blinking_lights_say = (
        "Sorry I dropped your call — your neighbor's microwave was "
        "telling me secrets in Morse and I simply had to listen."
    )
    return blinking_lights_say


if __name__ == "__main__":
    excuse_from_the_shelf = router_confesses()
    if len(excuse_from_the_shelf) > 160:
        raise ValueError("router excuse ran past 160 characters")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(excuse_from_the_shelf + "\n")
    except OSError:
        pass
    print(excuse_from_the_shelf)
