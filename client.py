import os
import requests
import time
API_URL = "http://127.0.0.1:8000/upload-chunk"

API_KEY = "internship_secret"

CHUNK_SIZE = 1024 * 10


def upload_file(file_path):

    filename = os.path.basename(file_path)

    file_size = os.path.getsize(file_path)

    total_chunks = (
        file_size + CHUNK_SIZE - 1
    ) // CHUNK_SIZE

    print(f"Uploading {filename}")
    print(f"Total chunks: {total_chunks}")

    with open(file_path, "rb") as f:

        chunk_number = 1

        while True:
            chunk_data = f.read(CHUNK_SIZE)

            if not chunk_data:
                break

            files = {
                "file": (
                    filename,
                    chunk_data,
                    "audio/mpeg"
                )
            }

            data = {
                "filename": filename,
                "chunk_number": chunk_number,
                "total_chunks": total_chunks
            }

            headers = {
                "x-api-key": API_KEY
            }

            response = requests.post(
                API_URL,
                files=files,
                data=data,
                headers=headers
            )
            
            if response.status_code != 200:
                print(f"Chunk {chunk_number} failed")
                print(response.text)
                break

            print(
                f"Chunk {chunk_number} uploaded"
            )
            time.sleep(1)

            print(response.json())

            # if chunk_number == 2:
            #     break
            chunk_number += 1


if __name__ == "__main__":

    file_name = input(
        "Enter audio file name: "
    )

    upload_file(file_name)