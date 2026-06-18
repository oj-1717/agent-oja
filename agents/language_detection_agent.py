from pathlib import Path


LANGUAGE_MAP = {

    ".py": "python",

    ".java": "java",

    ".js": "javascript",

    ".ts": "typescript",

    ".go": "go",

    ".cs": "csharp",

    ".cpp": "cpp",

    ".c": "c",

    ".rb": "ruby",

    ".php": "php"

}


def language_detection_agent(state):

    detected = {}

    for file in state["files"]:

        ext = Path(file["filename"]).suffix.lower()

        language = LANGUAGE_MAP.get(

            ext,

            "unknown"

        )

        detected.setdefault(

            language,

            []

        ).append(file)

    print("\n===== LANGUAGES DETECTED =====")

    for lang, files in detected.items():

        print(lang)

        for f in files:

            print("   ", f["filename"])

    return {

        "language_map": detected

    }