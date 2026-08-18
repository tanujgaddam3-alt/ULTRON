from pathlib import Path


class PatchApplier:
    """
    Applies approved patches safely.
    """


    def apply(
        self,
        file_path: str,
        content: str,
    ) -> dict:

        file = Path(file_path)


        if not file.exists():
            return {
                "success": False,
                "error": (
                    f"File not found: {file_path}"
                ),
            }


        try:

            file.write_text(
                content,
                encoding="utf-8",
            )


            return {
                "success": True,
                "file": str(file),
            }


        except Exception as error:

            return {
                "success": False,
                "error": str(error),
            }
