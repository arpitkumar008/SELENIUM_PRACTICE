# ARPIT KUMAR ,22052013
#---------------------------------------


##QUESTION 1
# from selenium import webdriver
# import time
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/")
#
# driver.find_element('xpath', '(//a[contains(text(),"Books")])[1]').click()
# time.sleep(1)
#
# driver.find_element('xpath', '(//input[@value="Add to cart"])[1]').click()
# time.sleep(1)
#
# driver.find_element('xpath', '//span[text()="Shopping cart"]').click()
# time.sleep(1)
#
# product = driver.find_element('xpath', '//a[@class="product-name"]')
#
# if product.is_displayed():
#     print("Product present")
# else:
#     print("Product is not present")

####################################################################################
##  QUESTION 2


# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/")
# time.sleep(2)
#
#
# driver.find_element("xpath" , '//a[contains(text(),"Electronics")]').click()
# driver.find_element("xpath" , '(//a[@title="Show products in category Cell phones"])[2]').click()


################################################################################
## QUESTION 3

# import time
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
# wait = WebDriverWait(driver, 20)
# driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
# time.sleep(2)
#
# driver.find_element('xpath', '//button[text()="Start"]').click()
#
# wait.until(EC.visibility_of_element_located(('xpath', '//h4[text()="Hello World!"]')))
# text = driver.find_element('xpath', '//h4[text()="Hello World!"]').text
# print(text)





##################################################################################
### QUESTION 4
#import time
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option('detach', True)
# driver = webdriver.Chrome(options=opts)
# driver.get("https://the-internet.herokuapp.com/dynamic_controls")
# remove_button = driver.find_element('xpath', "//button[text()='Remove']")
# remove_button.click()
# wait = WebDriverWait(driver, 10)
# add_button = wait.until(
#     EC.element_to_be_clickable(('xpath', "//button[text()='Add']"))
# )
# add_button.click()
#



##########################################################################
# #Question 5
# import time
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option('detach', True)
# driver.get("https://demoqa.com/select-menu")
#
# wait = WebDriverWait(driver,10)
# dropdown = wait.until(EC.element_to_be_clickable(('id',"withOptGroup")))
# dropdown.click()
#
# option = wait.until(EC.element_to_be_clickable(('xpath',"//div[text()='Group 2, option 1']")))
# option.click()
# selected_value = driver.find_element('xpath',"//div[@id='withOptGroup']//div[contains(@class,'singleValue')]").text
#
# print("Selected Value:",selected_value)
#
# if selected_value == "Group 2, option 1":
#     print("Verification Passed")
# else:
#     print("Verification Failed")
########################################################################################
##Question 6
# import time
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait ,Select
# from selenium.webdriver.support import expected_conditions as EC
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option('detach', True)
# driver = webdriver.Chrome(options=opts)
# driver.get("https://demoqa.com/select-menu")
#
# # Scroll to Standard multi select dropdown
# dropdown = driver.find_element('id', "cars")
# driver.execute_script("arguments[0].scrollIntoView();", dropdown)
#
#
# select = Select(dropdown)
#
#
# select.select_by_visible_text("Volvo")
# select.select_by_visible_text("Saab")
# select.select_by_visible_text("Opel")
#
#
# selected_options = select.all_selected_options
#
# print("Selected Options:")
# for option in selected_options:
#     print(option.text)

######################################################################################
#ques 7
# import time
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
# ac = ActionChains(driver)
#
# driver.get("https://demoqa.com/menu/")
# time.sleep(2)
#
# main_item = driver.find_element("xpath","//a[text()='Main Item 2']")
# ac.move_to_element(main_item).perform()
# time.sleep(2)
#
# sub_list = driver.find_element("xpath","//a[text()='SUB SUB LIST »']")
# ac.move_to_element(sub_list).perform()
# time.sleep(2)
#
# sub_item = driver.find_element("xpath","//a[text()='Sub Sub Item 1']")
# ac.move_to_element(sub_item).click().perform()

#####################################################################################################
# #ques 8
# import time
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains

# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)

# driver = webdriver.Chrome(opts)
# ac = ActionChains(driver)
#
# driver.get("https://demoqa.com/droppable")
# time.sleep(2)
#
# source = driver.find_element("xpath",'//div[@id="draggable"]')
# target = driver.find_element("xpath","//div[@id='droppable']")
#
# ac.drag_and_drop(source,target).perform()
# time.sleep(2)
#
# text = driver.find_element("xpath","//div[@id='droppable']/p").text
# print(text)
# time.sleep(2)
# driver.close()

########################################################################################
#ques 9
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get("https://the-internet.herokuapp.com/javascript_alerts")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//button[text()='Click for JS Confirm']").click()
# time.sleep(1)
#
# alert = driver.switch_to.alert
# alert.accept()
#
# result = driver.find_element("id","result").text
# print(result)
#
# if result == "You clicked: Ok":
#     print("Verification Passed")
# else:
#     print("Verification Failed")

####################################################################################################




#ques 10
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get("https://the-internet.herokuapp.com/upload")
# time.sleep(2)
#
# file_path = r"C:\Users\KIIT\PycharmProjects\selenium_training\training\hello.txt"
#
# driver.find_element("id","file-upload").send_keys(file_path)
# time.sleep(2)
#
# driver.find_element("id","file-submit").click()
# time.sleep(2)
#
# uploaded_file = driver.find_element("id","uploaded-files").text
# print(uploaded_file)
#
# time.sleep(1)
# driver.close()


#############################################################################
###QUEST 14

'''Steps to Read Data from Excel

Import xlrd

Provide the path of the Excel file

Open the workbook

Open the worksheet

Convert worksheet into rows

Iterate through rows

Access values using .value

Example:

import xlrd

path = "file_path.xlsx"

workbook = xlrd.open_workbook(path)

worksheet = workbook.sheet_by_name("Sheet1")

rows = worksheet.get_rows()

for row in rows:
    print(row[0].value, row[1].value, row[2].value)'''
#########################################################################################################
#QUEST 15

'''XPath Syntax
1️. Using Attribute
 //tagname[@attribute="value"]

Example

 //input[@id="user-name"]
2️. Using Text
 //tagname[text()="text"]

Example

 //a[text()="Books"]
3️. Group Indexing
 (//tagname[@attribute="value"])[index]

Example

 (//input[@type="text"])[2]
4️. Using Contains
 //tagname[contains(text(),"partial_text")]

Example

 //span[contains(text(),"Products")]'''
##########################################################################################













