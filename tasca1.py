#!/usr/bin/env python3

from functions import getDataFromCSV
from functions import writeDataToCSV
import re

#Function to generate the total price for each order
def ordersPrices():
    productsData = getDataFromCSV('products.csv')
    ordersData = getDataFromCSV('orders.csv')

    ordersTotalList =[]

    for order in ordersData:

        orderProducts = (re.findall(r'\b\d+\b', order[2])) #From an order get products separated by spaces to a list

        orderPrice = float(0.0)

        for orderItem in orderProducts:

            for product in productsData:

                if orderItem  == product[0]:

                    productPrice = float(product[2])
                    orderPrice = orderPrice+productPrice

        orderTotal = [order[0],str(orderPrice)]
        ordersTotalList.append(orderTotal)

    orderPricesHeader = ['id','euros']
    writeDataToCSV('order_prices.csv',orderPricesHeader,ordersTotalList)

ordersPrices()