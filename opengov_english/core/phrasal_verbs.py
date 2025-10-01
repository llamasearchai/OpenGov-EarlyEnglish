class PhrasalVerbs:
    DATA: dict[str, list[str]] = {
        "take": ["take off", "take up", "take over", "take on", "take away"],
        "get": ["get up", "get over", "get along", "get by", "get into"],
        "put": ["put off", "put up with", "put on", "put out"],
        "come": ["come up with", "come across", "come over", "come along"],
        "go": ["go on", "go over", "go through", "go off"],
    }

    def suggest(self, verb: str) -> list[str]:
        return self.DATA.get(verb.lower(), [])
