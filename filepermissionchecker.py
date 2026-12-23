import os
import stat
path = input("enter file path:")
if not os.path.exists(path):
    print("File does not exist")
else:
    mode = os.stat(path).st_mode
    print("Permissions:",stat.filemode(mode))
    print("Readable:",os.access(path,os.R_OK))
    print("Writable:",os.access(path,os.W_OK))
    print("Executable:",os.access(path,os.X_OK))
    print("Octal:",oct(stat.S_IMODE(mode)))
    if mode & stat.S_IWOTH:
        print("Waring:anyone can modify this file")
        