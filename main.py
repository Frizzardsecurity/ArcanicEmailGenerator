#!/usr/bin/python3

import argparse
import re
import os
import sys


# Take in cmd args and help menu
parser = argparse.ArgumentParser(description='A description of program.')
parser.add_argument('-t','--template',type=argparse.FileType('r'),help='.eml template file',required=True)
parser.add_argument('-u','--user-list',type=argparse.FileType('r'),help='Line-separated list of target email addresses',required=True)
parser.add_argument('-d','--output-directory',type=str,help='Name of the directory to store the generated emails',required=True)

args = parser.parse_args()

users = args.user_list.readlines()
emlTemplate = args.template.read()
writeDirectory = args.directory


# Create Directory to store the newly created emails.
def createDirectory():
    print(f"[*] Creating Directory: ", writeDirectory)
    try: 
        os.makedirs(writeDirectory, exist_ok=False)
        print("...Done\n")
    except FileExistsError:
        print(f"[*] Directory already exists, exiting program.")
        sys.exit(1)


# Assign RIDs to users and place in list of dicts.
userList = []
def RIDGeneration():
    print("[*] Generating RIDs.")
    i = 500
    for line in users:
        email = line.strip()
        if email:
            userList.append({"email":email,"rid":i})
            i += 1
        else:
            continue
    print("...Done\n")
    outputEML()
    

# Regex find and replace the .eml template and output file
def outputEML():
    createDirectory()
    print("[*] Writing Emails.")
    for item in userList:
        newEML = re.sub(r"\{\.EMAIL\}", item['email'], emlTemplate)
        newEML = re.sub(r"\{\.RID\}", str(item['rid']), newEML)
        file_name = item['email'].split('@')[0] + '.eml'
        # Save to file.
        writeEmail(file_name, newEML)
    print("...Done\n")


# Write emails to disk.
def writeEmail(file_name, newEML):
    directory = writeDirectory
    filename = str(file_name)
    full_path = os.path.join(directory, filename)
    with open(full_path, 'w') as file:
        file.write(newEML)
        file.close()


# Run program
#createDirectory()
RIDGeneration()
print("[*] Complete\n")

'''
To Do: 
- Stand up web server?
- Create a test-template function
- Create a main() to run it, like a professional...
'''
