import os

def create_file(filename):
    try:
        with open(filename, 'x') as f:
            print(f"FileName {filename} successfully created...")
    except FileExistsError:
        print(f"FileName {filename} already exists")
    except Exception as E:
        print("An error occured")

def view_all_files():
    files = os.listdir()
    if not files:
        print("files not found")
    else:
        print("files in directories")
        for file in files:
         print(file)

def delete_file(filename):
    try:
        os.remove(filename)
        print(f"{filename} has been deleted Successfully")
    except FileNotFoundError:
        print("file not found")
    except Exception as e:
        print("an error occured")

def read_file(filename):
    try:
        with open("sample.txt", "r") as f:
            content = f.read()
            print(f"Content of {filename}:\n{content}")
    except FileNotFoundError:
        print("file not found")
    except Exception as e:
        print("an error occured")

def edit_file(filename):
    try:
        with open("sample.txt", "a") as f:
            content = input("Enter The data to add")
            f.write(content + "\n")
    except FileNotFoundError:
           print("file not found")
    except Exception as e:
        print("an error occured")

def main():
    while True:
        print("File Management App")
        print("1: Create File")
        print("2: View all Files")
        print("3: Delete File")
        print("4: Read File")
        print("5: Edit File")
        print("6: Exit")

        choice = input("Enter Your Choice(1-6)= ")
        
        if choice == "1":
            filename = input("Enter the filename to create = ")
            create_file(filename)
        elif choice == "2":
            view_all_files()

        elif choice == "3":
             filename = input("Enter the filename to delete = ")
             delete_file(filename)

        elif choice == "4":
             filename = input("Enter the filename to read = ")
             read_file(filename)
        
        elif choice == "5":
             filename = input("Enter the filename to edit = ")
             edit_file(filename)

        elif choice == "6":
             filename = input("Closing The App")
             break
        else:
            print("Invalid Choice")
    
if __name__ == "__main__":
    main()
