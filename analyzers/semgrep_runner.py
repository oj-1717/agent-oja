import json
import subprocess

from analyzers.base_analyzer import BaseAnalyzer
from utils.file_manager import create_temp_file


class SemgrepRunner(BaseAnalyzer):

    def analyze(self, file):

        findings = []

        temp_file = create_temp_file(
            file["code"],
            file["extension"]
        )

        try:

            result = subprocess.run(

                [
                    "semgrep",
                    "--config=auto",
                    "--json",
                    temp_file
                ],

                capture_output=True,
                text=True

            )

            output = json.loads(result.stdout)

            for issue in output.get("results", []):

                findings.append({

                    "tool": "Semgrep",

                    "file": file["filename"],

                    "line": issue["start"]["line"],

                    "severity": issue["extra"].get(
                        "severity",
                        "INFO"
                    ),

                    "message": issue["extra"].get(
                        "message",
                        ""
                    )

                })

        except Exception as e:

            findings.append({

                "tool": "Semgrep",

                "file": file["filename"],

                "severity": "ERROR",

                "message": str(e)

            })

        return findings