import os

script_dir = os.path.dirname(os.path.abspath(__file__))
source_path = os.path.join(script_dir, "source.txt")
destination_path = os.path.join(script_dir, "destination.txt")

source = destination = None
try:
    # Open source file
    source = os.open(source_path, os.O_RDONLY)
    # Open destination file
    destination = os.open(destination_path,
                          os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
                          0o644)
    # Read and write data
    while True:
        data = os.read(source, 1024)
        if not data:
            break
        while data:
            n = os.write(destination, data)
            data = data[n:]
    print("File data copied successfully")
except OSError as e:
    print("Error:", e)
finally:
    # Close both files
    for fd in (source, destination):
        if fd is not None:
            try:
                os.close(fd)
            except OSError as e:
                print("Error closing file:", e)