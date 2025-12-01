#!/usr/bin/env python3
import csv
import re

#Extract data from csv file to a list
def getDataFromCSV(file: str):
    with open(file, newline='') as f:
        reader = csv.reader(f)
        rawData = list(reader)
        data = rawData[1:] #Remove csv headers and get only the data
    return data

#Write data to CSV file
def writeDataToCSV(file: str, fileHeaders: list, data: list):
    with open(file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(fileHeaders)
        writer.writerows(data)