# Concatenate .ts Files Script

# Credits
Developed By Synt4x3rror<br>
Github: [https://github.com/Synt4x3rror](https://github.com/Synt4x3rror)<br>
Version: 1.0.0

# Purpose
A simple script used to sequentially concatenate .ts video files located within a directory. Script uses the last modified date of .ts files in a directory to determine the sequence in which the files will be concatenated. Concatenation is done using the python CV2 library.

# Dependencies
This script was developed using python version 3.14.2. Most dependencies are prebuild with this release, however prior to running this script you should install the following dependencies in your python environment:<br>
- [OpenCV](https://pypi.org/project/opencv-python/) 

# Execution
Copy the [main.py](./main.py) file to a directory containing two or more .ts video files. Execute this script  and wait for it to finish.

I've included a .bat file for Windows users. Make sure to modify the path to your python interpreter prior to executing this script.
