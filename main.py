import os
import sys
import logging
import re
import cv2

# Define logger format
logging.basicConfig(format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %I:%M:%S %p", level=logging.INFO)

# Define current working directory and path to output file
cwd = os.getcwd()
target_path = os.path.join(cwd, 'out.ts')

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

def delete_src_videos(video_list):
    for pth in video_list:
        try:
            os.remove(pth)
        except Exception:
            pass

def main(src_delete=False):
    logging.info("Script run start")

    # Remove output file from last run if necessary
    remove_output_file()

    # Identify list of files to be merged
    video_list = identify_video_files()

    # Determine Bitrate and resolution from the 1st file -  Will be used to set output parameters
    sample = cv2.VideoCapture(video_list[0])
    resolution = (int(sample.get(cv2.CAP_PROP_FRAME_WIDTH)),
                  int(sample.get(cv2.CAP_PROP_FRAME_HEIGHT)))
    fps = sample.get(cv2.CAP_PROP_FPS)

    sample.release()
    del sample

    # Merge videos and produce output
    logging.info(f"Joining [{len(video_list)}] video files")
    count = 1
    try:
        output = cv2.VideoWriter(target_path, cv2.VideoWriter_fourcc(*'MPEG'), fps, resolution)
        for pth in video_list:
            logging.info(f"Processing video [{count} / {len(video_list)}]")
            current = cv2.VideoCapture(pth)
            while current.isOpened():
                r, frame = current.read()
                if not r:
                    break
                output.write(frame)
            count += 1

        output.release()

    except Exception as e:
        logging.critical(f'An error has occurred while stitching videos in sequence: {repr(e)}')

    if(src_delete):
        delete_src_videos(video_list)

    logging.info("Script Finished")


if __name__ == "__main__":
    src_delete = bool(sys.argv[1]) if len(sys.argv) > 1 else False
    main(src_delete)