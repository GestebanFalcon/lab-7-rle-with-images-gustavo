import console_gfx
from util import to_hex_string, count_runs, encode_rle, get_decoded_length, decode_rle, string_to_data, to_rle_string, string_to_rle

def execute_command(option):
    match option:
        case 1:
            file_to_load = input("Enter name of file to load: ")
            console_gfx.load_file(file_to_load)
        case 2:
            console_gfx.load_file(console_gfx.test_image)
            print("Test image data loaded.")
        case 3:
            print("yo")
            
        

def display_menu():
    prompting = True
    option
    while prompting:
        menu_text = """RLE Menu
--------
0. Exit
1. Load File
2. Load Test Image
3. Read RLE String
4. Read RLE Hex String
5. Read Data Hex String
6. Display Image
7. Display RLE String
8. Display Hex RLE Data
9, Display Hex Flat Data
"""
        print(menu_text)
        res = input("Select a Menu Option: ")
        try:
            option = int(res)
            prompting = False
        except ValueError as err:
            print("Error: please chose a valid option") 
            return -1
    return option


print("Welcome to the RLE image encoder!\n")
print("Displaying Spectrum Image:")

console_gfx.display_image(console_gfx.test_rainbow)
print("\n")
is_running = True
while (is_running):
    option = display_menu()
    if option < 0 or option > 9:
        continue
    execute_command(option)
