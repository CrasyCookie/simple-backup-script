#!/usr/bin/env python3

import logging
import argparse
import time
import shutil

from pathlib import Path

logger = logging.getLogger(__name__)

def empty_directory(directory):
    for item in directory.iterdir():
        if item.is_dir():
            shutil.rmtree(item)
        elif item.is_file():
            item.unlink()
        else:
            logger.warning(
                f"Unknown thing in {directory}: {item.name}\n" + \
                "\tUnable to remove"
            )

def parse_args():
    parser = argparse.ArgumentParser(
        description="Backups directories."
    )

    parser.add_argument(
        "source",
        type=str,
        help="Server directory"
    )
    parser.add_argument(
        "destination",
        type=str,
        help="Backups directory"
    )
    parser.add_argument(
        "timeframe",
        type=str,
        choices=("yearly", "monthly", "weekly", "daily"),
        help="One of: yearly, monthly, weekly or daily"
    )
    parser.add_argument(
        "--remove-other-backups",
        action="store_true",
        help="Remove other backups in the timeframe."
    )

    return parser.parse_args()

def main(args):
    gmtime = time.gmtime()
    isotime = time.strftime("%Y-%m-%dT%H:%M:%SZ", gmtime)
    timeframe = args.timeframe.lower()
    source = Path(args.source)
    backup_dir = Path(f"{args.destination}/{timeframe}")
    destination = Path(f"{backup_dir}/{isotime}")
    
    backup_dir.mkdir(exist_ok=True)

    if not source.is_dir():
        logger.fatal("SOURCE isn't a directory")
        exit(1)

    if args.remove_other_backups:
        logger.info(f"Emptying {backup_dir}")
        empty_directory(backup_dir)

    logger.info(f"Copying {str(source)} to {str(destination)}")
    if source.is_dir():
        shutil.copytree(source, destination)
    else:
        shutil.copy2(source, destination)


if __name__ == "__main__":
    args = parse_args()
    main(args)
