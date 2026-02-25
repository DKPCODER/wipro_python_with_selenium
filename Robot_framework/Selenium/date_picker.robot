*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}    https://jqueryui.com/datepicker/

*** Test Cases ***
Verify Date Picker
    Open Browser    ${url}    chrome
    Maximize Browser Window
    Set Selenium Implicit Wait    3s

    Select Frame    xpath://iframe[@class='demo-frame']

    Click Element    xpath://input[@id='datepicker']
    Sleep    2s
    Click Element    xpath://a[text()='21']

    Unselect Frame
    Close Browser