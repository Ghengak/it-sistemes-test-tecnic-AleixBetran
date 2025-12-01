#!/usr/bin/env python3

from functions import getDataFromCSV
from functions import writeDataToCSV
import re

#Function to get the amount of euros expended in orders from the costumers in descending order
def customerRanking():

    productsData = getDataFromCSV('products.csv')
    ordersData = getDataFromCSV('orders.csv')
    customersData = getDataFromCSV('customers.csv')

    customerRankData = []
    for customer in customersData:

        productsPrice = 0.0

        for order in ordersData:

            if order[1] == customer[0]:

                orderProducts = (re.findall(r'\b\d+\b', order[2])) #From an order get products separated by spaces to a list

                for item in orderProducts:

                    for product in productsData:

                        if item == product[0]:

                            productsPrice = productsPrice+float(product[2])

        customerRankData.append([customer[0],customer[1],customer[2],productsPrice])

    customerRankDataSorted = sorted(customerRankData, key=lambda x: x[3] ,reverse=True)

    customerRankingHeader = ['id','firstname','lastname','total_euros']
    writeDataToCSV('customer_ranking.csv',customerRankingHeader,customerRankDataSorted)

customerRanking()

