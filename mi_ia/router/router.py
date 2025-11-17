def router(prompt: str):
    p = prompt.lower()

    if p.startswith("#turbo"):
        return ("turbo", prompt.replace("#turbo", "").strip())

    if p.startswith("#rapido"):
        return ("rapido", prompt.replace("#rapido", "").strip())

    if p.startswith("#general"):
        return ("general", prompt.replace("#general", "").strip())

    if p.startswith("#razonar"):
        return ("razonar", prompt.replace("#razonar", "").strip())

    # por defecto: general
    return ("general", prompt)
