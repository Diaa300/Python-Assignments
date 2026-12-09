# ---------------------------------------------
# ---        Exceptions Handling             --
# ----  Try  |  Excep  |  Else  |  Finally ----
# --           Advanced Example              --
# ---------------------------------------------

the_file = None
the_tries = 5

while the_tries > 0:

    try:

        print("Etner The File Name With Absloute Path To Open")

        print(f"You Have {the_tries} Tries Left")

        print(r"Example: D:\Python\Files\yourfile.extension")

        file_name_and_path = input("Enter The File Name => : ").strip()

        the_file = open(file_name_and_path, "r")

        print(the_file.read())

        break

    except FileNotFoundError:

        print("File Not Found Be Sure The Name Is Valid")    
    
        the_tries -=1 
    
    except:

        print("Error Happen")

    finally:

        if the_file is not None:

            the_file.close()

            print('File Closed.')        

else:
    print("All Trise Is Done")

     