from analyzers.semgrep_runner import SemgrepRunner


class JavaPlugin:

    @staticmethod
    def get_analyzers():

        return [

            SemgrepRunner()

        ]