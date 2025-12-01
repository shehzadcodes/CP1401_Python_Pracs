# Question 4: Read name from file
# Pseudocode:
#   open name.txt for reading
#   read full text
#   strip whitespace
#   display greeting
#   close file

def question_4():
    in_ifle = open("names.txt", "r")
    name = in_ifle.read().strip()
    in_ifle.close()
    print(f"Greetings {name}!")

# Question 5: Greater than counter
# Pseudocode:
# ask user for filename and threshold
# open file
# for each line:
#   convert to float
#   count lines greater than threshold
#   count total lines
# display results

def question_5():
    filename = input("Filename: ")
    threshold = float(input("Threshold: "))

    in_file = open(filename, "r")

    count_total = 0
    count_above = 0

    print("Processing...")
    for line in in_file:
        value = float(line)
        count_total += 1
        if value > threshold:
            count_above += 1

    in_file.close()
    percentage = (count_above / count_total) * 100
    print(f"{count_above} out of {count_total}  ({percentage:.1f}%) values in {filename}"
          f"are greater than {threshold}.")

# Question 6: File filter
# Pseudocode:
# ask for input filename, output filename, and search string
# open input file for reading
# open output file for writing
# for each line in input file:
#       if search string in line:
#           write line to output file
# close both

def question_6():
    input_name = input("Input filename: ")
    output_name = input("Output filename: ")
    search = input("Search string: ")

    in_file = open(input_name, "r")
    out_file = open(output_name, "w")

    for line in in_file:
        if search in line:
            out_file.write(line)

    in_file.close()
    out_file.close()
    print("Filtering complete.")
