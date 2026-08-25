# sort the outliers into txt files of each functional group and bond type for condensing files
# code has some quirks, but I did check that it provided every single file and it does. 
def sort_outliers(file_name):
    data = set()
    add = False
    src = open('outliers_report.txt', 'r')
    output = open(f'outlier_files/{file_name}_outliers.txt', 'w')

    for line in src:
        if line[0:2] == '==':
            if f'_{file_name}_' in line:
                add = True
            else:
                add = False
        else:
            if add == True and line[0] != 'n':
                i = line.find(':') # if this line is the 'no outliers' line, it won't find the ':' and will return -1
                mol = line[0:i] # mol will still be 'no outliers'; not sure why because I tested it seperately and shouldn't but when i tested this code via print it does. 
                print(f'{i}:{mol}')
                if mol != 'no outliers': # this makes mol if the line is 'no outliers' to be 'no outlier'
                    data.add(mol)   

    for id in data:
        print(f'ID: {id}')
        output.write(f'{id}\n')

