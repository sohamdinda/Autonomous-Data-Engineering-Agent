# CSV ingestion module for ADEA

import logging
import time
from pathlib import Path
import pandas as pd

logger = logging.getLogger(__name__)

def load_csv(file_path:str) -> pd.DataFrame:
    """
    Load a CSV file and return a Pandas DataFrame.
    """

    start_time = time.time()
    path = Path(file_path)

    logger.info("Starting CSV ingestion: %s", path)

    try:
        # Check file existence
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        # Check whether it is a file
        if not path.is_file():
            raise ValueError(f"Path is not a file: {path}")

        # Read CSV
        dataframe = pd.read_csv(path)

        # Check whether the DataFrame is empty
        if dataframe.empty:
            raise ValueError(f"CSV file is empty: {path}")

        execution_time = time.time() - start_time

        logger.info(
            "Successfully loaded %d records from %s in %.2f seconds",
            len(dataframe),
            path.name,
            execution_time,
            )
        return dataframe
    
    except Exception:
        logger.exception("CSV ingestion failed: %s", path)
        raise