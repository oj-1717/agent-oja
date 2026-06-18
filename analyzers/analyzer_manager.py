from analyzers.semgrep_runner import run_semgrep
from analyzers.bandit_runner import run_bandit
from analyzers.ruff_runner import run_ruff


LANGUAGE_ANALYZERS = {

    "python": [

        run_semgrep,

        run_bandit,

        run_ruff

    ],

    "java": [

        run_semgrep

    ],

    "javascript": [

        run_semgrep

    ]

}


def run_analyzers(language_map):

    findings = []

    for language, files in language_map.items():

        analyzers = LANGUAGE_ANALYZERS.get(

            language,

            []

        )

        for file in files:

            for analyzer in analyzers:

                findings.extend(

                    analyzer(file)

                )

    return findings