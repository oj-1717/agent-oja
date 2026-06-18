from analyzers.semgrep_runner import SemgrepRunner
from analyzers.bandit_runner import BanditRunner
from analyzers.ruff_runner import RuffRunner


class PythonPlugin:

    @staticmethod
    def get_analyzers():

        return [

            SemgrepRunner(),

            BanditRunner(),

            RuffRunner()

        ]