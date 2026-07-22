from pathlib import Path
import shutil
import tempfile


class TempFileStorage:

    def save(
        self,
        file,
        filename: str,
    ) -> str:

        suffix = Path(filename).suffix

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix,
        ) as temp_file:

            shutil.copyfileobj(file, temp_file)

        return temp_file.name