import os

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

UPLOAD_STATUS = {}


def save_chunk(filename, chunk_data):
    file_path = os.path.join(
        UPLOAD_DIR,
        filename + ".part"
    )

    with open(file_path, "ab") as f:
        f.write(chunk_data)

    return file_path


def mark_chunk_received(filename, chunk_number):

    if filename not in UPLOAD_STATUS:
        UPLOAD_STATUS[filename] = {
            "received_chunks": []
        }

    if chunk_number not in UPLOAD_STATUS[filename]["received_chunks"]:
        UPLOAD_STATUS[filename]["received_chunks"].append(chunk_number)

        UPLOAD_STATUS[filename]["received_chunks"].sort()

def get_upload_status(filename):

    return UPLOAD_STATUS.get(
        filename,
        {"received_chunks": []}
    )


def complete_upload(filename):

    part_file = os.path.join(
        UPLOAD_DIR,
        filename + ".part"
    )

    final_file = os.path.join(
        UPLOAD_DIR,
        filename
    )
    if os.path.exists(final_file):
        os.remove(final_file)
        
    if os.path.exists(part_file):
        os.rename(
            part_file,
            final_file
        )
    if filename in UPLOAD_STATUS:
        del UPLOAD_STATUS[filename]

    return final_file