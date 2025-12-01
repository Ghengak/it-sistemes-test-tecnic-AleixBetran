#!/usr/bin/env python3

import unittest
import pathlib as pl
import os
from tasca1 import ordersPrices
from tasca2 import productCustomers
from tasca3 import customerRanking
from functions import getDataFromCSV

#Check if list from tasca3 is sorted
def is_sorted_descending(lst):
    return all(float(lst[i][3]) >= float(lst[i+1][3]) for i in range(len(lst)-1))
               
class TestTasks(unittest.TestCase):
    
    #Tasca1
    def testOrderPrice(self):
        ordersPrices()
        if pl.Path('order_prices.csv').resolve().is_file():
            orderPricesData = getDataFromCSV('order_prices.csv')
            self.assertEqual(orderPricesData[0][1],'18.943120182823662')
            os.remove('order_prices.csv') #Delete files after completing the test
        else:
            raise AssertionError("File does not exist: %s" % 'order_prices.csv')
    
    #Tasca2
    def testProductsCustomer(self):
        productCustomers()
        if pl.Path('product_customers.csv').resolve().is_file():
            customerProductsData = getDataFromCSV('product_customers.csv')
            self.assertEqual(customerProductsData[0][1],'0 22 20 28 40 32 5 45 37 38 6 44 50 24 54 59 15 21 34 19 47 48 46 10 17 29')
            os.remove('product_customers.csv') #Delete files after completing the test
        else:
            raise AssertionError("File does not exist: %s" % 'product_customers.csv')
     
    #Tasca3
    def testCustomerRanking(self):
        customerRanking()
        if pl.Path('customer_ranking.csv').resolve().is_file():
            customerRankingData = getDataFromCSV('customer_ranking.csv')
            self.assertEqual(customerRankingData[0][0],'34') and self.assertEqual(customerRankingData[0][1],'Samuel') and self.assertEqual(customerRankingData[0][2],'Lavoisier') and self.assertEqual(customerRankingData[0][3],145.25433593084847)
            self.assertTrue(is_sorted_descending(customerRankingData))
            os.remove('customer_ranking.csv') #Delete files after completing the test
        else:
            raise AssertionError("File does not exist: %s" % 'customer_ranking.csv')

if __name__=="__main__": 
    unittest.main()
