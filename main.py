import os
import shutil
import logging
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time


#Created function to handle files with same name and extension; keeping both files newly added duplicate with date/time appended to name
def handleDuplicate(folder_path,file):
    name,ext = os.path.splitext(file)
    #As we cannot join date and time types to filenames(string) so we are converting date-time to str using strftime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") 
    new_filename = f"{name}-{timestamp}{ext}"
    
    return os.path.join(folder_path,new_filename) #returns the final path+ new_filename

#logging file setup using basicConfig
logging.basicConfig(filename="main.log", level=logging.INFO,format="%(asctime)s :- %(levelname)s - %(message)s")

#Categories maps the extension with folder
categories = {
    "Documents": ["pdf", "docx", "txt"],
    "Images": ["jpg", "jpeg", "png"],
    "Audio": ["mp3", "wav"],
    "Videos": ["mp4", "mkv"],
    "Executables": ["exe", "msi"],
    "Spreadsheets": ["xlsx","csv"]
}

logging.info(f"File management system started!")
path = input("Enter folder path: ")
logging.info(f"Target directory set to: {path}")
path = path.strip()

#If path is incorrect or not a folder, terminate the program and return error log
if not os.path.isdir(path):
    logging.error(f"Terminated: {path} is not a directory or invalid!")
    exit()


#Handles batch processes at the start; Run one time for new folders which are not sorted yet
def management(path):
    #Used listdir() to list all files and directories in path, stores each item as a string in files (files -> class 'list')
    files = os.listdir(path)

    
    for file in files:
        #Used join to get complete path of file with filename.ext
        #Here path -> on which directory the file is present, file -> the filename.ext, file_path is used to directly refer to that file in path
        file_path = os.path.join(path,file)
        process_file(file_path) #Calling this function which sorts single files and using that inside for loop until all files are sorted


#Handles single file processes; after batch process is done
def process_file(file_path):
    if os.path.isdir(file_path):
        return #If it is a folder, return takes the flow out of the function, i.e, exit the function

    file = os.path.basename(file_path)
    filename,ext = os.path.splitext(file)
    extension = ext[1:].lower()

    #If a file has no extension, do not perform any operations on it 
    if extension == "":
        logging.info(f"File:{file} skipped because it has no extension!")
        return
    
    #Default folder name
    folder_name = "Others"
    #category.items() returns a tuple with key, value(list) for each key
    for category,value in categories.items():
    #Check for each ext if it exist under specific keys in categories dict.
        if extension in value:
            #If it exists the folder name is overwritten by the key(category) name
            folder_name = category
            break #Exit the loop once the match is found
    
    #Root folder path in which the file will reside
    folder_path = os.path.join(path,folder_name)
    #Complete path folderpath + filename -> Refer directly to file
    dest_path = os.path.join(folder_path,file)
    os.makedirs(folder_path, exist_ok=True) #exits_ok = True mean create dir if not present else skip
   
   #Check if file with same name exists
    if os.path.exists(dest_path):
        #Same folder_path just different filename
        new_dest_path = handleDuplicate(folder_path,file)
                    
        logging.warning(f"{file} already exists in {folder_path}.\nCreated new file {os.path.basename(new_dest_path)} at {folder_path}")
                    
        shutil.move(file_path,new_dest_path) #Move the file to respective folder
        logging.info(f"{file} moved to {new_dest_path}")
    
    #If not directly move it to destination
    else:
        shutil.move(file_path,dest_path)
        logging.info(f"{file} moved to {folder_path}")

#Observer is the engine that watches for new files
#FileSystemEventHandler says the observer what to do if new file is detected
class WatchdogHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        time.sleep(1) #Wait for 1 sec to complete file copying
        logging.info(f"New file detected: {event.src_path}")
        process_file(event.src_path)

management(path)
print("Press 'Ctrl+C' to stop monitoring...")

# Start watchdog for real-time monitoring
event_handler = WatchdogHandler()
observer = Observer()

observer.schedule(event_handler, path=path, recursive=False)
observer.start()

logging.info("Watchdog started. Waiting for new files...")

try:
    while True:
        time.sleep(1) #While True keeps the watchdog running and time.sleep(1) avoids CPU running it constantly
except KeyboardInterrupt:
    observer.stop()
    logging.info("Watchdog stopped by user")

observer.join()
