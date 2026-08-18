import subprocess


class TestRunner:
    """
    Runs system validation tests.
    """


    def run(
        self,
        command="pytest",
    ) -> dict:

        try:

            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=300,
            )


            return {
                "success": result.returncode == 0,

                "return_code": result.returncode,

                "output": result.stdout,

                "errors": result.stderr,
            }


        except subprocess.TimeoutExpired:

            return {
                "success": False,

                "error": "Test execution timeout",
            }
