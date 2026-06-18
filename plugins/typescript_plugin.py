from analyzers.semgrep_runner import SemgrepRunner


class TypeScriptPlugin:

    @staticmethod
    def get_analyzers():

        return [

            SemgrepRunner()

        ]