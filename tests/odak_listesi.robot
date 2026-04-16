*** Settings ***
Library           ${CURDIR}/app_keywords.py
Suite Setup       Start App
Suite Teardown    Stop App

*** Test Cases ***
Ana Sayfa Yuklenir
    Home Page Should Contain    Bugunun islerini sakin sakin toparla.
    Summary Should Be           1    1

Yeni Is Eklenir
    Create Task                 Robot Framework kabul testi
    Task List Should Contain    Robot Framework kabul testi
    Summary Should Be           1    2
