from pathlib import Path
import shutil
from datetime import datetime


class BackupManager:
    """
    Creates backups before applying changes.
    """


    def create_backup(
        self,
        file_path: str,
    ) -> str:

        source = Path(file_path)


        if not source.exists():
            raise FileNotFoundError(
                file_path
            )


        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )


        backup = source.with_suffix(
            source.suffix +
            f".backup_{timestamp}"
        )


        shutil.copy2(
            source,
            backup,
        )


        return str(backup)
