import console_gfx

def to_hex_string(data):
    hex_string = ""
    for i in data:
        hex_string += hex(i)[2:]
    return hex_string

def count_runs(flat_data):
    runs = 0
    prev = -1
    for current in flat_data:
        if current != prev:
            runs += 1
        prev = current
    return runs

def encode_rle(flat_data):
    count = 1
    prev = -1
    res = []
    for index, current in enumerate(flat_data):
        if index == 0:
            prev = current
            continue
        if current == prev:
            count += 1
        if current != prev or index == len(flat_data) - 1:
            res.append(count)
            res.append(prev)
            count = 1
        prev = current
    return res
    
def get_decoded_length(rle_data):
    res = 0
    for i in rle_data[::2]:
        res +=1
    return res

def decode_rle(rle_data):
    res = []
    for index, length in enumerate(rle_data[::2]):
        value = rle_data[index * 2 + 1]
        res += [value] * length
    return res

def string_to_data(data_string):
    res = []
    for char in data_string:
        value = int(char, 16)
        res.append(value)
    return res

def to_rle_string(rle_data):
    rle_string = ""
    for i in len(rle_data) / 2:
        index = 2 * i
        length = str(rle_data[index])
        value = hex(rle_data[index + 1])
        rle_string += length
        rle_string += value
        rle_string += ':'
    return rle_string

def string_to_rle(rle_string):
    rle_data = []
    rle_string_lengths = []
    count = 0
    for index, char in enumerate(rle_string):
        count += 1
        if char == ':':
            count -= 1
            rle_string_lengths.append(count)
            count = 0
        elif index == len(rle_string) - 1:
            rle_string_lengths.append(count)
            count = 0

    index = 0
    for string_length in rle_string_lengths:
        index += string_length
        run_length = int(rle_string[index - run_length : index - 1])
        value = int(rle_string[index - 1], 16)
        rle_data.append(run_length)
        rle_data.append(value)
    return rle_data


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
