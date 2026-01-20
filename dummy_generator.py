import os

#Created a function to generate dummy files with given extensions
def create_test_environment(target_folder):
    # Extensions to create
    extensions = ['jpg', 'png', 'pdf', 'txt', 'zip', 'docx', 'mp3']
    
    #To handle if target folder does not exists -> here target is the directory where the current script is
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)
        
    for ext in extensions:
        # Create 3 files for each extension
        for i in range(1, 4):
            filename = f"test_file_{i}.{ext}"
            file_path = os.path.join(target_folder, filename) #Relative link only target folder -> script dir and \filename.ext
    
            # This creates an empty file
            with open(file_path, 'w') as f:
                f.write("") 
            #Key note: extensions are just labels os uses to display different types of data
            #Generated files are not real types as real types have extensions headers inside the file, even if it looks empty
            #But here we are just concerned about what's the file ext not about what inside so this method works fine.
    
    # Create one file with NO extension to test your code's edge cases
    with open(os.path.join(target_folder, "README"), 'w') as f:
        f.write("")
    
    #abspath gives the entire path along with the folder created
    print(f"Successfully created dummy files in: {os.path.abspath(target_folder)}")

# Call the function
create_test_environment("dummy_folder")