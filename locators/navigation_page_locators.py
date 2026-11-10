from selenium.webdriver.common.by import By


class NavigationPageLocators():

   BUTTON_CONSTRUCTOR = (By.XPATH, "//header//a[contains(@class, 'AppHeader_header__link') and (contains(., 'Конструктор') or @href='/')]")
   BUTTON_ORDER_FEED = (By.XPATH, "//header//a[contains(@class, 'AppHeader_header__link') and contains(., 'Лента Заказов')]")



   