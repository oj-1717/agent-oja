from config.supported_languages import LANGUAGE_PLUGINS


def analyzer_manager_agent(state):

    all_findings = []

    for file in state["files"]:

        plugin = LANGUAGE_PLUGINS.get(
            file["extension"]
        )

        if not plugin:
            continue

        analyzers = plugin.get_analyzers()

        for analyzer in analyzers:

            findings = analyzer.analyze(file)

            all_findings.extend(findings)

    return {

        "merged_findings": all_findings

    }