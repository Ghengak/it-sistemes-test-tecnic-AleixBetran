#!/usr/bin/env python3

from functions import getDataFromCSV
from functions import writeDataToCSV
import re

#Function to get which products the customers purchased
def productCustomers():

    productsData = getDataFromCSV('products.csv')
    ordersData = getDataFromCSV('orders.csv')

    productsCustomerList = []
    for product in productsData:

        customerProductsTotal = []
        productCustomers=[]

        for order in ordersData:

            orderProducts = (re.findall(r'\b\d+\b', order[2])) #From an order get products separated by spaces to a list

            for item in orderProducts:

                if product[0] == item[0]:
                    productCustomers.append(order[1])

        customerProductsTotal = [product[0]," ".join(dict.fromkeys(productCustomers))]
        productsCustomerList.append(customerProductsTotal)

    productCustomersHeader = ['id','customer_ids']
    writeDataToCSV('product_customers.csv',productCustomersHeader,productsCustomerList)

productCustomers()