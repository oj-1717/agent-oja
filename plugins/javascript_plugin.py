from analyzers.semgrep_runner import SemgrepRunner


class JavaScriptPlugin:

    @staticmethod
    def get_analyzers():

        return [

            SemgrepRunner()

        ]