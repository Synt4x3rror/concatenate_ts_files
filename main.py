import os
import sys
import logging
import re

from moviepy import VideoFileClip, concatenate_videoclips

# Define logger format
logging.basicConfig(format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %I:%M:%S %p", level=logging.INFO)

# Define current working directory and path to output file
cwd = os.getcwd()
tmp_target_path = os.path.join(cwd, 'temp_out.ts')
target_path = os.path.join(cwd, 'out.ts')

# Define output video codec
# REF: https://zulko.github.io/moviepy/reference/reference/moviepy.video.VideoClip.VideoClip.html#moviepy.video.VideoClip.VideoClip.write_videofile
codec = 'libx264'

# Define number of cores for multithreding operation
cores = os.cpu_count()

def remove_output_file():
    if(os.path.isfile(target_path)):
        try:
            os.unlink(target_path)
        except Exception as e:
            logging.critical(f"An error has occurred while attempting to delete previous output file: {repr(e)}")
            sys.exit(1)


def identify_video_files():
    logging.info("Identifying videos to be merged")

    content = os.listdir(cwd)
    video_list = []

    # Identify .ts files and check last edited date
    for file in content:
        item_path = os.path.join(cwd, file)
        if(re.search(r'\.ts$', file, flags=re.IGNORECASE) and os.path.isfile(item_path)):
            modified = os.path.getmtime(item_path)
            video_list.append({
                'path': item_path,
                'modified': modified
            })

    # Organize list of .ts files according to their last edited date (ascending)
    video_list = sorted(video_list, key=lambda item: item['modified'])

    # Return a list of file paths in order to be stitched
    return [item['path'] for item in video_list]

def main():
    logging.info("Script run start")

    # Remove output file from last run if necessary
    remove_output_file()

    # Identify list of files to be merged
    video_list = identify_video_files()

    # Merge videos and produce output
    logging.info(f"Joining ({len(video_list)}) video files")
    try:


    except Exception as e:
        logging.critical(f'An error has occurred while stitching videos in sequence: {repr(e)}')

    logging.info("Script Finished")


if __name__ == "__main__":
    main()