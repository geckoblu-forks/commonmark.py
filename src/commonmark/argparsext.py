"""Extended argparse file type with file extension checking."""

from argparse import ArgumentTypeError
import os
import sys


class FileType:
    """Extended argparse FileType that checks file extensions."""

    def __init__(self, mode="r", extension=None):
        self._mode = mode
        if extension is None:
            self._extension = None
        else:
            self._extension = [ext.upper() for ext in extension.split(",")]

    def __call__(self, string):
        """Open a file with the given mode and check its extension."""

        # the special argument "-" means sys.std{in,out}
        if string == "-":
            if "r" in self._mode:
                return sys.stdin
            elif "w" in self._mode:
                return sys.stdout
            else:
                raise ArgumentTypeError(f"invalid mode '{self._mode}' with argument '-'")
        # all other arguments are used as file names

        filename = os.path.expanduser(string)

        if "r" in self._mode:
            if not os.path.exists(filename):
                raise ArgumentTypeError(f"doesn't exist: '{string}'")
            if not os.path.isfile(filename):
                raise ArgumentTypeError(f"not a file: '{string}'")
            if self._extension:
                __, ext = os.path.splitext(filename)
                if ext.startswith("."):
                    ext = ext[1:]
                if not ext.upper() in self._extension:
                    raise ArgumentTypeError(f"not an '{self._extension}' file: '{string}'")

        # Try to open but close immediately
        try:
            with open(filename, self._mode, encoding="utf-8") as _fp:
                return filename
        except OSError as ex:
            raise ArgumentTypeError(f"can't open: {ex}") from ex
